from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Project
from .forms import ProjectForm
from django.shortcuts import get_object_or_404
from .models import Task
from .forms import TaskForm

class ProjectListView(LoginRequiredMixin, ListView):
    model = Project
    template_name = 'tasks/project_list.html'
    context_object_name = 'projects'

    def get_queryset(self):
        # Security: Only return projects where the owner is the currently logged-in user
        return Project.objects.filter(owner=self.request.user).order_by('-created_at')
    
class ProjectCreateView(LoginRequiredMixin, CreateView):
    model = Project
    form_class = ProjectForm
    template_name = 'tasks/project_form.html'
    # Where to send the user after successfully creating a project
    success_url = reverse_lazy('project-list')

    def form_valid(self, form):
        """
        Security check: Before saving the form to the database, 
        automatically attach the currently logged-in user as the 'owner'.
        """
        form.instance.owner = self.request.user
        return super().form_valid(form)
    
class ProjectDetailView(LoginRequiredMixin, DetailView):
    model = Project
    template_name = 'tasks/project_detail.html'
    context_object_name = 'project'

    def get_queryset(self):
        """
        Security check: Prevent users from typing a random project ID in the URL
        and viewing a project that belongs to someone else.
        """
        return Project.objects.filter(owner=self.request.user)
    
class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_form.html'

    def form_valid(self, form):
        """
        Before saving the task, grab the specific project from the URL
        and attach it to this task.
        """
        project = get_object_or_404(Project, pk=self.kwargs['pk'])
        form.instance.project = project
        return super().form_valid(form)

    def get_success_url(self):
        """
        After the task is saved, send the user back to that specific project's detail page.
        """
        return reverse_lazy('project-detail', kwargs={'pk': self.kwargs['pk']})

class TaskUpdateView(LoginRequiredMixin, UpdateView):
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_form.html'
    pk_url_kwarg = 'task_pk'

    def get_queryset(self):
        """
        Security check: Ensure the task being updated belongs to a project
        owned by the current user.
        """
        project = get_object_or_404(Project, pk=self.kwargs['pk'], owner=self.request.user)
        return Task.objects.filter(project=project)

    def get_success_url(self):
        """
        After the task is updated, send the user back to the project's detail page.
        """
        return reverse_lazy('project-detail', kwargs={'pk': self.kwargs['pk']})

class TaskDeleteView(LoginRequiredMixin, DeleteView):
    model = Task
    template_name = 'tasks/task_confirm_delete.html'
    pk_url_kwarg = 'task_pk'

    def get_queryset(self):
        """
        Security check: Ensure the task being deleted belongs to a project
        owned by the current user.
        """
        project = get_object_or_404(Project, pk=self.kwargs['pk'], owner=self.request.user)
        return Task.objects.filter(project=project)

    def get_success_url(self):
        """
        After the task is deleted, send the user back to the project's detail page.
        """
        return reverse_lazy('project-detail', kwargs={'pk': self.kwargs['pk']})