

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import StudentLoginForm, StudentForm
from .models import Student
from django.contrib.auth.decorators import login_required

def student_login(request):
    if request.method == "POST":
        form = StudentLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("student_dashboard")
    else:
        form = StudentLoginForm()
    return render(request, "student/login.html", {"form": form})

@login_required(login_url='student_login')
def student_dashboard(request):
    students = Student.objects.all()
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save(commit=False)
            student.set_password(form.cleaned_data['password'])
            student.save()
            return redirect('student_dashboard')
    else:
        form = StudentForm()
    return render(request, "student/dashboard.html", {"students": students, "form": form})

def student_logout(request):
    logout(request)
    return redirect("student_login")
