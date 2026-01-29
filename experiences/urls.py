from django.urls import path
from . import views

urlpatterns = [
    path('', views.experience_list, name='experience_list'),
    path('create/', views.experience_create, name='experience_create'),
    path('<int:pk>/edit/', views.experience_update, name='experience_update'),
    path('<int:pk>/delete/', views.experience_delete, name='experience_delete'),
    path('<int:pk>/toggle/', views.experience_toggle_active, name='experience_toggle_active'),
]