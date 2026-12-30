from django.shortcuts import render
from .models import Product,Order
from django.shortcuts import render, get_object_or_404
from django.shortcuts import redirect

def home(request):
    products = Product.objects.all().order_by('-created_at')
    return render(request, 'store/index.html', {'products': products})
def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'store/detail.html', {'product': product})
def add_to_cart(request, pk):
    cart = request.session.get('cart', {})
    cart[str(pk)] = cart.get(str(pk), 0) + 1
    request.session['cart'] = cart
    return redirect('product_detail', pk=pk)
def cart_view(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0
    for pk, qty in cart.items():
        product = get_object_or_404(Product, pk=pk)
        subtotal = product.price * qty
        total += subtotal
        items.append({'product': product, 'qty': qty, 'subtotal': subtotal})
    return render(request, 'store/cart.html', {'items': items, 'total': total})
def remove_from_cart(request, pk):
    cart = request.session.get('cart', {})
    cart.pop(str(pk), None)
    request.session['cart'] = cart
    return redirect('cart')
def checkout(request):
    cart = request.session.get('cart', {})
    if request.method == 'POST':
        lines = []
        total = 0
        for pk, qty in cart.items():
            product = get_object_or_404(Product, pk=pk)
            total += product.price * qty
            lines.append(f"{product.name} x {qty}")
        Order.objects.create(
            name=request.POST['name'],
            phone=request.POST['phone'],
            address=request.POST['address'],
            items=", ".join(lines),
            total=total,
        )
        request.session['cart'] = {}
        return render(request, 'store/success.html')
    return render(request, 'store/checkout.html')
def update_cart(request, pk, action):
    cart = request.session.get('cart', {})
    key = str(pk)
    if key in cart:
        cart[key] += 1 if action == 'plus' else -1
        if cart[key] <= 0:
            del cart[key]
    request.session['cart'] = cart
    return redirect('cart')