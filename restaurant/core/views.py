from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Menu, Order

def home(request):
    featured = Menu.objects.all()[:3]
    return render(request, 'home.html', {'featured': featured})

def menu(request):
    category = request.GET.get('category', 'all')
    if category != 'all':
        items = Menu.objects.filter(category=category)
    else:
        items = Menu.objects.all()
    return render(request, 'menu.html', {
        'items': items,
        'current_category': category
    })

def add_to_cart(request, id):
    cart = request.session.get('cart', {})
    if isinstance(cart, list):
        cart = {}
    str_id = str(id)
    if str_id in cart:
        cart[str_id] += 1
    else:
        cart[str_id] = 1
    request.session['cart'] = cart
    messages.success(request, 'Item added to cart! 🛒')
    return redirect('menu')

def cart(request):
    cart = request.session.get('cart', {})
    if isinstance(cart, list):
        cart = {}
        request.session['cart'] = cart
    items_with_qty = []
    total = 0
    for item_id, qty in cart.items():
        try:
            item = Menu.objects.get(id=int(item_id))
            subtotal = item.price * qty
            total += subtotal
            items_with_qty.append({
                'item': item,
                'qty': qty,
                'subtotal': subtotal
            })
        except Menu.DoesNotExist:
            pass
    return render(request, 'cart.html', {
        'cart_items': items_with_qty,
        'total': total
    })

def update_qty(request, id, action):
    cart = request.session.get('cart', {})
    str_id = str(id)
    if str_id in cart:
        if action == 'increase':
            cart[str_id] += 1
        elif action == 'decrease':
            cart[str_id] -= 1
            if cart[str_id] <= 0:
                del cart[str_id]
    request.session['cart'] = cart
    return redirect('cart')

def remove_item(request, id):
    cart = request.session.get('cart', {})
    str_id = str(id)
    if str_id in cart:
        del cart[str_id]
    request.session['cart'] = cart
    messages.info(request, 'Item removed from cart')
    return redirect('cart')

@login_required
def checkout(request):
    cart = request.session.get('cart', {})
    if not cart:
        messages.warning(request, 'Your cart is empty!')
        return redirect('menu')

    items_list = []
    total = 0
    for item_id, qty in cart.items():
        try:
            item = Menu.objects.get(id=int(item_id))
            subtotal = item.price * qty
            total += subtotal
            items_list.append(f"{item.name} x{qty}")
        except Menu.DoesNotExist:
            pass

    if request.method == 'POST':
        names = ", ".join(items_list)
        customer = request.POST.get('customer_name', request.user.username)
        order_type = request.POST.get('order_type', 'delivery')
        phone = request.POST.get('phone', '')
        address = request.POST.get('address', '')
        table_number = request.POST.get('table_number', '')

        order = Order.objects.create(
            customer_name=customer,
            order_type=order_type,
            phone=phone,
            address=address,
            table_number=table_number,
            items=names,
            total=total
        )

        request.session['cart'] = {}
        return redirect('order_confirmation', order_id=order.id)
    
    return render(request, 'checkout.html', {'total': total})

def order_confirmation(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'order_confirmation.html', {'order': order})

@login_required
def track_order(request, order_id):
    order = get_object_or_404(Order, id=order_id, customer_name=request.user.username)
    return render(request, 'track_order.html', {'order': order})

@login_required
def orders(request):
    all_orders = Order.objects.filter(customer_name=request.user.username).order_by('-id')
    return render(request, 'orders.html', {'orders': all_orders})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}! 🎉')
            next_url = request.GET.get('next', 'home')
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid username or password! ❌')

    return render(request, 'login.html')

def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match! ❌')
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken! Try another one. ❌')
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered! ❌')
            return redirect('register')

        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)
        messages.success(request, f'Account created successfully! Welcome, {user.username}! 🎉')
        return redirect('home')

    return render(request, 'register.html')

def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out. See you soon! 👋')
    return redirect('home')