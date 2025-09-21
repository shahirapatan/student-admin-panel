from django.contrib import admin
from .models import Student

class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'roll_no', 'branch', 'year', 'user')  # ✅ matches model
    list_filter = ('branch', 'year')  # ✅ both exist now

admin.site.register(Student, StudentAdmin)





