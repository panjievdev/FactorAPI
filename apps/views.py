from django.shortcuts import render

# Create your views here.

from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Book, Category
from .serializers import BookSerializer, MessageSerializer


class BookListCreateView(generics.ListCreateAPIView):
    serializer_class = BookSerializer

    def get_queryset(self):
        queryset = Book.objects.all()
        category_id = self.request.query_params.get('category_id')
        money_type = self.request.query_params.get('money_type')

        if category_id:
            queryset = queryset.filter(category_id=category_id)
        if money_type:
            queryset = queryset.filter(money_type=money_type)

        return queryset


class BookDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        serializer = MessageSerializer(data={'message': 'Book deleted successfully'})
        serializer.is_valid()
        return Response(serializer.data, status=status.HTTP_200_OK)


class BookAvailableView(generics.ListAPIView):
    serializer_class = BookSerializer

    def get_queryset(self):
        return Book.objects.filter(amount__gt=0)





