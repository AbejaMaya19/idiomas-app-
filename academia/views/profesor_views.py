from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.db.models import ProtectedError
from django.shortcuts import get_object_or_404, redirect, render

from academia.forms import ProfesorForm
from academia.models import Profesor
from academia.views.permisos import verificar_propiedad


def profesor_list(request):
    profesores = Profesor.objects.all()
    return render(request, 'academia/profesores/lista.html', {'profesores': profesores})


def profesor_detail(request, pk):
    profesor = get_object_or_404(Profesor, pk=pk)
    return render(request, 'academia/profesores/detalle.html', {'profesor': profesor})


@login_required
@permission_required('academia.add_profesor', raise_exception=True)
def profesor_create(request):
    if request.method == 'POST':
        form = ProfesorForm(request.POST)
        if form.is_valid():
            profesor = form.save(commit=False)
            profesor.creado_por = request.user
            profesor.save()
            form.save_m2m()
            messages.success(request, 'Profesor creado exitosamente.')
            return redirect('profesor_list')
    else:
        form = ProfesorForm()
    return render(request, 'academia/profesores/formulario.html',
                  {'form': form, 'titulo': 'Nuevo profesor'})


@login_required
@permission_required('academia.change_profesor', raise_exception=True)
def profesor_update(request, pk):
    profesor = get_object_or_404(Profesor, pk=pk)
    verificar_propiedad(request.user, profesor)
    if request.method == 'POST':
        form = ProfesorForm(request.POST, instance=profesor)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profesor actualizado exitosamente.')
            return redirect('profesor_detail', pk=profesor.pk)
    else:
        form = ProfesorForm(instance=profesor)
    return render(request, 'academia/profesores/formulario.html',
                  {'form': form, 'titulo': 'Editar profesor', 'profesor': profesor})


@login_required
@permission_required('academia.delete_profesor', raise_exception=True)
def profesor_delete(request, pk):
    profesor = get_object_or_404(Profesor, pk=pk)
    verificar_propiedad(request.user, profesor)
    if request.method == 'POST':
        profesor.delete()
        messages.success(request, 'Profesor eliminado exitosamente.')
        return redirect('profesor_list')
    return render(request, 'academia/profesores/confirmar_eliminar.html', {'profesor': profesor})
