from django.conf import settings
from django.db import models
from django.urls import reverse


class Curso(models.Model):
    class Nivel(models.TextChoices):
        A1 = 'A1', 'A1 - Principiante'
        A2 = 'A2', 'A2 - Básico'
        B1 = 'B1', 'B1 - Intermedio'
        B2 = 'B2', 'B2 - Intermedio alto'
        C1 = 'C1', 'C1 - Avanzado'
        C2 = 'C2', 'C2 - Maestría'

    titulo = models.CharField('título', max_length=120)
    idioma = models.ForeignKey('academia.Idioma', on_delete=models.PROTECT,
                               related_name='cursos')
    profesor = models.ForeignKey('academia.Profesor', on_delete=models.SET_NULL,
                                 null=True, blank=True, related_name='cursos')
    nivel = models.CharField(max_length=2, choices=Nivel.choices, default=Nivel.A1)
    precio = models.DecimalField(max_digits=7, decimal_places=2)
    fecha_inicio = models.DateField('fecha de inicio')
    descripcion = models.TextField('descripción', blank=True)
    creado_por = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
                                   null=True, blank=True, related_name='cursos_creados')

    class Meta:
        ordering = ['-fecha_inicio', 'titulo']
        verbose_name = 'curso'
        verbose_name_plural = 'cursos'

    def __str__(self):
        return f'{self.titulo} - {self.get_nivel_display()}'

    def get_absolute_url(self):
        return reverse('curso_detail', args=[self.pk])
