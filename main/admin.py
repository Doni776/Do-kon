from django.contrib import admin

from main.models import Author, Book, Customer, Order

admin.site.register(Author)
admin.site.register(Book)
admin.site.register(Customer)
admin.site.register(Order)
