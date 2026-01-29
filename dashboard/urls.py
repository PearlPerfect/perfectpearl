# dashboard/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.DashboardRedirectView.as_view(), name='dashboard-redirect'),
    path('login/', views.DashboardLoginView.as_view(), name='dashboard-login'),
    path('logout/', views.DashboardLogoutView.as_view(), name='dashboard-logout'),
    path('home/', views.DashboardHomeView.as_view(), name='dashboard'),
    
    # Technology management
    path('technologies/', views.DashboardTechnologiesView.as_view(), name='dashboard-technologies'),
    path('technologies/create/', views.DashboardTechnologyCreateView.as_view(), name='dashboard-technology-create'),
    path('technologies/<int:pk>/edit/', views.DashboardTechnologyUpdateView.as_view(), name='dashboard-technology-edit'),
    path('technologies/<int:pk>/delete/', views.DashboardTechnologyDeleteView.as_view(), name='dashboard-technology-delete'),
    path('technologies/bulk/', views.DashboardTechnologyBulkCreateView.as_view(), name='dashboard-technology-bulk'),
    
    # Other management sections
    path('projects/', views.DashboardProjectsView.as_view(), name='dashboard-projects'),
    path('experiences/', views.DashboardExperiencesView.as_view(), name='dashboard-experiences'),
    path('certifications/', views.DashboardCertificationsView.as_view(), name='dashboard-certifications'),
]