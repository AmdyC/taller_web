from django.contrib import admin as dj_admin
from django.urls import path
from taller import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('acerca/', views.acerca, name='acerca'),
    path('servicios/', views.servicios, name='servicios'),
    path('contacto/', views.contacto, name='contacto'),
    path('cotizacion/', views.cotizacion, name='cotizacion'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('admin/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/servicios/', views.admin_servicios_list, name='admin_servicios_list'),
    path('admin/servicios/nuevo/', views.admin_servicios_nuevo, name='admin_servicios_nuevo'),
    path('admin/servicios/<int:sid>/editar/', views.admin_servicios_editar, name='admin_servicios_editar'),
    path('admin/servicios/<int:sid>/eliminar/', views.admin_servicios_eliminar, name='admin_servicios_eliminar'),

    path('admin/cotizaciones/', views.admin_cotizaciones_list, name='admin_cotizaciones_list'),
    path('admin/cotizaciones/<int:cid>/eliminar/', views.admin_cotizaciones_eliminar, name='admin_cotizaciones_eliminar'),

    path('admin/contactos/', views.admin_contactos_list, name='admin_contactos_list'),
    path('admin/contactos/<int:cid>/eliminar/', views.admin_contactos_eliminar, name='admin_contactos_eliminar'),
]
