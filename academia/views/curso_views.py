from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.db.models import ProtectedError
from django.shortcuts import get_object_or_404, redirect, render

from academia.forms import CursoForm
from academia.models import Curso
from academia.views.permisos import verificar_propiedad


def curso_list(request):
    cursos = Curso.objects.all()
    return render(request, 'academia/cursos/lista.html', {'cursos': cursos})


def curso_detail(request, pk):
    curso = get_object_or_404(Curso, pk=pk)
    return render(request, 'academia/cursos/detalle.html', {'curso': curso})


@login_required
@permission_required('academia.add_curso', raise_exception=True)
def curso_create(request):
    if request.method == 'POST':
        form = CursoForm(request.POST)
        if form.is_valid():
            curso = form.save(commit=False)
            curso.creado_por = request.user
            curso.save()
            form.save_m2m()
            messages.success(request, 'Curso creado exitosamente.')
            return redirect('curso_list')
    else:
        form = CursoForm()
    return render(request, 'academia/cursos/formulario.html',
                  {'form': form, 'titulo': 'Nuevo curso'})


@login_required
@permission_required('academia.change_curso', raise_exception=True)
def curso_update(request, pk):
    curso = get_object_or_404(Curso, pk=pk)
    verificar_propiedad(request.user, curso)
    if request.method == 'POST':
        form = CursoForm(request.POST, instance=curso)
        if form.is_valid():
            form.save()
            messages.success(request, 'Curso actualizado exitosamente.')
            return redirect('curso_detail', pk=curso.pk)
    else:
        form = CursoForm(instance=curso)
    return render(request, 'academia/cursos/formulario.html',
                  {'form': form, 'titulo': 'Editar curso', 'curso': curso})


@login_required
@permission_required('academia.delete_curso', raise_exception=True)
def curso_delete(request, pk):
    curso = get_object_or_404(Curso, pk=pk)
    verificar_propiedad(request.user, curso)
    if request.method == 'POST':
        curso.delete()
        messages.success(request, 'Curso eliminado exitosamente.')
        return redirect('curso_list')
    return render(request, 'academia/cursos/confirmar_eliminar.html', {'curso': curso})
