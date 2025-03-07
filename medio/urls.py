from django.contrib import admin
from django.urls import path
from .views import MedioFormView, MedioListView


urlpatterns = [
    path('', MedioListView.as_view(), name="lista_medios"),
    path('crear/', MedioFormView.as_view(), name="crear_medio"),
]
