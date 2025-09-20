
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Category, Product, Order, OrderItem
from .forms import RegisterForm, OrderForm
from .cart import Cart

def home(request):
    categories = Category.objects.all()
    return render(request, 'shop/home.html', {'categories': categories, 'brand': 'CshoesMD'})

def categories_list(request):
    categories = Category.objects.all()
    return render(request, 'shop/categories.html', {'categories': categories, 'brand': 'CshoesMD'})

def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = category.products.all()
    return render(request, 'shop/category_detail.html', {'category': category, 'products': products, 'brand': 'CshoesMD'})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        size = request.POST.get('size')
        qty = int(request.POST.get('qty', '1'))
        Cart(request).add(product, size, qty)
        return redirect('cart_view')
    return render(request, 'shop/product_detail.html', {'product': product, 'brand': 'CshoesMD'})

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'shop/register.html', {'form': form, 'brand': 'CshoesMD'})

def cart_view(request):
    cart = Cart(request)
    return render(request, 'shop/cart.html', {'cart': cart, 'brand': 'CshoesMD'})

@login_required
def checkout(request):
    cart = Cart(request)
    if len(cart) == 0:
        return redirect('home')
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user_id = request.user.id
            order.total = cart.total()
            order.save()
            for item in cart.items():
                OrderItem.objects.create(
                    order=order,
                    product=Product.objects.get(pk=item['product_id']),
                    size=item['size'],
                    price=item['subtotal'] / item['quantity'],
                    quantity=item['quantity'],
                )
            cart.clear()
            return redirect(reverse('thank_you') + f"?order={order.id}")
    else:
        form = OrderForm()
    return render(request, 'shop/checkout.html', {'form': form, 'cart': cart, 'brand': 'CshoesMD'})

def thank_you(request):
    order_id = request.GET.get('order')
    return render(request, 'shop/thank_you.html', {'order_id': order_id, 'brand': 'CshoesMD'})
