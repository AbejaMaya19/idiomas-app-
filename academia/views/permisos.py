from django.core.exceptions import PermissionDenied


def es_administrador(user):
    """Superusuarios y miembros del grupo 'administradores'."""
    return user.is_superuser or user.groups.filter(name='administradores').exists()


def verificar_propiedad(user, obj):
    """Regla de propiedad: solo el creador (o un administrador) modifica el registro."""
    if not es_administrador(user) and obj.creado_por_id != user.id:
        raise PermissionDenied('Solo quien creó este registro puede modificarlo.')
