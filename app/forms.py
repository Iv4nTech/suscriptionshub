from django import forms
from .models import Suscripcion
from django.core.exceptions import ValidationError

class SuscripcionesForm(forms.ModelForm):

    class Meta:
        model = Suscripcion
        fields = ['nombre', 'coste', 'ciclo_facturacion', 'fecha_inicio']

        widgets = {
            'fecha_inicio': forms.DateInput(attrs={'type': 'date'})
        }

    def clean_coste(self):
        coste = self.cleaned_data.get('coste')

        if coste <= 0:
            raise ValidationError('Las suscripciones cuestan dinero!')
        
        return coste
    
    def clean_nombre(self):
        nombre = self.cleaned_data.get('nombre')
        consulta = Suscripcion.objects.filter(nombre__iexact=nombre)
        
        if self.instance.pk:
            consulta = consulta.exclude(pk=self.instance.pk)

        if consulta.exists():
            raise ValidationError(f'Ya tienes una suscripcion llamada {nombre}')

        return nombre