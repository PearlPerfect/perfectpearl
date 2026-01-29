from django.urls import path
from .views import HomeView, AboutView, CertificationsView #ApiDocsView


urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('about/', AboutView.as_view(), name='about'),
    path('certifications/', CertificationsView.as_view(), name='certifications'), 
    # path('api/docs/', ApiDocsView.as_view(), name='api-docs'),
]