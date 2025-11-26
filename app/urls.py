from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.nueva_suscripcion, name='nueva_suscripcion'),
    path('editar/<int:pk>', views.editar_suscripcion, name='editar_suscripcion'),
    path('eliminar/<int:pk>', views.eliminar_suscripcion, name='eliminar_suscripcion')

]
