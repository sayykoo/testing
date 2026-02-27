from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from . import models
from . import forms

# Create your views here.

def index(request):
    posts = models.Post.objects.all()
    comments = models.Comments.objects.all()
    context = {
        'title': 'Главная страница',
        'posts': posts,
        'comments': comments,
    }
    return render(request, 'index.html', context)

def delete_post(request, id):
    post = get_object_or_404(models.Post, id=id)
    post.delete()
    return redirect('index')

def edit_post(request, id):
    edit = get_object_or_404(models.Post, id=id)
    if request.method == 'POST':
        form = forms.PostForm(request.POST, instance=edit)
        if form.is_valid():
            form.save()
        return redirect('index')
    else:
        form = forms.PostForm(instance=edit)
    context = {
        'form': form,
        'title': 'Редактировать пост',
    }
    return render(request, 'edit_post.html', context)
        

def add_post(request):
    if request.method == 'POST':
        form = forms.PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = forms.PostForm()
        
    context = {
        'title': 'Добавить пост',
        'form': form,
    }
    return render(request, 'add_post.html', context)

def post_detail(request, id):
    post = get_object_or_404(models.Post, id=id)
    if request.method == 'POST':
        form = forms.CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.save()
            return redirect('post_detail', id=post.id)
    else:
        form = forms.CommentForm()
    context = {
        'form': form,
        'post': post,
        'title': 'Детали поста',
    }
    return render(request, 'post_detail.html', context)
