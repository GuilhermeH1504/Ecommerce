from django.urls import path
from . import views

urlpatterns = [
    path("", views.list_pedidos, name="list_pedidos"),
    path('criar/', views.create_pedido, name='create_pedido'),
    path('editar/<int:pk>/', views.edit_pedido, name='edit_pedido'),
    path('deletar/<int:pk>/', views.delete_pedido, name='delete_pedido'),
    path('exportar/', views.exporta_pedidos_json, name='exporta_pedidos_json'),
    path('carrinho/', views.ver_carrinho, name='ver_carrinho'),
    path('carrinho/adicionar/<int:produto_id>/', views.adicionar_ao_carrinho, name='adicionar_ao_carrinho'),
    path('carrinho/remover/<int:produto_id>/', views.remover_do_carrinho, name='remover_do_carrinho'),
]