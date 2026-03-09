from django.shortcuts import render, get_object_or_404, redirect # <-- Ye line aisi honi chahiye
from .models import Product, Order

# Home Page ka function
def home(request):
    products = Product.objects.all() # Saare products database se uthao
    return render(request, 'shop/home.html', {'products': products})

# Track Order ka function (Iski zaroorat baad mein padegi)
def track_order(request):
    order = None
    error = None
    if request.method == 'POST':
        t_id = request.POST.get('tracking_id')
        order = Order.objects.filter(tracking_id=t_id).first()
        if not order:
            error = "Galat Tracking ID! Dubara check karein."
            
    return render(request, 'shop/track_order.html', {'order': order, 'error': error})
    from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Order, OrderItem
from django.core.mail import send_mail
from django.conf import settings

# Home view (Pehle se hoga)
def home(request):
    products = Product.objects.all()
    return render(request, 'shop/home.html', {'products': products})

# Track Order view (Iska code maine pehle diya tha, check karlein hai ya nahi)
def track_order(request):
    order = None
    error = None
    if request.method == 'POST':
        t_id = request.POST.get('tracking_id')
        order = Order.objects.filter(tracking_id=t_id).first()
        if not order:
            error = "Galat Tracking ID! Dubara check karein."
    return render(request, 'shop/track_order.html', {'order': order, 'error': error})

def checkout(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        fname = request.POST.get('first_name')
        lname = request.POST.get('last_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        pincode = request.POST.get('pincode')

        # 1. Database mein order save karein
        order = Order.objects.create(
            first_name=fname,
            last_name=lname,
            email=email,
            phone=phone,
            address=address,
            pincode=pincode,
            total_price=product.price
        )
        
        # 2. Order Item jodein
        OrderItem.objects.create(order=order, product=product, price=product.price, quantity=1)

        # 3. Aapko (Admin ko) Email bhejna
        subject = f"Naya Order Mila! ID: {order.tracking_id}"
        message = f"Customer: {fname} {lname}\nProduct: {product.name}\nPhone: {phone}\nAddress: {address}\nTracking ID: {order.tracking_id}"
        
        try:
            send_mail(subject, message, settings.EMAIL_HOST_USER, [settings.EMAIL_HOST_USER])
        except:
            pass # Email setup na hone par error nahi dega

        # 4. Success page par bhejna (Success page abhi banayenge)
        return render(request, 'shop/success.html', {'order': order})

    return render(request, 'shop/checkout.html', {'product': product})