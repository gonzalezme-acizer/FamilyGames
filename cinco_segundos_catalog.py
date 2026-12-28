"""Catálogo en español para Dilo en 5 Segundos (Solo TV)."""


def build_cinco_segundos():
    cards = [
        # Fácil
        ("Nombrá 3 frutas de color rojo", "facil", "Comida"),
        ("Nombrá 3 animales que viven en el mar", "facil", "Animales"),
        ("Nombrá 3 cosas que llevás a la playa", "facil", "Verano"),
        ("Nombrá 3 colores del arcoíris", "facil", "Colores"),
        ("Nombrá 3 películas de Disney o Pixar", "facil", "Cine"),
        ("Nombrá 3 cosas que hay en una heladera", "facil", "Hogar"),
        ("Nombrá 3 deportes que se juegan con pelota", "facil", "Deportes"),
        ("Nombrá 3 sabores de helado", "facil", "Comida"),
        ("Nombrá 3 partes del cuerpo humano", "facil", "Cuerpo"),
        ("Nombrá 3 medios de transporte con ruedas", "facil", "Transporte"),
        ("Nombrá 3 cosas que usás cuando llueve", "facil", "Clima"),
        ("Nombrá 3 personajes de superhéroes", "facil", "Ficción"),
        # Medio
        ("Nombrá 3 países de América del Sur", "medio", "Geografía"),
        ("Nombrá 3 instrumentos musicales de cuerda", "medio", "Música"),
        ("Nombrá 3 excusas para llegar tarde", "medio", "Humor"),
        ("Nombrá 3 cosas que hacés apenas te despertás", "medio", "Rutina"),
        ("Nombrá 3 comidas que se comen con la mano", "medio", "Comida"),
        ("Nombrá 3 cosas que encontrás en una mochila escolar", "medio", "Objetos"),
        ("Nombrá 3 profesiones que usan uniforme", "medio", "Trabajos"),
        ("Nombrá 3 cosas que brillan en la oscuridad o en el cielo", "medio", "Naturaleza"),
        ("Nombrá 3 marcas famosas de autos", "medio", "Marcas"),
        ("Nombrá 3 cosas que se rompen fácil", "medio", "Objetos"),
        ("Nombrá 3 palabras que empiecen con la letra M", "medio", "Palabras"),
        ("Nombrá 3 cosas que necesitás para hacer un asado", "medio", "Costumbres"),
        # Difícil
        ("Nombrá 3 capitales de Europa", "dificil", "Geografía"),
        ("Nombrá 3 inventos del siglo XX o XXI", "dificil", "Ciencia"),
        ("Nombrá 3 animales que no tienen patas", "dificil", "Animales"),
        ("Nombrá 3 palabras esdrújulas", "dificil", "Lengua"),
        ("Nombrá 3 planetas del sistema solar más lejanos que la Tierra", "dificil", "Astronomía"),
        ("Nombrá 3 cosas que existen pero no se pueden tocar", "dificil", "Ideas"),
        ("Nombrá 3 ríos o mares famosos del mundo", "dificil", "Geografía"),
        ("Nombrá 3 premios o competencias internacionales famosas", "dificil", "Cultura"),
        ("Nombrá 3 libros clásicos de la literatura", "dificil", "Literatura"),
        ("Nombrá 3 palabras que terminen en -CIÓN", "dificil", "Palabras"),
        ("Nombrá 3 elementos de la tabla periódica", "dificil", "Ciencia"),
        ("Nombrá 3 cosas que harías si ganaras la lotería hoy", "dificil", "Imaginación"),
    ]
    return [
        {"prompt": text, "difficulty": diff, "category": cat}
        for text, diff, cat in cards
    ]
