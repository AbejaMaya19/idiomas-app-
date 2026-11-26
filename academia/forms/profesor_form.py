from django import forms

from academia.models import Profesor


class ProfesorForm(forms.ModelForm):
    class Meta:
        model = Profesor
        fields = ['nombres', 'apellidos', 'email', 'fecha_contratacion', 'idiomas']
        widgets = {
            'fecha_contratacion': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
            'idiomas': forms.CheckboxSelectMultiple(),
        }

    def clean_nombres(self):
        nombres = self.cleaned_data['nombres'].strip()
        if any(c.isdigit() for c in nombres):
            raise forms.ValidationError('Los nombres no pueden contener números.')
        return nombres.title()
