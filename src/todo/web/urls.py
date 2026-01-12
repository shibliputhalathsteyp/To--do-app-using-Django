from django.urls import path
from . import views

app_name = 'web'

urlpatterns = [
    path('', views.task_list, name='home'),
    path('add/', views.add_task, name='add_task'),
    path('toggle/<int:pk>/', views.toggle_task, name='toggle_task'),
    path('delete/<int:pk>/', views.delete_task, name='delete_task'),
    path('clear/', views.clear_completed, name='clear_completed'),
]
