from django import forms

from academia.models import Curso


class CursoForm(forms.ModelForm):
    class Meta:
        model = Curso
        fields = ['titulo', 'idioma', 'profesor', 'nivel', 'precio',
                  'fecha_inicio', 'descripcion']
        widgets = {
            'fecha_inicio': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
            'precio': forms.NumberInput(attrs={'step': '0.01', 'min': '0'}),
            'descripcion': forms.Textarea(attrs={'rows': 3}),
        }

    def clean_precio(self):
        precio = self.cleaned_data['precio']
        if precio <= 0:
            raise forms.ValidationError('El precio debe ser mayor que cero.')
        return precio
