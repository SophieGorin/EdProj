from django.contrib.auth.models import AbstractUser
from django.db import models
from typing import Any, Optional


class User(AbstractUser):
    email: str = models.EmailField(unique=True)
    phone: str = models.CharField(max_length=15, blank=True)
    address: str = models.TextField(blank=True)
    date_joined: models.DateTimeField = models.DateTimeField(auto_now_add=True)
    
    USERNAME_FIELD: str = 'email'
    REQUIRED_FIELDS: list[str] = ['username']
    
    def __str__(self) -> str:
        return self.email
    
    class Meta:
        verbose_name: str = 'Пользователь'
        verbose_name_plural: str = 'Пользователи'