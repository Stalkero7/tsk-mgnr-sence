from django.urls import path
from . import views

urlpatterns = [
    path('', views.ProjectListView.as_view(), name='project-list'),
    path('project/new/', views.ProjectCreateView.as_view(), name='project-create'),
    # Add this line:
    path('project/<int:pk>/', views.ProjectDetailView.as_view(), name='project-detail'),
    # Add this right under your project-detail path:
    path('project/<int:pk>/add-task/', views.TaskCreateView.as_view(), name='task-create'),
    path('project/<int:pk>/task/<int:task_pk>/edit/', views.TaskUpdateView.as_view(), name='task-update'),
    path('project/<int:pk>/task/<int:task_pk>/delete/', views.TaskDeleteView.as_view(), name='task-delete'),
]