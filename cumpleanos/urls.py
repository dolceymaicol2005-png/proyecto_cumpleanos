from django.urls import path
from . import views

urlpatterns = [
    path('', views.calcular_cumpleanos, name='calcular_cumpleanos'),
]
