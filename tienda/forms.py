from django import forms
from .models import Producto, Categoria

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = '__all__' # Usamos todos los campos del modelo
        
        # Le ponemos clases de Bootstrap a cada input para que se vea moderno
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Pez Oscar'}),
            'categoria': forms.Select(attrs={'class': 'form-select'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'precio': forms.NumberInput(attrs={'class': 'form-control'}),
            'imagen': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'disponible': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'naturaleza': forms.Select(attrs={'class': 'form-select'}),
            'tipo': forms.Select(attrs={'class': 'form-select'}),
            'tipo_agua': forms.Select(attrs={'class': 'form-select'}),
            'ph_min': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}),
            'ph_max': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}),
            'temp_min': forms.NumberInput(attrs={'class': 'form-control'}),
            'temp_max': forms.NumberInput(attrs={'class': 'form-control'}),
            'litros_necesarios': forms.NumberInput(attrs={'class': 'form-control'}),
        }
class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nombre']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Filtros, Sustratos...'})
        }