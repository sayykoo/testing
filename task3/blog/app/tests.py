from django.test import TestCase, Client
from django.urls import reverse
from .models import Post, Comments
from .forms import PostForm, CommentForm

class PostTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.post = Post.objects.create(
            title="Тестовый пост",
            description="Описание тестового поста",
            date="2024-01-01"
        )
    
    def test_create_post(self):
        url = reverse('add_post')
        post_data = {
            'title': 'Новый пост',
            'description': 'Описание нового поста',
            'date': '2024-02-01'
        }
        response = self.client.post(url, post_data)
        self.assertRedirects(response, reverse('index'))
        self.assertEqual(Post.objects.count(), 2)
        new_post = Post.objects.get(title='Новый пост')
        self.assertEqual(new_post.description, 'Описание нового поста')
        self.assertEqual(str(new_post.date), '2024-02-01')
    
    def test_edit_post(self):
        url = reverse('edit_post', args=[self.post.id])
        updated_data = {
            'title': 'Обновленный заголовок',
            'description': 'Обновленное описание',
            'date': '2024-03-01'
        }
        response = self.client.post(url, updated_data)
        self.assertRedirects(response, reverse('index'))
        
        updated_post = Post.objects.get(id=self.post.id)
        self.assertEqual(updated_post.title, 'Обновленный заголовок')
        self.assertEqual(updated_post.description, 'Обновленное описание')
        self.assertEqual(str(updated_post.date), '2024-03-01')
    
    def test_delete_post(self):
        url = reverse('delete_post', args=[self.post.id])
        self.assertEqual(Post.objects.count(), 1)
        response = self.client.post(url)
        self.assertRedirects(response, reverse('index'))
        self.assertEqual(Post.objects.count(), 0)
    
    def test_index_view(self):
        url = reverse('index')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'index.html')
        self.assertIn('posts', response.context)
        self.assertEqual(len(response.context['posts']), 1)
        self.assertContains(response, 'Тестовый пост')
    
    def test_post_detail_view(self):
        url = reverse('post_detail', args=[self.post.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'post_detail.html')
        self.assertEqual(response.context['post'], self.post)
    
    def test_post_not_found(self):
        url = reverse('post_detail', args=[999])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)