from django.shortcuts import render, redirect
from django.http import HttpResponseForbidden
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.utils.html import escape

from . import repo

def require_login(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.session.get('empleado'):
            messages.error(request, 'Debes iniciar sesión.')
            return redirect('login')
        return view_func(request, *args, **kwargs)
    return wrapper

def require_admin(view_func):
    def wrapper(request, *args, **kwargs):
        emp = request.session.get('empleado')
        if not emp or emp.get('rol') != 'admin':
            return HttpResponseForbidden('No autorizado')
        return view_func(request, *args, **kwargs)
    return wrapper

def inicio(request):
    return render(request, 'taller/inicio.html')

def acerca(request):
    return render(request, 'taller/acerca.html')

def servicios(request):
    lista = repo.servicios_listar()
    return render(request, 'taller/servicios.html', {'servicios': lista})

@require_http_methods(['GET','POST'])
def contacto(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre','').strip()
        email = request.POST.get('email','').strip()
        mensaje = request.POST.get('mensaje','').strip()
        if not nombre or not email or not mensaje:
            messages.error(request, 'Todos los campos son obligatorios.')
        else:
            repo.contacto_crear(nombre, email, mensaje)
            messages.success(request, '¡Gracias! Te contactaremos pronto.')
            return redirect('contacto')
    return render(request, 'taller/contacto.html')

@require_http_methods(['GET','POST'])
def cotizacion(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre','').strip()
        email = request.POST.get('email','').strip()
        telefono = request.POST.get('telefono','').strip()
        detalle = request.POST.get('detalle','').strip()
        if not (nombre and email and telefono and detalle):
            messages.error(request, 'Todos los campos son obligatorios.')
        else:
            repo.cotizacion_crear(nombre, email, telefono, detalle)
            messages.success(request, 'Tu solicitud fue enviada.')
            return redirect('cotizacion')
    return render(request, 'taller/cotizacion.html')

@require_http_methods(['GET','POST'])
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username','').strip()
        password = request.POST.get('password','')
        emp = repo.validar_credenciales(username, password)
        if emp:
            request.session['empleado'] = {'id': emp['id'], 'username': emp['username'], 'nombre': emp['nombre'], 'rol': emp['rol']}
            messages.success(request, f'Bienvenido, {emp["nombre"]}!')
            return redirect('admin_dashboard')
        messages.error(request, 'Credenciales inválidas.')
    return render(request, 'taller/login.html')

def logout_view(request):
    request.session.flush()
    messages.info(request, 'Sesión cerrada.')
    return redirect('inicio')

@require_login
def admin_dashboard(request):
    metricas = repo.dashboard_metrics()
    return render(request, "taller/admin_dashboard.html", {"metricas": metricas})

@require_login
@require_admin
def admin_servicios_list(request):
    lista = repo.servicios_listar()
    return render(request, 'taller/admin/servicios_list.html', {'servicios': lista})

@require_login
@require_admin
@require_http_methods(['GET','POST'])
def admin_servicios_nuevo(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre','').strip()
        descripcion = request.POST.get('descripcion','').strip()
        precio = request.POST.get('precio','0').strip()
        if not nombre:
            messages.error(request, 'El nombre es obligatorio.')
        else:
            try:
                precio_val = float(precio.replace(',', '.'))
            except ValueError:
                precio_val = 0.0
            repo.servicio_crear(nombre, descripcion, precio_val)
            messages.success(request, 'Servicio creado.')
            return redirect('admin_servicios_list')
    return render(request, 'taller/admin/servicios_form.html', {'modo':'nuevo'})

@require_login
@require_admin
@require_http_methods(['GET','POST'])
def admin_servicios_editar(request, sid:int):
    serv = repo.servicio_por_id(sid)
    if not serv:
        messages.error(request, 'Servicio no encontrado.')
        return redirect('admin_servicios_list')
    if request.method == 'POST':
        nombre = request.POST.get('nombre','').strip()
        descripcion = request.POST.get('descripcion','').strip()
        precio = request.POST.get('precio','0').strip()
        try:
            precio_val = float(precio.replace(',', '.'))
        except ValueError:
            precio_val = serv['precio']
        repo.servicio_actualizar(sid, nombre or serv['nombre'], descripcion or serv['descripcion'], precio_val)
        messages.success(request, 'Servicio actualizado.')
        return redirect('admin_servicios_list')
    return render(request, 'taller/admin/servicios_form.html', {'modo':'editar', 'servicio': serv})

@require_login
@require_admin
def admin_servicios_eliminar(request, sid:int):
    repo.servicio_eliminar(sid)
    messages.info(request, 'Servicio eliminado.')
    return redirect('admin_servicios_list')

@require_login
@require_admin
def admin_cotizaciones_list(request):
    lista = repo.cotizaciones_listar()
    return render(request, 'taller/admin/cotizaciones_list.html', {'items': lista})

@require_login
@require_admin
def admin_cotizaciones_eliminar(request, cid:int):
    repo.cotizacion_eliminar(cid)
    messages.info(request, 'Cotización eliminada.')
    return redirect('admin_cotizaciones_list')

@require_login
@require_admin
def admin_contactos_list(request):
    lista = repo.contactos_listar()
    return render(request, 'taller/admin/contactos_list.html', {'items': lista})

@require_login
@require_admin
def admin_contactos_eliminar(request, cid:int):
    repo.contacto_eliminar(cid)
    messages.info(request, 'Contacto eliminado.')
    return redirect('admin_contactos_list')
