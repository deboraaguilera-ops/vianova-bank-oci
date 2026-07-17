# NOVA — VíaNova Bank en OCI

Chatbot RAG académico para consultar la documentación ficticia de VíaNova Bank.

## Tecnologías

- Python
- Gradio
- Gemini API
- FAISS
- Sentence Transformers
- Docker
- Oracle Cloud Infrastructure Compute

## Estructura

```text
vianova-bank-oci/
├── app.py
├── data/
│   └── Documentacion_ViaNova_Bank.pdf
├── notebooks/
│   └── ViaNova_Bank_Alura_Agente_Colab.ipynb
├── scripts/
│   └── deploy.sh
├── .env.example
├── .gitignore
├── .dockerignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── GITHUB.md
├── GUIA_OCI.md
├── MIGRACION_COLAB_OCI.md
└── README.md
```

## Ejecución local con Docker

```bash
cp .env.example .env
nano .env
docker compose up -d --build
```

Abrir:

```text
http://localhost:7860
```

## Variables sensibles

La API key se configura solamente en `.env`:

```env
GEMINI_API_KEY=tu_clave_real
```

`.env` está excluido mediante `.gitignore` y nunca debe subirse a GitHub.

## OCI

Consulta `GUIA_OCI.md` para el despliegue y `GITHUB.md` para publicar el repositorio.

## Comandos útiles

```bash
docker compose ps
docker compose logs -f
docker compose restart
docker compose down
docker compose up -d --build
```

## Versionado inicial

```bash
git init
git add .
git commit -m "feat: crear agente RAG de ViaNova Bank para OCI"
git branch -M main
git remote add origin URL_DEL_REPOSITORIO
git push -u origin main
```

## Uso académico

VíaNova Bank es una fintech ficticia. El proyecto no procesa cuentas ni datos financieros reales.
