from django.contrib import admin
from django.urls import include, path
from clientes import views as clientes_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', clientes_views.home, name='home'),
    path('clientes/', include('clientes.urls')),
    path('produtos/', include('produtos.urls')),
    path('pedidos/', include('pedidos.urls')),
    path('fiscal/', include('fiscal.urls')),
]