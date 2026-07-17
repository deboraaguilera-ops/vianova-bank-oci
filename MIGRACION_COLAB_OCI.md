# Migración desde Google Colab hacia OCI

El notebook de Colab se conserva en `notebooks/` como evidencia del desarrollo.

La aplicación de OCI no ejecuta el notebook. Utiliza `app.py`, que contiene el mismo flujo:

```text
PDF → fragmentación → embeddings → FAISS → contexto → Gemini → Gradio
```

## Cambios realizados

| Google Colab | OCI |
|---|---|
| API key en Colab Secrets | API key en `.env` |
| PDF cargado manualmente | PDF incluido en `data/` |
| `demo.launch(share=True)` | Gradio en `0.0.0.0:7860` |
| Sesión temporal | Contenedor con reinicio automático |
| Instalación en cada sesión | Imagen Docker reproducible |
| Enlace `gradio.live` | IP pública o dominio de OCI |

## Archivo de entrada

```text
app.py
```

## Puerto

```text
7860
```

## Variable obligatoria

```env
GEMINI_API_KEY=tu_clave
```

## Inicio

```bash
docker compose up -d --build
```
