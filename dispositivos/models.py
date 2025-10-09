from django.db import models
from django.contrib.auth.models import User, Group

# Create your models here.
class Zone(models.Model):
    name = models.CharField(max_length = 30)

    def __str__(self):
        datos = f"{self.name}"
        return datos

class Organization(models.Model):
    name = models.CharField(max_length = 100)

    def __str__(self):
        datos = f"{self.name}"
        return datos


class Category(models.Model):
    name = models.CharField(max_length= 30)

    def __str__(self):
        datos = f"{self.name}"
        return datos

class Product(models.Model):
    Category = models.ManyToManyField(Category)
    name = models.CharField(max_length= 50)

    def __str__(self):
        datos = f"{self.name}"
        return datos

class Alert(models.Model):
    FK_product = models.ForeignKey(Product, on_delete=models.CASCADE)
    message = models.CharField(max_length = 30)
    max = models.DecimalField(max_digits=20, decimal_places=2)
    min = models.DecimalField(max_digits=20, decimal_places=2)

    def __str__(self):
        datos = (f"FK: {self.pk}\n"
                 f"producto: {self.FK_product.name}\n"
                 f"mensaje: {self.message}\n"
                 f"rango: ({self.min} - {self.max})\n****************\n")
        return datos



class Device(models.Model):
    FK_Organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
    FK_Zone = models.ForeignKey(Zone, on_delete = models.CASCADE)
    FK_Product = models.ForeignKey(Product, on_delete = models.CASCADE)
    N_serial = models.CharField(max_length=100)
    crate_at = models.DateTimeField(auto_now_add= True) # auto_now_Add es para que se actualise la fecha solo cuando se crea
    update_at = models.DateTimeField(auto_now= True) # auto_now es para que se actualise la fecha cada ves que se actualisa el registro
    deleted_at = models.DateTimeField(null= True, blank= True) # null es para que pueda ser null y blanck para que pueda dejarse en blanco en el formulario

    def __str__(self):
        datos = f"{self.FK_Product.name}: {self.N_serial}"
        return datos

class Measurement(models.Model):
    FK_Device = models.ForeignKey(Device, on_delete= models.CASCADE)
    measurement = models.DecimalField(max_digits=20, decimal_places=2)
    date = models.DateTimeField(auto_now_add= True)

    def __str__(self):
        datos = f"empresa: {self.FK_Device.FK_Organization.name}   -   {self.measurement}\n"
        return datos
    
class Group(models.Model):
    name = models.CharField(max_length=100)
    permissions_view = models.BooleanField(default=False)
    permissions_add = models.BooleanField(default=False)
    permissions_change = models.BooleanField(default=False)
    permissions_deleted = models.BooleanField(default=False)



class Profile(models.Model):
    Group = models.ManyToManyField(Group)
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        datos = (f"Perfil de {self.user.username}\n"
                 f"organisacion {self.organization}\n****************\n") # esta bueno self.user.username es un tribito que le da django nomas que sturio code no lo ve
        return datos
"""
from dispositivos.models import Profile
Profile.objects.all()
product_to_update = Profile.objects.get(user__username = "j")
product_to_update.organization = Organization.objects.get(pk = 2)
product_to_update.save()


python manage.py shell

fecha_mediciones = datetime.datetime.now() - datetime.timedelta(days=7)

organisacion = Organization.objects.get(pk = 2)
mediciones_de_la_organicacion = Measurement.objects.filter(FK_Device__FK_Organization = organisacion, timestamp__gt = fecha_mediciones).prefetch_related('FK_Device__FK_Product__alert_set')

datos = []
for medicion in mediciones_de_la_organicacion:
    
    for a in medicion.FK_Device.FK_Product.alert_set.all():
        if medicion.measurement >= a.min and medicion.measurement <= a.max:
            datos.append({"empresa": medicion.FK_Device.FK_Organization.name, "producto": medicion.FK_Device.FK_Product.name, "medida": medicion.measurement,"mensaje": a.message, "max": a.max, "min": a.min})


for d in datos:
    print((f"producto: {d["producto"]}\n"
            f"medicion: {d["medida"]}"))

"""

"""

python manage.py shell

fecha_mediciones = datetime.datetime.now() - datetime.timedelta(days=7)

organisacion = Organization.objects.get(pk = 2)
mediciones_de_la_organicacion = Measurement.objects.filter(FK_Device__FK_Organization = organisacion, timestamp__gt = fecha_mediciones)

datos = []
for medicion in mediciones_de_la_organicacion:
    alertas_de_producto = Alert.objects.filter(FK_product = medicion.FK_Device.FK_Product)
    for a in alertas_de_producto:
        if medicion.measurement >= a.min and medicion.measurement <= a.max:
            datos.append({"empresa": medicion.FK_Device.FK_Organization.name, "producto":medicion.FK_Device.FK_Product.name,  "medida": medicion.measurement,"mensaje": a.message, "max": a.max, "min": a.min})
    
for d in datos:
    print(d)
    
"""

"""



python manage.py makemigrations
python manage.py migrate

python manage.py shell


Product.objects.get(name= "neuralizador gigante").Category.all()
Product.objects.get(name= "teletransportador").Category.all()
Product.objects.get(name= "maquina de expreso").Category.all()
Product.objects.get(name= "escáner para autopsias").Category.all()
Product.objects.get(name= "escaner de ADN").Category.all()
Product.objects.get(name= "congelador para material patogeno").Category.all()
Product.objects.get(name= "Sony Trinitron").Category.all()
Product.objects.get(name= "Wurlitzer 1015N").Category.all()

Profile.objects.get(user.username== "j").organization.all()


Zone.objects.all()
Organization.objects.all()
Category.objects.all()
Product.objects.all()
Alert.objects.all()
Profile.objects.all()


exit()

python manage.py makemigrations
python manage.py migrate

python manage.py shell
"""