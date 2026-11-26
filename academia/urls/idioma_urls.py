from django.urls import path

from academia.views import idioma_views as v

urlpatterns = [
    path('idiomas/', v.idioma_list, name='idioma_list'),
    path('idiomas/nuevo/', v.idioma_create, name='idioma_create'),
    path('idiomas/<int:pk>/', v.idioma_detail, name='idioma_detail'),
    path('idiomas/<int:pk>/editar/', v.idioma_update, name='idioma_update'),
    path('idiomas/<int:pk>/eliminar/', v.idioma_delete, name='idioma_delete'),
]
