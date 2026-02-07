from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre

class Producto(models.Model):
    # Opciones básicas
    NATURALEZA_CHOICES = [
        ('PACIFICA', 'Pacífica'),
        ('AGRESIVA', 'Agresiva / Territorial'),
        ('NA', 'No Aplica (Planta/Sustrato)'),
    ]

    # Opciones para el algoritmo de compatibilidad
    TIPO_AGUA_CHOICES = [
        ('DULCE', 'Agua Dulce Tropical'),
        ('FRIA', 'Agua Fría'),
        ('SALADA', 'Agua Salada'),
        ('NA', 'No Aplica'),
    ]

    ESPECIE_CHOICES = [
        ('PEZ', 'Pez'),
        ('INVERT', 'Invertebrado (Caracol/Gamba)'),
        ('PLANT', 'Planta'),
        ('ACC', 'Accesorio/Sustrato'),
    ]

    # --- CAMPOS VISUALES Y DE VENTA ---
    nombre = models.CharField(max_length=100)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    descripcion = models.TextField(verbose_name="Descripción detallada")
    precio = models.IntegerField(help_text="Precio en CLP")
    imagen = models.ImageField(upload_to='productos/', null=True, blank=True)
    disponible = models.BooleanField(default=True)
    
    # --- CAMPOS BIOLÓGICOS (CEREBRO DEL SISTEMA) ---
    naturaleza = models.CharField(max_length=20, choices=NATURALEZA_CHOICES, default='NA')
    tipo = models.CharField(max_length=10, choices=ESPECIE_CHOICES, default='ACC')
    tipo_agua = models.CharField(max_length=10, choices=TIPO_AGUA_CHOICES, default='NA')
    
    # Parámetros (Usamos decimales para pH y Enteros para temperatura)
    ph_min = models.DecimalField(max_digits=3, decimal_places=1, default=7.0, help_text="pH mínimo ideal (Ej: 6.5)")
    ph_max = models.DecimalField(max_digits=3, decimal_places=1, default=7.5, help_text="pH máximo ideal (Ej: 7.5)")
    temp_min = models.IntegerField(default=24, help_text="Temp. mínima (°C)")
    temp_max = models.IntegerField(default=28, help_text="Temp. máxima (°C)")
    
    litros_necesarios = models.IntegerField(default=0, help_text="Litros requeridos por ejemplar adulto")

    def __str__(self):
        return self.nombre