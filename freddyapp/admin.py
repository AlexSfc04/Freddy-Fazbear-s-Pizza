from django.contrib import admin
from .models import Animatronic, Party

# Registramos los modelos para poder gestionar fiestas y animatrónicos desde el panel
admin.site.register(Animatronic)
admin.site.register(Party)