from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone
from datetime import timedelta

from .models import Project, Task
from .forms import TaskForm

class TaskManagerTests(TestCase):

    def setUp(self):
        """Set up test users and initial data."""
        # Create two users to test ownership and permissions
        self.user1 = User.objects.create_user(username='user1', password='password123')
        self.user2 = User.objects.create_user(username='user2', password='password123')

        # Create a project owned by user1
        self.project1 = Project.objects.create(
            title='User 1 Project',
            owner=self.user1
        )
        
        # Create a task within that project
        self.task1 = Task.objects.create(
            title='User 1 Task',
            project=self.project1,
            assigned_to=self.user1
        )

    # --- Model Tests ---
    def test_project_model_creation(self):
        """Test that a Project can be created successfully."""
        self.assertEqual(self.project1.title, 'User 1 Project')
        self.assertEqual(self.project1.owner, self.user1)
        self.assertEqual(str(self.project1), 'User 1 Project')

    def test_task_model_creation(self):
        """Test that a Task can be created successfully."""
        self.assertEqual(self.task1.title, 'User 1 Task')
        self.assertEqual(self.task1.project, self.project1)
        self.assertEqual(str(self.task1), 'User 1 Task (Pending)')

    # --- Form Tests ---
    def test_task_form_due_date_in_past(self):
        """Test TaskForm validation for a due date in the past."""
        past_date = timezone.now().date() - timedelta(days=1)
        form_data = {
            'title': 'Test Task',
            'description': 'A description',
            'status': 'Pending',
            'due_date': past_date,
            'assigned_to': self.user1.pk
        }
        form = TaskForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('due_date', form.errors)
        self.assertEqual(form.errors['due_date'][0], "The due date cannot be in the past.")

    def test_task_form_due_date_in_future(self):
        """Test TaskForm validation for a valid due date."""
        future_date = timezone.now().date() + timedelta(days=1)
        form_data = {
            'title': 'Test Task',
            'description': 'A description',
            'status': 'Pending',
            'due_date': future_date,
            'assigned_to': self.user1.pk
        }
        form = TaskForm(data=form_data)
        self.assertTrue(form.is_valid())

    # --- View Security Tests ---
    def test_unauthenticated_user_redirect(self):
        """Test that unauthenticated users are redirected to the login page."""
        self.client.logout()
        response = self.client.get(reverse('project-list'))
        login_url = reverse('login')
        self.assertRedirects(response, f'{login_url}?next=/')

    def test_user_can_only_see_own_projects(self):
        """Test that a user cannot see projects owned by another user."""
        self.client.login(username='user2', password='password123')
        response = self.client.get(reverse('project-list'))
        self.assertEqual(response.status_code, 200)
        self.assertNotIn(self.project1, response.context['projects'])

    def test_user_cannot_access_other_users_project_detail(self):
        """Test that a user gets a 404 when trying to view another user's project detail."""
        self.client.login(username='user2', password='password123')
        url = reverse('project-detail', kwargs={'pk': self.project1.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)