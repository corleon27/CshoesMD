
from django.contrib import admin
from .models import Category, Product, Size, Order, OrderItem

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name','slug')
    prepopulated_fields = {'slug': ('name',)}

class SizeInline(admin.TabularInline):
    model = Size
    extra = 4

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name','category','price')
    list_filter = ('category',)
    inlines = [SizeInline]

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id','first_name','last_name','total','created_at')
    inlines = [OrderItemInline]

