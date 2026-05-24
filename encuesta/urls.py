from django.urls import path
from . import views

app_name = 'encuesta'
urlpatterns = [
    path('', views.index, name='index'),
    path('enviar/', views.enviar, name='enviar'), # <--- AGREGA ESTA LÍNEA
    path('calculadora/', views.calculadora, name='calculadora'),
    path('resultado_cal/', views.resultado_cal, name='resultado_cal'),
    path('cilindro/', views.cilindro, name='cilindro'),
    path('resultado_cil/', views.resultado_cil, name='resultado_cil'),
]
