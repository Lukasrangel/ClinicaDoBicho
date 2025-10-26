from django import forms
from .models import Consulta, Animal, Client



class AnimalForm(forms.ModelForm):

    class Meta:
        model = Animal
        fields = ['nome', 'idade', 'especie', 'raca', 'idade', 'peso']
        widgets = {
            'nome' : forms.TextInput(attrs={'class':'form-control'}),
            'idade' : forms.NumberInput(attrs={'class':'form-control'}),
            'especie' : forms.Select(attrs={'class':'form-select'}),
            'peso' : forms.NumberInput(attrs={'class':'form-control'})
        }


class ClienteForm(forms.ModelForm):

    class Meta:
        model = Client
        fields = ['name','cpf','telefone','email','endereco']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({'class':'form-control'})





class ConsultaForm(forms.ModelForm):

    class Meta:
        model = Consulta
        fields = ['animal','veterinario', 'data','motivo','observacoes']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class':'form-control'})

    def clean(self):
        cleaned_data = super().clean()
        data = cleaned_data.get('data')
        veterinario = cleaned_data.get('veterinario')

        if Consulta.objects.filter(data=data, veterinario=vaterinario).exists():
            raise forms.ValidationError('Já existe uma consulta agendada neste horário')
        return cleaned_data

    