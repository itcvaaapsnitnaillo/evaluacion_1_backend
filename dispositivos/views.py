import datetime
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Device, Alert, Measurement
from django.http import JsonResponse
from django.db.models import Case, When, F, Value, OuterRef, Subquery, DecimalField, Q
from django.core import serializers




# Create your views here.

def lista_dispositivos(request):
    # Esto es todo lo que necesitas para una vista simple
    return render(request, 'dispositivos/lista_dispositivos.html',{})

@login_required
def api_dispositivos_all(request):
    organization = request.user.profile.organization
    dispositivos = Device.objects.filter(FK_Organization=organization)
    datos = []
    for d in dispositivos:
        datos.append({"N_serie": d.N_serial,
                      "nombre": d.FK_Product.name,
                      "zona": d.FK_Zone.name
                      })

    #datos = serializers.serialize("json", dispositivos)
    return JsonResponse(datos, safe=False)


@login_required
def api_dispositivos(request):
    organization = request.user.profile.organization
    dispositivos_queryset = Device.objects.filter(FK_Organization=organization)
    
    datos_entrada = request.GET.get('q', '')

    dispositivo_de_salida = [] 

    # si llego algo se pasa
    if datos_entrada:
        palabras_clave = datos_entrada.split() # separamos las palabras 
        for palabra in palabras_clave: # anidamos una consulta por cada palabra 
            dispositivos_queryset = dispositivos_queryset.filter(
                Q(FK_Product__name__icontains=palabra) | 
                Q(FK_Product__Category__name__icontains=palabra) | 
                Q(FK_Zone__name__icontains=palabra) |
                Q(N_serial__icontains=palabra)
            )

    for dispositivo in dispositivos_queryset.distinct():
        categorias_del_producto = [cat.name for cat in dispositivo.FK_Product.Category.all()] # lista de comprecion aqui extraemos todas las categorias de productos y recorremos introducinedolas en cat para luego extraerles el cat.name y que quede todo en la lista 
        
        dispositivo_de_salida.append({
            "nombre": dispositivo.FK_Product.name,
            "categoria": categorias_del_producto,
            "N_serie": dispositivo.N_serial,
            "id": dispositivo.pk,
            "zona": dispositivo.FK_Zone.name
        })
    
    return JsonResponse(dispositivo_de_salida, safe=False)



@login_required
def alertas(request):
    organization = request.user.profile.organization
    fecha_medicion = datetime.datetime.now() - datetime.timedelta(days=7)
    datos = []
    mediciones_de_la_organisacion = Measurement.objects.filter(FK_Device__FK_Organization = organization, date__gt = fecha_medicion).prefetch_related('FK_Device__FK_Product__alert_set')
    # mediciones_de_la_organisacion = Measurement.objects.filter(FK_Device__FK_Organization = organization).prefetch_related('FK_Device__FK_Product__alert_set')
   
    m = (f"las mediciones de la organicasion son "
         f"{mediciones_de_la_organisacion}")
    print(m)
    for medicion in mediciones_de_la_organisacion:
        for a in medicion.FK_Device.FK_Product.alert_set.all():
            if medicion.measurement >= a.min and medicion.measurement <= a.max:
                datos.append({"empresa": medicion.FK_Device.FK_Organization.name, "producto": medicion.FK_Device.FK_Product.name,"n_serie": medicion.FK_Device.N_serial ,"medida": medicion.measurement,"mensaje": a.message,"fecha": medicion.date, "max": a.max, "min": a.min})
                break
    # datos = {"datos": "arroz"}
    return JsonResponse(datos, safe=False)

@login_required
def mediciones(request):
    oraganisacion = request.user.profile.organization
    datos = []
    mediciones = Measurement.objects.filter(FK_Device__FK_Organization = oraganisacion)
    for m in mediciones:
        datos.append({
            "producto": m.FK_Device.FK_Product.name,
            "n_serie": m.FK_Device.N_serial,
            "medicion": m.measurement,
            "fecha": m.date
        })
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