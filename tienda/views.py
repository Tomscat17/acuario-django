from django.shortcuts import render, redirect
from django.db.models import Q
from .models import Producto, Categoria

# --- VISTA 1: CATÁLOGO (Sin cambios) ---
def catalogo(request):
    productos = Producto.objects.filter(disponible=True)
    categorias = Categoria.objects.all()
    categoria_id = request.GET.get('categoria')
    if categoria_id:
        productos = productos.filter(categoria_id=categoria_id)
    busqueda = request.GET.get('q')
    if busqueda:
        productos = productos.filter(Q(nombre__icontains=busqueda) | Q(descripcion__icontains=busqueda))
    context = {
        'productos': productos,
        'categorias': categorias,
        'filtro_actual': int(categoria_id) if categoria_id else None,
        'busqueda_actual': busqueda
    }
    return render(request, 'tienda/catalogo.html', context)

# --- VISTA 2: CALCULADORA (Mejorada) ---
def calculadora_acuario(request):
    mi_acuario = request.session.get('mi_acuario', {
        'largo': 0, 'ancho': 0, 'alto': 0, 'litros': 0, 'peces': []
    })

    # A. Calcular Litros
    if request.method == 'POST' and 'calcular_litros' in request.POST:
        try:
            largo = int(request.POST.get('largo', 0))
            ancho = int(request.POST.get('ancho', 0))
            alto = int(request.POST.get('alto', 0))
            litros = (largo * ancho * alto) / 1000
            mi_acuario.update({'largo': largo, 'ancho': ancho, 'alto': alto, 'litros': round(litros, 1)})
            request.session['mi_acuario'] = mi_acuario
        except ValueError: pass

    # B. Agregar Pez
    if request.method == 'POST' and 'agregar_pez' in request.POST:
        pez_id = request.POST.get('pez_id')
        cantidad = int(request.POST.get('cantidad', 1))
        if pez_id:
            for _ in range(cantidad):
                mi_acuario['peces'].append(int(pez_id))
            request.session['mi_acuario'] = mi_acuario
    
    # C. Eliminar Pez (VERSIÓN MASIVA)
    if request.method == 'POST' and 'eliminar_pez' in request.POST:
        pez_id_eliminar = int(request.POST.get('eliminar_pez'))
        cantidad_a_borrar = int(request.POST.get('cantidad_eliminar', 1)) # Recibe cuánto borrar
        
        # Contamos cuántos de este tipo hay realmente
        cantidad_actual = mi_acuario['peces'].count(pez_id_eliminar)
        
        # Evitamos borrar más de los que existen (seguridad)
        borrar_real = min(cantidad_a_borrar, cantidad_actual)

        for _ in range(borrar_real):
            mi_acuario['peces'].remove(pez_id_eliminar)
            
        request.session['mi_acuario'] = mi_acuario
        
        # Truco: Redirigimos con un ancla (#resultados) para que baje solo
        return redirect('/calculadora/#resultados')

    # D. Limpiar Todo
    if request.GET.get('limpiar'):
        request.session['mi_acuario'] = {'largo': 0, 'ancho': 0, 'alto': 0, 'litros': 0, 'peces': []}
        return redirect('calculadora')

    # --- LÓGICA DE VISUALIZACIÓN (AGRUPAR) ---
    # Recuperamos los objetos únicos
    peces_en_tanque_qs = Producto.objects.filter(id__in=mi_acuario['peces'])
    
    # Creamos una lista con cantidades para el template: [{'obj': pez, 'cantidad': 5}, ...]
    peces_visual = []
    ids_lista = mi_acuario['peces']
    for pez in peces_en_tanque_qs:
        qty = ids_lista.count(pez.id)
        peces_visual.append({'obj': pez, 'cantidad': qty})

    # --- ALGORITMO DE COMPATIBILIDAD ---
    alertas = []
    info = {'litros_ocupados': 0, 'temp_ideal': 'N/A'}

    if peces_en_tanque_qs.exists():
        # 1. Temperatura
        t_min = max(p.temp_min for p in peces_en_tanque_qs)
        t_max = min(p.temp_max for p in peces_en_tanque_qs)
        if t_min > t_max:
            alertas.append("⚠️ **Temperatura:** Tienes peces de agua fría mezclados con tropicales.")
        else:
            info['temp_ideal'] = f"{t_min}°C - {t_max}°C"

        # 2. Agresividad (Incluye regla de Depredación Agresivo vs Agresivo)
        agresivos = peces_en_tanque_qs.filter(naturaleza='AGRESIVA')
        pacificos = peces_en_tanque_qs.filter(naturaleza='PACIFICA')

        # Agresivos comen Pacíficos
        if agresivos.exists() and pacificos.exists():
            names = ", ".join({p.nombre for p in agresivos})
            alertas.append(f"☠️ **Peligro:** Peces agresivos ({names}) atacarán a los pacíficos.")
        
        # Agresivos pelean entre sí (Tamaño y Bettas)
        if agresivos.exists():
            # Bettas
            if agresivos.filter(nombre__icontains='Betta').count() > 1 and ids_lista.count(agresivos.filter(nombre__icontains='Betta').first().id) > 1:
                 # Nota: La lógica anterior es simple, si hay mas de 1 ID de betta o mas de 1 especie betta
                 pass 
            
            # Revisamos la lista completa de IDs para ver si hay múltiples agresivos
            count_agresivos = 0
            for pid in ids_lista:
                if agresivos.filter(id=pid).exists(): count_agresivos += 1
            
            if count_agresivos > 1:
                # Regla de tamaño (Litros como proxy de tamaño)
                l_max = max(p.litros_necesarios for p in agresivos)
                l_min = min(p.litros_necesarios for p in agresivos)
                if l_max >= (l_min * 3):
                    alertas.append("⚠️ **Depredación:** Tienes peces agresivos de tamaños muy distintos. El grande comerá al chico.")
                
                # Regla específica Bettas (si hay mas de 1 en total en el tanque)
                bettas_en_tanque = 0
                for pid in ids_lista:
                    p = agresivos.filter(id=pid).first()
                    if p and 'Betta' in p.nombre: bettas_en_tanque += 1
                
                if bettas_en_tanque > 1:
                    alertas.append("⚔️ **Pelea Mortal:** No juntes dos o más Bettas Macho. Se matarán.")

        # 3. Capacidad
        total_l = sum(Producto.objects.get(id=pid).litros_necesarios for pid in ids_lista)
        info['litros_ocupados'] = total_l
        if mi_acuario['litros'] > 0 and total_l > mi_acuario['litros']:
            alertas.append(f"🐟 **Sobrepoblación:** Necesitas {total_l}L, tienes {mi_acuario['litros']}L.")

    catalogo_sel = Producto.objects.filter(Q(tipo='PEZ') | Q(tipo='INVERT'), disponible=True)

    return render(request, 'tienda/calculadora.html', {
        'acuario': mi_acuario,
        'peces_visual': peces_visual, # Usamos la lista nueva agrupada
        'catalogo': catalogo_sel,
        'alertas': alertas,
        'info': info
    })