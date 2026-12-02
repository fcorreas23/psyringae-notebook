"""El contrato del servicio: qué entra y qué sale de cada endpoint."""
from pydantic import BaseModel, Field


class Consulta(BaseModel):
    pregunta: str = Field(
        description="Pregunta sobre las publicaciones del complejo Pseudomonas syringae, en lenguaje natural.",
        examples=["¿Qué genes se usan para identificar Pseudomonas syringae pv. syringae por PCR?"],
    )


class Fuente(BaseModel):
    titulo: str = Field(description="Título de la publicación citada.")
    doi: str = Field(description="DOI de la publicación citada.")
    pagina: int = Field(description="Página del archivo PDF de donde sale la afirmación (1 = primera página).")


class Respuesta(BaseModel):
    respuesta: str = Field(
        description="Texto de la respuesta; cada afirmación lleva su cita [n], que apunta al elemento n de 'fuentes'."
    )
    fuentes: list[Fuente] = Field(
        description="Publicaciones y páginas que respaldan la respuesta, en el orden de las citas; vacía si no hay."
    )


class CampoFicha(BaseModel):
    valor: str = Field(description="Dato extraído de la publicación.")
    pagina: int = Field(description="Página del archivo PDF de donde sale el dato.")


class FichaPublicacion(BaseModel):
    doi: str = Field(description="DOI de la publicación.")
    titulo: str = Field(description="Título de la publicación.")
    organismo: CampoFicha = Field(description="Organismo o patovar estudiado.")
    hospedero: CampoFicha = Field(description="Planta hospedera de los aislados.")
    metodo_identificacion: CampoFicha = Field(description="Método usado para identificar los aislados.")
    genes_o_partidores: CampoFicha = Field(description="Genes marcadores o partidores de PCR usados.")
    resultado_principal: CampoFicha = Field(description="Resultado principal de la publicación.")
