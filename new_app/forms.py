from django import forms
from django.contrib.auth.forms import UserCreationForm

from new_app.models import Task, Login


# login
class LoginRegister(UserCreationForm):
    username = forms.CharField()
    password1 = forms.CharField(label= "password",widget=forms.PasswordInput)
    password2 = forms.CharField(label= "confirm password",widget=forms.PasswordInput)

    class Meta:
        model = Login
        fields = ('username','password1','password2')

# task form
class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'completed']
