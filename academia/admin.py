from django.contrib import admin

from academia.models import Curso, Idioma, Matricula, Profesor


@admin.register(Idioma)
class IdiomaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'codigo', 'dificultad', 'fecha_registro')
    list_filter = ('dificultad',)
    search_fields = ('nombre', 'codigo')


@admin.register(Profesor)
class ProfesorAdmin(admin.ModelAdmin):
    list_display = ('apellidos', 'nombres', 'email', 'fecha_contratacion')
    list_filter = ('idiomas', 'fecha_contratacion')
    search_fields = ('nombres', 'apellidos', 'email')


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'idioma', 'profesor', 'nivel', 'precio', 'fecha_inicio')
    list_filter = ('idioma', 'nivel', 'profesor')
    search_fields = ('titulo', 'descripcion')


@admin.register(Matricula)
class MatriculaAdmin(admin.ModelAdmin):
    list_display = ('estudiante', 'curso', 'estado', 'fecha_matricula', 'nota_final')
    list_filter = ('estado', 'curso__idioma', 'fecha_matricula')
    search_fields = ('estudiante', 'email_estudiante')
