from django.urls import path
from .views import (
    index, detail, create_order, success, download_invoice, 
    create_product, edit_product, delete_product, 
    register_view, login_view, logout_view, 
    dashboard, sales, my_purchases, invalid
)

urlpatterns = [
    path("", index, name="index"),
    path("product/<int:id>/", detail, name="detail"),
    path("create_order/<int:id>/", create_order, name="create_order"),
    path("success/<int:id>/", success, name="success"),
    
    # --- CORRECTED LINE ---
    # The URL now captures a string named 'order_id' to match the view function
    path("download_invoice/<str:order_id>/", download_invoice, name="download_invoice"),
    
    path("create_product/", create_product, name="create_product"),
    path("edit_product/<int:id>/", edit_product, name="edit_product"),
    path("delete_product/<int:id>/", delete_product, name="delete_product"),
    
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    
    path('dashboard/', dashboard, name='dashboard'),
    path('invalid/', invalid, name='invalid'),
    path('sales/', sales, name='sales'),
    path('purchases/', my_purchases, name='purchases'),
]
