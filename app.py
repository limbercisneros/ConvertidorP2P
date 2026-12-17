from concurrent.futures import ThreadPoolExecutor, as_completed
import threading
import time
from flask import Flask, jsonify, render_template, request
from confi import ApiBinance, Calcular, CalcularUsdt, Formatear

# Configuracion App
app = Flask(__name__)

# Fiats disponibles
Fiats = {"BOB", "ARS", "PEN", "USD", "COP", "EUR", "VES"}

# Evita condiciones de carrera al leer/escribir la variable global
lock = threading.Lock()
evento_ciclo = threading.Event()
hilo_actualizador = None

# Opciones permitidas para el apagado automatico por inactividad (en segundos)
TIEMPOS_AUTO_APAGADO = {300, 600, 900, 1800}

# Variable global unica (diccionario tipo JSON) para precios y estado de ajustes
DATOS_GLOBALES = {
    "precios": {
        "BUY": {},
        "SELL": {},
    },
    "ajustes": {
        "activo": False,
        "intervalo": 30,
        "tiempo_auto_apagado": 600,
        "ultima_actividad": 0.0,
        "ultima_actualizacion": 0.0,
        "actualizando": False,
        "motivo_apagado": None,
    },
}


def VerificarAutoApagado():
    """Desactiva la actualizacion automatica si se supero el tiempo de inactividad."""
    ahora = time.time()
    with lock:
        ajustes = DATOS_GLOBALES["ajustes"]
        if (
            ajustes["activo"]
            and ajustes["tiempo_auto_apagado"] > 0
            and ajustes["ultima_actividad"] > 0
            and (ahora - ajustes["ultima_actividad"]) >= ajustes["tiempo_auto_apagado"]
        ):
            ajustes["activo"] = False
            ajustes["motivo_apagado"] = "inactividad"
            return True
    return False


def ActualizarPrecioIndividual(fiat, tipo):
    """Consulta la API para un fiat y tipo especificos y actualiza el diccionario global."""
    fiat = fiat.upper()
    if tipo not in ("BUY", "SELL"):
        raise ValueError("Tipo no valido")

    resultado = ApiBinance(fiat, tipo)
    if resultado:
        item = resultado[0]
        with lock:
            DATOS_GLOBALES["precios"][tipo][fiat] = {
                "usuario": item["usuario"],
                "precio": item["precio"],
                "disponible": item["disponible"],
                "min": item["min"],
                "max": item["max"],
                "fiat": item["fiat"],
                "tiempo": time.time(),
            }
        return item["precio"]

    with lock:
        existente = DATOS_GLOBALES["precios"][tipo].get(fiat)
        return existente["precio"] if existente else None


def ActualizarTodosLosPrecios(forzar=False):
    """Actualiza todos los fiats (BUY y SELL) en la variable global."""
    with lock:
        if DATOS_GLOBALES["ajustes"]["actualizando"]:
            return
        if not forzar and not DATOS_GLOBALES["ajustes"]["activo"]:
            return
        DATOS_GLOBALES["ajustes"]["actualizando"] = True

    pares = [(fiat, tipo) for fiat in sorted(Fiats) for tipo in ("BUY", "SELL")]

    try:
        with ThreadPoolExecutor(max_workers=4) as executor:
            futuros = {
                executor.submit(ApiBinance, fiat, tipo): (fiat, tipo)
                for fiat, tipo in pares
            }
            for futuro in as_completed(futuros):
                fiat, tipo = futuros[futuro]
                if not forzar:
                    with lock:
                        if not DATOS_GLOBALES["ajustes"]["activo"]:
                            break
                try:
                    resultado = futuro.result()
                except Exception:
                    resultado = []

                if resultado:
                    item = resultado[0]
                    with lock:
                        DATOS_GLOBALES["precios"][tipo][fiat] = {
                            "usuario": item["usuario"],
                            "precio": item["precio"],
                            "disponible": item["disponible"],
                            "min": item["min"],
                            "max": item["max"],
                            "fiat": item["fiat"],
                            "tiempo": time.time(),
                        }

        with lock:
            DATOS_GLOBALES["ajustes"]["ultima_actualizacion"] = time.time()
    finally:
        with lock:
            DATOS_GLOBALES["ajustes"]["actualizando"] = False


def BucleActualizacion():
    """Hilo en segundo plano que consulta la API cada 30s mientras activo sea True."""
    while True:
        VerificarAutoApagado()

        with lock:
            activo = DATOS_GLOBALES["ajustes"]["activo"]
            intervalo = DATOS_GLOBALES["ajustes"]["intervalo"]

        if activo:
            ActualizarTodosLosPrecios(forzar=False)
            evento_ciclo.wait(timeout=intervalo)
            evento_ciclo.clear()
        else:
            evento_ciclo.wait(timeout=1.0)
            evento_ciclo.clear()


def AsegurarHiloActualizador():
    """Inicia el hilo en segundo plano una sola vez."""
    global hilo_actualizador
    with lock:
        if hilo_actualizador is None or not hilo_actualizador.is_alive():
            hilo_actualizador = threading.Thread(
                target=BucleActualizacion,
                daemon=True,
                name="actualizador-precios-30s",
            )
            hilo_actualizador.start()


def ObtenerEstadoAjustes():
    """Devuelve una instantanea segura para JSON del estado global de ajustes."""
    VerificarAutoApagado()
    ahora = time.time()
    with lock:
        ajustes = DATOS_GLOBALES["ajustes"]
        activo = ajustes["activo"]
        tiempo_auto = ajustes["tiempo_auto_apagado"]
        ultima_act = ajustes["ultima_actividad"]

        segundos_restantes = None
        if activo and tiempo_auto > 0 and ultima_act > 0:
            segundos_restantes = max(0, int(tiempo_auto - (ahora - ultima_act)))

        buy_cacheados = set(DATOS_GLOBALES["precios"]["BUY"].keys())
        sell_cacheados = set(DATOS_GLOBALES["precios"]["SELL"].keys())
        fiats_cacheados = len(buy_cacheados & sell_cacheados)

        return {
            "success": True,
            "activo": activo,
            "intervalo": ajustes["intervalo"],
            "tiempo_auto_apagado": tiempo_auto,
            "segundos_restantes": segundos_restantes,
            "ultima_actualizacion": ajustes["ultima_actualizacion"],
            "actualizando": ajustes["actualizando"],
            "motivo_apagado": ajustes["motivo_apagado"],
            "fiats_cacheados": fiats_cacheados,
            "total_fiats": len(Fiats),
        }


# Obtener precios de fiat y tipo desde la variable global
def Precio(fiat, tipo):
    fiat = fiat.upper()
    AsegurarHiloActualizador()
    VerificarAutoApagado()

    with lock:
        if DATOS_GLOBALES["ajustes"]["activo"]:
            DATOS_GLOBALES["ajustes"]["ultima_actividad"] = time.time()
        registro = DATOS_GLOBALES["precios"][tipo].get(fiat)

    if registro is not None:
        return registro["precio"]

    # Si aun no existe en memoria (primer uso), consulta una vez para ese par
    return ActualizarPrecioIndividual(fiat, tipo)


# La pagina Principal
@app.route("/", methods=["GET", "POST"])
def index():
    AsegurarHiloActualizador()

    # Get muestra index y post para realizar la operacion
    if request.method == "POST":

        # verifica que se manden formatos json
        if not request.is_json:
            return jsonify({"success": False, "Error": "No permitido"}), 403

        Datos = request.get_json()
        FiatA = Datos.get("FA")
        FiatB = Datos.get("FB")
        monto = Datos.get("monto")

        if not FiatA or not FiatB or not monto:
            return jsonify({"success": False, "Error": "Complete los Datos"})

        # Validar Fiats
        if FiatA not in Fiats:
            return jsonify({"success": False, "Error": "Fiat no valido"})

        if FiatB not in Fiats:
            return jsonify({"success": False, "Error": "Fiat no valido"})

        # Obtiene los precios desde el diccionario global (o carga inicial si falta)
        PrecioA = Precio(FiatA, "BUY")
        PrecioB = Precio(FiatB, "SELL")

        if PrecioA is None or PrecioB is None:
            return jsonify({"success": False, "Error": "Precios no obtenidos"})

        try:
            # El monto de la comision se fija
            # Puede ser modificada la variable MontoComision
            MontoComision = 0.14

            a = Formatear(PrecioA)
            b = Formatear(PrecioB)
            Monto = Formatear(monto)
            comision = Formatear(MontoComision)

            Resultado = Calcular(a, b, Monto, comision)

        except Exception:
            return jsonify({"success": False, "Error": "No se pudo calcular"})

        return jsonify({"success": True, "resultado": Resultado})
    else:
        return render_template("index.html")


# Pagina compra o venta de usdt
@app.route("/USDT", methods=["GET", "POST"])
def usdt():
    AsegurarHiloActualizador()

    if request.method == "POST":

        if not request.is_json:
            return jsonify({"success": False, "Error": "No permitido"}), 403

        Datos = request.get_json()
        tipo = Datos.get("Tipo")
        Fiat = Datos.get("Fiat")
        por = Datos.get("Por")
        monto = Datos.get("Monto")

        if not tipo or not Fiat or not monto or not por:
            return jsonify({"success": False, "Error": "Complete los Datos USDT"})

        # El tipo de operacion debe ser solo BUY o SELL
        if tipo == "compra":
            Tipo = "BUY"
        elif tipo == "venta":
            Tipo = "SELL"
        else:
            return jsonify({"success": False, "Error": "No permitido tipo"})

        if Fiat not in Fiats:
            return jsonify({"success": False, "Error": "Fiat no valido"})

        # Obtener el precio de ese fiat desde el diccionario global
        precioFiat = Precio(Fiat, Tipo)
        if precioFiat is None:
            return jsonify({"success": False, "Error": "Precios no obtenidos"})

        try:
            precio = Formatear(precioFiat)
            monto = Formatear(monto)
            comision = Formatear(0.07)

            # Convierte el valor esperado
            if por == "fiat":
                POR = "Fiat"
            elif por == "usdt":
                POR = "USDT"
            else:
                return jsonify({"success": False, "Error": "No permitido Por"})
            Resultado = CalcularUsdt(precio, monto, comision, POR, Tipo)
        except Exception:
            return jsonify({"success": False, "Error": "No se pudo calcular"})

        return jsonify({"success": True, "ResultadoUsdt": str(Resultado)})

    return render_template("index.html")


# Ruta de ajustes globales compartidos entre usuarios
@app.route("/ajustes", methods=["GET", "POST"])
def ajustes():
    AsegurarHiloActualizador()

    if request.method == "GET":
        return jsonify(ObtenerEstadoAjustes())

    if not request.is_json:
        return jsonify({"success": False, "Error": "No permitido"}), 403

    datos = request.get_json() or {}
    despertar_ciclo = False

    if "activo" in datos:
        if not isinstance(datos["activo"], bool):
            return jsonify({"success": False, "Error": "Valor de activo no valido"}), 400
        with lock:
            DATOS_GLOBALES["ajustes"]["activo"] = datos["activo"]
            if datos["activo"]:
                DATOS_GLOBALES["ajustes"]["ultima_actividad"] = time.time()
                DATOS_GLOBALES["ajustes"]["motivo_apagado"] = None
            else:
                DATOS_GLOBALES["ajustes"]["motivo_apagado"] = "manual"
        despertar_ciclo = True

    if "tiempo_auto_apagado" in datos:
        try:
            tiempo = int(datos["tiempo_auto_apagado"])
        except (TypeError, ValueError):
            return jsonify({"success": False, "Error": "Tiempo no valido"}), 400

        if tiempo not in TIEMPOS_AUTO_APAGADO:
            return jsonify({"success": False, "Error": "Tiempo no permitido"}), 400

        with lock:
            DATOS_GLOBALES["ajustes"]["tiempo_auto_apagado"] = tiempo
            if DATOS_GLOBALES["ajustes"]["activo"]:
                DATOS_GLOBALES["ajustes"]["ultima_actividad"] = time.time()

    if datos.get("accion") == "actualizar_ahora":
        with lock:
            if DATOS_GLOBALES["ajustes"]["activo"]:
                DATOS_GLOBALES["ajustes"]["ultima_actividad"] = time.time()
            ya_actualizando = DATOS_GLOBALES["ajustes"]["actualizando"]
        if not ya_actualizando:
            threading.Thread(
                target=ActualizarTodosLosPrecios,
                kwargs={"forzar": True},
                daemon=True,
                name="actualizacion-manual",
            ).start()

    if despertar_ciclo:
        evento_ciclo.set()

    return jsonify(ObtenerEstadoAjustes())


# Debug en local
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
