from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import uvicorn

app = FastAPI(title="AndesTech", description="Automatizacion, IA y Data Science")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# --- Datos del sitio ---
SERVICIOS = [
    {
        "icono": "🖥️",
        "titulo": "Soporte T1",
        "descripcion": "Atencion tecnica de primer nivel para empresas. Mesa de ayuda, gestion de incidentes y soporte remoto con tiempos de respuesta garantizados.",
        "destacado": False,
    },
    {
        "icono": "🤖",
        "titulo": "Inteligencia Artificial",
        "descripcion": "Soluciones de IA aplicada: automatizacion de procesos, chatbots empresariales, vision computacional y modelos predictivos a medida.",
        "destacado": True,
    },
    {
        "icono": "📊",
        "titulo": "Data Science",
        "descripcion": "Transformamos tus datos en decisiones. Dashboards interactivos, pipelines de datos, analisis estadistico avanzado y machine learning.",
        "destacado": False,
    },
]

EQUIPO = [
    {
        "nombre": "Marco Chacon",
        "cargo": "Fundador & CEO",
        "especialidad": "IA · Data Science · Automatizacion",
        "github": "https://github.com/tu-usuario",
    },
]

PLANES = [
    {
        "nombre": "Starter",
        "precio": "$290.000",
        "periodo": "/ mes",
        "descripcion": "Ideal para PYMEs que inician su transformacion digital.",
        "features": [
            "Soporte T1 (8x5)",
            "Hasta 3 usuarios",
            "Dashboard basico",
            "Reportes mensuales",
        ],
        "destacado": False,
        "cta": "Comenzar",
    },
    {
        "nombre": "Business",
        "precio": "$690.000",
        "periodo": "/ mes",
        "descripcion": "Para empresas que necesitan IA y analisis de datos.",
        "features": [
            "Soporte T1 (24x7)",
            "Hasta 20 usuarios",
            "1 modelo de IA a medida",
            "Dashboard avanzado",
            "Data pipeline incluido",
            "Reportes semanales",
        ],
        "destacado": True,
        "cta": "Lo quiero",
    },
    {
        "nombre": "Enterprise",
        "precio": "A medida",
        "periodo": "",
        "descripcion": "Solucion completa para grandes organizaciones.",
        "features": [
            "Soporte dedicado 24x7",
            "Usuarios ilimitados",
            "Modelos de IA ilimitados",
            "Infraestructura cloud",
            "SLA garantizado",
            "Consultoria estrategica",
        ],
        "destacado": False,
        "cta": "Contactar",
    },
]

PROYECTOS = [
    {
        "titulo": "Sistema de Iluminacion Dinamica",
        "descripcion": "Automatizacion con ESP32, sensor ultrasonico y LDR usando MicroPython. Deteccion de presencia con ajuste de brillo segun luz ambiental.",
        "tags": ["ESP32", "MicroPython", "IoT", "Automatizacion"],
        "github": "https://github.com/tu-usuario/iluminacion-dinamica",
        "imagen": "iot",
    },
    {
        "titulo": "Dashboard de Data Science",
        "descripcion": "Pipeline de datos con Python, visualizaciones interactivas y modelos de machine learning para prediccion de demanda.",
        "tags": ["Python", "Pandas", "ML", "Plotly"],
        "github": "https://github.com/tu-usuario/dashboard-ds",
        "imagen": "data",
    },
    {
        "titulo": "Chatbot Empresarial con IA",
        "descripcion": "Asistente virtual para atencion al cliente con procesamiento de lenguaje natural y conexion a bases de datos internas.",
        "tags": ["Python", "NLP", "FastAPI", "IA"],
        "github": "https://github.com/tu-usuario/chatbot-ia",
        "imagen": "ai",
    },
]


# --- Rutas ---
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {
        "request": request,
        "servicios": SERVICIOS,
        "equipo": EQUIPO,
        "planes": PLANES,
        "proyectos": PROYECTOS,
        "pagina": "inicio",
    })


@app.post("/contacto", response_class=HTMLResponse)
async def contacto(
    request: Request,
    nombre: str = Form(...),
    email: str = Form(...),
    empresa: str = Form(""),
    mensaje: str = Form(...),
):
    # Aqui puedes agregar logica para enviar email o guardar en DB
    return templates.TemplateResponse("index.html", {
        "request": request,
        "servicios": SERVICIOS,
        "equipo": EQUIPO,
        "planes": PLANES,
        "proyectos": PROYECTOS,
        "pagina": "inicio",
        "mensaje_enviado": True,
        "nombre_contacto": nombre,
    })


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)