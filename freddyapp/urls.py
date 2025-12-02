from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from . import views

urlpatterns = [
    path('list', views.animatronic_list, name='animatronic_list'), 
    path('new', views.animatronic_new, name='animatronic_new'), 
    path('<int:id>/view', views.animatronic_view, name='animatronic_view'), 
    path('<int:id>/edit', views.AnimatronicUpdate.as_view(), name='animatronic_edit'), 
    path('<int:id>/delete', views.AnimatronicDelete.as_view(), name='animatronic_delete'), 
    
    # Rutas Auth
    path('newuser', views.newuser, name='newuser'), 
    path('login', LoginView.as_view(template_name='freddyapp/login.html'), name='login'), 
    path('logout', LogoutView.as_view(), name='logout'), 
    
    # Rutas Cookies
    path('theme', views.theme, name='theme'), # 
    path('clearcookies', views.clearcookies, name='clearcookies'), # 
]