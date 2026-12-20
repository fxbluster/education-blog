from django.urls import path
from . import views

urlpatterns = [
    path('app-status/', views.app_status, name='app_status'),
    path('', views.home, name='home'),
    path('courses/', views.courses, name='courses'),
    path('study-tips/', views.study_tips, name='study_tips'),
]
