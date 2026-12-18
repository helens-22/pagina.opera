# necesario: pip install Flask
# ejemplo básico de uso de Flask

from flask import Flask
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
from flask import jsonify

import re
import os

import model.repositorio_conciertos as repositorio

app = Flask(__name__)


@app.template_filter("fecha_es")
def fecha_es(valor):
    if not valor:
        return ""
    texto = str(valor).strip().replace("T", " ")
    if not texto:
        return ""
    partes_fecha_hora = texto.split()
    partes_fecha = partes_fecha_hora[0].split("-")
    if len(partes_fecha) != 3:
        return valor
    anio, mes, dia = partes_fecha
    fecha = f"{dia.zfill(2)}/{mes.zfill(2)}/{anio}"
    hora = partes_fecha_hora[1][:5] if len(partes_fecha_hora) > 1 else ""
    return f"{fecha} · {hora}" if hora else fecha


def validar_datos_reserva(datos):
    reserva = {
        "nombre": str(datos.get("nombre") or "").strip(),
        "apellidos": str(datos.get("apellidos") or "").strip(),
        "email": str(datos.get("email") or "").strip(),
        "telefono": str(datos.get("telefono") or "").strip(),
        "ciudad": str(datos.get("ciudad") or "").strip(),
        "codigo_postal": str(datos.get("codigo_postal") or "").strip(),
        "tipo_entrada": str(datos.get("tipo_entrada") or "").strip()
    }

    patron_nombre = r"^[A-Za-zÁÉÍÓÚÜÑáéíóúüñ\s'-]{2,50}$"
    if not re.match(patron_nombre, reserva["nombre"]) or not any(c.isalpha() for c in reserva["nombre"]):
        return None, "El nombre debe tener entre 2 y 50 letras."
    if not re.match(patron_nombre, reserva["apellidos"]) or not any(c.isalpha() for c in reserva["apellidos"]):
        return None, "Los apellidos deben tener entre 2 y 50 letras."
    if len(reserva["email"]) > 120 or not re.match(r"^[^\s@]+@[^\s@]+\.[^\s@]+$", reserva["email"]):
        return None, "Introduce un correo electrónico válido."
    if (not re.match(r"^[0-9+() -]{6,20}$", reserva["telefono"])
            or sum(c.isdigit() for c in reserva["telefono"]) < 6):
        return None, "Introduce un teléfono válido."
    patron_ciudad = r"^[A-Za-zÁÉÍÓÚÜÑáéíóúüñ\s'-]{2,60}$"
    if not re.match(patron_ciudad, reserva["ciudad"]) or not any(c.isalpha() for c in reserva["ciudad"]):
        return None, "La ciudad debe tener entre 2 y 60 letras."
    if not re.match(r"^[0-9]{5}$", reserva["codigo_postal"]):
        return None, "El código postal debe tener 5 números."

    numero_entradas = str(datos.get("numero_entradas") or "")
    if not re.fullmatch(r"[1-6]", numero_entradas):
        return None, "Puedes reservar entre 1 y 6 entradas."
    reserva["numero_entradas"] = int(numero_entradas)

    if reserva["tipo_entrada"] not in ("General", "Reducida", "Estudiante"):
        return None, "Selecciona un tipo de entrada válido."

    return reserva, None

# --- API REST

@app.route("/rest/obtener-conciertos")
def obtener_conciertos_rest():
    conciertos = repositorio.obtener_conciertos_json()
    return jsonify(conciertos)


@app.route("/rest/obtener-detalles-concierto")
def obtener_detalles_concierto():
    id_concierto = request.args.get("id")
    concierto = repositorio.obtener_concierto_por_id(id_concierto)
    return jsonify(concierto)


@app.post("/rest/registrar-reserva-concierto")
def registrar_reserva_concierto():
    data = request.get_json(silent=True) or {}
    if not isinstance(data, dict):
        return jsonify("Los datos de la reserva no son válidos.")
    reserva_enviada = data.get("reserva")

    if not isinstance(reserva_enviada, dict):
        return jsonify("No se recibieron los datos de la reserva.")

    reserva, error = validar_datos_reserva(reserva_enviada)
    if error:
        return jsonify(error)

    try:
        id_concierto = int(data.get("id_concierto"))
    except (TypeError, ValueError):
        return jsonify("La función seleccionada no es válida.")

    if repositorio.obtener_concierto_por_id(id_concierto) is None:
        return jsonify("No se ha encontrado esa función de ópera.")

    repositorio.registrar_reserva_concierto({
        "id_concierto": id_concierto,
        "reserva": reserva
    })
    return jsonify("ok")


# --- Parte pública: aplicación Angular

@app.route("/")
def inicio():
    return render_template("index.html")


# --- Administración

@app.route("/admin")
def inicio_admin():
    return render_template("admin.html")


@app.route("/listar-conciertos")
def listar_conciertos():
    conciertos = repositorio.obtener_conciertos()
    return render_template("conciertos.html", data=conciertos)


@app.route("/listar-reservas")
def listar_reservas():
    reservas = repositorio.obtener_reservas()
    return render_template("reservas.html", reservas=reservas)


@app.route("/registrar-concierto")
def registrar_concierto():
    return render_template("nuevo-concierto.html")


@app.route("/guardar-nuevo-concierto", methods=["POST"])
def guardar_nuevo_concierto():
    # recibir los datos del formulario
    titulo_opera = request.form.get("titulo_opera", "").strip()
    compositor = request.form.get("compositor", "").strip()
    director = request.form.get("director", "").strip()
    reparto_principal = request.form.get("reparto_principal", "").strip()
    recinto = request.form.get("recinto", "").strip()
    ciudad = request.form.get("ciudad", "").strip()
    fecha = request.form.get("fecha", "").strip()
    precio_entrada = request.form.get("precio_entrada", "").strip()
    estado = request.form.get("estado", "Programada").strip()
    descripcion = request.form.get("descripcion", "").strip()

    # validar los campos obligatorios de texto
    patron_texto = r'^[a-zA-Z0-9\sáéíóúñüÁÉÍÓÚÑÜ\-.,:()\'¡!¿?]{2,100}$'

    if not re.match(patron_texto, titulo_opera):
        return render_template(
            "nuevo-concierto.html",
            error="El título de la ópera debe tener entre 2 y 100 caracteres."
        )

    if not re.match(patron_texto, compositor):
        return render_template(
            "nuevo-concierto.html",
            error="El compositor debe tener entre 2 y 100 caracteres."
        )

    if not re.match(patron_texto, recinto):
        return render_template(
            "nuevo-concierto.html",
            error="El nombre del teatro debe tener entre 2 y 100 caracteres."
        )

    if not re.match(patron_texto, ciudad):
        return render_template(
            "nuevo-concierto.html",
            error="La ciudad debe tener entre 2 y 100 caracteres."
        )

    # validar el precio, si se ha indicado
    if precio_entrada:
        try:
            precio_entrada = float(precio_entrada)
            if precio_entrada < 0:
                raise ValueError
        except ValueError:
            return render_template(
                "nuevo-concierto.html",
                error="El precio debe ser un número igual o mayor que cero."
            )
    else:
        precio_entrada = None

    # convertir el formato de datetime-local al formato usado en la base de datos
    fecha = fecha.replace("T", " ")

    # guardar la función en la base de datos
    id_generada = repositorio.registrar_concierto(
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

    # guardar el cartel si se ha seleccionado uno
    portada = request.files.get("portada")

    if portada and portada.filename:
        ruta_actual = os.path.dirname(__file__)
        ruta_imagenes = os.path.join(ruta_actual, "static", "imagenes")
        os.makedirs(ruta_imagenes, exist_ok=True)

        ruta_portada = os.path.join(
            ruta_imagenes,
            str(id_generada) + ".jpg"
        )
        portada.save(ruta_portada)

    return redirect(url_for("listar_conciertos"))


@app.route("/editar-concierto/<int:id_concierto>", methods=["GET", "POST"])
def editar_concierto(id_concierto):
    funcion = repositorio.obtener_concierto_por_id(id_concierto)
    if funcion is None:
        return redirect(url_for("listar_conciertos"))

    if request.method == "GET":
        funcion["fecha"] = (funcion.get("fecha") or "").replace(" ", "T")
        return render_template("editar-concierto.html", funcion=funcion)

    formulario = request.form.to_dict()
    formulario["id"] = id_concierto
    titulo_opera = formulario.get("titulo_opera", "").strip()
    compositor = formulario.get("compositor", "").strip()
    director = formulario.get("director", "").strip()
    reparto_principal = formulario.get("reparto_principal", "").strip()
    recinto = formulario.get("recinto", "").strip()
    ciudad = formulario.get("ciudad", "").strip()
    fecha = formulario.get("fecha", "").strip()
    precio_entrada = formulario.get("precio_entrada", "").strip()
    estado = formulario.get("estado", "Programada").strip()
    descripcion = formulario.get("descripcion", "").strip()
    patron_texto = r'^[a-zA-Z0-9\sáéíóúñüÁÉÍÓÚÑÜ\-.,:()\'¡!¿?]{2,100}$'

    if not re.match(patron_texto, titulo_opera):
        return render_template("editar-concierto.html", funcion=formulario,
                               error="El título debe tener entre 2 y 100 caracteres.")
    if not re.match(patron_texto, compositor):
        return render_template("editar-concierto.html", funcion=formulario,
                               error="El compositor debe tener entre 2 y 100 caracteres.")
    if not re.match(patron_texto, recinto) or not re.match(patron_texto, ciudad):
        return render_template("editar-concierto.html", funcion=formulario,
                               error="Revisa el teatro y la ciudad: deben tener entre 2 y 100 caracteres.")
    if not fecha:
        return render_template("editar-concierto.html", funcion=formulario,
                               error="Indica la fecha y la hora de la función.")
    if estado not in ("Programada", "Agotada", "Cancelada"):
        return render_template("editar-concierto.html", funcion=formulario,
                               error="Selecciona un estado válido.")

    if precio_entrada:
        try:
            precio_entrada = float(precio_entrada)
            if precio_entrada < 0:
                raise ValueError
        except ValueError:
            return render_template("editar-concierto.html", funcion=formulario,
                                   error="El precio debe ser un número igual o mayor que cero.")
    else:
        precio_entrada = None

    repositorio.actualizar_concierto(
        id_concierto, titulo_opera, compositor, director, reparto_principal,
        recinto, ciudad, fecha.replace("T", " "), precio_entrada, estado, descripcion
    )

    portada = request.files.get("portada")
    if portada and portada.filename:
        ruta_imagenes = os.path.join(os.path.dirname(__file__), "static", "imagenes")
        os.makedirs(ruta_imagenes, exist_ok=True)
        portada.save(os.path.join(ruta_imagenes, str(id_concierto) + ".jpg"))

    return redirect(url_for("listar_conciertos"))


@app.post("/eliminar-concierto/<int:id_concierto>")
def eliminar_concierto(id_concierto):
    funcion = repositorio.obtener_concierto_por_id(id_concierto)
    if funcion is not None and repositorio.eliminar_concierto(id_concierto):
        ruta_portada = os.path.join(
            os.path.dirname(__file__), "static", "imagenes", str(id_concierto) + ".jpg"
        )
        if os.path.isfile(ruta_portada):
            os.remove(ruta_portada)
    return redirect(url_for("listar_conciertos"))


@app.route("/editar-reserva/<int:id_reserva>", methods=["GET", "POST"])
def editar_reserva(id_reserva):
    reserva = repositorio.obtener_reserva_por_id(id_reserva)
    if reserva is None:
        return redirect(url_for("listar_reservas"))

    funciones = repositorio.obtener_conciertos()

    if request.method == "GET":
        return render_template("editar-reserva.html", reserva=reserva, funciones=funciones)

    reserva.update({
        "nombre": request.form.get("nombre", "").strip(),
        "apellidos": request.form.get("apellidos", "").strip(),
        "email": request.form.get("email", "").strip(),
        "telefono": request.form.get("telefono", "").strip(),
        "numero_entradas": request.form.get("numero_entradas", ""),
        "ciudad": request.form.get("ciudad", "").strip(),
        "codigo_postal": request.form.get("codigo_postal", "").strip(),
        "tipo_entrada": request.form.get("tipo_entrada", "").strip(),
        "id_concierto": request.form.get("id_concierto", "")
    })

    datos_validados, error = validar_datos_reserva(reserva)
    if error:
        return render_template("editar-reserva.html", reserva=reserva, funciones=funciones,
                               error=error)
    reserva.update(datos_validados)

    try:
        reserva["id_concierto"] = int(reserva["id_concierto"])
    except (TypeError, ValueError):
        return render_template("editar-reserva.html", reserva=reserva, funciones=funciones,
                               error="Selecciona una función válida.")

    if repositorio.obtener_concierto_por_id(reserva["id_concierto"]) is None:
        return render_template("editar-reserva.html", reserva=reserva, funciones=funciones,
                               error="La función seleccionada ya no existe.")

    repositorio.actualizar_reserva(
        id_reserva, reserva["nombre"], reserva["apellidos"],
        reserva["telefono"], reserva["email"], reserva["numero_entradas"],
        reserva["ciudad"], reserva["codigo_postal"], reserva["tipo_entrada"],
        reserva["id_concierto"]
    )
    return redirect(url_for("listar_reservas"))


@app.post("/eliminar-reserva/<int:id_reserva>")
def eliminar_reserva(id_reserva):
    repositorio.eliminar_reserva(id_reserva)
    return redirect(url_for("listar_reservas"))


# estas líneas no harán falta en el hosting
if __name__ == "__main__":
    app.config["DEBUG"] = True
    # Puerto propio para no mezclar esta copia con el Flask del profesor.
    app.run(port=5001)
