from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_chamados, name='lista'),
    path('novo/', views.novo_chamado, name='novo'),
    path('<int:pk>/', views.detalhe_chamado, name='detalhe'),
]
