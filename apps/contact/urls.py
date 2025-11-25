"""
Contact App URLs
Contact form and quote request pages
"""

from django.urls import path
from . import views

app_name = 'contact'

urlpatterns = [
    path('contact/', views.ContactView.as_view(), name='contact'),
    path('quote/', views.QuoteRequestView.as_view(), name='quote_request'),
]
