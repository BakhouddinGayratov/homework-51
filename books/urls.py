from django.urls import path
from .views import book_list,category_list,category_create,category_update,category_delete

urlpatterns = [
    path('', book_list, name='book_list'),
    path('categories/', category_list, name='category_list'),
    path('categories/create/', category_create, name='category_create'),
    path('categories/<int:pk>/edit/', category_update, name='category_update'),
    path('categories/<int:pk>/delete/', category_delete, name='category_delete'),
]
