from django.conf import settings
from django.db import models
from django.urls import reverse


class Profesor(models.Model):
    nombres = models.CharField(max_length=80)
    apellidos = models.CharField(max_length=80)
    email = models.EmailField(unique=True)
    fecha_contratacion = models.DateField('fecha de contratación')
    idiomas = models.ManyToManyField('academia.Idioma', related_name='profesores',
                                     blank=True)
    creado_por = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
                                   null=True, blank=True, related_name='profesores_creados')

    class Meta:
        ordering = ['apellidos', 'nombres']
        verbose_name = 'profesor'
        verbose_name_plural = 'profesores'

    def __str__(self):
        return f'{self.apellidos} {self.nombres}'

    def get_absolute_url(self):
        return reverse('profesor_detail', args=[self.pk])
