import datetime
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Device, Alert, Measurement
from django.http import JsonResponse
# from django.forms.models import model_to_dict
from django.db.models import Case, When, F, Value, OuterRef, Subquery, DecimalField, Q
# from django.db.models.functions import Coalesce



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
        # query_conditions = Q(FK_Product__name__icontains=datos_entrada) | Q(FK_Product__Category__name__icontains=datos_entrada) | Q(FK_Zone__name__icontains=datos_entrada)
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
    fecha_medicion = datetime.datetime.now() - datetime.timedelta(days=7)
    datos = []
    mediciones_de_la_organisacion = Measurement.objects.filter(FK_Device__FK_Organization = organization, date__gt = fecha_medicion).prefetch_related('FK_Device__FK_Product__alert_set')

    for medicion in mediciones_de_la_organisacion:
        for a in medicion.FK_Device.FK_Product.alert_set.all():
            if medicion.measurement >= a.min and medicion.measurement <= a.max:
                datos.append({"empresa": medicion.FK_Device.FK_Organization.name, "producto": medicion.FK_Device.FK_Product.name, "medida": medicion.measurement,"mensaje": a.message, "max": a.max, "min": a.min})
                break
    return JsonResponse(datos, safe=False)


    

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