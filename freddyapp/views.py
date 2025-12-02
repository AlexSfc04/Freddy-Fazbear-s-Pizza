from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import UpdateView, DeleteView
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login 
from .models import Animatronic
from .forms import AnimatronicForm

# 1. Listado (Accesible para todos)
def animatronic_list(request):
    animatronics = Animatronic.objects.all()
    return render(request, 'freddyapp/list.html', {'animatronics': animatronics})

# 2. Detalles (Usuarios autenticados)
@login_required
def animatronic_view(request, id):
    animatronic = get_object_or_404(Animatronic, id=id)
    return render(request, 'freddyapp/view.html', {'animatronic': animatronic})

# 3. Crear (Requiere permiso)
@permission_required('freddyapp.add_animatronic', raise_exception=True)
def animatronic_new(request):
    if request.method == 'POST':
        form = AnimatronicForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('animatronic_list')
    else:
        form = AnimatronicForm()
    return render(request, 'freddyapp/form.html', {'form': form, 'title': 'New animatronic'})

# 4. Editar (Clase, requiere permiso)
class AnimatronicUpdate(PermissionRequiredMixin, UpdateView):
    model = Animatronic
    form_class = AnimatronicForm
    template_name = 'freddyapp/form.html'
    permission_required = 'freddyapp.change_animatronic' 
    success_url = reverse_lazy('animatronic_list')
    
    # Necesario para mapear <id> de la URL a la pk que espera la vista genérica
    def get_object(self):
        return get_object_or_404(Animatronic, id=self.kwargs.get('id'))

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Edit animatronic'
        return context

# 5. Borrar (Clase, requiere permiso)
class AnimatronicDelete(PermissionRequiredMixin, DeleteView): # Nombre clase
    model = Animatronic
    template_name = 'freddyapp/delete.html'
    permission_required = 'freddyapp.delete_animatronic' 
    success_url = reverse_lazy('animatronic_list')
    
    def get_object(self):
        return get_object_or_404(Animatronic, id=self.kwargs.get('id'))

def newuser(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            from django.contrib.auth.models import Group
            client_group, created = Group.objects.get_or_create(name='Client')
            user.groups.add(client_group)
            login(request, user)
            return redirect('animatronic_list')
    else:
        form = UserCreationForm()
    return render(request, 'freddyapp/register.html', {'form': form})

def theme(request):
    response = redirect(request.META.get('HTTP_REFERER', 'animatronic_list'))
    response.set_cookie('theme', 'dark')
    return response

def clearcookies(request):
    response = redirect(request.META.get('HTTP_REFERER', 'animatronic_list'))
    response.delete_cookie('theme')
    return response