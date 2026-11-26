from django.conf import settings
from django.db import models
from django.urls import reverse


class Matricula(models.Model):
    class Estado(models.TextChoices):
        ACTIVA = 'ACT', 'Activa'
        COMPLETADA = 'COM', 'Completada'
        RETIRADA = 'RET', 'Retirada'

    curso = models.ForeignKey('academia.Curso', on_delete=models.CASCADE,
                              related_name='matriculas')
    estudiante = models.CharField('nombre del estudiante', max_length=120)
    email_estudiante = models.EmailField('correo del estudiante')
    fecha_matricula = models.DateField('fecha de matrícula')
    estado = models.CharField(max_length=3, choices=Estado.choices, default=Estado.ACTIVA)
    nota_final = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    creado_por = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
                                   null=True, blank=True, related_name='matriculas_creadas')

    class Meta:
        ordering = ['-fecha_matricula', 'estudiante']
        verbose_name = 'matrícula'
        verbose_name_plural = 'matrículas'

    def __str__(self):
        return f'{self.estudiante} en {self.curso.titulo}'

    def get_absolute_url(self):
        return reverse('matricula_detail', args=[self.pk])
