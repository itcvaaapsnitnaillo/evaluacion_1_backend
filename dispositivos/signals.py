from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Profile, Organization
"""
este decorador es como un addeventlistener
recibe dos parametros @receiver(señal , emisor)
la señal es lo que pasa y puede ser 
 - post_save cuando un objeto se guardo en la base de datos
 - pre_save se envia antes que se guarde (tipo haces el comando se envia y depues se guarda )
 - post_delete este te avisa cuando se elimina algo 

su segundo parametro es el emiso que es a quien estamos escuchando 
que en js hacemos un emisor.addeventlistener("señal", funccion() => {} ), aqui asemos un  @receiver(señal , emisor)
y el emiso en este caso no se si habra otros es una clase de los modelos de ma base de datos 
"""
@receiver(post_save, sender=User) # vamos a guardar el sender porsiacaso porque despues me maneo 
def create_user_profile(sender, instance, created, **kwargs): # sender es la clase User que guardamos porsiaca, el instance guarda la instancia de la clase que estamos escuchando ,created es un bool que dice si fue creada esto para que no nos cree un nuevo usuario si es modificado y el kwargs esta por si se me ocurre algo 
    if created: # para ver si es nuevo el user 
        """
        first_org = Organization.objects.first()
        if first_org:
            Profile.objects.create(user=instance, organization=first_org)
        """
        Profile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()