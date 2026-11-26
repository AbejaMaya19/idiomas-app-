from django import forms

from academia.models import Idioma


class IdiomaForm(forms.ModelForm):
    class Meta:
        model = Idioma
        fields = ['nombre', 'codigo', 'dificultad', 'descripcion']
        widgets = {
            'nombre': forms.TextInput(attrs={'placeholder': 'Ej: Inglés'}),
            'codigo': forms.TextInput(attrs={'placeholder': 'Ej: en'}),
            'descripcion': forms.Textarea(attrs={'rows': 3}),
        }

    def clean_codigo(self):
        codigo = self.cleaned_data['codigo'].strip().lower()
        if len(codigo) < 2:
            raise forms.ValidationError('El código debe tener al menos 2 letras.')
        if not codigo.isalpha():
            raise forms.ValidationError('El código solo puede contener letras.')
        return codigo
