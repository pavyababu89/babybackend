from django.db import models


# 1. Category
class Category(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='categories/')

    def __str__(self):
        return self.name


# 2. Product
class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    price = models.FloatField()
    description = models.TextField()
    image = models.ImageField(upload_to='products/')
    age_group = models.CharField(max_length=50)
    color = models.CharField(max_length=50)
    is_new = models.BooleanField(default=False)
    is_top_selling = models.BooleanField(default=False)
    duration = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return self.name


# 3. Cart
class Cart(models.Model):
    user = models.CharField(max_length=100)

    def __str__(self):
        return self.user


# 4. Cart Items
class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()

    def __str__(self):
        return self.product.name


# 5. Order
class Order(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    total_price = models.FloatField()
    status = models.CharField(max_length=50, default='Placed')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# 6. Contact
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    message = models.TextField()

    def __str__(self):
        return self.name


# 7. Chat / Forum
class Message(models.Model):
    user = models.CharField(max_length=100)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user
