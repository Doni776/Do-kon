from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=255)
    birth_year = models.IntegerField()

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Authors'
        verbose_name = 'Author'

class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True)
    price = models.FloatField()
    stock = models.IntegerField()

    def __str__(self):
        return self.title

    class Meta:
        verbose_name_plural = 'Books'
        verbose_name = 'Book'

class Customer(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(max_length=255)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Customers'
        verbose_name = 'Customer'

class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True)
    book = models.ForeignKey(Book, on_delete=models.SET_NULL, null=True)
    quantity = models.IntegerField()


    def total_price(self):
        return self.book.price * self.quantity

    def __str__(self):
        return self.customer.name

    class Meta:
        verbose_name_plural = 'Orders'
        verbose_name = 'Order'