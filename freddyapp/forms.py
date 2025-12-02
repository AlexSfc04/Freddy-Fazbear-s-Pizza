from django import forms
from .models import Animatronic

class AnimatronicForm(forms.ModelForm):
    class Meta:
        model = Animatronic
        fields = ['name', 'animal', 'build_date', 'decommissioned', 'parties']
        
        # Configuración de widgets para el calendario y checkbox de fiestas
        widgets = {
            'build_date': forms.DateInput(attrs={'type': 'date'}), 
            'parties': forms.CheckboxSelectMultiple(), # Para que se vea como en el mockup 
        }

        # Mensajes de error específicos solicitados 
        error_messages = {
            'name': {
                'max_length': "The name of the animatronic must not be more than 50 characters long",
                'required': "The name of the animatronic is required",
            },
            'build_date': {
                'required': "The build date is required",
            }
        }