from django.urls import path
from . import views

urlpatterns = [
    path("", views.list_clients, name="list_clients"), 
    path("novo/", views.create_client, name="create_client"),
    path("editar/<int:pk>/", views.edit_cliente, name="edit_cliente"),
    path("deletar/<int:pk>/", views.delete_cliente, name="delete_cliente"),
]
