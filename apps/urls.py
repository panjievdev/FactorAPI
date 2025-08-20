
from django.urls import path
from .views import BookListCreateView, BookDetailView, BookAvailableView

urlpatterns = [
    path('book/', BookListCreateView.as_view(), name='book-list-create'),
    path('book/<int:pk>/', BookDetailView.as_view(), name='book-detail'),
    path('book/available/', BookAvailableView.as_view(), name='book-available'),
]