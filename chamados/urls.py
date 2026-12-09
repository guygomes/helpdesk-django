from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_chamados, name='lista'),
    path('novo/', views.novo_chamado, name='novo'),
    path('<int:pk>/', views.detalhe_chamado, name='detalhe'),
    path("chamado/<int:pk>/editar/", views.editar_chamado, name="editar"),
    path("chamado/<int:pk>/excluir/", views.excluir_chamado, name="excluir"),
    path("exportar-csv/", views.exportar_csv, name="exportar_csv"),
]
