from django.contrib import admin
from .models import Container, ContainerType, MediaRecipe, Culture

admin.site.register(Container)
admin.site.register(ContainerType)
admin.site.register(MediaRecipe)
admin.site.register(Culture)