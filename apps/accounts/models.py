from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = "admin", "Admin"
        STAFF = "staff", "Staff"
        USER = "user", "User"

    email = models.EmailField(unique=True)
    role = models.CharField(max_length=10, choices=Role.choices, default=Role.USER)

    def save(self, *args, **kwargs):
        if self.is_superuser:
            self.role = self.Role.ADMIN
        self.is_staff = self.role in (self.Role.ADMIN, self.Role.STAFF)
        super().save(*args, **kwargs)

    @property
    def is_admin_member(self):
        return self.role == self.Role.ADMIN

    @property
    def is_staff_member(self):
        return self.role in (self.Role.ADMIN, self.Role.STAFF)

    def __str__(self):
        return self.email or self.username