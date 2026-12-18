# Conexión y datos de ejemplo para la aplicación de funciones de ópera.
import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "conciertos.db")


def conectar():
    con = sqlite3.connect(DB_PATH)
    con.execute("PRAGMA foreign_keys = ON")
    iniciar_bd(con)
    return con


def iniciar_bd(con):
    cursor = con.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS conciertos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo_opera TEXT NOT NULL,
        compositor TEXT NOT NULL,
        director TEXT,
        reparto_principal TEXT,
        recinto TEXT NOT NULL,
        ciudad TEXT NOT NULL,
        fecha TEXT NOT NULL,
        precio_entrada REAL,
        estado TEXT DEFAULT 'Programada',
        descripcion TEXT
    );
    ''')
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS reservas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        apellidos TEXT NOT NULL,
        telefono TEXT NOT NULL,
        email TEXT NOT NULL,
        numero_entradas INTEGER NOT NULL DEFAULT 1,
        ciudad TEXT NOT NULL DEFAULT '',
        codigo_postal TEXT NOT NULL DEFAULT '',
        tipo_entrada TEXT NOT NULL DEFAULT 'General',
        id_concierto INTEGER NOT NULL,
        FOREIGN KEY (id_concierto) REFERENCES conciertos(id)
    );
    ''')

    # Añadir las columnas nuevas también a bases de datos de reservas existentes.
    columnas_reserva = {
        fila[1] for fila in cursor.execute("PRAGMA table_info(reservas)").fetchall()
    }
    migraciones_reserva = {
        "numero_entradas": "INTEGER NOT NULL DEFAULT 1",
        "ciudad": "TEXT NOT NULL DEFAULT ''",
        "codigo_postal": "TEXT NOT NULL DEFAULT ''",
        "tipo_entrada": "TEXT NOT NULL DEFAULT 'General'"
    }
    for columna, definicion in migraciones_reserva.items():
        if columna not in columnas_reserva:
            cursor.execute(
                f"ALTER TABLE reservas ADD COLUMN {columna} {definicion}"
            )

    # Datos iniciales de ejemplo: se cargan solo al crear una base vacía.
    # Si después se borra una función, no se volverá a insertar al reconectar.
    funciones_prueba = [
        (
            "La Traviata", "Giuseppe Verdi", "María López",
            "Ana Ruiz (Violetta), Carlos Martín (Alfredo)",
            "Teatro Real", "Madrid", "2026-10-12 19:00", 45.00,
            "Programada", "Ópera en tres actos. Cantada en italiano con subtítulos en español."
        ),
        (
            "Las bodas de Fígaro", "Wolfgang Amadeus Mozart", "Laura Sánchez",
            "Elena Torres (Susanna), Javier Ruiz (Fígaro)",
            "Gran Teatre del Liceu", "Barcelona", "2026-11-08 18:00", 38.50,
            "Programada", "Ópera bufa en cuatro actos. Cantada en italiano con subtítulos."
        ),
        (
            "Carmen", "Georges Bizet", "Pablo Herrera",
            "Lucía Gómez (Carmen), Daniel Pérez (Don José)",
            "Teatro de la Maestranza", "Sevilla", "2026-12-03 20:00", 32.00,
            "Programada", "Ópera en cuatro actos. Cantada en francés con subtítulos en español."
        ),
        (
            "La flauta mágica", "Wolfgang Amadeus Mozart", "Marta Díaz",
            "Sofía Martín (Pamina), Álvaro León (Tamino)",
            "Palau de les Arts", "Valencia", "2027-01-17 19:30", 29.00,
            "Programada", "Ópera en dos actos. Recomendada para nuevos espectadores."
        ),
        (
            "Tosca", "Giacomo Puccini", "Andrés Vidal",
            "Clara Romero (Tosca), Miguel Santos (Cavaradossi)",
            "Ópera de Bilbao", "Bilbao", "2027-02-21 19:00", 41.00,
            "Programada", "Ópera en tres actos. Cantada en italiano con subtítulos en español."
        ),
        (
            "Don Giovanni", "Wolfgang Amadeus Mozart", "Elena Marín",
            "Jorge Navarro (Don Giovanni), Paula Ferrer (Donna Anna)",
            "Teatro Real", "Madrid", "2027-03-06 19:00", 52.00,
            "Programada", "Drama jocoso en dos actos. Cantada en italiano con sobretítulos."
        ),
        (
            "Rigoletto", "Giuseppe Verdi", "Sergio Valdés",
            "David Romero (Rigoletto), Irene Soler (Gilda)",
            "Gran Teatre del Liceu", "Barcelona", "2027-03-14 18:00", 47.50,
            "Programada", "Ópera en tres actos basada en la obra de Victor Hugo."
        ),
        (
            "Madama Butterfly", "Giacomo Puccini", "Claudia Reyes",
            "Nuria Campos (Cio-Cio-San), Álvaro Gil (Pinkerton)",
            "Teatro de la Maestranza", "Sevilla", "2027-03-28 19:30", 39.00,
            "Programada", "Ópera en tres actos. Cantada en italiano con sobretítulos en español."
        ),
        (
            "El barbero de Sevilla", "Gioachino Rossini", "Mateo Rivas",
            "Álvaro León (Fígaro), Sara Molina (Rosina)",
            "Palau de les Arts", "Valencia", "2027-04-04 18:00", 34.00,
            "Programada", "Ópera bufa en dos actos, llena de agilidad y humor."
        ),
        (
            "Nabucco", "Giuseppe Verdi", "Teresa Vidal",
            "Miguel Santos (Nabucco), Clara Romero (Abigaille)",
            "Ópera de Bilbao", "Bilbao", "2027-04-11 19:00", 36.00,
            "Programada", "Ópera en cuatro actos con coro y sobretítulos en español."
        ),
        (
            "La bohème", "Giacomo Puccini", "Andrés Vidal",
            "Lucía Gómez (Mimì), Daniel Pérez (Rodolfo)",
            "Teatro Real", "Madrid", "2027-04-18 19:00", 49.00,
            "Programada", "Ópera en cuatro actos ambientada en el París bohemio."
        ),
        (
            "El holandés errante", "Richard Wagner", "Marta Díaz",
            "Pablo Herrera (El Holandés), Elena Marín (Senta)",
            "Gran Teatre del Liceu", "Barcelona", "2027-04-25 18:00", 56.00,
            "Programada", "Ópera romántica en tres actos. Cantada en alemán con sobretítulos."
        ),
        (
            "Norma", "Vincenzo Bellini", "Sergio Valdés",
            "Irene Soler (Norma), Jorge Navarro (Pollione)",
            "Teatro de la Maestranza", "Sevilla", "2027-05-02 19:00", 42.00,
            "Programada", "Ópera belcantista en dos actos, cantada en italiano."
        ),
        (
            "Lucia di Lammermoor", "Gaetano Donizetti", "Claudia Reyes",
            "Sara Molina (Lucia), David Romero (Edgardo)",
            "Palau de les Arts", "Valencia", "2027-05-09 18:00", 37.50,
            "Programada", "Ópera en tres actos con sobretítulos en español."
        ),
        (
            "El caballero de la rosa", "Richard Strauss", "Teresa Vidal",
            "Nuria Campos (Mariscala), Paula Ferrer (Sophie)",
            "Ópera de Bilbao", "Bilbao", "2027-05-16 18:00", 44.00,
            "Programada", "Comedia lírica en tres actos. Cantada en alemán con sobretítulos."
        )
    ]

    sql_insertar = '''
        INSERT INTO conciertos (
            titulo_opera, compositor, director, reparto_principal,
            recinto, ciudad, fecha, precio_entrada, estado, descripcion
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    '''

    cursor.execute("SELECT COUNT(*) FROM conciertos")
    cantidad = cursor.fetchone()[0]
    if cantidad == 0:
        cursor.executemany(sql_insertar, funciones_prueba)

    con.commit()
