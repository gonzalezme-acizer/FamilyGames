"""Catálogo en español para La Palabra Prohibida (Solo TV)."""


def build_tabu():
    cards = [
        # Fácil
        ("Playa", ["Arena", "Mar", "Sol", "Verano"], "facil", "Lugares"),
        ("Pizza", ["Queso", "Horno", "Masa", "Tomate"], "facil", "Comida"),
        ("Fútbol", ["Pelota", "Gol", "Cancha", "Arco"], "facil", "Deportes"),
        ("Cumpleaños", ["Torta", "Velas", "Regalo", "Fiesta"], "facil", "Celebración"),
        ("Hospital", ["Médico", "Enfermo", "Ambulancia", "Remedio"], "facil", "Lugares"),
        ("Perro", ["Ladrar", "Mascota", "Hueso", "Cola"], "facil", "Animales"),
        ("Cine", ["Película", "Pantalla", "Pochoclo", "Butaca"], "facil", "Entretenimiento"),
        ("Invierno", ["Frío", "Nieve", "Abrigo", "Bufanda"], "facil", "Estaciones"),
        ("Escuela", ["Maestro", "Alumno", "Pizarrón", "Estudiar"], "facil", "Vida diaria"),
        ("Mate", ["Yerba", "Bombilla", "Termo", "Caliente"], "facil", "Costumbres"),
        ("Avión", ["Volar", "Alas", "Aeropuerto", "Piloto"], "facil", "Transporte"),
        ("Dormitorio", ["Cama", "Almohada", "Dormir", "Sábana"], "facil", "Hogar"),
        # Medio
        ("Astronauta", ["Espacio", "Luna", "Cohete", "Casco"], "medio", "Profesiones"),
        ("Asado", ["Parrilla", "Carne", "Carbón", "Domingo"], "medio", "Comida"),
        ("Detective", ["Pista", "Lupa", "Misterio", "Crimen"], "medio", "Personajes"),
        ("Semáforo", ["Rojo", "Verde", "Esquina", "Cruzar"], "medio", "Ciudad"),
        ("Fotografía", ["Cámara", "Sonreír", "Recuerdo", "Flash"], "medio", "Arte"),
        ("Pirata", ["Barco", "Tesoro", "Parche", "Mar"], "medio", "Aventura"),
        ("Supermercado", ["Changuito", "Caja", "Comprar", "Góndola"], "medio", "Ciudad"),
        ("Montaña Rusa", ["Parque", "Rápido", "Gritar", "Vueltas"], "medio", "Diversión"),
        ("Receta", ["Cocinar", "Ingredientes", "Médico", "Pasos"], "medio", "Vida diaria"),
        ("Mago", ["Truco", "Sombrero", "Conejo", "Varita"], "medio", "Espectáculo"),
        ("Despertador", ["Mañana", "Sonar", "Hora", "Temprano"], "medio", "Objetos"),
        ("Biblioteca", ["Libros", "Silencio", "Leer", "Estante"], "medio", "Lugares"),
        # Difícil
        ("Nostalgia", ["Recuerdo", "Pasado", "Extrañar", "Triste"], "dificil", "Emociones"),
        ("Gravedad", ["Caer", "Tierra", "Newton", "Peso"], "dificil", "Ciencia"),
        ("Maratón", ["Correr", "Kilómetros", "Meta", "Cansancio"], "dificil", "Deportes"),
        ("Arquitecto", ["Planos", "Edificio", "Construir", "Diseñar"], "dificil", "Profesiones"),
        ("Eclipse", ["Sol", "Luna", "Sombra", "Oscuro"], "dificil", "Astronomía"),
        ("Orquesta", ["Instrumentos", "Director", "Música", "Violín"], "dificil", "Música"),
        ("Improvisar", ["Inventar", "Momento", "Sin", "Ensayar"], "dificil", "Arte"),
        ("Brújula", ["Norte", "Aguja", "Perderse", "Mapa"], "dificil", "Objetos"),
        ("Equilibrio", ["Caerse", "Cuerda", "Sostener", "Peso"], "dificil", "Física"),
        ("Pacifista", ["Paz", "Guerra", "Pelear", "Violencia"], "dificil", "Ideas"),
        ("Submarino", ["Agua", "Fondo", "Barco", "Profundo"], "dificil", "Transporte"),
        ("Camaleón", ["Color", "Cambiar", "Lagarto", "Ocultar"], "dificil", "Animales"),
    ]
    return [
        {"prompt": word, "forbidden": forbidden, "difficulty": diff, "category": cat}
        for word, forbidden, diff, cat in cards
    ]
