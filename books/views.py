from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth import login
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy

from .models import Book
from .forms import BookForm, RegisterForm


# 1-kun:birinchi view
def home(request):
    return HttpResponse("Salom")


# 3-kun:barcha kitoblarni chiqarish
# 9-kun:qidiruv filteri
def book_list(request):
    books = Book.objects.all()

    query = request.GET.get('q')
    if query:
        books = books.filter(title__icontains=query)

    return render(request, 'books/book_list.html', {
        'books': books,
        'query': query or '',
    })


# 5-kun: bitta kitobni pk orqali ko'rsatish
def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'books/book_detail.html', {'book': book})


# 6-kun: kitob qo'shish (forms.Form bilan boshlangan, 7-kun'da ModelForm bo'ldi)
# 12-kun: faqat login qilgan foydalanuvchi qo'sha oladi
@login_required
def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save(commit=False)
            book.owner = request.user
            book.save()
            return redirect('book_list')
    else:
        form = BookForm()

    return render(request, 'books/book_form.html', {
        'form': form,
        'title': "Kitob qo'shish",
    })


# 7-kun: mavjud kitobni tahrirlash (instance=)
# 12-kun: faqat kitob egasi tahrirlashi mumkin
@login_required
def book_update(request, pk):
    book = get_object_or_404(Book, pk=pk)

    if book.owner and book.owner != request.user:
        return HttpResponse("Sizga bu kitobni tahrirlashga ruxsat yo'q", status=403)

    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('book_detail', pk=book.pk)
    else:
        form = BookForm(instance=book)

    return render(request, 'books/book_form.html', {
        'form': form,
        'title': "Kitobni tahrirlash",
    })


# 8-kun: o'chirish uchun tasdiqlash sahifasi (GET) + o'chirish (POST)
# 12-kun: faqat kitob egasi o'chirishi mumkin
@login_required
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)

    if book.owner and book.owner != request.user:
        return HttpResponse("Sizga bu kitobni o'chirishga ruxsat yo'q", status=403)

    if request.method == 'POST':
        book.delete()
        return redirect('book_list')

    return render(request, 'books/book_confirm_delete.html', {'book': book})


# 10-kun: ro'yxatdan o'tish, muvaffaqiyatli bo'lsa login sahifasiga redirect
def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegisterForm()

    return render(request, 'books/register.html', {'form': form})


# 11-kun: LoginView/LogoutView built-in class-based view'lar orqali
class MyLoginView(LoginView):
    template_name = 'books/login.html'


class MyLogoutView(LogoutView):
    next_page = reverse_lazy('login')
