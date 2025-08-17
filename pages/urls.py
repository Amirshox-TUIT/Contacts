from django.urls import path

from pages.views import *

urlpatterns = [
    path('', home_pages, name='home'),
    path('about/', about_pages, name='about'),
    path('contacts/', contacts_pages, name='contacts'),
]