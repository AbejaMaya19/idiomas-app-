from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.db.models import ProtectedError
from django.shortcuts import get_object_or_404, redirect, render

from academia.forms import IdiomaForm
from academia.models import Idioma
from academia.views.permisos import verificar_propiedad


def idioma_list(request):
    idiomas = Idioma.objects.all()
    return render(request, 'academia/idiomas/lista.html', {'idiomas': idiomas})


def idioma_detail(request, pk):
    idioma = get_object_or_404(Idioma, pk=pk)
    return render(request, 'academia/idiomas/detalle.html', {'idioma': idioma})


@login_required
@permission_required('academia.add_idioma', raise_exception=True)
def idioma_create(request):
    if request.method == 'POST':
        form = IdiomaForm(request.POST)
        if form.is_valid():
            idioma = form.save(commit=False)
            idioma.creado_por = request.user
            idioma.save()
            form.save_m2m()
            messages.success(request, 'Idioma creado exitosamente.')
            return redirect('idioma_list')
    else:
        form = IdiomaForm()
    return render(request, 'academia/idiomas/formulario.html',
                  {'form': form, 'titulo': 'Nuevo idioma'})


@login_required
@permission_required('academia.change_idioma', raise_exception=True)
def idioma_update(request, pk):
    idioma = get_object_or_404(Idioma, pk=pk)
    verificar_propiedad(request.user, idioma)
    if request.method == 'POST':
        form = IdiomaForm(request.POST, instance=idioma)
        if form.is_valid():
            form.save()
            messages.success(request, 'Idioma actualizado exitosamente.')
            return redirect('idioma_detail', pk=idioma.pk)
    else:
        form = IdiomaForm(instance=idioma)
    return render(request, 'academia/idiomas/formulario.html',
                  {'form': form, 'titulo': 'Editar idioma', 'idioma': idioma})


@login_required
@permission_required('academia.delete_idioma', raise_exception=True)
def idioma_delete(request, pk):
    idioma = get_object_or_404(Idioma, pk=pk)
    verificar_propiedad(request.user, idioma)
    if request.method == 'POST':
        try:
            idioma.delete()
            messages.success(request, 'Idioma eliminado exitosamente.')
        except ProtectedError:
            messages.error(request, 'No se puede eliminar: tiene cursos asociados.')
            return redirect('idioma_detail', pk=idioma.pk)
        return redirect('idioma_list')
    return render(request, 'academia/idiomas/confirmar_eliminar.html', {'idioma': idioma})
