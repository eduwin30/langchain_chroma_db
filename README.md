# Asistente Virtual de Librería (RAG + LangChain + Chroma + Gemini)

Este proyecto implementa un asistente virtual para una librería, capaz de recomendar productos, gestionar un carrito de compras y mantener memoria de las interacciones del usuario. Utiliza RAG, LangChain, ChromaDB y Gemini.

## Requisitos previos

- Python 3.9 o superior
- pip (gestor de paquetes de Python)
- (Opcional) virtualenv para entornos virtuales

## Instalación y configuración

1. **Clona el repositorio y entra al directorio del proyecto:**
   ```bash
   git clone <URL_DEL_REPO>
   cd <NOMBRE_DEL_REPO>
   ```

2. **Crea y activa un entorno virtual (recomendado):**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instala las dependencias:**
   ```bash
   pip install -r agentic_rag_libreria/requirements.txt
   ```

4. **Configura las variables de entorno:**
   - Crea un archivo `.env` en `agentic_rag_libreria/` con tu clave de API de Google Gemini:
     ```
     GOOGLE_API_KEY=tu_clave_api
     ```

5. **Ejecuta el asistente virtual:**
   ```bash
   python agentic_rag_libreria/main.py
   ```
