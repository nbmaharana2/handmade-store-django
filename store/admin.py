from django.contrib import admin
from .models import Product, Order

admin.site.register(Product)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'phone', 'total', 'created_at')
    readonly_fields = ('name', 'phone', 'address', 'total', 'created_at')