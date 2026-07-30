perfil_autor = {
    "nombre": "Patrick Jane",
    "bio": "Consultor experto en observar personas y resolver crimenes.",
    "especialidad": "Investigacion y lectura del comportamiento",
    "redes_sociales": ["@patrick_jane", "@consultor_cbi"]
}

estados_post = ("borrador", "publicado", "archivado")
etiquetas_blog = {"Python", "Django", "Web", "Backend", "Python"}

posts = [
    {
        "id": 1,
        "titulo": "La lógica detrás de una investigación",
        "autor": perfil_autor,
        "tags": ["Python", "Investigación"],
        "estado": "publicado"
    },

    {
        "id": 2,
        "titulo": "El arte de observar detalles",
        "autor": perfil_autor,
        "tags": ["Python", "Datos"],
        "estado": "borrador"
    },

    {
        "id": 3,
        "titulo": "Psicología aplicada a la resolución de casos",
        "autor": perfil_autor,
        "tags": ["Python", "Psicología"],
        "estado": "archivado"
    }
]
print("Autor del segundo post:", posts[1]["autor"]["nombre"])
print("Lista de posts guardados:")
print(posts)