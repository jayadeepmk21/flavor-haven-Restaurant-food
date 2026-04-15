from django.contrib import admin
from .models import Menu, Order

@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price')
    list_filter = ('category',)
    search_fields = ('name',)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_name', 'order_type', 'table_number', 'phone', 'total', 'status', 'created_at')
    list_filter = ('status', 'order_type')
    list_editable = ('status',)
    search_fields = ('customer_name', 'phone', 'table_number')