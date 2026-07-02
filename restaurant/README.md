# Flavor Haven - Restaurant Web App

A full-stack Django web application for managing restaurant food items, categories, and customer interactions.

## Features
- **Dynamic Menu:** Categorized food items displayed beautifully.
- **Admin Panel:** Powerful Django admin interface to manage items, categories, and orders.
- **Responsive Design:** A fully responsive frontend.

## Technologies Used
- **Backend:** Python, Django
- **Frontend:** HTML, CSS, JavaScript
- **Database:** SQLite (default)

## Getting Started

### Prerequisites
- Python 3.8+ installed
- pip (Python package manager)

### Installation & Setup

1. **Clone the repository** (if you haven't already).
2. **Navigate to the project directory:**
   ```bash
   cd restaurant
   ```
3. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```
4. **Install dependencies:**
   *(If you have a `requirements.txt` file, run:)*
   ```bash
   pip install -r requirements.txt
   ```
   *(Otherwise, ensure Django is installed:)*
   ```bash
   pip install django
   ```
5. **Run Database Migrations:**
   ```bash
   python manage.py migrate
   ```
6. **Start the Development Server:**
   ```bash
   python manage.py runserver
   ```
7. **Access the application:**
   Open your browser and navigate to `http://127.0.0.1:8000`.

### Admin Access
To create an admin user for managing the content, run:
```bash
python manage.py createsuperuser
```
Follow the prompts to set up your username and password, then access the admin panel at `http://127.0.0.1:8000/admin/`.
