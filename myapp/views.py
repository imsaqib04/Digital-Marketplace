from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Order
from .forms import ProductForm
from django.conf import settings
import razorpay
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.db.models import Sum
import datetime

# --- User Authentication Views ---

def register_view(request):
    """Handles user registration."""
    if request.user.is_authenticated:
        return redirect('index')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'myapp/register.html', {'form': form})

def login_view(request):
    """Handles user login."""
    if request.user.is_authenticated:
        return redirect('index')
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            # Redirect to the next page if it exists, otherwise to index
            next_url = request.GET.get('next')
            if next_url:
                return redirect(next_url)
            return redirect('index')
    else:
        form = AuthenticationForm()
    return render(request, 'myapp/login.html', {'form': form})

def logout_view(request):
    """Handles user logout."""
    if request.method == 'POST':
        logout(request)
        return redirect('index')
    # It's better to redirect even for GET requests to prevent accidental logout
    return redirect('index')

# --- Product and Core Views ---

def index(request):
    """Displays all products on the homepage."""
    products = Product.objects.all()
    return render(request, 'myapp/index.html', {'products': products})

def detail(request, id):
    """Displays the details of a single product."""
    product = get_object_or_404(Product, id=id)
    return render(request, 'myapp/detail.html', {'product': product})

@login_required
def create_product(request):
    """Allows a logged-in user to create a new product."""
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            # Assign the logged-in user as the seller
            product.seller = request.user
            product.save()
            return redirect('dashboard')
    else:
        form = ProductForm()
    return render(request, 'myapp/create_product.html', {'form': form})

@login_required
def edit_product(request, id):
    """Allows the seller to edit their product."""
    # Ensure only the seller can edit the product
    product = get_object_or_404(Product, id=id, seller=request.user)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ProductForm(instance=product)
    return render(request, 'myapp/edit_product.html', {'form': form, 'product': product})

@login_required
def delete_product(request, id):
    """Allows the seller to delete their product."""
    # Ensure only the seller can delete the product
    product = get_object_or_404(Product, id=id, seller=request.user)
    if request.method == 'POST':
        product.delete()
        return redirect('dashboard')
    return render(request, 'myapp/delete_product.html', {'product': product})

# --- Dashboard and Sales Views ---

@login_required
def dashboard(request):
    """Shows the products listed by the current logged-in user (seller)."""
    # Changed filter from 'user' to 'seller'
    products = Product.objects.filter(seller=request.user)
    return render(request, 'myapp/dashboard.html', {'products': products})

@login_required
def my_purchases(request):
    """Shows all orders/purchases made by the current logged-in user."""
    # Querying by the 'customer' foreign key is more reliable than email
    orders = Order.objects.filter(customer=request.user).order_by('-order_date')
    return render(request, 'myapp/purchases.html', {'orders': orders})

@login_required
def sales(request):
    """Displays sales statistics for the logged-in seller."""
    # Correctly filter orders related to products sold by the current user
    orders = Order.objects.filter(product__seller=request.user)
    total_sales = orders.aggregate(Sum('amount'))['amount__sum'] or 0

    # 365 day sales sum
    last_year = datetime.date.today() - datetime.timedelta(days=365)
    # Corrected field name from 'created_on' to 'order_date'
    yearly_sales = orders.filter(order_date__gt=last_year).aggregate(Sum('amount'))['amount__sum'] or 0

    # 30 day sales sum
    last_month = datetime.date.today() - datetime.timedelta(days=30)
    monthly_sales = orders.filter(order_date__gt=last_month).aggregate(Sum('amount'))['amount__sum'] or 0

    # 7 day sales sum
    last_week = datetime.date.today() - datetime.timedelta(days=7)
    weekly_sales = orders.filter(order_date__gt=last_week).aggregate(Sum('amount'))['amount__sum'] or 0

    # Daily sales for the past 30 days for charting
    daily_sales_sums = orders.filter(order_date__gt=last_month).values('order_date__date').order_by('order_date__date').annotate(sum=Sum('amount'))

    # Sales per product
    product_sales_sums = orders.values('product__name').order_by('product__name').annotate(sum=Sum('amount'))

    context = {
        'total_sales': total_sales,
        'yearly_sales': yearly_sales,
        'monthly_sales': monthly_sales,
        'weekly_sales': weekly_sales,
        'daily_sales_sums': daily_sales_sums,
        'product_sales_sums': product_sales_sums,
    }
    return render(request, 'myapp/sales.html', context)

# --- Payment and Order Processing Views ---

@login_required
def create_order(request, id):
    """Initiates the Razorpay payment order."""
    product = get_object_or_404(Product, id=id)
    
    # Check if user is trying to buy their own product
    if product.seller == request.user:
        return redirect('invalid') # Redirect to an 'invalid action' page

    client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
    order_amount = int(product.price * 100)  # Amount in paise
    order_currency = 'INR'
    order_receipt = f'receipt_{product.id}_{request.user.id}'

    # Create the order
    payment_order = client.order.create(dict(
        amount=order_amount,
        currency=order_currency,
        receipt=order_receipt,
        payment_capture=1
    ))
    payment_order_id = payment_order['id']

    context = {
        'amount': order_amount,
        'api_key': settings.RAZORPAY_KEY_ID,
        'order_id': payment_order_id,
        'product': product,
        'user_email': request.user.email, # Pass user details to payment form
        'user_phone': '9999999999' # You might want to get this from user profile
    }
    return render(request, 'myapp/payment.html', context)

# @csrf_exempt
# def success(request, id):
#     """Handles the successful payment callback from Razorpay."""
#     product = get_object_or_404(Product, id=id)
    
#     # It's important to verify the payment signature here in a real application
#     # For now, we will trust the callback for simplicity.
    
#     razorpay_order_id = request.POST.get('razorpay_order_id')
#     razorpay_payment_id = request.POST.get('razorpay_payment_id')

#     order = get_object_or_404(Order, order_id=razorpay_order_id)

#     # Check if an order with this ID already exists to prevent duplicates
#     if not Order.objects.filter(order_id=razorpay_order_id).exists():
#         if razorpay_order_id and razorpay_payment_id:
#             # Create the order and link it to the logged-in user
#             order = Order.objects.create(
#                 product=product,
#                 customer=request.user,
#                 customer_email=request.user.email,
#                 order_id=razorpay_order_id,
#                 payment_id=razorpay_payment_id,
#                 amount=product.price
#             )
            
#             # OPTIONAL: Update product sales stats
#             product.total_sales += 1
#             product.total_sales_amount += product.price
#             product.save()

#     return render(request, 'myapp/success.html', {'product': product})

@csrf_exempt
def success(request, id):
    """
    Handles the successful payment callback from Razorpay.
    It creates the order record on the first visit and fetches it on subsequent visits 
    (like a page refresh) to prevent errors and duplicates.
    """
    product = get_object_or_404(Product, id=id)
    razorpay_order_id = request.POST.get('razorpay_order_id')
    razorpay_payment_id = request.POST.get('razorpay_payment_id')

    # This is the order object we will pass to the template.
    order = None

    # We only proceed if we get the order and payment IDs from Razorpay.
    if razorpay_order_id and razorpay_payment_id:
        
        # First, try to find the order. This handles page refreshes.
        # .first() returns the object or None, preventing an error if it doesn't exist.
        order = Order.objects.filter(order_id=razorpay_order_id).first()

        # If the order is not found in the database, it means this is the first time
        # the user is visiting the page after payment. So, we create the order.
        if not order:
            order = Order.objects.create(
                product=product,
                customer=request.user,
                customer_email=request.user.email,
                order_id=razorpay_order_id,
                payment_id=razorpay_payment_id,
                amount=product.price
            )
            
            # We only update the sales stats when the order is first created.
            product.total_sales += 1
            product.total_sales_amount += product.price
            product.save()

    # Finally, we render the template, passing BOTH the product and the order.
    # The template needs the 'order' object to create the correct invoice link.
    context = {
        'product': product,
        'order': order, 
    }
    return render(request, 'myapp/success.html', context)


def download_invoice(request, order_id):
    """Generates and downloads a PDF invoice for a specific order."""
    # Ensure the user requesting the invoice is the one who bought it or sold it
    order = get_object_or_404(Order, order_id=order_id)
    if request.user != order.customer and request.user != order.product.seller:
        return HttpResponse("You do not have access to this invoice.", status=403)

    template_path = 'myapp/invoice.html'
    context = {'order': order}
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="invoice_{order.order_id}.pdf"'
    
    template = get_template(template_path)
    html = template.render(context)

    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('We had some errors <pre>' + html + '</pre>')
    return response

def invalid(request):
    """A simple view to show an error or invalid action page."""
    return render(request, 'myapp/invalid.html')
