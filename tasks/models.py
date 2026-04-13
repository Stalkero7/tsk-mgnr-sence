from django.db import models
from django.contrib.auth.models import User

class Project(models.Model):
    """
    Represents a high-level project that belongs to a specific user.
    """
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    # ForeignKey links this project to a specific User.
    # on_delete=models.CASCADE means if the user is deleted, their projects are too.
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='projects')

    def __str__(self):
        return self.title


class Task(models.Model):
    """
    Represents an individual task that belongs to a Project and is assigned to a User.
    """
    # Define the choices for the status field
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    due_date = models.DateField(null=True, blank=True)
    
    # Link the task to a specific project
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='tasks')
    
    # Link the task to the user responsible for it
    assigned_to = models.ForeignKey(User, on_delete=models.CASCADE, related_name='assigned_tasks')

    def __str__(self):
        return f"{self.title} ({self.status})"