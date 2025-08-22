from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_filmes, name='lista_filmes'),
    path('filme/<int:pk>/', views.detalhe_filme, name='detalhe_filme'),
    path('novo/', views.criar_filme, name='criar_filme'),
    path('filme/<int:pk>/editar/', views.editar_filme, name='editar_filme'),
    path('filme/<int:pk>/excluir/', views.excluir_filme, name='excluir_filme'),
]
