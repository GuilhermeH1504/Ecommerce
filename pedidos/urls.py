from django.urls import path
from . import views

urlpatterns = [
    path("", views.list_pedidos, name="list_pedidos"),
    path('criar/', views.create_pedido, name='create_pedido'),
    path('editar/<int:pk>/', views.edit_pedido, name='edit_pedido'),
    path('deletar/<int:pk>/', views.delete_pedido, name='delete_pedido'),
]