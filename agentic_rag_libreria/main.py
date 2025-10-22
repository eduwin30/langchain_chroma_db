from rag import build_vectorstore, get_llm
from memory import get_message_history
from utils import load_env
from langchain_classic.chains import ConversationalRetrievalChain
from langchain_core.runnables.history import RunnableWithMessageHistory
from products import get_all_products

import os
import json
from colorama import init, Fore, Style

init(autoreset=True)

def cargar_carrito(carrito_file):
    if os.path.exists(carrito_file):
        with open(carrito_file, "r") as f:
            return json.load(f)
    return []

def guardar_carrito(carrito_file, carrito):
    with open(carrito_file, "w") as f:
        json.dump(carrito, f, indent=2)

def mostrar_carrito(carrito):
    if not carrito:
        print(Fore.RED + "Asistente: Tu carrito está vacío.")
        return
    print(Fore.CYAN + "Asistente: Estos son los productos en tu carrito:")
    for idx, prod in enumerate(carrito, 1):
        print(Fore.GREEN + f"{idx}. {prod['nombre']} ({prod['marca']}) | S/ {prod['precio']}")

def es_consulta_carrito(pregunta):
    consulta = pregunta.lower()
    keywords = [
        "carrito", "productos en mi carrito", "qué tengo en mi carrito",
        "que productos tengo en mi carrito", "ver carrito", "mostrar carrito"
    ]
    return any(k in consulta for k in keywords)

def buscar_productos(pregunta, productos):
    palabras = [p for p in pregunta.lower().split() if len(p) > 2]
    coincidencias = []
    for prod in productos:
        texto = f"{prod['nombre']} {prod['marca']} {prod['categoria']}".lower()
        if any(pal in texto for pal in palabras):
            coincidencias.append(prod)
    return coincidencias

def mostrar_lista_productos(productos):
    if not productos:
        print(Fore.RED + "Asistente: No se encontraron productos que coincidan con tu búsqueda.")
        return
    print(Fore.CYAN + "Asistente: Estos son los productos que coinciden con tu búsqueda:")
    for idx, prod in enumerate(productos, 1):
        print(Fore.GREEN + f"{idx}. {prod['nombre']} ({prod['marca']}) | S/ {prod['precio']} | Stock: {prod['stock']}")

def seleccionar_producto(productos):
    while True:
        seleccion = input(Fore.YELLOW + "Asistente: Indica el número del producto que deseas agregar al carrito (o escribe 'cancelar' para omitir): ")
        if seleccion.lower() == "cancelar":
            return None
        if seleccion.isdigit():
            idx = int(seleccion)
            if 1 <= idx <= len(productos):
                return productos[idx - 1]
        print(Fore.RED + "Asistente: Selección inválida. Por favor, ingresa un número válido o 'cancelar'.")

def main():
    api_key = load_env()
    if not api_key:
        print(Fore.RED + "Por favor, configura tu GOOGLE_API_KEY en el archivo .env.")
        return

    print(Fore.CYAN + Style.BRIGHT + "Asistente de Librería (RAG + LangChain + Chroma + Gemini)")
    print(Fore.CYAN + "Puedes preguntar por productos, precios, categorías, carrito, etc. Escribe 'salir' para terminar.\n")

    nombre = input(Fore.YELLOW + "¿Cuál es tu nombre? ")
    session_id = nombre.strip().lower().replace(" ", "_")
    history_file = f"chat_history_{session_id}.json"
    carrito_file = f"carrito_{session_id}.json"

    chat_history = []
    if os.path.exists(history_file):
        with open(history_file, "r") as f:
            chat_history = json.load(f)
        print(Fore.CYAN + f"Asistente: ¡Bienvenido de nuevo, {nombre}!")
    else:
        print(Fore.CYAN + f"Asistente: ¡Hola, {nombre}! Soy tu asistente virtual de librería. ¿Qué producto necesitas o en qué puedo ayudarte?")

    carrito = cargar_carrito(carrito_file)
    if carrito:
        print(Fore.CYAN + "Asistente: Estos son los productos que tienes en tu carrito de compras de la sesión anterior:")
        mostrar_carrito(carrito)

    productos = get_all_products()

    vectordb = build_vectorstore()
    retriever = vectordb.as_retriever(search_kwargs={"k": 3})
    llm = get_llm()

    qa_chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=retriever,
        return_source_documents=True
    )

    runnable = RunnableWithMessageHistory(
        qa_chain,
        get_message_history,
        input_messages_key="question",
        history_messages_key="chat_history"
    )

    while True:
        pregunta = input(Fore.YELLOW + "Cliente: ")
        if pregunta.lower() in ["salir", "exit", "quit"]:
            print(Fore.CYAN + "Asistente: ¡Hasta luego!")
            break

        # Interceptar consulta sobre el carrito
        if es_consulta_carrito(pregunta):
            mostrar_carrito(carrito)
            continue

        coincidencias = buscar_productos(pregunta, productos)
        if coincidencias:
            if len(coincidencias) > 1:
                mostrar_lista_productos(coincidencias)
                print(Fore.YELLOW + "Asistente: ¿Cuál de estos productos deseas agregar al carrito?")
                seleccionado = seleccionar_producto(coincidencias)
                if seleccionado:
                    carrito.append(seleccionado)
                    guardar_carrito(carrito_file, carrito)
                    print(Fore.GREEN + f"Asistente: '{seleccionado['nombre']}' de marca '{seleccionado['marca']}' ha sido agregado al carrito.")
                    continue
            else:
                prod = coincidencias[0]
                print(Fore.GREEN + f"Asistente: Se encontró el producto '{prod['nombre']}' de marca '{prod['marca']}' | S/ {prod['precio']} | Stock: {prod['stock']}")
                agregar = input(Fore.YELLOW + "Asistente: ¿Deseas agregar este producto al carrito? (sí/no): ").strip().lower()
                if agregar == "sí":
                    carrito.append(prod)
                    guardar_carrito(carrito_file, carrito)
                    print(Fore.GREEN + f"Asistente: '{prod['nombre']}' de marca '{prod['marca']}' ha sido agregado al carrito.")
                continue

        result = runnable.invoke(
            {"question": pregunta, "chat_history": chat_history},
            config={"session_id": session_id}
        )
        respuesta = result.get("output", result.get("answer", "No se pudo obtener respuesta."))
        print(Fore.CYAN + f"Asistente: {respuesta}\n")
        chat_history = result.get("chat_history", chat_history)
        with open(history_file, "w") as f:
            json.dump(chat_history, f, indent=2)

if __name__ == "__main__":
    main()
