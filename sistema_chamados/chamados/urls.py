from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('criar/', views.criar_chamado, name='criar_chamado'),
    path('meus-chamados/', views.meus_chamados, name='meus_chamados'),
    path('chamado/<int:chamado_id>/', views.detalhe_chamado, name='detalhe_chamado'),  # nova rota
]