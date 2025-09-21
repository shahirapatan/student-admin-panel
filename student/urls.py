from django.contrib import admin
from django.urls import path
from django.shortcuts import render

# Home view
def home(request):
    return render(request, "home.html")

urlpatterns = [
    path('admin/', admin.site.urls),  # Admin URL
    path('', home, name='home'),      # Root URL
]

