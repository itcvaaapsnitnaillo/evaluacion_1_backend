from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Zone(models.Model):
    name = models.CharField(max_length = 30)

    def __str__(self):
        datos = f"zona: {self.name}\n\n****************\n"
        return datos

class Organization(models.Model):
    name = models.CharField(max_length = 30)

    def __str__(self):
        datos = f"organisacion: {self.name}\n****************\n"
        return datos


class Category(models.Model):
    name = models.CharField(max_length= 30)

    def __str__(self):
        datos = f"categoria: {self.name}\n****************\n"
        return datos

class Product(models.Model):
    Category = models.ManyToManyField(Category)
    name = models.CharField(max_length= 50)

    def __str__(self):
        datos = f"producto: {self.name}\n****************\n"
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
# kukaracho kukarachon se nos puso sentimental


class Device(models.Model):
    FK_Organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
    FK_Zone = models.ForeignKey(Zone, on_delete = models.CASCADE)
    FK_Product = models.ForeignKey(Product, on_delete = models.CASCADE)
    N_serial = models.CharField(max_length=20)
    crate_at = models.DateField(auto_now_add= True) # auto_now_Add es para que se actualise la fecha solo cuando se crea
    update_at = models.DateField(auto_now= True) # auto_now es para que se actualise la fecha cada ves que se actualisa el registro
    deleted_at = models.DateField(null= True, blank= True) # null es para que pueda ser null y blanck para que pueda dejarse en blanco en el formulario

    def __str__(self):
        datos = f"N°serie: {self.N_serial}\n\n****************\n"
        return datos

class Measurement(models.Model):
    FK_Device = models.ForeignKey(Device, on_delete= models.CASCADE)
    measurement = models.DecimalField(max_digits=20, decimal_places=2)
    date = models.DateField(auto_now_add= True)


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE)

    def __str__(self):
        datos = f"Perfil de {self.user.username}\n\n****************\n" # esta bueno self.user.username es un tribito que le da django nomas que sturio code no lo ve
        return datos


"""

Profile.objects.create(user=User.objects.get(username='j'), organization=Organization.objects.get(name='los hombres de negro'))



python manage.py makemigrations
python manage.py migrate

python manage.py shell

from dispositivos.models import Zone, Organization, Alert, Category, Product, Device, Measurement, Profile

Zone.objects.create(name="edificio_A")
Zone.objects.create(name="edificio_b")
Zone.objects.create(name="hogar_de_juan")
Zone.objects.create(name="sector_9")


Organization.objects.create(name= "equipo alfa buena maravilla onda dinamita escuadron lobo")
Organization.objects.create(name= "los hombres de negro")
Organization.objects.create(name= "MNU")


Category.objects.create(name= "equipo medico")
Category.objects.create(name= "elementos de oficina")
Category.objects.create(name= "transporte")
Category.objects.create(name= "audio visual")
Category.objects.create(name= "elementos de cosina")
Category.objects.create(name= "contenedor especializado")
Category.objects.create(name= "equipo de oftalmologia")


Product.objects.create(name= "neuralizador gigante")
Product.objects.create(name= "teletransportador")
Product.objects.create(name= "maquina de expreso")
Product.objects.create(name= "escáner para autopsias")
Product.objects.create(name= "escaner de ADN")
Product.objects.create(name= "congelador para material patogeno")
Product.objects.create(name= "Sony Trinitron")
Product.objects.create(name= "Wurlitzer 1015N")

Product.objects.get(name= "neuralizador gigante").Category.add(Category.objects.get(name = "equipo medico"))
Product.objects.get(name= "neuralizador gigante").Category.add(Category.objects.get(name = "equipo de oftalmologia"))
Product.objects.get(name= "teletransportador").Category.add(Category.objects.get(name= "elementos de oficina"), Category.objects.get(name= "transporte"))
Product.objects.get(name= "maquina de expreso").Category.add(Category.objects.get(name= "elementos de oficina"), Category.objects.get(name= "elementos de cosina"))
Product.objects.get(name= "escáner para autopsias").Category.add(Category.objects.get(name= "equipo medico"))
Product.objects.get(name= "escaner de ADN").Category.add(Category.objects.get(name= "equipo medico"))
Product.objects.get(name= "congelador para material patogeno").Category.add(Category.objects.get(name= "equipo medico"), Category.objects.get(name= "elementos de cosina"), Category.objects.get(name= "contenedor especializado"))
Product.objects.get(name= "Sony Trinitron").Category.add(Category.objects.get(name= "audio visual"))
Product.objects.get(name= "Wurlitzer 1015N").Category.add(Category.objects.get(name= "audio visual"))


Alert.objects.create(FK_product= Product.objects.get(name= "neuralizador gigante"), message= "optimas condiciones", min = 500000000.00, max = 1000000000) # 500.000.000 - 1.000.000.000
Alert.objects.create(FK_product= Product.objects.get(name= "neuralizador gigante"), message= "alerta amarilla", min = 1000000000.01, max = 4000000000) # 1.000.000.001 - 4.000.000.000
Alert.objects.create(FK_product= Product.objects.get(name= "neuralizador gigante"), message= "alerta roja", min = 4000000000.01, max = 8000000000) # 4.000.000.001 - 8.000.000.000
Alert.objects.create(FK_product= Product.objects.get(name= "teletransportador"), message= "optimas condiciones", min = 1000000, max =1500000 ) # 
Alert.objects.create(FK_product= Product.objects.get(name= "teletransportador"), message= "alerta amarilla", min = 1500000.01, max =2000000 ) # 
Alert.objects.create(FK_product= Product.objects.get(name= "teletransportador"), message= "alerta roja", min = 2000000.01, max =3000000 ) # 
Alert.objects.create(FK_product= Product.objects.get(name= "maquina de expreso"), message= "optimas condiciones", min = 0.80 , max = 1.40) # 
Alert.objects.create(FK_product= Product.objects.get(name= "maquina de expreso"), message= "alerta amarilla", min = 1.41, max = 1.80 ) # 
Alert.objects.create(FK_product= Product.objects.get(name= "maquina de expreso"), message= "alerta roja", min = 1.81 , max = 2.4) # 
Alert.objects.create(FK_product= Product.objects.get(name= "escáner para autopsias"), message= "optimas condiciones", min = 5 , max = 20) # entre 50 y 150 kW por uso (unos 20 a 30 minutos) y unos 2 a 5 en reposo por lo que lo normal es de 5 a 20kWh
Alert.objects.create(FK_product= Product.objects.get(name= "escáner para autopsias"), message= "alerta amarilla", min = 20.01 , max = 25.00 ) # 
Alert.objects.create(FK_product= Product.objects.get(name= "escáner para autopsias"), message= "alerta roja", min = 25.01, max = 30) # por ensina de 28 el equipo ya murio
Alert.objects.create(FK_product= Product.objects.get(name= "escaner de ADN"), message= "optimas condiciones", min = 0.50 , max = 1.00) # 
Alert.objects.create(FK_product= Product.objects.get(name= "escaner de ADN"), message= "alerta amarilla", min = 1.01 , max = 2.00 ) # 
Alert.objects.create(FK_product= Product.objects.get(name= "escaner de ADN"), message= "alerta roja", min = 2.01 , max = 4.00) # 
Alert.objects.create(FK_product= Product.objects.get(name= "congelador para material patogeno"), message= "optimas condiciones", min = 0.80 , max = 1.7) # 
Alert.objects.create(FK_product= Product.objects.get(name= "congelador para material patogeno"), message= "alerta amarilla", min = 1.71 , max = 2.30) # 
Alert.objects.create(FK_product= Product.objects.get(name= "congelador para material patogeno"), message= "alerta roja", min = 2.31 , max = 3.5 ) # apartir del 3 el equipo esta muerto
Alert.objects.create(FK_product= Product.objects.get(name= "Sony Trinitron"), message= "optimas condiciones", min = 0.15 , max = 0.35) # 
Alert.objects.create(FK_product= Product.objects.get(name= "Sony Trinitron"), message= "alerta amarilla", min = 0.36 , max = 0.45) # 
Alert.objects.create(FK_product= Product.objects.get(name= "Sony Trinitron"), message= "alerta roja", min =0.46 , max = 0.55) # por el 0.50 ya esta muerto
Alert.objects.create(FK_product= Product.objects.get(name= "Wurlitzer 1015N"), message= "optimas condiciones", min = 2.00 , max = 2.50) # 
Alert.objects.create(FK_product= Product.objects.get(name= "Wurlitzer 1015N"), message= "alerta amarilla", min = 2.51 , max = 3.00) # 
Alert.objects.create(FK_product= Product.objects.get(name= "Wurlitzer 1015N"), message= "alerta roja", min = 3.01, max = 4.00) # por el 3.5 ya esta muerta pero las lucesitas igual pueden seguir

Device.objects.create(FK_Organization= Organization.objects.get(name= "los hombres de negro"), FK_Zone= Zone.objects.get(name= "edificio_A"), FK_Product= Product.objects.get(name= "neuralizador gigante"), N_serial= "AB0025")
Device.objects.create(FK_Organization= Organization.objects.get(name= "los hombres de negro"), FK_Zone= Zone.objects.get(name= "edificio_A"), FK_Product= Product.objects.get(name= "neuralizador gigante"), N_serial= "AB0026")
Device.objects.create(FK_Organization= Organization.objects.get(name= "los hombres de negro"), FK_Zone= Zone.objects.get(name= "edificio_b"), FK_Product= Product.objects.get(name= "neuralizador gigante"), N_serial= "AB0027")
Device.objects.create(FK_Organization= Organization.objects.get(name= "los hombres de negro"), FK_Zone= Zone.objects.get(name= "edificio_b"), FK_Product= Product.objects.get(name= "neuralizador gigante"), N_serial= "AB0028")
Device.objects.create(FK_Organization= Organization.objects.get(name= "los hombres de negro"), FK_Zone= Zone.objects.get(name= "edificio_A"), FK_Product= Product.objects.get(name= "teletransportador"), N_serial= "G5S56OMCRONPC8N00532")
Device.objects.create(FK_Organization= Organization.objects.get(name= "los hombres de negro"), FK_Zone= Zone.objects.get(name= "edificio_b"), FK_Product= Product.objects.get(name= "teletransportador"), N_serial= "G7S56OMICIONPC9N088554")
Device.objects.create(FK_Organization= Organization.objects.get(name= "los hombres de negro"), FK_Zone= Zone.objects.get(name= "edificio_A"), FK_Product= Product.objects.get(name= "maquina de expreso"), N_serial= "00000000001")
Device.objects.create(FK_Organization= Organization.objects.get(name= "los hombres de negro"), FK_Zone= Zone.objects.get(name= "edificio_A"), FK_Product= Product.objects.get(name= "maquina de expreso"), N_serial= "00000000002")
Device.objects.create(FK_Organization= Organization.objects.get(name= "los hombres de negro"), FK_Zone= Zone.objects.get(name= "edificio_A"), FK_Product= Product.objects.get(name= "maquina de expreso"), N_serial= "00000000003")
Device.objects.create(FK_Organization= Organization.objects.get(name= "los hombres de negro"), FK_Zone= Zone.objects.get(name= "edificio_A"), FK_Product= Product.objects.get(name= "maquina de expreso"), N_serial= "00000000004")
Device.objects.create(FK_Organization= Organization.objects.get(name= "los hombres de negro"), FK_Zone= Zone.objects.get(name= "edificio_A"), FK_Product= Product.objects.get(name= "maquina de expreso"), N_serial= "00000000005")
Device.objects.create(FK_Organization= Organization.objects.get(name= "los hombres de negro"), FK_Zone= Zone.objects.get(name= "edificio_b"), FK_Product= Product.objects.get(name= "maquina de expreso"), N_serial= "00000000006")
Device.objects.create(FK_Organization= Organization.objects.get(name= "los hombres de negro"), FK_Zone= Zone.objects.get(name= "edificio_b"), FK_Product= Product.objects.get(name= "maquina de expreso"), N_serial= "00000000007")
Device.objects.create(FK_Organization= Organization.objects.get(name= "los hombres de negro"), FK_Zone= Zone.objects.get(name= "edificio_b"), FK_Product= Product.objects.get(name= "maquina de expreso"), N_serial= "00000000008")
Device.objects.create(FK_Organization= Organization.objects.get(name= "MNU"), FK_Zone= Zone.objects.get(name= "sector_9"), FK_Product= Product.objects.get(name= "maquina de expreso"), N_serial= "00000000009")
Device.objects.create(FK_Organization= Organization.objects.get(name= "MNU"), FK_Zone= Zone.objects.get(name= "sector_9"), FK_Product= Product.objects.get(name= "maquina de expreso"), N_serial= "00000000010")
Device.objects.create(FK_Organization= Organization.objects.get(name= "los hombres de negro"), FK_Zone= Zone.objects.get(name= "edificio_A"), FK_Product= Product.objects.get(name= "escáner para autopsias"), N_serial= "1234124")
Device.objects.create(FK_Organization= Organization.objects.get(name= "los hombres de negro"), FK_Zone= Zone.objects.get(name= "edificio_A"), FK_Product= Product.objects.get(name= "escáner para autopsias"), N_serial= "123QWE2")
Device.objects.create(FK_Organization= Organization.objects.get(name= "MNU"), FK_Zone= Zone.objects.get(name= "sector_9"), FK_Product= Product.objects.get(name= "escáner para autopsias"), N_serial= "123QWE3")
Device.objects.create(FK_Organization= Organization.objects.get(name= "MNU"), FK_Zone= Zone.objects.get(name= "sector_9"), FK_Product= Product.objects.get(name= "escáner para autopsias"), N_serial= "123QWE4")
Device.objects.create(FK_Organization= Organization.objects.get(name= "MNU"), FK_Zone= Zone.objects.get(name= "sector_9"), FK_Product= Product.objects.get(name= "escáner para autopsias"), N_serial= "123QWE5")
Device.objects.create(FK_Organization= Organization.objects.get(name= "MNU"), FK_Zone= Zone.objects.get(name= "sector_9"), FK_Product= Product.objects.get(name= "escáner para autopsias"), N_serial= "123QWE6")
Device.objects.create(FK_Organization= Organization.objects.get(name= "los hombres de negro"), FK_Zone= Zone.objects.get(name= "edificio_A"), FK_Product= Product.objects.get(name= "escaner de ADN"), N_serial= "0005480015")
Device.objects.create(FK_Organization= Organization.objects.get(name= "los hombres de negro"), FK_Zone= Zone.objects.get(name= "edificio_A"), FK_Product= Product.objects.get(name= "escaner de ADN"), N_serial= "0005480016")
Device.objects.create(FK_Organization= Organization.objects.get(name= "MNU"), FK_Zone= Zone.objects.get(name= "sector_9"), FK_Product= Product.objects.get(name= "congelador para material patogeno"), N_serial= "123QWE6")
Device.objects.create(FK_Organization= Organization.objects.get(name= "equipo alfa buena maravilla onda dinamita escuadron lobo"), FK_Zone= Zone.objects.get(name= "hogar_de_juan"), FK_Product= Product.objects.get(name= "Sony Trinitron"), N_serial= "DGdf5dfg54D")
Device.objects.create(FK_Organization= Organization.objects.get(name= "equipo alfa buena maravilla onda dinamita escuadron lobo"), FK_Zone= Zone.objects.get(name= "hogar_de_juan"), FK_Product= Product.objects.get(name= "Wurlitzer 1015N"), N_serial= "DGdf5dfg54D")

from dispositivos.models import Zone, Organization, Alert, Category, Product, Device, Measurement
from decimal import Decimal
import random

# ----- Mediciones para neuralizador gigante -----
device_neuralizador = Device.objects.get(N_serial="AB0025")
Measurement.objects.create(FK_Device=device_neuralizador, measurement=Decimal(random.uniform(500000000.00, 1000000000.00)))
Measurement.objects.create(FK_Device=device_neuralizador, measurement=Decimal(random.uniform(500000000.00, 1000000000.00)))
Measurement.objects.create(FK_Device=device_neuralizador, measurement=Decimal(random.uniform(500000000.00, 1000000000.00)))
Measurement.objects.create(FK_Device=device_neuralizador, measurement=Decimal(random.uniform(500000000.00, 1000000000.00)))
Measurement.objects.create(FK_Device=device_neuralizador, measurement=Decimal(random.uniform(500000000.00, 1000000000.00)))

# ----- Mediciones para teletransportador -----
device_teletransportador = Device.objects.get(N_serial="G5S56OMCRONPC8N00532")
Measurement.objects.create(FK_Device=device_teletransportador, measurement=Decimal(random.uniform(1000000.00, 1500000.00)))
Measurement.objects.create(FK_Device=device_teletransportador, measurement=Decimal(random.uniform(1000000.00, 1500000.00)))
Measurement.objects.create(FK_Device=device_teletransportador, measurement=Decimal(random.uniform(1000000.00, 1500000.00)))
Measurement.objects.create(FK_Device=device_teletransportador, measurement=Decimal(random.uniform(1000000.00, 1500000.00)))
Measurement.objects.create(FK_Device=device_teletransportador, measurement=Decimal(random.uniform(1000000.00, 1500000.00)))

# ----- Mediciones para maquina de expreso (incluyendo alertas) -----
device_expresso = Device.objects.get(N_serial="00000000001")
Measurement.objects.create(FK_Device=device_expresso, measurement=Decimal(random.uniform(0.80, 1.40))) # Normal
Measurement.objects.create(FK_Device=device_expresso, measurement=Decimal(random.uniform(0.80, 1.40))) # Normal
Measurement.objects.create(FK_Device=device_expresso, measurement=Decimal(random.uniform(1.41, 1.80))) # Alerta Amarilla ⚠️
Measurement.objects.create(FK_Device=device_expresso, measurement=Decimal(random.uniform(1.81, 2.40))) # Alerta Roja 🚨
Measurement.objects.create(FK_Device=device_expresso, measurement=Decimal(random.uniform(0.80, 1.40))) # Normal

# ----- Mediciones para escáner para autopsias -----
device_autopsias = Device.objects.get(N_serial="1234124")
Measurement.objects.create(FK_Device=device_autopsias, measurement=Decimal(random.uniform(5.00, 20.00)))
Measurement.objects.create(FK_Device=device_autopsias, measurement=Decimal(random.uniform(5.00, 20.00)))
Measurement.objects.create(FK_Device=device_autopsias, measurement=Decimal(random.uniform(5.00, 20.00)))
Measurement.objects.create(FK_Device=device_autopsias, measurement=Decimal(random.uniform(5.00, 20.00)))
Measurement.objects.create(FK_Device=device_autopsias, measurement=Decimal(random.uniform(5.00, 20.00)))

# ----- Mediciones para escaner de ADN -----
device_adn = Device.objects.get(N_serial="0005480015")
Measurement.objects.create(FK_Device=device_adn, measurement=Decimal(random.uniform(0.50, 1.00)))
Measurement.objects.create(FK_Device=device_adn, measurement=Decimal(random.uniform(0.50, 1.00)))
Measurement.objects.create(FK_Device=device_adn, measurement=Decimal(random.uniform(0.50, 1.00)))
Measurement.objects.create(FK_Device=device_adn, measurement=Decimal(random.uniform(0.50, 1.00)))
Measurement.objects.create(FK_Device=device_adn, measurement=Decimal(random.uniform(0.50, 1.00)))

# ----- Mediciones para congelador para material patogeno -----
# CORREGIDO: Usando .get() con 2 filtros para ser más específico
device_congelador = Device.objects.get(N_serial="123QWE6", FK_Product__name="congelador para material patogeno")
Measurement.objects.create(FK_Device=device_congelador, measurement=Decimal(random.uniform(0.80, 1.70)))
Measurement.objects.create(FK_Device=device_congelador, measurement=Decimal(random.uniform(0.80, 1.70)))
Measurement.objects.create(FK_Device=device_congelador, measurement=Decimal(random.uniform(0.80, 1.70)))
Measurement.objects.create(FK_Device=device_congelador, measurement=Decimal(random.uniform(0.80, 1.70)))
Measurement.objects.create(FK_Device=device_congelador, measurement=Decimal(random.uniform(0.80, 1.70)))

# ----- Mediciones para Sony Trinitron -----
# CORREGIDO: Usando .get() con 2 filtros para ser más específico
device_trinitron = Device.objects.get(N_serial="DGdf5dfg54D", FK_Product__name="Sony Trinitron")
Measurement.objects.create(FK_Device=device_trinitron, measurement=Decimal(random.uniform(0.15, 0.35)))
Measurement.objects.create(FK_Device=device_trinitron, measurement=Decimal(random.uniform(0.15, 0.35)))
Measurement.objects.create(FK_Device=device_trinitron, measurement=Decimal(random.uniform(0.15, 0.35)))
Measurement.objects.create(FK_Device=device_trinitron, measurement=Decimal(random.uniform(0.15, 0.35)))
Measurement.objects.create(FK_Device=device_trinitron, measurement=Decimal(random.uniform(0.15, 0.35)))

# ----- Mediciones para Wurlitzer 1015N -----
# CORREGIDO: Usando .get() con 2 filtros para ser más específico
device_wurlitzer = Device.objects.get(N_serial="DGdf5dfg54D", FK_Product__name="Wurlitzer 1015N")
Measurement.objects.create(FK_Device=device_wurlitzer, measurement=Decimal(random.uniform(2.00, 2.50)))
Measurement.objects.create(FK_Device=device_wurlitzer, measurement=Decimal(random.uniform(2.00, 2.50)))
Measurement.objects.create(FK_Device=device_wurlitzer, measurement=Decimal(random.uniform(2.00, 2.50)))
Measurement.objects.create(FK_Device=device_wurlitzer, measurement=Decimal(random.uniform(2.00, 2.50)))
Measurement.objects.create(FK_Device=device_wurlitzer, measurement=Decimal(random.uniform(2.00, 2.50)))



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