from django.contrib import admin
from .models import Product, Order, OrderItem

# Admin mein products ko sundar dikhane ke liye
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price') # Admin list mein Name aur Price dikhega

# Admin mein orders ko manage karne ke liye
class OrderAdmin(admin.ModelAdmin):
    list_display = ('tracking_id', 'first_name', 'status', 'created_at')
    list_filter = ('status',) # Side mein filter aayega status ke liye
    search_fields = ('tracking_id', 'first_name', 'phone') # Search karne ke liye

# Models ko register karein
admin.site.register(Product, ProductAdmin)
admin.site.register(Order, OrderAdmin)
admin.site.register(OrderItem)