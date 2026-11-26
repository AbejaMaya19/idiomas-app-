from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand

MODELOS = ['idioma', 'profesor', 'curso', 'matricula']


class Command(BaseCommand):
    help = 'Crea los grupos administradores y consultores con sus permisos.'

    def handle(self, *args, **options):
        admins, _ = Group.objects.get_or_create(name='administradores')
        consultores, _ = Group.objects.get_or_create(name='consultores')

        # administradores: add/change/delete/view sobre las cuatro entidades
        perms_admin = Permission.objects.filter(
            content_type__app_label='academia',
            codename__regex=r'^(add|change|delete|view)_(%s)$' % '|'.join(MODELOS))
        admins.permissions.set(perms_admin)

        # consultores: ver todo + crear/editar/eliminar SOLO la entidad principal (curso)
        # (editar/eliminar además exige ser el creador: ver views/permisos.py)
        codenames = [f'view_{m}' for m in MODELOS] + ['add_curso', 'change_curso', 'delete_curso']
        consultores.permissions.set(
            Permission.objects.filter(content_type__app_label='academia',
                                      codename__in=codenames))
        self.stdout.write(self.style.SUCCESS('Grupos administradores y consultores listos.'))
