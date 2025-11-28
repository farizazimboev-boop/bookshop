from django.contrib import admin
from .models import Book, Category, Author,Order,OrderItem

admin.site.register([Book,Category,Author,OrderItem,Order])