from django.urls import path
from . import views

urlpatterns = [
    # 1-kun:birinchi view
    path('', views.home, name='home'),

    # 3-kun:kitoblar ro'yxati
    path('books/', views.book_list, name='book_list'),

    # 5-kun:bitta kitobning detail sahifasi
    path('books/<int:pk>/', views.book_detail, name='book_detail'),

    # 6-kun:yangi kitob qo'shish
    path('books/create/', views.book_create, name='book_create'),

    # 7-kun:kitobni tahrirlash
    path('books/<int:pk>/update/', views.book_update, name='book_update'),

    # 8-kun:kitobni o'chirish
    path('books/<int:pk>/delete/', views.book_delete, name='book_delete'),

    # 10-kun:ro'yxatdan o'tish
    path('register/', views.register, name='register'),

    # 11-kun:login / logout
    path('login/', views.MyLoginView.as_view(), name='login'),
    path('logout/', views.MyLogoutView.as_view(), name='logout'),
]
