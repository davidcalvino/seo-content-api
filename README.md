# SEO Content API

API desarrollada con FastAPI y Azure OpenAI SDK para la generación automática de contenidos orientados al SEO.

## Instalación

1. Crear un entorno virtual e instalar las dependencias:
   ```bash
   python -m venv venv
   source venv/bin/activate  # En Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Configurar variables de entorno:
   Copia el archivo `.env.example` a un nuevo archivo `.env` y rellena con tus credenciales de Azure OpenAI.
   ```bash
   cp .env.example .env
   ```

## Ejecución

Lanza la API utilizando Uvicorn (desde el directorio raíz del proyecto \`seo-content-api\`):

```bash
uvicorn app.main:app --reload
```

## Endpoints y Pruebas

Puedes explorar y probar interactivamente todos los endpoints generados desde la página de Swagger UI provista automáticamente por FastAPI:

Accede a [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
