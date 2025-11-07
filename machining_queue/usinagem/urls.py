from django.urls import path
from .views import (
    FilaListView, FilaDetailView, FilaCreateView, FilaUpdateView,
    PecaCreateView, PecaUpdateView, import_excel, FilaDeleteView, PecaDeleteView,
    FilaUsinagemDetailView, fila_update_operador_status, PecaStatusDetailView, peca_update_status, fila_detail
)

urlpatterns = [
    path('filas/', FilaListView.as_view(), name='fila_list'),
    # Use a função fila_detail que você modificou para renderizar os detalhes da fila
    path('filas/<int:pk>/', fila_detail, name='fila_detail'),
    #path('filas/<int:pk>/', FilaDetailView.as_view(), name='fila_detail'),
    path('filas/novo/', FilaCreateView.as_view(), name='fila_create'),
    path('filas/<int:pk>/editar/', FilaUpdateView.as_view(), name='fila_update'),
    path('filas/<int:fila_id>/pecas/novo/', PecaCreateView.as_view(), name='peca_create'),
    path('pecas/<int:pk>/editar/', PecaUpdateView.as_view(), name='peca_update'),
    path('importar/', import_excel, name='import_excel'),
]

urlpatterns += [
    path('filas/<int:pk>/deletar/', FilaDeleteView.as_view(), name='fila_delete'),
    path('pecas/<int:pk>/deletar/', PecaDeleteView.as_view(), name='peca_delete'),
]

# REV OPERADOR PODE EDITAR  
urlpatterns += [
    # A FilaUsinagemDetailView não é mais estritamente necessária se fila_detail for a principal
    #path('fila_status/<int:pk>/', FilaUsinagemDetailView.as_view(), name='fila_detail_item_status'),
    path('fila_status/<int:pk>/update_operador_status/', fila_update_operador_status, name='fila_update_operador_status'),
    # ... (suas outras URLs) ...
]

# REV03 OPERADOR PODE EDITAR  
urlpatterns += [
    # A PecaStatusDetailView não é mais estritamente necessária se o mini-form inline for usado
    #path('peca_status/<int:pk>/', PecaStatusDetailView.as_view(), name='fila_detail_peca_status'),
    path('peca_status/<int:pk>/update_status/', peca_update_status, name='peca_update_status'),
    #path('peca_status/<int:pk>/', fila_detail, name='peca_update_status'),
    # ... (suas outras URLs) ...
]