"""
╔══════════════════════════════════════════════════════════╗
║     DAVID OS — Notificador 24/7 en la nube               ║
║     Servidor: Render.com (free)                          ║
║     Caller:   cron-job.org (free, cada minuto)           ║
║     Destino:  ntfy.sh → teléfono + smartwatch            ║
╚══════════════════════════════════════════════════════════╝
"""

from flask import Flask, request, jsonify
import requests
from datetime import datetime

app = Flask(__name__)

NTFY_CANAL = "DavidOs"

def enviar(titulo, mensaje, nivel="media"):
    config = {
        "urgente":    {"priority": "urgent",  "tags": "rotating_light,loudspeaker"},
        "alta":       {"priority": "high",    "tags": "bell"},
        "media":      {"priority": "default", "tags": "spiral_notepad"},
        "silenciosa": {"priority": "low",     "tags": "white_check_mark"},
    }
    cfg = config.get(nivel, config["media"])
    try:
        requests.post(
            f"https://ntfy.sh/{NTFY_CANAL}",
            data=mensaje.encode("utf-8"),
            headers={
                "Title": titulo,
                "Priority": cfg["priority"],
                "Tags": cfg["tags"],
                "Content-Type": "text/plain; charset=utf-8",
            },
            timeout=8
        )
        return True
    except Exception as e:
        print(f"Error ntfy: {e}")
        return False

def get_dia():
    dias = ["Lunes","Martes","Miercoles","Jueves","Viernes","Sabado","Domingo"]
    return dias[datetime.now().weekday()]

def get_entreno():
    entrenos = {
        "Lunes": "Pecho + Triceps + Core — 45 min",
        "Martes": "Cardio + Piernas + Resistencia — 40 min",
        "Miercoles": "Espalda + Biceps + Postura — 45 min",
        "Jueves": "Full Body HIIT — 30 min intenso",
        "Viernes": "Hombros + Core + Fuerza — 45 min",
        "Sabado": "Movilidad + Postura — 30 min",
        "Domingo": "Recuperacion activa — camina 20 min",
    }
    return entrenos.get(get_dia(), "Descanso activo")

def get_video():
    videos = {
        "Lunes": "ETF de la semana — explica 1 ETF de tu cartera en 60 seg",
        "Martes": "Bitcoin — precio actual, tu estrategia DCA, DABIT",
        "Miercoles": "Historia de vida — tu proceso desde Vilcabamba hacia el yate",
        "Jueves": "Tip financiero — 60 segundos de valor puro",
        "Viernes": "Filosofia + dinero — estoicismo aplicado a las finanzas",
        "Sabado": "Behind the scenes — tu rutina, Vilcabamba, la vida real",
        "Domingo": "Recap semanal — que aprendiste, que mejoraras",
    }
    return videos.get(get_dia(), "Contenido libre")

CALENDARIO = {
    "05:30": ("DESPERTADOR — Arriba David", "Sin snooze. Agua fria, luz natural. Hoy construyes el yate un dia mas.", "alta"),
    "06:00": ("Activacion fisica", "Cuelgate de la barra 3x30 seg. Postura de poder 2 min. Tu cuerpo es tu primera inversion.", "media"),
    "06:30": ("ENTRENO — Empieza ya", "Hoy: " + get_entreno() + ". Nada de excusas. El musculo se construye hoy.", "alta"),
    "07:20": ("Proteina post-entreno", "Ventana anabolica: 40g proteina ahora. Huevos o batido. Tu cuerpo lo necesita.", "media"),
    "07:30": ("Desayuno", "4 huevos + avena + banano. 600 kcal. Come despacio, sin pantallas.", "media"),
    "08:00": ("Revisar ETFs — max 15 min", "Precios y dividendos en IBKR. $71/mes actuales meta $2,000/mes. No hagas cambios sin analisis.", "media"),
    "08:15": ("BTC + DABIT", "Revisa precio BTC. Israel Pangay sigue en -23%, mantén comunicacion esta semana.", "media"),
    "08:30": ("3 intenciones del dia", "Escribe en papel las 3 cosas mas importantes que haras hoy. Solo 3. Enfocate.", "media"),
    "09:00": ("GRABAR VIDEO — Enciende el Infinix", "Tema hoy: " + get_video() + ". 60-90 seg. Primera toma es la buena. 670 seguidores esperan.", "alta"),
    "10:00": ("Publicar + responder DMs", "Publica el video. Responde DMs en max 20 min. Engagement = alcance organico.", "media"),
    "11:00": ("Duolingo Italiano", "20 min. No rompas la racha. Italiano = acceso al Mediterraneo desde tu yate.", "media"),
    "12:00": ("Preparar llamadas", "3 llamadas hoy: 1 nuevo contacto, 1 seguimiento, 1 cierre potencial.", "media"),
    "13:00": ("Almuerzo", "200g pollo/atun + arroz + aguacate. 700 kcal. Come presente, sin pantallas.", "media"),
    "14:00": ("3 LLAMADAS — La venta es diaria", "Llama ahora. No manana. Cada no te acerca al si. Seguros + ETFs escalan.", "alta"),
    "15:30": ("Plataforma educativa", "30 min en la plataforma de tu broker. Nuevos productos y certificaciones.", "media"),
    "17:00": ("Habilidades sociales", "1 conversacion real hoy. Escucha mas de lo que hablas. La red es el activo.", "media"),
    "18:30": ("Hidratacion + pre-cena", "2 vasos de agua. Prepara la cena. Cierra el dia con buena nutricion.", "media"),
    "19:00": ("Cena ligera", "Proteina + vegetales antes de las 8pm. Menos carbos en la noche.", "media"),
    "20:00": ("Lectura estoica", "20 min. Marco Aurelio, Epicteto o Seneca. Controla lo que puedes, suelta lo que no.", "media"),
    "20:30": ("Revision del dia", "5 min: Cumpliste tus 3 intenciones? Que funciono? Que mejoraras manana?", "silenciosa"),
    "21:00": ("DUTASTERIDE + MINOXIDIL — TOMAR AHORA", "MEDICACION OBLIGATORIA. Dutasteride + Minoxidil oral ahora mismo. Cada dia cuenta.", "urgente"),
    "21:30": ("Sin pantallas", "Modo avion. El sueno profundo construye musculo y consolida lo aprendido.", "silenciosa"),
    "22:00": ("A dormir", "7-8 horas. Manana 05:30 el dia vuelve a empezar. El yate se construye durmiendo bien.", "silenciosa"),
}

@app.route("/")
def index():
    return jsonify({
        "status": "DAVID OS Notificador activo",
        "canal": NTFY_CANAL,
        "hora_servidor": datetime.now().strftime("%H:%M"),
        "dia": get_dia()
    })

@app.route("/tick")
def tick():
    ahora = datetime.now().strftime("%H:%M")
    if ahora in CALENDARIO:
        titulo, mensaje, nivel = CALENDARIO[ahora]
        exito = enviar(titulo, mensaje, nivel)
        return jsonify({"hora": ahora, "enviado": exito, "titulo": titulo, "nivel": nivel})
    return jsonify({"hora": ahora, "enviado": False, "mensaje": "Sin notificacion programada"})

@app.route("/prueba")
def prueba():
    exito = enviar(
        "DAVID OS Nube activa",
        f"Notificador 24/7 funcionando. Son las {datetime.now().strftime('%H:%M')} del {get_dia()}. Tu sistema nunca duerme.",
        "alta"
    )
    return jsonify({"enviado": exito})

@app.route("/meta_cumplida")
def meta_cumplida():
    meta = request.args.get("meta", "Meta")
    completadas = request.args.get("completadas", "?")
    total = request.args.get("total", "8")
    exito = enviar(f"Meta cumplida {completadas}/{total}", f"{meta}. Cada meta suma hacia el yate.", "silenciosa")
    return jsonify({"enviado": exito})

if __name__ == "__main__":
    app.run(debug=True)
