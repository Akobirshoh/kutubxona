from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # 1-kun: books app'ning url'larini ulash
    path('', include('books.urls')),
]
