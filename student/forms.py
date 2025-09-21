

from .models import Student
from django import forms
from .models import Student  # Make sure this model exists

class StudentLoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)

class StudentForm(forms.ModelForm):
    class Meta:

        model = Student
        fields = '__all__'
