from django.contrib import admin

# Register your models here.

from django.contrib import admin
from apps.models import Book, Category

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'amount', 'money_type', 'created_at']
    list_filter = ['category', 'money_type', 'created_at']
    search_fields = ['title', 'author']
    list_editable = ['amount']



