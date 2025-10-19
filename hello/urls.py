from django.urls import path
from . import views

urlpatterns = [
    path('', views.hello_world, name='hello_world'),
    path('simple/', views.simple_hello, name='simple_hello'),
    path('singlepage/', views.single_page, name='single_page'),
]