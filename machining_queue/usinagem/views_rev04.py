# views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import FilaUsinagem, Peca, StatusPecaChoices
from .forms import FilaUsinagemForm, PecaForm, ImportExcelForm, FilaUsinagemOperadorStatusForm, PecaUsinagemStatusForm
import pandas as pd
from django.contrib import messages
from django.core.paginator import Paginator

# ... (suas outras classes e funções) ...

def fila_detail(request, pk):
    fila = get_object_or_404(FilaUsinagem, pk=pk)

    # Formulário para o modal de edição do operador/status da fila
    form_operador_status = FilaUsinagemOperadorStatusForm(instance=fila)

    # Para o select manual de status da peça (no loop)
    status_choices = StatusPecaChoices.choices

    context = {
        'fila': fila,
        'form_operador_status': form_operador_status, # Passa o formulário para o modal do operador
        'status_choices': status_choices, # Para o select manual de status da peça
    }

    return render(request, 'usinagem/fila_detail.html', context)

# A função fila_update_operador_status está correta.
# A função peca_update_status precisa de uma pequena correção no redirect.

def peca_update_status(request, pk):
    peca = get_object_or_404(Peca, pk=pk)
    if request.method == 'POST':
        # O formulário inline já está enviando apenas o campo 'status'
        # Se você quiser usar o PecaUsinagemStatusForm completo, precisaria de um modal por peça.
        # Para o mini-form inline, podemos atualizar diretamente o campo 'status'.
        new_status = request.POST.get('status')
        if new_status:
            peca.status = new_status
            peca.save()
            messages.success(request, f'Status da peça {peca.id_peca} atualizado para {peca.get_status_display()}.')
        else:
            messages.error(request, 'Status inválido fornecido.')
        return redirect('fila_detail', pk=peca.fila.pk) # Redireciona para a fila da peça
    # Se não for POST, apenas redireciona de volta para a página de detalhes da fila
    return redirect('fila_detail', pk=peca.fila.pk)

