from django.contrib import admin
from .models import Establecimiento
# Register your models here.
class EstableciientoAdmin(admin.ModelAdmin):
    pass
admin.site.register(Establecimiento,EstableciientoAdmin)