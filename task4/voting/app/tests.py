from django.test import TestCase, Client
from django.urls import reverse
from .models import Poll, Choice

class PollModelTest(TestCase):
    def setUp(self):
        self.poll = Poll.objects.create(question="Тестовый вопрос?")
        self.choice1 = Choice.objects.create(poll=self.poll, choice_text="Вариант 1", votes=0)
        self.choice2 = Choice.objects.create(poll=self.poll, choice_text="Вариант 2", votes=0)
    
    def test_poll_creation(self):
        self.assertEqual(self.poll.question, "Тестовый вопрос?")
        self.assertEqual(str(self.poll), "Тестовый вопрос?")
    
    def test_choice_creation(self):
        self.assertEqual(self.choice1.choice_text, "Вариант 1")
        self.assertEqual(self.choice1.votes, 0)
        self.assertEqual(str(self.choice1), "Вариант 1")
    
    def test_poll_choices_relationship(self):
        choices = self.poll.choices.all()
        self.assertEqual(choices.count(), 2)
        self.assertIn(self.choice1, choices)

class PollViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.poll = Poll.objects.create(question="Тестовый вопрос?")
        self.choice1 = Choice.objects.create(poll=self.poll, choice_text="Вариант 1", votes=5)
        self.choice2 = Choice.objects.create(poll=self.poll, choice_text="Вариант 2", votes=3)
    
    def test_index_view(self):
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'index.html')
        self.assertContains(response, "Тестовый вопрос?")
    
    def test_detail_view(self):
        response = self.client.get(reverse('detail', args=[self.poll.id]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'detail.html')
        self.assertContains(response, "Вариант 1")
    
    def test_results_view(self):
        response = self.client.get(reverse('results', args=[self.poll.id]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'results.html')
        self.assertContains(response, "5 голос(ов)")
        self.assertContains(response, "3 голос(ов)")
    
    def test_vote_functionality(self):
        response = self.client.post(reverse('vote', args=[self.poll.id]), {'choice': self.choice1.id})
        self.assertRedirects(response, reverse('results', args=[self.poll.id]))
        self.assertEqual(Choice.objects.get(id=self.choice1.id).votes, 6)
        self.assertEqual(Choice.objects.get(id=self.choice2.id).votes, 3)
    
    def test_vote_without_choice(self):
        response = self.client.post(reverse('vote', args=[self.poll.id]), {})
        self.assertRedirects(response, reverse('detail', args=[self.poll.id]))
        self.assertEqual(Choice.objects.get(id=self.choice1.id).votes, 5)

class PollCreationTest(TestCase):
    def setUp(self):
        self.client = Client()
    
    def test_create_poll_success(self):
        poll_data = {
            'question': 'Новый вопрос?',
            'choices': ['Первый вариант', 'Второй вариант']
        }
        response = self.client.post(reverse('create_poll'), poll_data)
        self.assertRedirects(response, reverse('index'))
        self.assertEqual(Poll.objects.count(), 1)
        poll = Poll.objects.first()
        self.assertEqual(poll.question, 'Новый вопрос?')
        self.assertEqual(poll.choices.count(), 2)
    
    def test_create_poll_invalid_data(self):
        response = self.client.post(reverse('create_poll'), {'choices': ['Вариант 1']})
        self.assertEqual(Poll.objects.count(), 0)
    
    def test_create_poll_minimum_choices(self):
        response = self.client.post(reverse('create_poll'), {
            'question': 'Вопрос?',
            'choices': ['Только один вариант']
        })
        self.assertEqual(Poll.objects.count(), 0)

class PollDeletionTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.poll = Poll.objects.create(question="Вопрос для удаления")
    
    def test_delete_poll(self):
        self.assertEqual(Poll.objects.count(), 1)
        response = self.client.get(reverse('delete_poll', args=[self.poll.id]))
        self.assertRedirects(response, reverse('index'))
        self.assertEqual(Poll.objects.count(), 0)
    
    def test_delete_nonexistent_poll(self):
        response = self.client.get(reverse('delete_poll', args=[999]))
        self.assertEqual(response.status_code, 404)