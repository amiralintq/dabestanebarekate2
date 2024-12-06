from django.conf import settings
from django.conf.urls.static import static
from django.urls import path

from .views import *
urlpatterns = [
    path('', index, name='index'),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
    path('category/', category, name='category'),

    path('activityview/<id>', activityview, name='activityview'),
]