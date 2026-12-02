"""La capa HTTP: un endpoint por funcionalidad, sin lógica de negocio."""
from fastapi import FastAPI

from servicio import logica
from servicio.esquemas import Consulta, FichaPublicacion, Respuesta

app = FastAPI(
    title="Análisis de publicaciones del complejo Pseudomonas syringae",
    version="0.1.0",
    description="Responde preguntas sobre una colección de publicaciones citando publicación y página, "
                "y entrega la ficha estructurada de cada publicación. Corpus simulado hasta el hito H1.",
)


@app.get("/salud", tags=["sistema"], summary="Comprobar el servicio")
def salud():
    return {"estado": "ok"}


@app.post("/consultas", response_model=Respuesta, tags=["consultas"], summary="Consultar las publicaciones")
def consultar(consulta: Consulta):
    """Devuelve la respuesta con citas [n] y la publicación y página de cada cita (RF-01, RF-02)."""
    texto, fuentes = logica.responder(consulta.pregunta)
    return Respuesta(respuesta=texto, fuentes=fuentes)


@app.get(
    "/publicaciones/{doi:path}/ficha",
    response_model=FichaPublicacion,
    tags=["publicaciones"],
    summary="Ficha estructurada de una publicación",
)
def ficha_publicacion(doi: str):
    """Devuelve organismo, hospedero, método, genes o partidores y resultado, cada uno con su página (RF-04)."""
    return FichaPublicacion(**logica.ficha(doi))
