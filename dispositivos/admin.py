from django.contrib import admin
from .models import Device, Product, Organization, Profile,Zone,Category,Measurement, Alert

# Register your models here.
@admin.register(Device)
class Device_admin(admin.ModelAdmin):
    list_display = ("FK_Product__name", "N_serial", "FK_Zone__name")
    search_fields = ("FK_Product__name",
                     "N_serial"
                     )
    
@admin.register(Profile)
class Profile_admin(admin.ModelAdmin):
    list_display = ("user","organization__name")
    search_fields = ("organization__name", "user__username")

@admin.register(Product)
class Product_admin(admin.ModelAdmin):
    list_display = ("name", "Product_Category", "Product_alert")
    search_fields = ("name",)

    def Product_Category(self, obj):
        categorias = []
        for c in obj.Category.all():
            categorias.append(c.name)
        return ", ".join(categorias)
    
    def Product_alert(self, obj):
        alertas = ""
        
        for a in Alert.objects.filter(FK_product = obj):
            alertas += f"{a.message}: (desde {a.min}kw asta {a.max}); \n"

        return alertas
    
@admin.register(Organization)
class Organization_admin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Zone)
class Zone_admin(admin.ModelAdmin):
    list_display = ("name","Organization_Zone")

    def Organization_Zone(self, obj):
        producto = Device.objects.filter(FK_Zone = obj).first().FK_Organization.name
        return producto
    
@admin.register(Category)
class Category_admin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Measurement)
class Measurement_admin(admin.ModelAdmin):
    list_display = ("FK_Device__FK_Product__name", "measurement", "date", "alertas")

    def alertas (self, obj):
        mensaje = ''
        for a in obj.FK_Device.FK_Product.alert_set.all():
            if obj.measurement <= a.max and obj.measurement >= a.min:
                mensaje = a.message
                #mensaje = a
                break
            else:
                mensaje = "dentro de la media"
        return mensaje
    
@admin.register(Alert)
class Alert_admin(admin.ModelAdmin):
    list_display = ("FK_product__name","rangos", "message")
    def rangos (self, obj):
        return f" rango (desde {obj.min}KW asta los {obj.max}KW)"