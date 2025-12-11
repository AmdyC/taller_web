from .db import query, execute, execute_returning_id
import hashlib

def servicios_listar():
    return query("""SELECT id, nombre, descripcion, precio FROM servicios ORDER BY nombre""")

def servicio_por_id(sid:int):
    return query("""SELECT id, nombre, descripcion, precio FROM servicios WHERE id=%s""", (sid,), fetch='one')

def servicio_crear(nombre, descripcion, precio):
    return execute_returning_id("""INSERT INTO servicios(nombre, descripcion, precio) VALUES(%s,%s,%s)""", (nombre, descripcion, precio))

def servicio_actualizar(sid, nombre, descripcion, precio):
    execute("""UPDATE servicios SET nombre=%s, descripcion=%s, precio=%s WHERE id=%s""", (nombre, descripcion, precio, sid))

def servicio_eliminar(sid):
    execute("""DELETE FROM servicios WHERE id=%s""", (sid,))

def contacto_crear(nombre, email, mensaje):
    return execute_returning_id("""INSERT INTO contactos(nombre, email, mensaje) VALUES(%s,%s,%s)""", (nombre, email, mensaje))

def contactos_listar():
    return query("""SELECT id, nombre, email, mensaje, fecha_creacion FROM contactos ORDER BY fecha_creacion DESC""")

def contacto_eliminar(cid):
    execute("""DELETE FROM contactos WHERE id=%s""", (cid,))

def cotizacion_crear(nombre, email, telefono, detalle):
    return execute_returning_id("""INSERT INTO cotizaciones(nombre, email, telefono, detalle) VALUES(%s,%s,%s,%s)""", (nombre, email, telefono, detalle))

def cotizaciones_listar():
    return query("""SELECT id, nombre, email, telefono, detalle, fecha_creacion FROM cotizaciones ORDER BY fecha_creacion DESC""")

def cotizacion_eliminar(cid):
    execute("""DELETE FROM cotizaciones WHERE id=%s""", (cid,))

def empleado_por_username(username):
    return query("""SELECT id, username, password_hash, nombre, rol FROM empleados WHERE username=%s""", (username,), fetch='one')

def hash_password(plain):
    return hashlib.sha256(plain.encode('utf-8')).hexdigest()

def validar_credenciales(username, password):
    emp = empleado_por_username(username)
    if not emp:
        return None
    return emp if emp['password_hash'] == hash_password(password) else None

def dashboard_metrics():
    # Diccionario "normalito" con las métricas del panel.
    datos = {
        "servicios": 0,
        "contactos": 0,
        "cotizaciones": 0,
        "empleados": 0,
    }

    # Cada bloque está dentro de un try para que si falta alguna tabla
    # no se rompa todo el panel.
    try:
        fila = query("SELECT COUNT(*) FROM servicios", fetch="one")
        if fila:
            datos["servicios"] = fila[0]
    except Exception:
        pass

    try:
        fila = query("SELECT COUNT(*) FROM contactos", fetch="one")
        if fila:
            datos["contactos"] = fila[0]
    except Exception:
        pass

    try:
        fila = query("SELECT COUNT(*) FROM cotizaciones", fetch="one")
        if fila:
            datos["cotizaciones"] = fila[0]
    except Exception:
        pass

    try:
        fila = query("SELECT COUNT(*) FROM empleados", fetch="one")
        if fila:
            datos["empleados"] = fila[0]
    except Exception:
        pass

    return datos