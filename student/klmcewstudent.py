# from django.contrib import admin
# from .models import Student
#
# class StudentAdmin(admin.ModelAdmin):
#     list_display = ('id', 'username', 'roll_number', 'branch')  # Use actual fields
#
# admin.site.register(Student, from django.db import models
# from django.contrib.auth.models import AbstractUser
#
# class Student(AbstractUser):
#     roll_number = models.CharField(max_length=20)
#     branch = models.CharField(max_length=20)
#
#     REQUIRED_FIELDS = ['roll_number', 'branch']
#
#     def __str__(self):
#         return self.username
from django.db import models
from django.contrib.auth.models import User

# Add choices for year (if you need it)
YEAR_CHOICES = [
    ('1', '1st Year'),
    ('2', '2nd Year'),
    ('3', '3rd Year'),
    ('4', '4th Year'),
]

class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_no = models.CharField(max_length=20)
    branch = models.CharField(max_length=50)
    year = models.CharField(max_length=1, choices=YEAR_CHOICES, null=True, blank=True)  # optional
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.name





