from django.urls import path
from .views import (
    ContactCreateView,
    ContactListView,
    ContactDetailView,
    ContactSuccessView
)

urlpatterns = [
    path('', ContactCreateView.as_view(), name='contact'),
    path('list/', ContactListView.as_view(), name='contact-list'),
    path('<int:pk>/', ContactDetailView.as_view(), name='contact-detail'),
    path('success/', ContactSuccessView.as_view(), name='contact-success'),
]