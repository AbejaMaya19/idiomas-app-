from datetime import date

from django import forms

from academia.models import Matricula


class MatriculaForm(forms.ModelForm):
    class Meta:
        model = Matricula
        fields = ['curso', 'estudiante', 'email_estudiante', 'fecha_matricula',
                  'estado', 'nota_final']
        widgets = {
            'fecha_matricula': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
            'nota_final': forms.NumberInput(attrs={'step': '0.01', 'min': '0', 'max': '10'}),
        }

    def clean_fecha_matricula(self):
        fecha = self.cleaned_data['fecha_matricula']
        if fecha > date.today():
            raise forms.ValidationError('La fecha de matrícula no puede ser futura.')
        return fecha

    def clean_nota_final(self):
        nota = self.cleaned_data['nota_final']
        if nota is not None and not (0 <= nota <= 10):
            raise forms.ValidationError('La nota debe estar entre 0 y 10.')
        return nota
