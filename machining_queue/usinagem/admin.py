from django.contrib import admin
from .models import FilaUsinagem, Peca
class PecaInline(admin.TabularInline):  # Ou StackedInline para visualização empilhada
    model = Peca
    extra = 1  # Número de formulários vazios para adicionar novas peças
    fields = ('quantidade_pecas', 'imagem_usinagem', 'material', 'tipo_usinagem', 'caminho_arquivo', 'status', 'tempo_usinagem_horas', 'codigo_barra')
    readonly_fields = ('id_peca',)  # ID é auto-gerado
@admin.register(FilaUsinagem)
class FilaUsinagemAdmin(admin.ModelAdmin):
    list_display = ('id_fila', 'nome_item', 'cc_projeto', 'nome_projeto', 'maquina_para_usinar', 'status', 'prioridade', 'numero_lote')
    search_fields = ('nome_item', 'cc_projeto', 'nome_projeto', 'numero_lote')
    list_filter = ('status', 'maquina_para_usinar', 'prioridade')
    inlines = [PecaInline]  # Permite editar peças diretamente na página da fila
    fieldsets = (
        (None, {
            'fields': ('nome_item', 'cc_projeto', 'nome_projeto', 'maquina_para_usinar', 'projetista', 'pessoa_programou')
        }),
        ('Execução', {
            'fields': ('operador_executou', 'maquina_executou', 'status', 'numero_lote', 'prioridade', 'obs')
        }),
    )
@admin.register(Peca)
class PecaAdmin(admin.ModelAdmin):
    list_display = ('id_peca', 'fila', 'quantidade_pecas', 'material', 'tipo_usinagem', 'status', 'tempo_usinagem_horas', 'codigo_barra')
    search_fields = ('material', 'tipo_usinagem', 'caminho_arquivo', 'codigo_barra')
    list_filter = ('status', 'fila__maquina_para_usinar')
    fields = ('fila', 'quantidade_pecas', 'imagem_usinagem', 'material', 'tipo_usinagem', 'caminho_arquivo', 'status', 'tempo_usinagem_horas', 'codigo_barra')
    readonly_fields = ('id_peca',)  # ID é auto-gerado