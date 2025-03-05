from django.shortcuts import render
from django.views import generic
from django.urls import reverse_lazy
from .models import Producto
from .forms import ProductoForm
from rest_framework.views import APIView
from .serializers import ProductoSerializer
from rest_framework.response import Response

class ProductoFormView(generic.FormView):
    template_name= "producto/crear_producto.html"
    form_class=  ProductoForm
    success_url= reverse_lazy('crear_producto')


    def form_valid(self, form):
        form.save()
        return super().form_valid(form)
    

class ProductoListView(generic.ListView):
    model= Producto
    template_name= 'producto/lista_producto.html'
    context_object_name= 'productos'


class ProductoListAPI(APIView):
    authentication_classes=[]
    permission_classes=[]


    def get(self, request):
        productos=Producto.objects.all()
        serializer= ProductoSerializer(productos,many=True)
        return Response(serializer.data)
        