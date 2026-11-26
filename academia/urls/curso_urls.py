from django.urls import path

from academia.views import curso_views as v

urlpatterns = [
    path('cursos/', v.curso_list, name='curso_list'),
    path('cursos/nuevo/', v.curso_create, name='curso_create'),
    path('cursos/<int:pk>/', v.curso_detail, name='curso_detail'),
    path('cursos/<int:pk>/editar/', v.curso_update, name='curso_update'),
    path('cursos/<int:pk>/eliminar/', v.curso_delete, name='curso_delete'),
]
