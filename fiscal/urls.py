from django.urls import path
from . import views

urlpatterns = [
    path("", views.list_notas, name="list_notas"),
    path('<int:pk>/', views.nota_detail, name='detail_nota'),
]