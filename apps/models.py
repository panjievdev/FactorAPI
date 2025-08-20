from django.db import models
from django.db.models import TextField, ForeignKey, CASCADE, Model
from django.db.models.fields import CharField, IntegerField, DateTimeField
from django.db.models.fields.files import ImageField

class Category(Model):
    name = CharField(max_length=100)
    description = TextField(blank=True)
    created_at = DateTimeField(auto_now_add=True)



class Book(Model):
    MONEY_TYPE_CHOICES = [
        ('UZS', 'UZS'),
    ]

    title = CharField(max_length=200)
    author = CharField(max_length=100)
    page = IntegerField()
    description = TextField()
    amount = IntegerField()
    category = ForeignKey(Category, on_delete=CASCADE)
    photo = ImageField(upload_to='books/', null=True, blank=True)
    money_type = CharField(max_length=3, choices=MONEY_TYPE_CHOICES)
    created_at = DateTimeField(auto_now_add=True)
