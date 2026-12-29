# 🛍️ ShopNest — E-Commerce Website

ShopNest is a full-stack e-commerce web application built using Django. It provides a convenient online shopping experience with product browsing, wishlist management, shopping cart, secure user authentication, checkout, and order tracking.

The project focuses on combining functional e-commerce features with a clean, modern, and responsive user interface.

---

## 📌 Project Overview

ShopNest allows users to explore products, manage their shopping cart, place orders, and track their order history. It also provides an administrative interface for managing products, categories, and orders.

This project was developed as a B.Tech Computer Science project to gain practical experience in full-stack web development using Python and Django.

---

## ✨ Features

### 👤 User Authentication
- User registration
- Login and logout
- Account management
- Profile editing
- Authentication-protected shopping and order features

### 🛒 Shopping
- Browse products
- Product details
- Product categories
- Product search and filtering
- Add products to cart
- Update product quantities
- Remove products from cart

### ❤️ Wishlist
- Add products to wishlist
- Remove products from wishlist
- Manage favorite products

### 📦 Order Management
- Checkout system
- Place orders
- Order confirmation page
- Order history
- Order details
- Order status tracking

### ⚙️ Admin Panel
- Manage products
- Manage categories
- Manage orders
- View order information
- Update order status

### 🎨 User Interface
- Modern marketplace-style design
- Responsive layouts
- Orange, charcoal, and white theme
- Styled login and registration pages
- Product and shopping interfaces
- Account and order pages

---

## 🧰 Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| HTML5 | Page structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend interactions |
| SQLite | Database |
| Django Admin | Administrative management |
| Git | Version control |
| GitHub | Repository hosting |

---

## 📁 Project Structure

The project is organized into Django applications for different functionalities.

```text
ShopNest/
│
├── accounts/
├── cart/
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── orders/
├── products/
├── media/
│
├── manage.py
├── db.sqlite3
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

> The structure above is an illustrative overview. Your actual folders may differ depending on how the Django apps and templates are organized.

---

## 🚀 Installation and Setup

Run these commands from the `ShopNest` project folder (the folder containing `manage.py`). In VS Code, open this folder using **File → Open Folder**.

### 1. Open the VS Code terminal

Choose **Terminal → New Terminal**.

### 2. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt instead:

```cmd
py -m venv .venv
.venv\Scripts\activate.bat
```

### 3. Install the project dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env` and set a private `DJANGO_SECRET_KEY` in `.env` before deploying. The current local-development settings include a development-only fallback key.

### 5. Apply migrations and run the website

```bash
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

### 6. Create an admin account (optional)

```bash
python manage.py createsuperuser
```

Then visit `http://127.0.0.1:8000/admin/`.

## 📸 Screenshots

Screenshots of the application will be added here.

### Home Page

![Home page](media/products/image-1.png)

### Product Listing

![Product Listing](media/products/image-2.png)

### Product Details

![Product Details](media/products/image-4.png)

### Shopping Cart

![Shopping Cart](media/products/image-5.png)

### Checkout

![checkout](media/products/image-6.png)

### Wishlist

![wishlist](media/products/image-7.png)

### My Account

![My Account](media/products/image-8.png)

### Order History

![Order History](media/products/image.png)

### Login & Registration

![Login](media/products/image-10.png)
![Register](media/products/image-9.png)

---

## 🔐 Security Notes

- User authentication is handled using Django's authentication system.
- CSRF protection is enabled for form submissions.
- Authentication restrictions are applied to protected user features.
- Passwords are managed through Django's password-handling system.
- Secret keys and private credentials should never be committed to GitHub.

---

## 🔮 Future Enhancements

Possible future improvements include:

- Online payment gateway integration
- Product reviews and ratings
- Advanced product filtering
- Email notifications
- Product recommendations
- Deployment to a cloud platform
- Improved analytics and reporting

---

## 🎓 Project Purpose

ShopNest was developed as an academic and portfolio project to demonstrate practical knowledge of:

- Python programming
- Django web development
- Database integration
- CRUD operations
- Authentication and authorization
- E-commerce workflows
- Frontend design
- Responsive web development

---

## 👨‍💻 Author

**K.Mahesh Kumar, B.Tech Computer Science Student**

Developed as a full-stack web development project.

---

## 📄 License

This project is developed for educational and portfolio purposes.