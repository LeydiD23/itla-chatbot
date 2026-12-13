# knowledge_base.py
# Preguntas y respuestas del chatbot del ITLA (Instituto Tecnologico de Las Americas)
# Cada entrada contiene: palabras clave/reconocidas, variantes comunes y la respuesta.

knowledge_base = [
    {
        "tag": "saludo",
        "keywords": ["hola", "klk", "saludos", "buenas", "hey", "hello"],
        "required": [],
        "single_response": True,
        "answer": "Hola! Soy el asistente virtual del ITLA (Instituto Tecnologico de Las Americas). En que puedo ayudarte?"
    },
    {
        "tag": "que_es_itla",
        "keywords": ["que", "es", "itla", "instituto", "tecnologico", "americas", "sobre", "conocer", "significa", "informacion"],
        "required": ["itla"],
        "single_response": False,
        "answer": "El ITLA (Instituto Tecnologico de Las Americas) es una institucion tecnica superior especializada en educacion tecnologica en la Republica Dominicana, fundada en el ano 2000."
    },
    {
        "tag": "que_es_itla_nombre",
        "keywords": ["que", "es", "instituto", "tecnologico", "las", "americas", "sobre", "conocer", "significa", "informacion"],
        "required": ["instituto", "tecnologico"],
        "single_response": False,
        "answer": "El ITLA (Instituto Tecnologico de Las Americas) es una institucion tecnica superior especializada en educacion tecnologica en la Republica Dominicana, fundada en el ano 2000."
    },
    {
        "tag": "ubicacion",
        "keywords": ["donde", "queda", "ubicado", "ubicacion", "direccion", "localizacion", "encuentra", "lugar", "sede", "campus"],
        "required": [],
        "single_response": True,
        "answer": "El ITLA esta ubicado en Autopista Las Americas, km. 27, Parque Cibernetico de Santo Domingo (PCSD), La Caleta, Boca Chica, Republica Dominicana."
    },
    {
        "tag": "carreras",
        "keywords": ["carreras", "carrera", "programas", "tecnologias", "estudiar", "ofrecen", "imparten", "disponibles", "tecnologos", "cursos", "materias"],
        "required": [],
        "single_response": True,
        "answer": "El ITLA ofrece carreras tecnologicas como Desarrollo de Software, Redes de la Informacion, Multimedia, Mecatronica, Seguridad Informatica, Inteligencia Artificial, Manufactura Automatizada, entre otras. Para ver la lista actualizada visita https://itla.edu.do"
    },
    {
        "tag": "admisiones",
        "keywords": ["admisiones", "admision", "inscripcion", "inscribirme", "inscribir", "inscribo", "aplicar", "ingresar", "entrar", "admitido", "proceso"],
        "required": [],
        "single_response": True,
        "answer": "El proceso de admision del ITLA incluye completar la solicitud en linea, realizar el examen de admision (PAI) y cumplir con los requisitos de la convocatoria vigente. Revisa las fechas en https://itla.edu.do/admisiones"
    },
    {
        "tag": "requisitos",
        "keywords": ["requisitos", "requisito", "documentos", "necesito", "papeles", "exigencias", "pedir", "llevar"],
        "required": [],
        "single_response": True,
        "answer": "Los requisitos generales de admision suelen incluir: acta de nacimiento, copia de cedula, record de notas del bachillerato, certificado de bachiller, fotos 2x2 y completar el formulario de admision. Confirma los detalles en https://itla.edu.do/admisiones"
    },
    {
        "tag": "costos",
        "keywords": ["costo", "costos", "precio", "cuanto", "cuesta", "pagar", "pago", "colegiatura", "matricula", "creditos", "mensualidad"],
        "required": [],
        "single_response": True,
        "answer": "El ITLA es una institucion publica con costos muy accesibles. Se paga un monto por credito segun la convocatoria. Para los montos actualizados consulta https://itla.edu.do o el departamento de admisiones."
    },
    {
        "tag": "horario",
        "keywords": ["horario", "horarios", "hora", "abren", "cierran", "atienden", "tanda", "manana", "noche", "sabado", "laboran"],
        "required": [],
        "single_response": True,
        "answer": "El ITLA ofrece docencia en distintas tandas (matutina, vespertina y nocturna, segun la carrera). El horario de oficinas administrativas es generalmente de lunes a viernes en horario laboral. Verifica horarios especificos en https://itla.edu.do"
    },
    {
        "tag": "contacto",
        "keywords": ["contacto", "telefono", "correo", "email", "comunicarme", "llamar", "whatsapp", "numero", "redes", "comunicarse"],
        "required": [],
        "single_response": True,
        "answer": "Puedes contactar al ITLA por el telefono (809) 738-4852, por correo a info@itla.edu.do, o a traves de su sitio web https://itla.edu.do y sus redes sociales oficiales."
    },
    {
        "tag": "becas",
        "keywords": ["beca", "becas", "ayuda", "financiera", "economica", "descuento", "gratis", "mescyt"],
        "required": [],
        "single_response": True,
        "answer": "El ITLA participa en programas de becas y financiamiento para estudiantes que califican (como becas del MESCyT y otros programas). Para informacion y requisitos visita el departamento de servicios estudiantiles o https://itla.edu.do"
    },
    {
        "tag": "modalidad",
        "keywords": ["modalidad", "virtual", "presencial", "online", "linea", "distancia", "hibrida", "hibrido", "clases", "remota"],
        "required": [],
        "single_response": True,
        "answer": "El ITLA imparte clases principalmente en modalidad presencial en su campus de La Caleta, aunque algunas asignaturas o programas pueden ofrecerse en modalidad virtual o hibrida segun la planificacion academica."
    },
    {
        "tag": "despedida",
        "keywords": ["adios", "bye", "hasta", "luego", "chao", "nos", "vemos", "gracias", "salir"],
        "required": [],
        "single_response": True,
        "answer": "Gracias por comunicarte con el asistente del ITLA. Hasta luego!"
    },
]
