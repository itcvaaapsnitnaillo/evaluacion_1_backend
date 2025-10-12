from django.contrib import admin
from .models import Device, Product, Organization, Profile,Zone,Category,Measurement, Alert
from django.utils import timezone


# clase inline ---------------------------------

class Product_Alert_Inline(admin.TabularInline):
    model = Alert
    fields = ("message", "min", "max")
"""
class Category_Product_Inline(admin.TabularInline):
    model = Product
    fields = ("name",)
"""

class Organization_Profile_Inline(admin.TabularInline):
    model = Profile
    fields = ("user",)



# modelos   ------------------------------------
@admin.register(Device)
class Device_admin(admin.ModelAdmin):
    list_display = ("FK_Product__name", "N_serial", "FK_Zone__name")
    search_fields = ("FK_Product__name","N_serial")
    list_filter = ("FK_Zone","FK_Organization", "FK_Product__Category")
    ordering = ("FK_Product__name","FK_Zone__name")
    list_select_related = ("FK_Product","FK_Zone","FK_Organization")

    @admin.action(description= "desactivar productos")
    def desactivar(self, request, queryset):
        queryset.update(deleted_at = timezone.now())

    
    
@admin.register(Profile)
class Profile_admin(admin.ModelAdmin):
    list_display = ("user","organization__name")
    search_fields = ("organization__name", "user__username")
    list_filter = ("organization",)
    ordering = ("user", "organization__name")
    list_select_related = ("organization",)



@admin.register(Product)
class Product_admin(admin.ModelAdmin):
    list_display = ("name", "Product_Category", "Product_alert")
    search_fields = ("name", "Category__name")
    list_filter = ("Category",)
    ordering = ("name",)
    inlines = [Product_Alert_Inline]
    # list_select_related = ("Category",)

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
    ordering = ("name",)
    inlines = [Organization_Profile_Inline]

@admin.register(Zone)
class Zone_admin(admin.ModelAdmin):
    list_display = ("name","Organization_Zone")
    search_fields = ("name",)
    ordering = ("name",)
    #list_select_related = ("Organization",)
    

    def Organization_Zone(self, obj):
        producto = Device.objects.filter(FK_Zone = obj).first().FK_Organization.name
        return producto
    
@admin.register(Category)
class Category_admin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)
    # inlines = [Category_Product_Inline]


@admin.register(Measurement)
class Measurement_admin(admin.ModelAdmin):
    list_display = ("FK_Device__FK_Product__name", "FK_Device__N_serial", "measurement", "date", "alertas")
    search_fields = ("FK_Device__FK_Product_name", "measurement", "date", )
    list_filter = ("FK_Device__FK_Product", "FK_Device")
    ordering = ("-date", "FK_Device__FK_Product__name",)
    list_select_related = ("FK_Device__FK_Product",)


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
    search_fields = ("FK_product__name", "message")
    list_filter = ("message",)
    ordering = ("FK_product__name", "message")
    list_select_related = ("FK_product",)
    def rangos (self, obj):
        return f" rango (desde {obj.min}KW asta los {obj.max}KW)"
    
#a