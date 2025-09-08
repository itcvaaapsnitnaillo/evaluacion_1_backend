from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Device, Alert, Measurement
from django.http import JsonResponse
from django.forms.models import model_to_dict
from django.db.models import Q

# Create your views here.

@login_required
def lista_dispositivos(request):
    organization = request.user.profile.organization
    dispositivos = Device.objects.filter(FK_Organization=organization)
    datos = {'dispositivos': dispositivos}
    return render(request, 'dispositivos/lista_dispositivos.html', datos)


@login_required
def api_dispositivos(request):
    organization = request.user.profile.organization
    dispositivos_queryset = Device.objects.filter(FK_Organization=organization)
    
    # Obtiene el término de búsqueda de la petición GET
    datos_entrada = request.GET.get('q', '')

    # Filtra los dispositivos si hay un término de búsqueda
    if datos_entrada:
        palabras_clave = datos_entrada.split()
        # query_conditions = Q(FK_Product__name__icontains=datos_entrada) | Q(FK_Product__category__icontains=datos_entrada) | Q(FK_Zone__name__icontains=datos_entrada)
        #query_conditions = Q(FK_Product__name__icontains=datos_entrada) | Q(FK_Product__Category__name__icontains=datos_entrada) | Q(FK_Zone__name__icontains=datos_entrada)
        for palabra in palabras_clave:
            dispositivos_queryset = dispositivos_queryset.filter(
                Q(FK_Product__name__icontains=palabra) | 
                Q(FK_Product__Category__name__icontains=palabra) | 
                Q(FK_Zone__name__icontains=palabra)
            )
        # dispositivos_queryset = dispositivos_queryset.filter(query_conditions)


        dispositivo_de_salida = []
        for dispositivo in dispositivos_queryset:
            categorias_del_producto = [cat.name for cat in dispositivo.FK_Product.Category.all()]

            

            dispositivo_de_salida.append({
                "nombre": dispositivo.FK_Product.name,
                "categoria": categorias_del_producto,
                "N_serie": dispositivo.N_serial,
                "id":dispositivo.pk,
                "zona": dispositivo.FK_Zone.name
            })
        
    # Convierte el QuerySet de Django a una lista de diccionarios
    # dispositivos_data = [model_to_dict(dispositivo) for dispositivo in dispositivos_queryset]

    # Devuelve los datos en formato JSON
    return JsonResponse(dispositivo_de_salida, safe=False)

@login_required
def alertas(request):
    organization = request.user.profile.organization
    dispositivos_queryset = Device.objects.filter(FK_Organization=organization)
    
    dispositivo_de_salida = []
    
    for dispositivo in dispositivos_queryset:
        ultima_medicion = None
        try:
            mediciones_del_dispositivo = dispositivo.measurement_set.filter(FK_Device=dispositivo)
            ultima_medicion = mediciones_del_dispositivo.latest('timestamp')
        except Measurement.DoesNotExist:
            ultima_medicion = None
        
        alerta_activa = "No hay alertas"
        if ultima_medicion:
            for alerta in dispositivo.FK_Product.alerts.all():
                if ultima_medicion.value >= alerta.min_value and ultima_medicion.value <= alerta.max_value:
                    alerta_activa = alerta.message
                    break  

        dispositivo_de_salida.append({
            "id": dispositivo.pk,
            "nombre": dispositivo.FK_Product.name,
            "N_serie": dispositivo.N_serial,
            "estado_alerta": alerta_activa
        })
        
    return JsonResponse(dispositivo_de_salida, safe=False)

"""
@login_required
def alertas(request):

    
    mensaje = ""
    organization = request.user.profile.organization
    dispositivos_queryset = Device.objects.filter(FK_Organization=organization)
    for dispositivo in dispositivos_queryset:
        for alerta in Alert.objects.filter(FK_product=dispositivo.FK_Product):
            for medicion in Measurement.objects.filter(FK_Device= dispositivo.pk):
                if medicion.measurement >= alerta.min and  medicion.measurement <= alerta.max :
                    mensaje = alerta.message
    
    dispositivo_de_salida = []
    for dispositivo in dispositivos_queryset:

        dispositivo_de_salida.append({
            "id": dispositivo.pk,
            "nombre": dispositivo.FK_Product.name,
            "N_serie": dispositivo.N_serial
        })
        
    # Devolvemos la lista en formato JSON
    return JsonResponse(dispositivo_de_salida, safe=False)

"""