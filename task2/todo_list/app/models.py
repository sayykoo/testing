from django.db import models

# Create your models here.

class TaskList(models.Model):
    title = models.CharField(max_length=50)
    description = models.CharField(max_length=255)
    is_completed = models.BooleanField()

    class Meta:
        verbose_name = "Задача"
        verbose_name_plural = "Задачи"
    
    def __str__(self):
        return self.title