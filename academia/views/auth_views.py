from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import Group
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from academia.forms import RegistroForm


def registro_view(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            grupo, _ = Group.objects.get_or_create(name='consultores')
            user.groups.add(grupo)  # todo usuario nuevo entra como consultor
            login(request, user)
            messages.success(request, f'Bienvenido, {user.username}. Cuenta creada.')
            return redirect('idioma_list')
    else:
        form = RegistroForm()
    return render(request, 'academia/auth/registro.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            messages.success(request, 'Sesión iniciada correctamente.')
            return redirect(request.GET.get('next') or 'idioma_list')
    else:
        form = AuthenticationForm()
    return render(request, 'academia/auth/login.html', {'form': form})


@require_POST
def logout_view(request):
    logout(request)
    messages.success(request, 'Sesión cerrada.')
    return redirect('login')
