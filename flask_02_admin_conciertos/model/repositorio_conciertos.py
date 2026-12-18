# operaciones para crear, listar, editar y borrar funciones de ópera en la base de datos
from . import conexion


def obtener_conciertos():
    # conectar con la base de datos y obtener las funciones
    con = conexion.conectar()
    sql = "SELECT * FROM conciertos ORDER BY id DESC"
    con.row_factory = conexion.sqlite3.Row
    cur = con.cursor()
    cur.execute(sql)
    resultado = cur.fetchall()
    cur.close()
    con.close()
    return resultado


def registrar_concierto(
    titulo_opera,
    compositor,
    director,
    reparto_principal,
    recinto,
    ciudad,
    fecha,
    precio_entrada,
    estado,
    descripcion
):
    con = conexion.conectar()
    sql = '''
        INSERT INTO conciertos (
            titulo_opera,
            compositor,
            director,
            reparto_principal,
            recinto,
            ciudad,
            fecha,
            precio_entrada,
            estado,
            descripcion
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    '''
    cur = con.cursor()
    cur.execute(sql, (
        titulo_opera,
        compositor,
        director,
        reparto_principal,
        recinto,
        ciudad,
        fecha,
        precio_entrada,
        estado,
        descripcion
    ))
    con.commit()
    id_generada = cur.lastrowid
    cur.close()
    con.close()
    return id_generada


def dict_factory(cursor, row):
    return {
        columna[0]: row[i]
        for i, columna in enumerate(cursor.description)
    }


def obtener_conciertos_json():
    con = conexion.conectar()
    sql = "SELECT * FROM conciertos ORDER BY id DESC"
    con.row_factory = dict_factory
    cur = con.cursor()
    cur.execute(sql)
    conciertos = cur.fetchall()
    cur.close()
    con.close()
    return conciertos


def obtener_concierto_por_id(id):
    con = conexion.conectar()
    sql = "SELECT * FROM conciertos WHERE id = ?"
    con.row_factory = dict_factory
    cur = con.cursor()
    cur.execute(sql, (id,))
    concierto = cur.fetchone()
    cur.close()
    con.close()
    return concierto


def registrar_reserva_concierto(data):
    reserva = data["reserva"]
    id_concierto = int(data["id_concierto"])

    con = conexion.conectar()
    cur = con.cursor()
    cur.execute('''
        INSERT INTO reservas (
            nombre, apellidos, telefono, email, numero_entradas,
            ciudad, codigo_postal, tipo_entrada, id_concierto
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        reserva["nombre"],
        reserva["apellidos"],
        reserva["telefono"],
        reserva["email"],
        reserva["numero_entradas"],
        reserva["ciudad"],
        reserva["codigo_postal"],
        reserva["tipo_entrada"],
        id_concierto
    ))
    con.commit()
    id_generada = cur.lastrowid
    cur.close()
    con.close()
    return id_generada


def obtener_reservas():
    con = conexion.conectar()
    con.row_factory = conexion.sqlite3.Row
    cur = con.cursor()
    cur.execute('''
        SELECT r.id, r.nombre, r.apellidos, r.telefono, r.email,
               r.numero_entradas, r.ciudad AS ciudad_reserva,
               r.codigo_postal, r.tipo_entrada,
               c.titulo_opera, c.recinto, c.ciudad, c.fecha
        FROM reservas AS r
        INNER JOIN conciertos AS c ON c.id = r.id_concierto
        ORDER BY r.id DESC
    ''')
    reservas = cur.fetchall()
    cur.close()
    con.close()
    return reservas


def actualizar_concierto(
    id_concierto,
    titulo_opera,
    compositor,
    director,
    reparto_principal,
    recinto,
    ciudad,
    fecha,
    precio_entrada,
    estado,
    descripcion
):
    con = conexion.conectar()
    cur = con.cursor()
    cur.execute('''
        UPDATE conciertos
        SET titulo_opera = ?, compositor = ?, director = ?, reparto_principal = ?,
            recinto = ?, ciudad = ?, fecha = ?, precio_entrada = ?, estado = ?,
            descripcion = ?
        WHERE id = ?
    ''', (
        titulo_opera, compositor, director, reparto_principal, recinto,
        ciudad, fecha, precio_entrada, estado, descripcion, id_concierto
    ))
    con.commit()
    actualizado = cur.rowcount > 0
    cur.close()
    con.close()
    return actualizado


def eliminar_concierto(id_concierto):
    con = conexion.conectar()
    cur = con.cursor()
    # Eliminar primero las reservas vinculadas para no dejar registros huérfanos.
    cur.execute("DELETE FROM reservas WHERE id_concierto = ?", (id_concierto,))
    cur.execute("DELETE FROM conciertos WHERE id = ?", (id_concierto,))
    eliminado = cur.rowcount > 0
    con.commit()
    cur.close()
    con.close()
    return eliminado


def obtener_reserva_por_id(id_reserva):
    con = conexion.conectar()
    con.row_factory = dict_factory
    cur = con.cursor()
    cur.execute('''
        SELECT r.id, r.nombre, r.apellidos, r.telefono, r.email,
               r.numero_entradas, r.ciudad, r.codigo_postal, r.tipo_entrada,
               r.id_concierto, c.titulo_opera
        FROM reservas AS r
        INNER JOIN conciertos AS c ON c.id = r.id_concierto
        WHERE r.id = ?
    ''', (id_reserva,))
    reserva = cur.fetchone()
    cur.close()
    con.close()
    return reserva


def actualizar_reserva(
    id_reserva, nombre, apellidos, telefono, email,
    numero_entradas, ciudad, codigo_postal, tipo_entrada, id_concierto
):
    con = conexion.conectar()
    cur = con.cursor()
    cur.execute('''
        UPDATE reservas
        SET nombre = ?, apellidos = ?, telefono = ?, email = ?,
            numero_entradas = ?, ciudad = ?, codigo_postal = ?,
            tipo_entrada = ?, id_concierto = ?
        WHERE id = ?
    ''', (
        nombre, apellidos, telefono, email, numero_entradas, ciudad,
        codigo_postal, tipo_entrada, id_concierto, id_reserva
    ))
    con.commit()
    actualizado = cur.rowcount > 0
    cur.close()
    con.close()
    return actualizado


def eliminar_reserva(id_reserva):
    con = conexion.conectar()
    cur = con.cursor()
    cur.execute("DELETE FROM reservas WHERE id = ?", (id_reserva,))
    con.commit()
    eliminado = cur.rowcount > 0
    cur.close()
    con.close()
    return eliminado
