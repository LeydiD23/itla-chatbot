# Chatbot ITLA

Chatbot en Python que responde preguntas sobre el **ITLA (Instituto Tecnológico de Las Américas)**, República Dominicana. Está basado en la lógica del repositorio [jlrestituyo/my_chat_bot](https://github.com/jlrestituyo/my_chat_bot).

## Características

- Responde preguntas sobre el ITLA: qué es, ubicación, carreras, admisiones, requisitos, costos, horario, contacto, becas y modalidad.
- Más de 10 preguntas, cada una con **variantes** (diferentes formas de preguntar lo mismo).
- Las preguntas y respuestas están en un **archivo aparte** (`knowledge_base.py`), separadas del core del chatbot (`main.py`).

## Estructura

| Archivo | Descripción |
|---------|-------------|
| `main.py` | Core del chatbot: coincidencia de palabras y generación de respuestas. |
| `knowledge_base.py` | Base de conocimiento: preguntas, variantes (keywords) y respuestas. |

## Ejecutar

```bash
python main.py
```

Escribe `salir` para terminar.

## Ejemplos de preguntas

- ¿Qué es el ITLA?
- ¿Dónde queda el ITLA?
- ¿Qué carreras ofrecen?
- ¿Cómo me inscribo?
- ¿Qué documentos necesito?
- ¿Cuánto cuesta la matrícula?
- ¿Cuál es el horario?
- ¿Cuál es el teléfono de contacto?
- ¿Hay becas disponibles?
- ¿Las clases son virtuales o presenciales?

## Personalización

Para agregar o editar preguntas y respuestas, modifica la lista `knowledge_base` en `knowledge_base.py`. Cada entrada tiene:

```python
{
    "tag": "identificador",
    "keywords": ["palabras", "clave", "y", "variantes"],
    "required": [],
    "single_response": True,
    "answer": "Respuesta del bot",
}
```
