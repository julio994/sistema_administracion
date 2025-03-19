from django import template

register = template.Library()

@register.filter
def get_item(dictionary, key):
    """Filtro para obtener un valor de un diccionario de forma segura"""
    if isinstance(dictionary, dict):
        return dictionary.get(key, 0)  # Si no existe, devuelve 0
    return 0  # Si dictionary no es un diccionario, devuelve 0
