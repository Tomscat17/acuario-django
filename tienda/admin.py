from django.contrib import admin
from .models import Categoria, Producto

admin.site.register(Categoria)

# CORRECCIÓN AQUÍ: Es admin.ModelAdmin (sin el .site)
@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'categoria', 'disponible')
    list_filter = ('categoria', 'naturaleza')