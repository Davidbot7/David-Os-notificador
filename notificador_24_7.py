"""
DAVID OS — Servidor completo en la nube
- Notificaciones 24/7 via ntfy.sh
- App móvil PWA accesible desde celular y smartwatch
"""

from flask import Flask, request, jsonify, send_file, Response
import requests, os, json
from datetime import datetime

app = Flask(__name__)
NTFY_CANAL = "DavidOs"

def get_dia():
    dias = ["Lunes","Martes","Miercoles","Jueves","Viernes","Sabado","Domingo"]
    return dias[datetime.now().weekday()]

def get_entreno():
    entrenos = {
        "Lunes":"EMPUJE — Press banca 4x8 | Press militar 4x8 | Fondos 3xfallo",
        "Martes":"RESISTENCIA FAE — Carrera 30min | Abdominales FAE 3x1:30min",
        "Miercoles":"JALONES — Dominadas 4x5+ | Remo barra 4x8 | Curl biceps 3x10",
        "Jueves":"PIERNAS — Sentadilla 4x8 | Prensa 3x10 | Pantorrillas 4x15",
        "Viernes":"EMPUJE+VELOCIDAD — Press inclinado 3x10 | Intervalos 200m x6",
        "Sabado":"NATACION+MOVILIDAD — Nadar 400-600m | Movilidad | Barra 3x45seg",
        "Domingo":"RECUPERACION — Caminata 30min | Estiramientos | Barra 3x30seg",
    }
    return entrenos.get(get_dia(), "Descanso activo")

def enviar(titulo, mensaje, nivel="default"):
    config = {
        "urgente": {"priority":"urgent","tags":"rotating_light"},
        "alta":    {"priority":"high",  "tags":"bell"},
        "media":   {"priority":"default","tags":"spiral_notepad"},
        "silenciosa":{"priority":"low", "tags":"white_check_mark"},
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

# ── CALENDARIO DE NOTIFICACIONES ──────────────────────────
CALENDARIO = {
    "05:30": ("Despertar — Arriba David",      "Sin snooze. Agua fria. Barra 3x30seg al levantarte.",                          "alta"),
    "06:00": ("Desayuno ligero",                "2 huevos + fruta antes del gym. Come liviano.",                                "media"),
    "06:50": ("Salir al gimnasio",              "15 min de traslado. Llegar a las 7:00.",                                       "alta"),
    "07:00": ("ENTRENO — " + get_entreno()[:40],"Abre DAVID OS app para ver ejercicios. FAE + masa muscular.",                  "alta"),
    "09:00": ("Ducha fria 2 min",               "Recuperacion + testosterona. Termina el entreno.",                             "media"),
    "09:30": ("ETFs + BTC + DABIT",             "Max 20 min. Precios en IBKR. Estado DABIT. Israel Pangay pendiente.",          "media"),
    "10:45": ("Preparate — almuerzo",           "Almuerzo con tu abuelo en 15 min. Post-entreno principal.",                    "media"),
    "11:00": ("Almuerzo con abuelo",            "Doble proteina. Arroz con menestra. Aguacate. Come bien.",                     "alta"),
    "12:30": ("Academia FAE 45 min",            "Finanzas, macro Ecuador o legislacion. Estudia el tema del bloque actual.",    "media"),
    "13:30": ("Grabar video Instagram",         "Enciende el Infinix. Tema del dia. 60-90 seg. Primera toma es la buena.",     "alta"),
    "14:30": ("3 LLAMADAS — La venta es diaria","Llama 3 prospectos ahora. Seguros + ETFs + DABIT. Cada no acerca al si.",    "alta"),
    "15:30": ("Duolingo italiano 20 min",       "No rompas la racha. Italiano = Mediterraneo desde tu yate.",                  "media"),
    "16:30": ("Merienda",                       "Tostadas + mantequilla de mani + banano. Sostenimiento.",                     "media"),
    "17:00": ("Habilidad del dia",              "1 conversacion intencional nueva. Escucha mas de lo que hablas.",              "media"),
    "17:30": ("Publicar video + DMs",           "Publica el video. Responde DMs en max 20 min.",                               "media"),
    "18:45": ("Preparate — cena",               "Cena con tus abuelos en 15 min. Sin pantallas en la mesa.",                   "media"),
    "19:00": ("Cena con abuelos",               "Proteina + vegetales. Come con ellos. Estos momentos no regresan.",           "silenciosa"),
    "20:00": ("Lectura estoica 20 min",         "Marco Aurelio, Epicteto o Seneca. Controla lo que puedes.",                   "media"),
    "20:30": ("Revision del dia",               "5 min: cumpliste tus 3 intenciones? Que mejoraras manana?",                   "silenciosa"),
    "08:00": ("Omega 3 + Vitamina D3",           "2-3g Omega 3 (aceite pescado) + Vitamina D3. Prevencion diabetes, Alzheimer y salud cerebral.",  "media"),
    "20:45": ("Creatina + proteina nocturna",   "5g creatina + batido leche + huevo. El musculo crece de noche.",              "media"),
    "20:50": ("Glucosa en ayunas — recordatorio","Manana en ayunas: no comas nada hasta hacer el examen si lo tienes agendado. Historial familiar de diabetes.", "silenciosa"),
    "21:00": ("DUTASTERIDE + MINOXIDIL",        "MEDICACION OBLIGATORIA. Tomar AHORA. Cada dia cuenta para el tratamiento.",  "urgente"),
    "21:30": ("Sin pantallas",                  "Modo avion. El sueno profundo construye musculo y consolida lo aprendido.",   "silenciosa"),
    "22:00": ("A dormir",                       "7-8 horas. El musculo crece mientras duermes. Manana 05:30.",                 "silenciosa"),
}

# ── RUTAS ─────────────────────────────────────────────────

@app.route("/")
def index():
    """Sirve la app móvil PWA"""
    return send_file("david_os_app.html")

@app.route("/app")
def app_movil():
    return send_file("david_os_app.html")

@app.route("/tick")
def tick():
    """cron-job.org llama cada minuto"""
    ahora = datetime.now().strftime("%H:%M")
    if ahora in CALENDARIO:
        titulo, mensaje, nivel = CALENDARIO[ahora]
        exito = enviar(titulo, mensaje, nivel)
        return jsonify({"hora":ahora,"enviado":exito,"titulo":titulo,"nivel":nivel})
    return jsonify({"hora":ahora,"enviado":False,"msg":"Sin notificacion"})

@app.route("/prueba")
def prueba():
    dia = get_dia()
    entreno = get_entreno()
    exito = enviar(
        "DAVID OS Nube activa",
        f"Sistema funcionando. {dia}: {entreno[:50]}. A construir el yate.",
        "alta"
    )
    return jsonify({"enviado":exito,"hora":datetime.now().strftime("%H:%M"),"dia":dia})

@app.route("/status")
def status():
    return jsonify({
        "status":"DAVID OS activo",
        "hora":datetime.now().strftime("%H:%M"),
        "dia":get_dia(),
        "entreno_hoy":get_entreno(),
        "canal_ntfy":NTFY_CANAL,
        "notificaciones":len(CALENDARIO),
        "app_movil":"https://david-os-notificador.onrender.com"
    })

@app.route("/meta_cumplida")
def meta_cumplida():
    meta = request.args.get("meta","Meta")
    comp = request.args.get("completadas","?")
    total = request.args.get("total","8")
    exito = enviar(f"Meta cumplida {comp}/{total}", f"{meta}. Cada meta suma hacia el yate.", "silenciosa")
    return jsonify({"enviado":exito})

if __name__ == "__main__":
    app.run(debug=True)
