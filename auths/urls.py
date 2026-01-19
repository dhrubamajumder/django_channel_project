from django.urls import path
from . import views

app_name = 'auths'

urlpatterns = [
    path('', views.main, name='main'),
    path('<slug>/', views.dashboard, name='dashboard'),
    path('<slug>/chart/', views.chart_data, name='chart'),
]
