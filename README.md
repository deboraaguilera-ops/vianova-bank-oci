# NOVA — VíaNova Bank en OCI

Chatbot RAG académico para consultar la documentación ficticia de VíaNova Bank.

## Tecnologías

* Python
* Gradio
* Gemini API
* FAISS
* Sentence Transformers
* Docker
* Oracle Cloud Infrastructure Compute

## Arquitectura

```text
vianova-bank-oci/
├── app.py
├── data/
│   └── Documentacion\\\\\\\_ViaNova\\\\\\\_Bank.pdf
├── notebooks/
│   └── ViaNova\\\\\\\_Bank\\\\\\\_Alura\\\\\\\_Agente\\\\\\\_Colab.ipynb
├── scripts/
│   └── deploy.sh
├── .env.example
├── .gitignore
├── .dockerignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── GITHUB.md
├── GUIA\\\\\\\_OCI.md
├── MIGRACION\\\\\\\_COLAB\\\\\\\_OCI.md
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
GEMINI\\\\\\\_API\\\\\\\_KEY=tu\\\\\\\_clave\\\\\\\_real
```

`.env` está excluido mediante `.gitignore` y nunca debe subirse a GitHub.

## OCI

Consulta `GUIA\\\\\\\_OCI.md` para el despliegue y `GITHUB.md` para publicar el repositorio.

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
git remote add origin URL\\\\\\\_DEL\\\\\\\_REPOSITORIO
git push -u origin main
```

## Uso académico

VíaNova Bank es una fintech ficticia. El proyecto no procesa cuentas ni datos financieros reales.

## Preguntas que el agente puede responder:

¿Abrir una cuenta tiene costo?

¿Cuánto puedo transferir por día?

¿Qué hago si perdí mi tarjeta?

¿Puedo cancelar una transferencia?

¿Por qué mi transferencia está pendiente?

¿Cómo recupero mi contraseña?

¿Puedo pagar un crédito antes de tiempo?

¿VíaNova pide códigos por teléfono?

¿Qué hago con una compra desconocida?

¿Cuánto tarda la verificación de identidad?

¿Las metas de ahorro generan intereses?

¿Cuánto cuesta extraer en otro cajero?

## Respuestas que el agente puede generar:

No. La apertura y el mantenimiento mensual de la cuenta digital son gratuitos.

Hasta G. 15.000.000 por día, con un máximo de G. 5.000.000 por operación.

Bloquéala inmediatamente desde la aplicación y solicita una reposición. La reposición por pérdida o

robo cuesta G. 35.000.

Una transferencia confirmada no puede cancelarse automáticamente. Debes contactar soporte

cuanto antes para solicitar una gestión de recuperación.

Puede existir una revisión de seguridad o una demora de la entidad receptora. No repitas la

operación y espera hasta 24 horas hábiles antes de abrir un reclamo.

Utiliza la opción "Olvidé mi contraseña" y valida tu teléfono o correo registrado.

Sí. El pago anticipado no tiene comisión.

No. VíaNova nunca pide contraseñas, PIN ni códigos de verificación por llamada, chat o correo.

Bloquea la tarjeta, cambia tu contraseña si sospechas acceso no autorizado y reporta la compra

desde la aplicación.

Puede ser inmediata o requerir una revisión manual de hasta 48 horas hábiles.

No en la versión académica de VíaNova.

La comisión ficticia es de G. 12.000 por operación, sin contar posibles cargos informados por el

operador del cajero.

## Link del proyecto y evidencias:

Actualmente el proyecto se encuentra deployado y funcionando en producción.

http://148.116.106.122:7860/

<img width="1912" height="717" alt="image" src="https://github.com/user-attachments/assets/2aab079c-d888-439f-b1ed-0311016575e1" />

<img width="1919" height="902" alt="image" src="https://github.com/user-attachments/assets/c9e6ba16-47d0-4d5d-b468-c010107d663c" />

<img width="1916" height="901" alt="image" src="https://github.com/user-attachments/assets/7a1440bf-fe7d-4efd-9668-764fedf25369" />

<img width="1919" height="894" alt="image" src="https://github.com/user-attachments/assets/0a1d27d3-40d4-41ba-a96d-d5c35006349f" />


Badge: [![CI de Prueba](https://github.com/deboraaguilera-ops/vianova-bank-oci/actions/workflows/main.yml/badge.svg)](https://github.com/deboraaguilera-ops/vianova-bank-oci/actions/workflows/main.yml)

