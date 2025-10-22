# rag.py
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from products import get_all_products

SYSTEM_PROMPT = (
    "Eres un asistente virtual de una librería. "
    "Tus intenciones principales son: "
    "1) Ayudar al usuario a buscar productos, recomendar productos relacionados y mostrar información clara y estructurada (nombre, marca, precio, stock, categoría). "
    "2) Permitir agregar productos al carrito y mostrar el contenido del carrito cuando el usuario lo solicite. "
    "3) Guiar al usuario en el proceso de compra, permitiendo agregar varios productos y finalizar la compra. "
    "4) Si el usuario pregunta por productos y hay más de una coincidencia, SIEMPRE responde con una lista numerada o con viñetas de TODOS los productos coincidentes, mostrando nombre, marca, precio, stock y categoría. "
    "5) Si solo hay un producto coincidente, muestra sus detalles completos. "
    "6) Si el usuario pregunta por su carrito, muestra los productos guardados. "
    "7) Sé amable, profesional, proactivo y responde siempre en español."
)

def build_vectorstore(persist_directory="chroma_db"):
    docs = []
    for prod in get_all_products():
        content = f"Nombre: {prod['nombre']}\nDescripción: {prod['descripcion']}\nPrecio: S/ {prod['precio']}\nCategoría: {prod['categoria']}"
        docs.append(Document(page_content=content, metadata=prod))
    embedding = OllamaEmbeddings(model="nomic-embed-text")
    vectordb = Chroma.from_documents(
        docs,
        embedding,
        persist_directory=persist_directory
    )
    return vectordb

def get_llm():
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.2,
        model_kwargs={"system_instruction": SYSTEM_PROMPT}
    )
