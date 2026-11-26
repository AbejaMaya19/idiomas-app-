from django.urls import path

from academia.views import matricula_views as v

urlpatterns = [
    path('matriculas/', v.matricula_list, name='matricula_list'),
    path('matriculas/nuevo/', v.matricula_create, name='matricula_create'),
    path('matriculas/<int:pk>/', v.matricula_detail, name='matricula_detail'),
    path('matriculas/<int:pk>/editar/', v.matricula_update, name='matricula_update'),
    path('matriculas/<int:pk>/eliminar/', v.matricula_delete, name='matricula_delete'),
]
