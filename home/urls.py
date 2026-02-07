from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('ciudad/<str:nombre_ciudad>/', views.personas_ciudad, name='personas_ciudad'),
    path('edad/<int:edad>/', views.personas_mayores_de_cierta_edad, name='personas_edad'),
    path('salarios/desc/', views.personas_orden_salarial, name='personas_salario'),
    path('persona/detalle/<int:nro_dni>/', views.personas_detalle, name='personas_detalle'),
]