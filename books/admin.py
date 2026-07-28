from django.contrib import admin
from .models import Book


# 2-kun:Book modelini admin panelga ro'yxatdan o'tkazish
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'year', 'owner', 'created_at')
    search_fields = ('title', 'author')
    list_filter = ('year',)
