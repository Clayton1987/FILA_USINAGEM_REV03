from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import FilaUsinagem, Peca, StatusPecaChoices 
from .forms import FilaUsinagemForm, PecaForm, ImportExcelForm
import pandas as pd
from django.contrib import messages
from django.core.paginator import Paginator
from .forms import FilaUsinagemOperadorStatusForm, PecaUsinagemStatusForm # Importe o formulário

class FilaListView(ListView):
    model = FilaUsinagem
    template_name = 'usinagem/fila_list.html'
    context_object_name = 'filas'
    ordering = ['-prioridade']  # Ordena por prioridade descendente

class FilaDetailView(DetailView):
    model = FilaUsinagem
    template_name = 'usinagem/fila_detail.html'
    context_object_name = 'fila'

class FilaCreateView(CreateView):
    model = FilaUsinagem
    form_class = FilaUsinagemForm
    template_name = 'usinagem/fila_form.html'
    success_url = '/filas/'

class FilaUpdateView(UpdateView):
    model = FilaUsinagem
    form_class = FilaUsinagemForm
    template_name = 'usinagem/fila_form.html'
    success_url = '/filas/'

class PecaCreateView(CreateView):
    model = Peca
    form_class = PecaForm
    template_name = 'usinagem/peca_form.html'

    def form_valid(self, form):
        form.instance.fila = get_object_or_404(FilaUsinagem, pk=self.kwargs['fila_id'])
        return super().form_valid(form)

    def get_success_url(self):
        return f'/filas/{self.object.fila.pk}/'

class PecaUpdateView(UpdateView):
    model = Peca
    form_class = PecaForm
    template_name = 'usinagem/peca_form.html'

    def get_success_url(self):
        return f'/filas/{self.object.fila.pk}/'


# REV_ novaversao do importador
def import_excel(request):
    cabecalho = None
    linha_exemplo = None
    if request.method == 'POST':
        form = ImportExcelForm(request.POST, request.FILES)
        if form.is_valid():
            try:
                df = pd.read_excel(request.FILES['arquivo_excel'] )  #header=None)
                print(df)
                # Pega o cabeçalho e uma linha de exemplo para mostrar no template
                df.columns = df.columns.str.lower().str.strip()
                df = df.dropna(how='all')  # Remove linhas completamente vazias
                df = df.replace('', None)  # Converte células vazias para None (para get_or_create)
                cabecalho = list(df.columns)
                print(cabecalho)
                if not df.empty:
                    linha_exemplo = df.iloc[0].to_dict()
                for _, row in df.iterrows():
                    row = row.to_dict()
                    print(row)
                    fila, _ = FilaUsinagem.objects.get_or_create(
                        nome_item=row['nome_item'],
                        defaults={
                            'cc_projeto': row['cc_projeto'],
                            'nome_projeto': row['nome_projeto'],
                            'maquina_para_usinar': row['maquina_para_usinar'],
                            'projetista': row['projetista'],
                            'pessoa_programou': row['pessoa_programou'],
                            'operador_executou': row.get('operador_executou', ''),
                            'maquina_executou': row.get('maquina_executou', ''),
                            'status': row['status'],
                            'numero_lote': row['numero_lote'],
                            'prioridade': row['prioridade'],
                            'obs': row.get('obs', '')
                        }
                    )
                    Peca.objects.create(
                        fila=fila,
                        quantidade_pecas=row['quantidade_pecas'],
                        material=row['material'],
                        tipo_usinagem=row['tipo_usinagem'],
                        caminho_arquivo=row['caminho_arquivo'],
                        status=row.get('status_peca', 'PROGRAMADO'),
                        tempo_usinagem_horas=row.get('tempo_usinagem_horas', 0),
                        codigo_barra=row.get('codigo_barra', '')
                    )
                messages.success(request, 'Importação realizada com sucesso!')
                return redirect('/filas/')  # Redireciona só se sucesso
            except Exception as e:
                messages.error(request, f'Erro na importação: {str(e)}')
                # Não redireciona, continua para renderizar o template com erro e dados
        else:
            messages.error(request, 'Formulário inválido. Verifique o arquivo enviado.')
    else:
        form = ImportExcelForm()
    return render(request, 'usinagem/import_excel.html', {
        'form': form,
        'cabecalho': cabecalho,
        #'linha_exemplo': linha_exemplo,
    })



# def import_excel(request):
#     if request.method == 'POST':
#         form = ImportExcelForm(request.POST, request.FILES)
#         if form.is_valid():
#             try:
#                 df = pd.read_excel(request.FILES['arquivo_excel'])
#                 for _, row in df.iterrows():
#                     print(f"{_}: {row['cc_projeto']}")
#                     print(type(row))
#                     row = row.to_dict()
#                     print(type(row))
#                     print(row[0])
#                     print(row)

#                     fila, _ = FilaUsinagem.objects.get_or_create(
#                         nome_item=row['nome_item'],
#                         defaults={
#                             'cc_projeto': row['cc_projeto'],
#                             'nome_projeto': row['nome_projeto'],
#                             'maquina_para_usinar': row['maquina_para_usinar'],
#                             'projetista': row['projetista'],
#                             'pessoa_programou': row['pessoa_programou'],
#                             'operador_executou': row.get('operador_executou', ''),
#                             'maquina_executou': row.get('maquina_executou', ''),
#                             'status': row['status'],
#                             'numero_lote': row['numero_lote'],
#                             'prioridade': row['prioridade'],
#                             'obs': row.get('obs', '')
#                         }
#                     )
#                     # Adiciona peças (assumindo colunas como id_peca, quantidade_pecas, etc.)
#                     Peca.objects.create(
#                         fila=fila,
#                         quantidade_pecas=row['quantidade_pecas'],
#                         material=row['material'],
#                         tipo_usinagem=row['tipo_usinagem'],
#                         caminho_arquivo=row['caminho_arquivo'],
#                         status=row.get('status_peca', 'PROGRAMADO'),
#                         tempo_usinagem_horas=row.get('tempo_usinagem_horas', 0),
#                         codigo_barra=row.get('codigo_barra', '')
#                         # Imagem não importada via Excel; adicione manualmente
#                     )
#                 messages.success(request, 'Importação realizada com sucesso!')
#             except Exception as e:
#                 messages.error(request, f'Erro na importação: {str(e)}')
#             return redirect('/filas/')
#     else:
#         form = ImportExcelForm()
#     return render(request, 'usinagem/import_excel.html', {'form': form})


class FilaDeleteView(DeleteView):
    model = FilaUsinagem
    template_name = 'usinagem/confirm_delete.html'
    success_url = '/filas/'

class PecaDeleteView(DeleteView):
    model = Peca
    template_name = 'usinagem/confirm_delete.html'

    def get_success_url(self):
        return f'/filas/{self.object.fila.id}/'
    

def fila_detail(request, id_fila):
    fila = get_object_or_404(fila, id_fila=id_fila)
    tempo_total = sum(peca.tempo_usinagem_horas or 0 for peca in fila.pecas.all())
    return render(request, 'template.html', {'fila': fila, 'tempo_total': tempo_total})


# def fila_list(request):
#     filas_list = fila.objects.all().order_by('-id_fila')
#     paginator = Paginator(filas_list, 10)  # 10 filas por página
#     page_number = request.GET.get('page')
#     filas = paginator.get_page(page_number)
    
#     return render(request, 'usinagem/fila_list.html', {'filas': filas})


############ REV02 PRO OPERADOR EDITAR ITEM

class FilaUsinagemDetailView(DetailView):
    model = FilaUsinagem
    template_name = 'usinagem/fila_detail.html'
    context_object_name = 'fila_ST'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Adiciona o formulário ao contexto para ser usado no template
        context['form_operador_status'] = FilaUsinagemOperadorStatusForm(instance=self.object)
        return context
    
def fila_update_operador_status(request, pk):
    fila = get_object_or_404(FilaUsinagem, pk=pk)
    if request.method == 'POST':
        form = FilaUsinagemOperadorStatusForm(request.POST, instance=fila)
        if form.is_valid():
            form.save()
            return redirect('fila_detail', pk=fila.pk) # Redireciona de volta para a página de detalhes
    else:
        form = FilaUsinagemOperadorStatusForm(instance=fila)
    
    # Se a requisição não for POST ou o formulário for inválido, 
    # você pode renderizar o formulário novamente ou redirecionar.
    # Para este caso, vamos redirecionar para a página de detalhes,
    # onde o formulário será exibido com os dados atuais.
    return redirect('fila_detail', pk=fila.pk)


# ... (suas outras views) ...
############ REV03 PRO OPERADOR EDITAR STATUS PECA

class PecaStatusDetailView(DetailView):
    model = Peca
    template_name = 'usinagem/fila_detail.html'
    context_object_name = 'peca_status'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Adiciona o formulário ao contexto para ser usado no template
        context['form_peca_status'] = PecaUsinagemStatusForm(instance=self.object)
        return context


####### rev00
# def peca_update_status(request, pk):
#     peca = get_object_or_404(Peca, pk=pk)
#     if request.method == 'POST':
#         form = PecaUsinagemStatusForm(request.POST, instance=peca)
#         if form.is_valid():
#             form.save()
#             print(peca.pk)
#             return redirect('fila_detail', pk=peca.pk) # Redireciona de volta para a página de detalhes
#     else:
#         form = PecaUsinagemStatusForm(instance=peca)
    
#     # Se a requisição não for POST ou o formulário for inválido, 
#     # você pode renderizar o formulário novamente ou redirecionar.
#     # Para este caso, vamos redirecionar para a página de detalhes,
#     # onde o formulário será exibido com os dados atuais.
#     #return render(request, 'fila_detail.html', {'form': form})
#     return redirect('fila_detail', pk=peca.pk)
#####################

#
#from django.shortcuts import get_object_or_404, render
#from .models import FilaUsinagem, StatusPecaChoices  # Importe StatusPecaChoices se não estiver

###########   rev00
# def fila_detail(request, pk):  # Ou id_fila
#     fila = get_object_or_404(FilaUsinagem, pk=pk)
#     print(pk)
#     print(fila)
    
#     # NÃO crie peca_forms - remova essa parte
#     # Em vez disso, passe as choices para o template
#     status_choices = StatusPecaChoices.choices  # Tupla: [('PROG', 'Programado'), ...]
#     print(StatusPecaChoices.choices)
#     print(status_choices)
#     # Para o form do operador (se ainda usar o modal para fila, mantenha)
#     form_operador_status2 = FilaUsinagemOperadorStatusForm(instance=fila)
#     form_peca_status2 = FilaUsinagemOperadorStatusForm(instance=fila)
    
#     context = {
#         'fila': fila,
#         'status_choices': status_choices,  # Para o select manual
#         'form_operador_status2': form_operador_status2,  # Opcional, se ainda precisar
#         'form_peca_status2': form_peca_status2,  # Opcional, se ainda precisar
#         # Outros contextos, ex.: total_tempo
#     }
    
#     return render(request, 'usinagem/fila_detail.html', context)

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
