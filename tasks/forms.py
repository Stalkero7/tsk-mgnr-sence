from django import forms
from django.utils import timezone
from .models import Project, Task

class ProjectForm(forms.ModelForm):
    """
    Form for creating and updating Projects.
    We only expose the title and description to the user.
    The 'owner' will be set automatically in the backend for security.
    """
    class Meta:
        model = Project
        fields = ['title', 'description']
        # Adding some basic CSS classes to make the form look cleaner
        widgets = {
            'title': forms.TextInput(attrs={'style': 'width: 100%; padding: 8px; margin-bottom: 10px;'}),
            'description': forms.Textarea(attrs={'style': 'width: 100%; padding: 8px; margin-bottom: 10px;', 'rows': 4}),
        }


class TaskForm(forms.ModelForm):
    """
    Form for creating and updating Tasks.
    """
    class Meta:
        model = Task
        # We leave out 'project' because it will be automatically assigned based on the URL
        fields = ['title', 'description', 'status', 'due_date', 'assigned_to']
        widgets = {
            'title': forms.TextInput(attrs={'style': 'width: 100%; padding: 8px; margin-bottom: 10px;'}),
            'description': forms.Textarea(attrs={'style': 'width: 100%; padding: 8px; margin-bottom: 10px;', 'rows': 3}),
            'status': forms.Select(attrs={'style': 'width: 100%; padding: 8px; margin-bottom: 10px;'}),
            # This turns the normal text input into a neat HTML5 calendar date picker
            'due_date': forms.DateInput(attrs={'type': 'date', 'style': 'width: 100%; padding: 8px; margin-bottom: 10px;'}),
            'assigned_to': forms.Select(attrs={'style': 'width: 100%; padding: 8px; margin-bottom: 10px;'}),
        }

    def clean_due_date(self):
        """
        Custom Validation: Ensure the user cannot set a task's due date in the past.
        This fulfills the validation requirement from the project blueprint.
        """
        due_date = self.cleaned_data.get('due_date')
        
        # If a date was provided, check if it is before today
        if due_date and due_date < timezone.now().date():
            raise forms.ValidationError("The due date cannot be in the past.")
            
        return due_date