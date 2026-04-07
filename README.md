📥 Descargador de Videos de Instagram con Docker
📌 Descripción

Este proyecto consiste en una aplicación web desarrollada con Flask que permite descargar videos desde Instagram mediante el uso de la librería yt-dlp.

La aplicación ha sido containerizada con Docker, lo que permite ejecutarla de manera sencilla y consistente en cualquier entorno sin necesidad de instalar dependencias manualmente.

🚀 Tecnologías utilizadas
Python 3.11
Flask
yt-dlp
Docker
📁 Estructura del proyecto
practica_01/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── Dockerfile.optimizado
├── Dockerfile.multistage
├── .dockerignore
└── README.md
⚙️ Instrucciones de uso
1️⃣ Clonar el repositorio
git clone <URL_DEL_REPOSITORIO>
cd practica_01
2️⃣ Construir la imagen Docker
docker build -t insta-downloader:v1 .
3️⃣ Ejecutar el contenedor
docker run -d -p 5000:5000 --name insta-app insta-downloader:v1
4️⃣ Acceder a la aplicación

Abrir el navegador y dirigirse a:

http://localhost:5000
📥 Uso de la aplicación
Copiar el enlace de un video de Instagram
Pegar el enlace en el campo de entrada
Hacer clic en el botón Descargar
El archivo se descargará automáticamente en el navegador




Dockerfiles incluidos
🔹 Dockerfile (Básico)
Usa imagen python:3.11-slim
Instala dependencias
Ejecuta la aplicación
🔹 Dockerfile.optimizado
Usa imagen python:3.11-alpine
Reduce tamaño de la imagen
Mejora seguridad (usuario no root)
🔹 Dockerfile.multistage
Usa multi-stage build
Separa fase de construcción y ejecución
Reduce significativamente el tamaño final