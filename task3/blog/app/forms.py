from django import forms
from . import models

class PostForm(forms.ModelForm):
    class Meta:
        model = models.Post
        fields = '__all__'
        
class CommentForm(forms.ModelForm):
    class Meta:
        model = models.Comments
        fields = ['author_name', 'text']