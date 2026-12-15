from django.db import models


class Users(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=70)
    telegram = models.BigIntegerField(unique=True)
    phone = models.CharField(max_length=20, null=True, blank=True)
    language = models.CharField(max_length=10, default='ru')

    class Meta:
        db_table = 'users'
        managed = False
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'
        ordering = ['id']

    def __str__(self):
        return self.name


class Categories(models.Model):
    id = models.BigAutoField(primary_key=True)
    category_name = models.CharField(max_length=20, unique=True, verbose_name='Название')

    class Meta:
        db_table = 'categories'
        managed = False
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['id']

    def __str__(self):
        return self.category_name


class Products(models.Model):
    id = models.BigAutoField(primary_key=True)
    product_name = models.CharField(max_length=30, unique=True, verbose_name='Название')
    description = models.CharField(max_length=255, verbose_name='Описание')
    image = models.CharField(max_length=255,verbose_name='Изображение')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')

    category = models.ForeignKey(
        Categories, on_delete=models.CASCADE,
        related_name='products',
        db_column='category_id',
        verbose_name = 'Категория'

    )


    class Meta:
        db_table = 'products'
        managed = False
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['id']

    def __str__(self):
        return self.product_name


# class Orders(models.Model):
#     product_name = models.CharField(max_length=50)
#     quantity = models.IntegerField()
#     final_price = models.DecimalField(max_digits=10, decimal_places=2)
#     created_at = models.DateTimeField(auto_now_add=True)
#
#     class Meta:
#         db_table = 'orders'
#         managed = False
#         verbose_name = 'Заказ'
#         verbose_name_plural = 'Заказы'
#         ordering = ['-created_at']
#
#     def __str__(self):
#         return f"{self.product_name} x{self.quantity} — {self.final_price} руб"


# class Carts(models.Model):
#     total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
#     total_products = models.IntegerField(default=0)
#     user = models.OneToOneField(Users, on_delete=models.CASCADE, related_name='carts', db_column='user_id', verbose_name='Пользователь')
#
#     class Meta:
#         db_table = 'carts'
#         managed = False
#         verbose_name = 'Корзина'
#         verbose_name_plural = 'Корзины'
#         ordering = ['id']
#
#     def __str__(self):
#         return f'Корзина #{self.id}'


# class FinallyCarts(models.Model):
#     product_id = models.IntegerField(verbose_name='Товар')
#     product_name = models.CharField(max_length=50, verbose_name='Название')
#     final_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')
#     quantity = models.IntegerField(verbose_name='Количество')
#     cart = models.ForeignKey(Carts, on_delete=models.CASCADE, related_name='items', db_column='cart_id', verbose_name='Корзина')
#
#     class Meta:
#         db_table = 'finally_carts'
#         managed = False
#         verbose_name = 'Товар в корзине'
#         verbose_name_plural = 'Товары в корзине'
#         ordering = ['id']
#
#     def __str__(self):
#         return f"{self.product_name} x{self.quantity} — Корзина #{self.cart_id}"
