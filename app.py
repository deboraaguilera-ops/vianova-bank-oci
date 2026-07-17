from __future__ import annotations

import logging
import os
import random
import time
from functools import lru_cache
from pathlib import Path
from typing import Any

import gradio as gr
from google import genai
from google.genai.errors import ClientError, ServerError
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO"),
    format="%(asctime)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger("vianova")

BASE_DIR = Path(__file__).resolve().parent
PDF_PATH = Path(
    os.getenv(
        "PDF_PATH",
        str(BASE_DIR / "data" / "Documentacion_ViaNova_Bank.pdf"),
    )
)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash").strip()
GEMINI_FALLBACK_MODELS = [
    model.strip()
    for model in os.getenv(
        "GEMINI_FALLBACK_MODELS",
        "gemini-3.1-flash-lite,gemini-2.5-flash-lite",
    ).split(",")
    if model.strip()
]

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
)
TOP_K = int(os.getenv("TOP_K", "5"))
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "900"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "150"))

if not GEMINI_API_KEY:
    raise RuntimeError(
        "Falta GEMINI_API_KEY. Configúrala como variable de entorno "
        "o dentro del archivo .env usado por Docker Compose."
    )

if not PDF_PATH.exists():
    raise FileNotFoundError(f"No se encontró el PDF: {PDF_PATH}")

client = genai.Client(api_key=GEMINI_API_KEY)


def formatear_historial(history: Any, max_mensajes: int = 6) -> str:
    """Convierte el historial reciente de Gradio en texto."""
    if not history:
        return "Sin conversación anterior."

    lineas: list[str] = []

    if isinstance(history, list) and history and isinstance(history[0], dict):
        for mensaje in history[-max_mensajes:]:
            rol = mensaje.get("role", "")
            contenido = mensaje.get("content", "")
            if not isinstance(contenido, str):
                continue
            nombre_rol = "Usuario" if rol == "user" else "Asistente"
            lineas.append(f"{nombre_rol}: {contenido}")
    elif isinstance(history, list):
        for par in history[-max_mensajes:]:
            if not isinstance(par, (list, tuple)) or len(par) != 2:
                continue
            usuario, asistente = par
            if usuario:
                lineas.append(f"Usuario: {usuario}")
            if asistente:
                lineas.append(f"Asistente: {asistente}")

    return "\n".join(lineas) if lineas else "Sin conversación anterior."


@lru_cache(maxsize=1)
def crear_recuperador():
    """Carga el PDF, genera fragmentos y construye el índice FAISS."""
    logger.info("Cargando documentación desde %s", PDF_PATH)
    loader = PyPDFLoader(str(PDF_PATH))
    paginas = loader.load()

    if not paginas:
        raise ValueError("No se pudo extraer texto del PDF.")

    for indice, pagina in enumerate(paginas, start=1):
        pagina.metadata["page_number"] = indice
        pagina.metadata["source"] = PDF_PATH.name

    divisor = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""],
    )
    fragmentos = divisor.split_documents(paginas)

    logger.info(
        "Documento preparado: %s páginas y %s fragmentos",
        len(paginas),
        len(fragmentos),
    )

    modelo_embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )

    base_vectorial = FAISS.from_documents(
        documents=fragmentos,
        embedding=modelo_embeddings,
    )

    return base_vectorial.as_retriever(search_kwargs={"k": TOP_K})


def generar_con_reintentos(prompt: str, intentos_por_modelo: int = 3):
    """Reintenta errores temporales y cambia de modelo cuando corresponde."""
    modelos = list(dict.fromkeys([GEMINI_MODEL, *GEMINI_FALLBACK_MODELS]))
    ultimo_error: Exception | None = None

    for modelo in modelos:
        for intento in range(intentos_por_modelo):
            try:
                respuesta = client.models.generate_content(
                    model=modelo,
                    contents=prompt,
                )
                return respuesta, modelo
            except ServerError as error:
                ultimo_error = error
                logger.warning("Error temporal de Gemini con %s: %s", modelo, error)
            except ClientError as error:
                ultimo_error = error
                codigo = getattr(error, "code", None)
                if codigo != 429:
                    raise
                logger.warning("Límite temporal de Gemini con %s: %s", modelo, error)

            if intento < intentos_por_modelo - 1:
                espera = (2**intento) + random.uniform(0.2, 1.0)
                time.sleep(espera)

        logger.warning("Probando modelo alternativo después de %s", modelo)

    raise RuntimeError(
        "Gemini no respondió después de varios reintentos."
    ) from ultimo_error


def responder_vianova(pregunta: str, history: Any = None) -> str:
    """Ejecuta el flujo RAG y devuelve una respuesta fundamentada."""
    pregunta = (pregunta or "").strip()

    if not pregunta:
        return "Escribí una pregunta sobre la documentación de VíaNova Bank."

    recuperador = crear_recuperador()
    documentos = recuperador.invoke(pregunta)

    bloques_contexto: list[str] = []
    paginas_usadas: list[str] = []

    for documento in documentos:
        pagina = documento.metadata.get("page_number", "?")
        paginas_usadas.append(str(pagina))
        bloques_contexto.append(f"[Página {pagina}]\n{documento.page_content}")

    contexto = "\n\n---\n\n".join(bloques_contexto)
    historial = formatear_historial(history)
    paginas_ordenadas = sorted(
        set(paginas_usadas),
        key=lambda valor: int(valor) if valor.isdigit() else 9999,
    )

    prompt = f"""
Sos NOVA, el asistente virtual de la fintech bancaria ficticia VíaNova Bank.

REGLAS OBLIGATORIAS:
- Respondé en español claro, profesional y amable.
- Utilizá solamente la información del CONTEXTO DOCUMENTAL.
- No inventes tarifas, límites, teléfonos, correos, leyes ni procedimientos.
- Si la respuesta no aparece en el contexto, respondé:
  "No encontré esa información en la documentación disponible de VíaNova Bank."
- Cuando corresponda, mencioná montos, plazos y condiciones exactas.
- No solicites contraseñas, PIN, códigos de verificación ni números completos de tarjeta.
- No afirmes que realizaste bloqueos, transferencias, devoluciones o cambios de datos.
- En casos de fraude, priorizá el bloqueo preventivo y el contacto con el canal de emergencias.
- Finalizá con una línea breve que indique las páginas utilizadas.
- No afirmes que VíaNova Bank es una entidad real; es un caso académico ficticio.

HISTORIAL RECIENTE:
{historial}

CONTEXTO DOCUMENTAL:
{contexto}

PREGUNTA ACTUAL:
{pregunta}

Redactá ahora la respuesta:
""".strip()

    try:
        resultado, modelo_usado = generar_con_reintentos(prompt)
        respuesta = (resultado.text or "").strip()
        logger.info("Consulta respondida con %s", modelo_usado)
    except Exception as error:
        logger.exception("No se pudo consultar Gemini")
        return (
            "No pude consultar el modelo de Gemini en este momento. "
            f"Detalle técnico: {type(error).__name__}: {error}"
        )

    if not respuesta:
        respuesta = (
            "No encontré esa información en la documentación disponible "
            "de VíaNova Bank."
        )

    if "página" not in respuesta.lower():
        respuesta += (
            f"\n\n**Fuentes consultadas:** páginas "
            f"{', '.join(paginas_ordenadas)}."
        )

    return respuesta


ejemplos = [
    "¿La cuenta tiene costo mensual?",
    "¿Cuánto puedo transferir por día?",
    "¿Qué hago si detecto una compra desconocida?",
    "¿Cuál es el límite diario de compras con tarjeta?",
    "¿Cuánto cuesta retirar dinero en otro cajero?",
    "¿Puedo cancelar una transferencia confirmada?",
]

demo = gr.ChatInterface(
    fn=responder_vianova,
    title="NOVA — Asistente de VíaNova Bank",
    description=(
        "Consultá las políticas, límites, tarifas, seguridad y procedimientos "
        "de la fintech bancaria ficticia VíaNova Bank."
    ),
    examples=ejemplos,
)

if __name__ == "__main__":
    demo.launch(
        server_name=os.getenv("GRADIO_SERVER_NAME", "0.0.0.0"),
        server_port=int(os.getenv("GRADIO_SERVER_PORT", "7860")),
        share=False,
        show_error=True,
    )
