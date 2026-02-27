from django.db import models

# Create your models here.

class Poll(models.Model):
    question = models.CharField(max_length=200)
    
    class Meta:
        verbose_name = 'Голосование'
        verbose_name_plural = 'Голосования'
        
    def __str__(self):
        return self.question
    

class Choice(models.Model):
    poll = models.ForeignKey(Poll, on_delete=models.CASCADE, related_name='choices')
    choice_text = models.CharField(max_length=100)
    votes = models.IntegerField(default=0)
    
    class Meta:
        verbose_name = 'Вариант ответа'
        verbose_name_plural = 'Варианты ответов'
        
    def __str__(self):
        return self.choice_text