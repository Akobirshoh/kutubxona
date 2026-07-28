from django.db import models
from django.contrib.auth.models import User


# 2-kun:Book modeli
class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    year = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    # 12-kun:har bir kitobning egasi
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='books',
        null=True,
        blank=True,
    )

    def __str__(self):
        return f"{self.title} ({self.year})"
