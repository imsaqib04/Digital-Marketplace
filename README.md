# 🛒 Digital Marketplace

A full-stack e-commerce platform built with **Django**, designed for buying and selling **digital products**. It includes user authentication, product management, a seller dashboard, Razorpay payment integration, and more.

---

## 🚀 Features

- 🔐 **User Authentication** – Secure registration, login, and logout.
- 🎨 **Product Management** – Sellers can create, update, and delete products from their dashboard.
- 🖼️ **Dynamic Product Display** – Homepage shows live product listings; detail pages offer in-depth info.
- 📊 **Seller Dashboard** – Manage products and track sales stats in real-time.
- 📈 **Sales Analytics** – Lifetime revenue, 365-day, 30-day, and 7-day stats with trend & pie charts.
- 🧾 **Invoice Generation** – Automatic PDF invoices for each successful purchase.
- 💳 **Secure Payments** – Integrated with **Razorpay** for seamless checkout.
- 📁 **Purchase History** – Buyers can view and download invoices from their profile.

---

## 🛠️ Tech Stack

| Layer       | Technology         |
|------------|--------------------|
| Backend     | Django             |
| Frontend    | HTML, Tailwind CSS |
| Database    | SQLite             |
| Payments    | Razorpay           |

---

## ⚙️ Getting Started

### ✅ Prerequisites

- Python 3.10+
- Django 5.x
- Razorpay account (for API keys)

---

### 📦 Installation

1. **Clone the repository**  
   ```bash
   git clone https://github.com/yourusername/digital-marketplace.git
   cd digital-marketplace


2. **Create virtual environment & install dependencies**

   ```bash
   python -m venv env
   source env/bin/activate  # or `env\Scripts\activate` on Windows
   pip install -r requirements.txt
   ```

3. **Configure Razorpay credentials**
   In `settings.py`, add:

   ```python
   RAZORPAY_KEY_ID = 'your_key_id'
   RAZORPAY_KEY_SECRET = 'your_key_secret'
   ```

4. **Run migrations**

   ```bash
   python manage.py migrate
   ```

5. **Start development server**

   ```bash
   python manage.py runserver
   ```

---

## 🧪 Usage

* Visit `http://127.0.0.1:8000/`
* Register as a new user
* Start listing (if seller) or buying products (if buyer)

---

## 📌 Screenshots
<img width="1888" height="947" alt="image" src="https://github.com/user-attachments/assets/8e65343b-71f9-4430-9866-6f45044b05aa" />
<img width="1919" height="957" alt="image" src="https://github.com/user-attachments/assets/92248447-b06e-4703-a505-f990a13ff8d0" />

<img width="1901" height="943" alt="image" src="https://github.com/user-attachments/assets/be207092-2d68-46fe-83c6-79361469d6e7" />
<img width="1913" height="947" alt="image" src="https://github.com/user-attachments/assets/b56aa7ed-f1ff-4462-9585-8677dcb78655" />
<img width="1902" height="926" alt="image" src="https://github.com/user-attachments/assets/fd08dd64-18bc-4d5d-b4a1-f2c6ce9e5f3a" />
<img width="958" height="470" alt="image" src="https://github.com/user-attachments/assets/1d898e0a-cd90-47bd-963a-18b3a7f3e385" />
<img width="1914" height="928" alt="image" src="https://github.com/user-attachments/assets/c8ac3e13-4120-4cf9-8c88-26355cec1fd0" />
<img width="1919" height="908" alt="image" src="https://github.com/user-attachments/assets/f0f03513-6930-44e2-8cf4-8e0ca67afdcf" />







---

## 💡 Future Improvements

* Email notifications
* Coupon codes & discount logic
* Multi-payment gateway support (e.g., Stripe, PayPal)
* Admin panel for managing users and payouts

---

## 📄 License

MIT License – *Feel free to use and modify this project for personal or commercial use.*

---

## 🙌 Acknowledgments

* [Django](https://www.djangoproject.com/)
* [Razorpay](https://razorpay.com/)
* [Tailwind CSS](https://tailwindcss.com/)

```
