from django.contrib import admin
from .models import Project, Task

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    # Columns to display in the list view
    list_display = ('title', 'owner', 'created_at')
    # Add a search bar to search by title or owner's username
    search_fields = ('title', 'owner__username')
    # Filter sidebar by creation date
    list_filter = ('created_at',)

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    # Columns to display in the list view
    list_display = ('title', 'project', 'assigned_to', 'status', 'due_date')
    # Search by task title
    search_fields = ('title',)
    # Filter sidebar by status and due date
    list_filter = ('status', 'due_date')