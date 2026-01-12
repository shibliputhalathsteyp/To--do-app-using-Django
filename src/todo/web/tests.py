from django.test import TestCase
from django.urls import reverse
from .models import Task


class TaskModelTest(TestCase):
    def setUp(self):
        self.task = Task.objects.create(
            title='Test Task',
            description='Test Description',
            status='pending',
            priority='high'
        )

    def test_task_creation(self):
        """Test that a task can be created"""
        self.assertEqual(self.task.title, 'Test Task')
        self.assertEqual(self.task.status, 'pending')

    def test_task_string_representation(self):
        """Test task __str__ method"""
        self.assertEqual(str(self.task), 'Test Task')


class TaskViewTest(TestCase):
    def setUp(self):
        self.task = Task.objects.create(
            title='Test Task',
            description='Test Description',
            status='pending',
            priority='medium'
        )

    def test_task_list_view(self):
        """Test task list view"""
        response = self.client.get(reverse('web:home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'web/home.html')
        self.assertIn(self.task, response.context['tasks'].object_list)

    def test_task_detail_view(self):
        """Test task detail view"""
        response = self.client.get(reverse('web:task_detail', args=[self.task.id]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'web/task_detail.html')
        self.assertEqual(response.context['task'], self.task)

    def test_task_create_view(self):
        """Test task creation view"""
        response = self.client.get(reverse('web:task_create'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'web/task_form.html')

    def test_task_create_post(self):
        """Test creating a task via POST"""
        data = {
            'title': 'New Task',
            'description': 'New Description',
            'status': 'pending',
            'priority': 'low'
        }
        response = self.client.post(reverse('web:task_create'), data)
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Task.objects.filter(title='New Task').exists())

    def test_task_update_view(self):
        """Test task update view"""
        response = self.client.get(reverse('web:task_edit', args=[self.task.id]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'web/task_form.html')

    def test_task_update_post(self):
        """Test updating a task via POST"""
        data = {
            'title': 'Updated Task',
            'description': 'Updated Description',
            'status': 'in_progress',
            'priority': 'high'
        }
        response = self.client.post(reverse('web:task_edit', args=[self.task.id]), data)
        self.task.refresh_from_db()
        self.assertEqual(self.task.title, 'Updated Task')
        self.assertEqual(self.task.status, 'in_progress')

    def test_task_delete_view(self):
        """Test task deletion view"""
        response = self.client.get(reverse('web:task_delete', args=[self.task.id]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'web/task_confirm_delete.html')

    def test_task_delete_post(self):
        """Test deleting a task via POST"""
        task_id = self.task.id
        response = self.client.post(reverse('web:task_delete', args=[task_id]))
        self.assertFalse(Task.objects.filter(id=task_id).exists())

