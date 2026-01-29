from django.urls import path
from .views import (
    ProjectListView, 
    ProjectDetailView, 
    ProjectCreateView,
    ProjectUpdateView,
    ProjectDeleteView,
    HNGProjectListView
)

urlpatterns = [
    path('', ProjectListView.as_view(), name='project-list'),
    path('hng/', HNGProjectListView.as_view(), name='hng-projects'),
    path('create/', ProjectCreateView.as_view(), name='project-create'),
    path('<slug:slug>/', ProjectDetailView.as_view(), name='project-detail'),
    path('<slug:slug>/edit/', ProjectUpdateView.as_view(), name='project-update'),
    path('<slug:slug>/delete/', ProjectDeleteView.as_view(), name='project-delete'),
]