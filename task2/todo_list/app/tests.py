from django.test import TestCase, Client
from django.urls import reverse
from .models import TaskList
from .forms import TaskForm

class TaskTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.task = TaskList.objects.create(
            title="Тестовая задача",
            description="Описание тестовой задачи",
            is_completed=False
        )
    
    def test_create_task(self):
        url = reverse('add_task')
        task_data = {
            'title': 'Новая задача',
            'description': 'Описание новой задачи',
            'is_completed': False
        }
        response = self.client.post(url, task_data)
        self.assertRedirects(response, reverse('index'))
        self.assertEqual(TaskList.objects.count(), 2)
        new_task = TaskList.objects.get(title='Новая задача')
        self.assertEqual(new_task.description, 'Описание новой задачи')
        self.assertFalse(new_task.is_completed)
    
    def test_read_task(self):
        url = reverse('task_view', args=[self.task.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'task_views.html')
        self.assertEqual(response.context['item'], self.task)
    
    def test_update_task(self):
        url = reverse('edit_task', args=[self.task.id])
        updated_data = {
            'title': 'Обновленный заголовок',
            'description': 'Обновленное описание',
            'is_completed': True
        }
        response = self.client.post(url, updated_data)
        self.assertRedirects(response, reverse('index'))
        
        updated_task = TaskList.objects.get(id=self.task.id)
        self.assertEqual(updated_task.title, 'Обновленный заголовок')
        self.assertEqual(updated_task.description, 'Обновленное описание')
        self.assertTrue(updated_task.is_completed)
    
    def test_delete_task(self):
        url = reverse('task_delete', args=[self.task.id])
        self.assertEqual(TaskList.objects.count(), 1)
        response = self.client.post(url)
        self.assertRedirects(response, reverse('index'))
        self.assertEqual(TaskList.objects.count(), 0)
    
    def test_mark_task_completed(self):
        self.assertFalse(self.task.is_completed)
        url = reverse('edit_task', args=[self.task.id])
        updated_data = {
            'title': self.task.title,
            'description': self.task.description,
            'is_completed': True
        }
        self.client.post(url, updated_data)
        
        updated_task = TaskList.objects.get(id=self.task.id)
        self.assertTrue(updated_task.is_completed)
    
    def test_completed_tasks_view(self):
        TaskList.objects.create(
            title="Выполненная задача",
            description="Описание",
            is_completed=True
        )
        url = reverse('completed_tasks')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'completed_task.html')
        self.assertIn('items', response.context)