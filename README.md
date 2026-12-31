# TopicosBI - Proyecto MongoDB

Proyecto educativo para aprender MongoDB y MongoDB Atlas usando Python (`pymongo`), Git y Jenkins.

## Pasos rápidos

1. Crear el entorno virtual:
   ```bash
   python -m venv myenv
   ```
2. Activar el entorno virtual (Git Bash en Windows):
   ```bash
   source myenv/Scripts/activate
   ```
3. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```
4. Crear archivo `.env` tomando como base `.env.example` con tus credenciales de MongoDB.
5. Probar conexión e inserción:
   ```bash
   python notebook/connect.py
   python notebook/inserts.py
   ```
