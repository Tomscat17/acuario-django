from django.urls import path
from . import views

urlpatterns = [
    # La página principal (Catálogo)
    path('', views.catalogo, name='catalogo'),
    
    # La página nueva (Calculadora)
    path('calculadora/', views.calculadora_acuario, name='calculadora'),
]