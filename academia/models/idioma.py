from django.conf import settings
from django.db import models
from django.urls import reverse


class Idioma(models.Model):
    class Dificultad(models.TextChoices):
        FACIL = 'FAC', 'Fácil'
        MEDIA = 'MED', 'Media'
        DIFICIL = 'DIF', 'Difícil'

    nombre = models.CharField(max_length=60, unique=True)
    codigo = models.CharField('código ISO', max_length=5, unique=True)
    dificultad = models.CharField(max_length=3, choices=Dificultad.choices,
                                  default=Dificultad.MEDIA)
    descripcion = models.TextField('descripción', blank=True)
    fecha_registro = models.DateField(auto_now_add=True)
    creado_por = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
                                   null=True, blank=True, related_name='idiomas_creados')

    class Meta:
        ordering = ['nombre']
        verbose_name = 'idioma'
        verbose_name_plural = 'idiomas'

    def __str__(self):
        return f'{self.nombre} ({self.codigo})'

    def get_absolute_url(self):
        return reverse('idioma_detail', args=[self.pk])
