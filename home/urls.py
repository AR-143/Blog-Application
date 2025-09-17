from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name="home"),
    path('create/', views.create_post, name="create_post"),
    path('update/<int:pk>/', views.update_post, name="update_post"),
    path('delete/<int:pk>/', views.delete_post, name="delete_post"),
    path('register/', views.register, name='register'),
    path('login/', views.loginView, name='login'),
     
]