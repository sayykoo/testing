from django import forms
from . import models

class TaskForm(forms.ModelForm):
    class Meta:
        model = models.TaskList
        fields = '__all__'
        