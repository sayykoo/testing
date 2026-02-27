from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from . import models

# Create your views here.

def index(request):
    polls = models.Poll.objects.all()
    return render(request, 'index.html', {'polls': polls,})

def create_poll(request):
    if request.method == 'POST':
        question = request.POST.get('question')
        choices = request.POST.getlist('choices')
        
        if question and choices and len(choices) >= 2:
            poll = models.Poll.objects.create(question=question)
            
            for choice_text in choices:
                if choice_text.strip():
                    models.Choice.objects.create(poll=poll, choice_text=choice_text.strip())
            
            messages.success(request, 'ok')
            return redirect('index')
        else:
            messages.error(request, 'net')
    
    return render(request, 'create_poll.html')

def delete_poll(request, poll_id):
    poll = get_object_or_404(models.Poll, id=poll_id)
    poll.delete()
    return redirect('index')

def detail(request, poll_id):
    poll = get_object_or_404(models.Poll, id=poll_id)
    return render(request, 'detail.html', {'poll': poll})

def vote(request, poll_id):
    poll = get_object_or_404(models.Poll, pk=poll_id)
    
    if request.method == 'POST':
        choice_id = request.POST.get('choice')
        
        if choice_id:
            try:
                selected_choice = poll.choices.get(pk=choice_id)
                selected_choice.votes += 1
                selected_choice.save()
                return redirect('results', poll_id=poll.id)
            except models.Choice.DoesNotExist:
                messages.error(request, 'Выбранный вариант не существует')
        else:
            messages.error(request, 'Выберите вариант ответа')
    
    return redirect('detail', poll_id=poll_id)

def results(request, poll_id):
    poll = get_object_or_404(models.Poll, id=poll_id)
    return render(request, 'results.html', {'poll': poll})


    