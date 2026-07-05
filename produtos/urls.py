from django.urls import path
from . import views

urlpatterns = [
    path('', views.list_produtos, name='list_produtos'),
    path('criar/', views.create_produto, name='create_produto'),
    path('editar/<int:pk>/', views.edit_produto, name='edit_produto'),
    path('deletar/<int:pk>/', views.delete_produto, name='delete_produto'),
]
