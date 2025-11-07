from django.db import models
from django.utils.translation import gettext_lazy as _

class StatusFilaChoices(models.TextChoices):
    PROGRAMADO = 'PROGRAMADO', _('Programado')
    EM_ANDAMENTO = 'EM_ANDAMENTO', _('Em Andamento')
    PAUSADO = 'PAUSADO', _('Pausado')
    CANCELADO = 'CANCELADO', _('Cancelado')
    NAO_INICIADO = 'NAO_INICIADO', _('Não Iniciado')

class StatusPecaChoices(models.TextChoices):
    PROGRAMADO = 'PROGRAMADO', _('Programado')
    INICIADO = 'INICIADO', _('Iniciado')
    PAUSADO = 'PAUSADO', _('Pausado')
    CONCLUIDO = 'CONCLUIDO', _('Concluído')
    REFAZENDO = 'REFAZENDO', _('Refazendo')

class MaquinaChoices(models.TextChoices):
    Z1 = 'Z1', _('Z1')
    PRATICA = 'PRATICA', _('Pratica')

class FilaUsinagem(models.Model):
    id_fila = models.AutoField(primary_key=True, verbose_name='ID da Fila')
    desenho_item = models.FileField(upload_to='desenhos_item/', blank=True, null=True)
    nome_item = models.CharField(max_length=255, verbose_name='Nome do Item')
    cc_projeto = models.CharField(max_length=100, verbose_name='CC-Projeto')
    nome_projeto = models.CharField(max_length=255, verbose_name='Nome do Projeto')
    maquina_para_usinar = models.CharField(max_length=50, choices=MaquinaChoices.choices, verbose_name='Máquina para Usinar')
    projetista = models.CharField(max_length=255, verbose_name='Projetista')
    pessoa_programou = models.CharField(max_length=255, verbose_name='Pessoa que Programou Usinagem')
    operador_executou = models.CharField(max_length=255, blank=True, verbose_name='Operador que Executou Usinagem')
    maquina_executou = models.CharField(max_length=50, choices=MaquinaChoices.choices, blank=True, verbose_name='Máquina que Executou a Usinagem')
    status = models.CharField(max_length=50, choices=StatusFilaChoices.choices, default=StatusFilaChoices.NAO_INICIADO, verbose_name='Status')
    numero_lote = models.CharField(max_length=6, verbose_name='Número do Lote (xxxxxx)')
    prioridade = models.IntegerField(default=0, verbose_name='Prioridade')  # Maior número = maior prioridade
    obs = models.TextField(blank=True, verbose_name='OBS')

    def __str__(self):
        return f'Fila {self.id_fila} - {self.nome_item}'

class Peca(models.Model):
    fila = models.ForeignKey(FilaUsinagem, on_delete=models.CASCADE, related_name='pecas', verbose_name='Fila')
    id_peca = models.AutoField(primary_key=True, verbose_name='ID Peça')
    quantidade_pecas = models.PositiveIntegerField(verbose_name='Quantidade Peças')
    imagem_usinagem = models.ImageField(upload_to='imagens_pecas/', blank=True, verbose_name='Imagem da Usinagem')
    material = models.CharField(max_length=255, verbose_name='Material')
    tipo_usinagem = models.CharField(max_length=255, verbose_name='Tipo Usinagem')
    caminho_arquivo = models.CharField(max_length=512, verbose_name='Caminho do Arquivo da Usinagem')
    status = models.CharField(max_length=50, choices=StatusPecaChoices.choices, default=StatusPecaChoices.PROGRAMADO, verbose_name='Status')
    tempo_usinagem_horas = models.FloatField(default=0, verbose_name='Tempo de Usinagem em Horas')
    codigo_barra = models.CharField(max_length=100, blank=True, verbose_name='Código de Barra')

    def __str__(self):
        return f'Peça {self.id_peca} - Fila {self.fila.id_fila}'