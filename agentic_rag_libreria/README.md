# Asistente Conversacional RAG para Librería (LangChain + Chroma + Gemini + Ollama)

Este proyecto implementa un asistente conversacional para una librería (papelería) usando RAG (Retrieval-Augmented Generation) con LangChain, ChromaDB, Gemini (Google Generative AI) y embeddings locales gratuitos con Ollama. El asistente responde preguntas sobre productos como cuadernos, lapiceros, plumones, témperas, etc., manteniendo el contexto de la conversación y guardando el historial en disco.

---

## Requisitos Previos

- **Python 3.9+**
- **Ollama** (para embeddings locales y gratuitos)
- **Cuenta de Gemini** (Google Generative AI, solo para el LLM)
- **API Key de Gemini** (obtenla en https://aistudio.google.com/app/apikey)

---

## Instalación de Ollama y Modelo de Embeddings

1. **Instala Ollama** siguiendo las instrucciones oficiales: https://ollama.com/download

2. **Descarga el modelo de embeddings gratuito** (nomic-embed-text):

   ```bash
   ollama pull nomic-embed-text
   ```

   > Este modelo se usará localmente para generar los embeddings, sin costo ni límite de uso.

---

## Creación y Activación de Entorno Virtual

Se recomienda usar un entorno virtual para aislar las dependencias:

```bash
# Crear el entorno virtual
python3 -m venv venv

# Activar el entorno virtual
# En macOS/Linux:
source venv/bin/activate
# En Windows:
venv\Scripts\activate
```

---

## Instalación de Dependencias

Instala las dependencias usando pip (si pip no está en el PATH, usa python -m pip):

```bash
pip install -r requirements.txt
# o
python -m pip install -r requirements.txt
```

> **Nota:** Si ves un warning sobre la deprecación de `OllamaEmbeddings`, puedes ignorarlo por ahora. Para máxima compatibilidad futura, instala el paquete recomendado:
>
> ```bash
> pip install -U langchain-ollama
> ```
> Y cambia el import en `rag.py` a:
> ```python
> from langchain_ollama import OllamaEmbeddings
> ```

---

## Configuración del archivo .env

Edita el archivo `.env` y coloca tu API key de Gemini:

```
GOOGLE_API_KEY=tu_api_key_de_gemini_aqui
```

---

## Ejecución del Asistente

Asegúrate de que Ollama esté corriendo (normalmente se inicia automáticamente al usar `ollama pull` o puedes correr `ollama serve`).

Ejecuta el asistente desde la terminal:

```bash
python main.py
```

Interactúa con el asistente haciendo preguntas sobre productos, precios, categorías, etc. Escribe `salir` para terminar la conversación.

---

## Estructura del Proyecto

```
agentic_rag_libreria/
│
├── main.py                # Punto de entrada, orquesta la interacción conversacional
├── rag.py                 # Lógica de embeddings (Ollama), vectorstore y LLM Gemini
├── products.py            # Datos simulados de productos de librería
├── memory.py              # Manejo de historial de mensajes con FileChatMessageHistory
├── utils.py               # Carga de variables de entorno desde .env
├── requirements.txt       # Dependencias necesarias
├── .env                   # Configuración de la API key de Gemini
├── README.md              # Este archivo
└── chroma_db/             # Carpeta generada automáticamente para la base vectorial
```

---

## Ejemplo de preguntas

- ¿Cuánto cuesta un cuaderno?
- ¿Tienen plumones de colores?
- ¿Qué productos hay para pintar?
- ¿Cuáles son los precios de los lapiceros?
- ¿Tienen tijeras para niños?

---

**Notas:**
- Puedes modificar o ampliar la lista de productos en el archivo `products.py` para simular otros escenarios.
- Los embeddings son 100% locales y gratuitos gracias a Ollama.
- El LLM Gemini funciona en el tier free, pero requiere API key.
- Si tienes problemas con embeddings, asegúrate de que Ollama esté corriendo y el modelo "nomic-embed-text" esté descargado.
