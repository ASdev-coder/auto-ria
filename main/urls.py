from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('likes/', views.likes, name='likes'),
    path('api/get-liked-cars/', views.get_liked_cars_api, name='get_liked_cars_api'),
    path('Cars/<int:car_id>/', views.car, name='car'),
    path('used-cars/', views.used_cars, name='used_cars'),
    path('new-cars/', views.new_cars, name='new_cars'),
    path('search/', views.search, name='search'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('register/', views.register, name='register'),
]
