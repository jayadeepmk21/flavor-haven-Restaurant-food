# Flavor Haven - Smart Restaurant Management System 🍽️

A complete, full-stack Restaurant Management System built with Django, featuring user authentication, an interactive "Dine-in vs Delivery" checkout flow, a smart visual table booking UI, and a real-time tracking timeline. Backed by a **MySQL Database** for enterprise-level data storage.

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat&logo=python)
![Django](https://img.shields.io/badge/Django-Full_Stack-darkgreen?style=flat&logo=django)
![MySQL](https://img.shields.io/badge/MySQL-Enterprise_DB-orange?style=flat&logo=mysql)

## 🌟 Key Features

1. **Interactive Menu & Cart System**
   - Browse food by categories (Starters, Main, Desserts, Drinks).
   - Dynamic Cart with quantity controls (+/-) and automatic total calculation.
   - Beautiful masonry layout for menu items with high-quality imagery.

2. **Smart Checkout Architecture**
   - **Delivery Mode:** Requires Phone Number and Address.
   - **Dine-In Mode:** Features a **Visual Seat Booking Map** where users can visually select their table (T1 - T12) using a theater-style interactive grid.

3. **Live Order Tracking (Swiggy/Zomato Style)**
   - Custom dynamic timeline UI.
   - Tracker intelligently shifts terminology:
     - Delivery: `Prepared` ➡️ `Out for Delivery` ➡️ `Delivered`
     - Dine-In: `Prepared` ➡️ `Ready to Serve` ➡️ `Served`

4. **Enterprise Backend (MySQL & Django Admin)**
   - All orders securely stored in a relational MySQL database (`flavor_haven_db`).
   - The Django Admin dashboard is customized to allow Staff to actively manage Order status states.
   - Saving the status in Admin immediately updates the Live Tracking timeline for the customer.

5. **Security & Authentication**
   - Full Registration & Login system utilizing Django's native authentication.
   - Users can only see and track their personal past orders.
   - Route protection using `@login_required`.

## 🛠️ Installation & Setup

**1. Clone the repository**
```bash
git clone https://github.com/yourusername/flavor-haven.git
cd flavor-haven
```

**2. Create Virtual Environment & Install Dependencies**
```bash
python -m venv venv
venv\Scripts\activate      # For Windows
# source venv/bin/activate # For Mac/Linux

pip install -r requirements.txt
```

**3. Configure MySQL Database**
- Create a MySQL Database named `flavor_haven_db`.
- Update the credentials in `restaurant/settings.py` (USER, PASSWORD).

**4. Run Migrations & Load Data**
```bash
python manage.py makemigrations
python manage.py migrate

# Load initial 12 beautiful menu items automatically
python manage.py load_menu

# Create Admin User
python manage.py createsuperuser
```

**5. Start the Server**
```bash
python manage.py runserver
```
Visit the application at `http://127.0.0.1:8000/`.

## 🧑‍💻 Database & System Architecture

Developed as an academic software engineering project demonstrating Model-View-Template (MVT) architecture, REST API fundamentals, and relational database schema design.

Core SQL models include:
- `core_menu`: Manages restaurant items.
- `core_order`: Manages relational customer checkout logic.
- `auth_user`: Handles session security. 

---
*Developed with modern UI/UX practices and robust backend database engineering.*
