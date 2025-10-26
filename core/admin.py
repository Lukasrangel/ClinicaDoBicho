from django.contrib import admin
from .models import Client, Animal, MedicoVeterinario, Consulta



# Register your models here.
admin.site.register(Client)
admin.site.register(Animal)
admin.site.register(MedicoVeterinario)
admin.site.register(Consulta)
