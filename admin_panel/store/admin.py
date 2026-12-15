from django.contrib import admin
from .models import Users, Categories, Products


@admin.register(Users)
class UsersAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'telegram', 'phone')
    search_fields = ('name', 'telegram')


@admin.register(Categories)
class CategoriesAdmin(admin.ModelAdmin):
    list_display = ('id', 'category_name')
    search_fields = ('category_name',)


@admin.register(Products)
class ProductsAdmin(admin.ModelAdmin):
    list_display = ('id', 'product_name', 'category', 'display_price')
    list_filter = ('category',)
    list_per_page = 10
    search_fields = ('product_name', 'category')
    ordering = ('product_name',)

    @admin.display(description='Стоимость')
    def display_price(self, obj):
        return f'{obj.price:.2f}₽'


# @admin.register(Orders)
# class OrdersAdmin(admin.ModelAdmin):
#     list_display = ('id', 'product_name', 'quantity', 'final_price', 'created_at')
#     search_fields = ('product_name', 'created_at',)
#
#
# @admin.register(Carts)
# class CartsAdmin(admin.ModelAdmin):
#     list_display = ('id', 'user', 'total_price', 'total_products')
#     search_fields = ('user__name', 'user__telegram')
#     list_filter = ('user',)
#
#
# @admin.register(FinallyCarts)
# class FinallyCartsAdmin(admin.ModelAdmin):
#     list_display = ('id', 'cart', 'product_name', 'quantity', 'final_price')
#     search_fields = ('product_name', 'cart__user__name')
#     list_filter = ('cart',)
#
