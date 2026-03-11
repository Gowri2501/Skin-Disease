from django.urls import path
from . import views

urlpatterns = [
    path('home', views.home, name='home'),
    path('about-us/', views.about_us, name='about_us'),
    path('info/', views.info, name='info'),
    path('detection/', views.detection, name='detection'),
    path('', views.skin_disease_detect, name='skin_disease_detect'),
]
