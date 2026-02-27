from django.shortcuts import render, redirect, get_object_or_404
from . import models
from . import forms

# Create your views here.

def index(request):
    items = models.TaskList.objects.all()
    context = {
        'title': 'ToDoList',
        'items': items,
    }
    return render(request, 'index.html', context)

def add_task(request):
    context = {
        'title': 'Добавить задачу',
    }
    if request.method == 'POST':
        form = forms.TaskForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect('index')
    return render(request, 'add_task_page.html', context)

def task_views(request, id):
    item = get_object_or_404(models.TaskList, id=id)
    return render(request, 'task_views.html', {'item': item})

def task_delete(request, id):
    item_del = get_object_or_404(models.TaskList, id=id)
    item_del.delete()
    return redirect('index')

def completed_tasks(request):
    items = models.TaskList.objects.all()
    return render(request, 'completed_task.html', {'items': items})

def edit_task(request, id):
    task_to_edit = get_object_or_404(models.TaskList, id=id)
    context = {
        'task_to_edit': task_to_edit,
        'title': 'Изменение задачи',
    }
    if request.method == 'POST':
        form = forms.TaskForm(request.POST, instance=task_to_edit)
        if form.is_valid():
            form.save()
        return redirect('index')
    return render(request, 'edit_task.html', context)
