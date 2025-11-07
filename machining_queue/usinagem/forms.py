from django import forms
from .models import FilaUsinagem, Peca, MaquinaChoices, StatusFilaChoices, StatusPecaChoices

class FilaUsinagemForm(forms.ModelForm):
    class Meta:
        model = FilaUsinagem
        fields = '__all__'

class PecaForm(forms.ModelForm):
    class Meta:
        model = Peca
        fields = '__all__'

class ImportExcelForm(forms.Form):
    arquivo_excel = forms.FileField(label='Selecione o arquivo Excel')

# rev02 AJUSTE PRO OPERADOR EDITAR
class FilaUsinagemOperadorStatusForm(forms.ModelForm):
    class Meta:
        model = FilaUsinagem
        fields = ['operador_executou', 'maquina_executou', 'status', 'obs']
        widgets = {
            'operador_executou': forms.TextInput(attrs={'class': 'form-control'}),
            'maquina_executou': forms.Select(choices=MaquinaChoices.choices, attrs={'class': 'form-control'}),
            'status': forms.Select(choices=StatusFilaChoices.choices, attrs={'class': 'form-control'}),
            'obs': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


# rev03 AJUSTE PRO OPERADOR EDITAR STATUS PEÇA
class PecaUsinagemStatusForm(forms.ModelForm):
    class Meta:
        model = Peca
        fields = ['status',]
        widgets = {
            'status': forms.Select(choices=StatusPecaChoices.choices, attrs={'class': 'form-control'}),
        }