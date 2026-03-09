# all task
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import render, redirect

from new_app.filters import TaskFilter
from new_app.forms import LoginRegister, TaskForm
from new_app.models import Task



# task base
@login_required(login_url='login_view')
def task_base(request):
    return render(request,'task/task_base.html')

# task form
def task_form(request):
    form1 = LoginRegister()
    if request.method == "POST":
        form3 = LoginRegister(request.POST)
        if form3.is_valid():
            data1 = form3.save(commit = False)
            data1.is_user = True
            data1.save()

            return redirect('login_view')
    return render(request,'task/task_form.html',{'form1':form1})

# task add
@login_required(login_url='login_view')
def task_add(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            data = form.save(commit=False)
            data.user = request.user
            data.save()
            return redirect('all_task')
    else:
        form = TaskForm()
    return render(request, 'task/task_add.html', {'form': form})

# all task
@login_required(login_url='login_view')
def all_task(request):
    data = Task.objects.filter(user=request.user)
    taskFilter = TaskFilter(request.GET, queryset=data)
    data = taskFilter.qs
    paginator = Paginator(data, 3)
    page = request.GET.get('page')
    data = paginator.get_page(page)
    context = {
        'data1': data,
        'taskFilter': taskFilter
    }
    return render(request,"task/all_task.html",context)

# details
@login_required(login_url='login_view')
def details(request,id):
    data = Task.objects.get(id=id)
    return render(request,'task/details.html',{'data':data})

# edit task
@login_required(login_url='login_view')
def edit_task(request, id):
    data = Task.objects.get(id=id)
    form = TaskForm(instance=data)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=data)
        if form.is_valid():
            form.save()
            return redirect('all_task')
    return render(request, 'task/edit_task.html', {'form': form})

# delete jobs
@login_required(login_url='login_view')
def delete_task(request,id):
    data = Task.objects.get(id=id)
    data.delete()
    return redirect('all_task')