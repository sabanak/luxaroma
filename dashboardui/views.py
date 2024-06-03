from django.shortcuts import render
from .models import product
# Create your views here.

def home(request):
    products= product.objects.all()
    return render(request,"home.html",{'products':products})


# views.py



from django.shortcuts import redirect, render, get_object_or_404


def add_to_cart(request, product_id):
    products = get_object_or_404(product, pk=product_id)
    cart = request.session.get('cart', [])

    # Check if the product is already in the cart
    for item in cart:
        if item['product_id'] == product_id:
            # If yes, increase the quantity
            item['quantity'] += 1
            break
    else:
        # If the product is not in the cart, add it as a new item
        cart.append({
            'product_id': product_id,
            'product_name': products.name,
            'price': products.price,
            'quantity': 1
        })

    request.session['cart'] = cart

    return redirect('cart_view')


def increment_item(request, product_id):
    cart = request.session.get('cart', [])

    # Find the item in the cart and increment its quantity
    for item in cart:
        if item['product_id'] == product_id:
            item['quantity'] += 1
            break

    request.session['cart'] = cart

    return redirect('cart_view')


def decrement_item(request, product_id):
    cart = request.session.get('cart', [])

    # Find the item in the cart and decrement its quantity
    for item in cart:
        if item['product_id'] == product_id:
            if item['quantity'] > 1:
                item['quantity'] -= 1
            break

    request.session['cart'] = cart

    return redirect('cart_view')


def delete_item(request, product_id):
    cart = request.session.get('cart', [])

    # Remove the item from the cart based on its product_id
    for index, item in enumerate(cart):
        if item['product_id'] == product_id:
            del cart[index]
            break

    request.session['cart'] = cart

    return redirect('cart_view')


def cart_view(request):
    cart = request.session.get('cart', [])
    total_price = sum(int(item['price']) * int(item['quantity']) for item in cart)

    # Fetch product details for each item in the cart
    for item in cart:
        products = get_object_or_404(product, pk=item['product_id'])
        item['price'] = products.price

    return render(request, 'cart.html', {'cart': cart, 'total_price': total_price})



def checkout_view(request):
    # Add your checkout logic here, such as processing the order, calculating total price, etc.
    # This is just a placeholder view for demonstration purposes.

    # Assuming you want to clear the cart after checkout
    request.session['cart'] = []

    return render(request, 'checkout.html')