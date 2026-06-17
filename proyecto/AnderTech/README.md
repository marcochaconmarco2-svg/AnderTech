# 🏔️ AndesTech

> Automatización, Inteligencia Artificial y Data Science para empresas chilenas.

Sitio web corporativo construido con **FastAPI** + **Jinja2**, con diseño propio en azul marino y dorado.

🔗 **Demo en vivo:** _(agrega aquí tu link de Railway/Render cuando lo despliegues)_

---

## ✨ Características

- 🖥️ **Soporte T1** — Mesa de ayuda y atención técnica empresarial
- 🤖 **Inteligencia Artificial** — Automatización, chatbots y modelos predictivos
- 📊 **Data Science** — Dashboards, pipelines de datos y machine learning
- 💼 **Portafolio de proyectos** con enlaces directos a GitHub
- 💰 **Planes y precios** en CLP (Starter, Business, Enterprise)
- 📬 **Formulario de contacto** funcional
- 📱 **100% responsive** — funciona en móvil, tablet y escritorio

---

## 🛠️ Tecnologías

| Capa | Tecnología |
|---|---|
| Backend | FastAPI |
| Templates | Jinja2 |
| Servidor ASGI | Uvicorn |
| Frontend | HTML5, CSS3, JavaScript vanilla |
| Tipografías | Sora (display) + DM Mono (código) |

---

## 📁 Estructura del proyecto

```
andestech/
├── main.py                 # Rutas, lógica y datos del sitio
├── requirements.txt        # Dependencias de Python
├── templates/
│   └── index.html          # Plantilla principal (Jinja2)
└── static/
    ├── css/
    │   └── style.css       # Estilos (paleta navy/dorado)
    └── js/
        └── main.js         # Animaciones y menú móvil
```

---

## 🚀 Instalación local

### Requisitos previos
- Python 3.10 o superior instalado

### Pasos

```bash
# 1. Clonar el repositorio
git clone https://github.com/tu-usuario/andestech.git
cd andestech

# 2. Crear entorno virtual
python -m venv venv

# 3. Activar entorno virtual
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac / Linux

# 4. Instalar dependencias
pip install -r requirements.txt

# 5. Levantar el servidor
python main.py
```

El sitio quedará disponible en:
```
http://localhost:8000
```

---

## ⚙️ Personalización rápida

Todo el contenido (servicios, equipo, precios, proyectos) está centralizado en **`main.py`**, dentro de listas de Python fáciles de editar:

```python
SERVICIOS = [...]   # Tarjetas de servicios
EQUIPO = [...]      # Miembros del equipo
PLANES = [...]      # Planes y precios
PROYECTOS = [...]   # Portafolio con links a GitHub
```

No necesitas tocar el HTML para actualizar textos, precios o agregar un nuevo proyecto.

---

## ☁️ Despliegue en producción

### Railway (recomendado)
1. Sube el proyecto a GitHub
2. Crea cuenta en [railway.app](https://railway.app)
3. **New Project → Deploy from GitHub repo**
4. Railway detecta `requirements.txt` y `main.py` automáticamente

### Render
1. Crea cuenta en [render.com](https://render.com)
2. **New → Web Service**, conecta tu repositorio
3. Start Command:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

---

## 📄 Licencia

Proyecto privado de AndesTech SpA. Todos los derechos reservados © 2026.

---

## 📬 Contacto

**AndesTech** — Santiago, Chile 🇨🇱
[GitHub](https://github.com/marcochaconmarco2-svg) · Automatización · IA · Data Science
