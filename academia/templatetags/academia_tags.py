from django import template

from academia.views.permisos import es_administrador

register = template.Library()


def _puede(user, obj, accion):
    if not user.is_authenticated:
        return False
    perm = f'{obj._meta.app_label}.{accion}_{obj._meta.model_name}'
    if not user.has_perm(perm):
        return False
    return es_administrador(user) or obj.creado_por_id == user.id


@register.filter
def puede_editar(user, obj):
    return _puede(user, obj, 'change')


@register.filter
def puede_borrar(user, obj):
    return _puede(user, obj, 'delete')
