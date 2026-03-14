from django.urls import path
from . import views

app_name = 'projects'

urlpatterns = [
    path('', views.project_list, name='list'),
    path('projects/create/', views.project_create, name='create'),
    path('projects/<int:pk>/', views.project_detail, name='detail'),
    path('projects/<int:pk>/edit/', views.project_edit,   name='edit'),
    path('projects/<int:pk>/cancel/', views.project_cancel, name='cancel'),
    path('projects/my/', views.my_projects, name='my_projects'),
]
