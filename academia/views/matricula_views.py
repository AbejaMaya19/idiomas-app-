from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.db.models import ProtectedError
from django.shortcuts import get_object_or_404, redirect, render

from academia.forms import MatriculaForm
from academia.models import Matricula
from academia.views.permisos import verificar_propiedad


def matricula_list(request):
    matriculas = Matricula.objects.all()
    return render(request, 'academia/matriculas/lista.html', {'matriculas': matriculas})


def matricula_detail(request, pk):
    matricula = get_object_or_404(Matricula, pk=pk)
    return render(request, 'academia/matriculas/detalle.html', {'matricula': matricula})


@login_required
@permission_required('academia.add_matricula', raise_exception=True)
def matricula_create(request):
    if request.method == 'POST':
        form = MatriculaForm(request.POST)
        if form.is_valid():
            matricula = form.save(commit=False)
            matricula.creado_por = request.user
            matricula.save()
            form.save_m2m()
            messages.success(request, 'Matrícula creada exitosamente.')
            return redirect('matricula_list')
    else:
        form = MatriculaForm()
    return render(request, 'academia/matriculas/formulario.html',
                  {'form': form, 'titulo': 'Nueva matrícula'})


@login_required
@permission_required('academia.change_matricula', raise_exception=True)
def matricula_update(request, pk):
    matricula = get_object_or_404(Matricula, pk=pk)
    verificar_propiedad(request.user, matricula)
    if request.method == 'POST':
        form = MatriculaForm(request.POST, instance=matricula)
        if form.is_valid():
            form.save()
            messages.success(request, 'Matrícula actualizada exitosamente.')
            return redirect('matricula_detail', pk=matricula.pk)
    else:
        form = MatriculaForm(instance=matricula)
    return render(request, 'academia/matriculas/formulario.html',
                  {'form': form, 'titulo': 'Editar matrícula', 'matricula': matricula})


@login_required
@permission_required('academia.delete_matricula', raise_exception=True)
def matricula_delete(request, pk):
    matricula = get_object_or_404(Matricula, pk=pk)
    verificar_propiedad(request.user, matricula)
    if request.method == 'POST':
        matricula.delete()
        messages.success(request, 'Matrícula eliminada exitosamente.')
        return redirect('matricula_list')
    return render(request, 'academia/matriculas/confirmar_eliminar.html', {'matricula': matricula})
