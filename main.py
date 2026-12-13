# main.py
# Chatbot del ITLA (Instituto Tecnologico de Las Americas)
# Core del chatbot. Las preguntas y respuestas estan en knowledge_base.py

import re
import random
from knowledge_base import knowledge_base


def get_response(user_input):
    split_message = re.split(r"\s+|[,:;.?!\-_]\s*", user_input.lower().strip())
    split_message = [word for word in split_message if word]
    response = check_all_messages(split_message)
    return response


def message_probability(user_message, recognized_words, single_response=False, required_words=[]):
    message_certainty = 0
    has_required_words = True

    for word in user_message:
        if word in recognized_words:
            message_certainty += 1

    percentage = float(message_certainty) / float(len(recognized_words))

    for word in required_words:
        if word not in user_message:
            has_required_words = False
            break

    if has_required_words or single_response:
        return int(percentage * 100)
    else:
        return 0


def check_all_messages(message):
    highest_prob = {}

    def response(bot_response, list_of_words, single_response=False, required_words=[]):
        nonlocal highest_prob
        score = message_probability(message, list_of_words, single_response, required_words)
        # Keep the highest score when multiple intents share the same answer
        if bot_response not in highest_prob or score > highest_prob[bot_response]:
            highest_prob[bot_response] = score

    for item in knowledge_base:
        response(
            item["answer"],
            item["keywords"],
            single_response=item.get("single_response", False),
            required_words=item.get("required", []),
        )

    best_match = max(highest_prob, key=highest_prob.get)
    return unknown() if highest_prob[best_match] < 1 else best_match


def unknown():
    responses = [
        "No estoy seguro de lo que quieres decir. Puedes preguntarme sobre el ITLA (ubicacion, carreras, admisiones, etc.).",
        "Puedes decirlo de otra forma? Puedo responder preguntas sobre el ITLA.",
        "No tengo esa informacion. Intenta preguntar sobre admisiones, carreras, contacto o ubicacion del ITLA.",
    ]
    return responses[random.randrange(len(responses))]


if __name__ == "__main__":
    print("Bot ITLA: Hola! Soy el asistente virtual del ITLA. Escribe 'salir' para terminar.")
    while True:
        user_text = input("Tu: ")
        if user_text.lower().strip() in ["salir", "exit", "quit"]:
            print("Bot ITLA: Gracias por comunicarte con el asistente del ITLA. Hasta luego!")
            break
        print("Bot ITLA: " + get_response(user_text))
