from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Book


# 6-kun:oddiy forms.Form keyinchalik 7-kun'da
# class BookForm(forms.Form):
#     title = forms.CharField(max_length=200)
#     author = forms.CharField(max_length=200)
#     year = forms.IntegerField()

# 7-kun:BookForm forms.ModelForm'ga o'tkazildi
class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'year']


# 10-kun:ro'yxatdan o'tish uchun forma Django tayor
class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
