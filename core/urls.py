from django.contrib import admin
from django.urls import path
from core import views
from django.views.generic import TemplateView

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('', TemplateView.as_view(template_name='inicio.html'), name='home'),
    path('animais/', views.list_animals, name='lista_animais'),
    path('clientes/', views.lista_clientes, name='lista_clientes'),
    path('agendar_consulta', views.agendar_consulta, name='agendar_consulta'),
    path('consultas/', views.lista_consultas, name='listar_consultas'),
    path('add_animal/', views.add_animal, name='add_animal'),
    path('add_cliente/', views.add_cliente, name='add_cliente'),
    path('eventos/', views.consulta_eventos, name='consulta_eventos'),
    path('eventos_doctor', views.consulta_eventos_veterinario, name='eventos_veterinario'),
]