from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect

from new_app.models import Task


# Create your views here.

# main page
def home(request):
    return render(request,"home.html")

# login view
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('uname')
        password = request.POST.get('pass')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request,user)
            if user.is_user:
                return redirect('task_base')

        else:
            print('Invalid username or password')
    return render(request,'login.html')

# logout
def logout_view(request):
    logout(request)
    return redirect('home')

