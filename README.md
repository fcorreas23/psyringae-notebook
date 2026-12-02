# Análisis de publicaciones del complejo *Pseudomonas syringae*

Servicio que responde preguntas sobre una colección de publicaciones científicas del complejo
*Pseudomonas syringae*, citando la publicación y la página de cada afirmación, y que entrega la
ficha estructurada de cada publicación (organismo, hospedero, método de identificación, genes o
partidores y resultado principal). Está pensado para integrarse más adelante con un servicio de
identificación de *P. syringae* pv. *syringae*.

El diseño (problema, requerimientos, arquitectura, criterios de aceptación y plan por hitos) está en
la ficha de diseño funcional del repositorio `proyecto_core` (`docs/ficha_diseno_funcional.md`).

> **Estado actual (hito H2): corpus simulado.** `servicio/logica.py` usa cuatro publicaciones
> ficticias (DOI `10.0000/sim-*`) para que el servicio funcione sin API ni índice. La ingesta de PDF
> reales de acceso abierto, la recuperación con Chroma y la generación con Gemini llegan en los hitos
> H1 y H3; la API no cambia.

## Instalación

Requiere Python 3.10 o superior. Todos los comandos se ejecutan desde la raíz del repositorio.

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Arrancar el servicio

```bash
uvicorn servicio.main:app --reload
```

La documentación interactiva queda en http://127.0.0.1:8000/docs.

| Endpoint | Qué hace |
|---|---|
| `GET /salud` | Comprueba que el servicio está arriba. |
| `POST /consultas` | Recibe `{"pregunta": "..."}` (3 a 500 caracteres) y devuelve `respuesta` con citas `[n]` y `fuentes` con título, DOI y página. |
| `GET /publicaciones/{doi}/ficha` | Ficha estructurada de una publicación; 404 si el DOI no está indexado y 422 si no tiene formato de DOI. |

Todos los errores tienen la misma forma: `{"codigo": ..., "mensaje": ..., "campos": [...]}`.

```bash
curl -s -X POST http://127.0.0.1:8000/consultas -H "Content-Type: application/json" \
     -d '{"pregunta": "¿Qué genes se usan para identificar pv. syringae por PCR?"}'
curl -s http://127.0.0.1:8000/publicaciones/10.0000/sim-001/ficha
```

## Pruebas

```bash
python verificar_servicio.py        # criterios de aceptación de la ficha (sin servidor)
python -m pytest -q                 # tabla de casos válidos e inválidos (casos.py), desde dentro
python cliente_externo.py           # la misma tabla contra el servicio en marcha
python registrar_pruebas.py         # comprueba la cobertura y escribe docs/registro_pruebas.md
```

`cliente_externo.py` y `registrar_pruebas.py` necesitan el servicio arrancado en otra terminal;
para otro puerto, pasa la dirección: `python cliente_externo.py http://127.0.0.1:8001`.
