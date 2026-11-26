from django.urls import path

from academia.views import profesor_views as v

urlpatterns = [
    path('profesores/', v.profesor_list, name='profesor_list'),
    path('profesores/nuevo/', v.profesor_create, name='profesor_create'),
    path('profesores/<int:pk>/', v.profesor_detail, name='profesor_detail'),
    path('profesores/<int:pk>/editar/', v.profesor_update, name='profesor_update'),
    path('profesores/<int:pk>/eliminar/', v.profesor_delete, name='profesor_delete'),
]
