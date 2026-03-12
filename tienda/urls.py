from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # --- PÁGINAS PÚBLICAS ---
    path('', views.catalogo, name='catalogo'),
    path('calculadora/', views.calculadora_acuario, name='calculadora'),
    
    # --- SISTEMA DE LOGIN PERSONALIZADO ---
    path('login/', auth_views.LoginView.as_view(template_name='tienda/login.html', redirect_authenticated_user=True), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),

    # --- RUTAS DEL PANEL DE ADMINISTRADOR ---
    path('panel/', views.panel_admin, name='panel_admin'),
    path('panel/crear/', views.producto_crear, name='producto_crear'),
    path('panel/editar/<int:pk>/', views.producto_editar, name='producto_editar'),
    path('panel/eliminar/<int:pk>/', views.producto_eliminar, name='producto_eliminar'),
    path('panel/toggle/<int:pk>/', views.producto_toggle_disponible, name='producto_toggle'),
    
    # --- RUTAS DE CATEGORÍAS ---
    path('panel/categorias/', views.panel_categorias, name='panel_categorias'),
    path('panel/categorias/eliminar/<int:pk>/', views.categoria_eliminar, name='categoria_eliminar'),
]