"""
URL configuration for todo_list project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('add_task/', views.add_task, name='add_task'),
    path('task/<int:id>/', views.task_views, name='task_view'),
    path('task_delete/<int:id>/', views.task_delete, name='task_delete'),
    path('completed_tasks', views.completed_tasks, name='completed_tasks'),
    path('task/edit_task/<int:id>/', views.edit_task, name='edit_task'),
]
