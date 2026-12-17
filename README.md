# Convertidor P2P

Aplicación web desarrollada con Python y Flask para estimar conversiones entre monedas fíat y cálculos de compra/venta de USDT utilizando precios en tiempo real del mercado P2P de Binance.

Video Demo (CS50x): [Ver Video](https://youtu.be/Fg7LUde0xG4)

## Características

- **Convertir**: Calcula el monto estimado al convertir entre monedas fíat (`ARS`, `BOB`, `COP`, `EUR`, `PEN`, `USD`, `VES`) aplicando las comisiones configuradas y evitando seleccionar la misma divisa de origen y destino.
- **USDT**: Calcula operaciones de compra o venta de USDT ingresando el monto en moneda fíat o en USDT.
- **Caché global en memoria**: Los precios y la configuración se almacenan en una única variable global en memoria (`DATOS_GLOBALES`, diccionario tipo JSON) protegida con `threading.Lock`, evitando accesos a disco y consultas repetitivas.
- **Ajustes compartidos y actualización cada 30s**:
  - Permite activar o pausar las consultas automáticas cada 30 segundos a la API de Binance para todas las divisas.
  - El estado se guarda en el backend de forma global, por lo que cualquier usuario ve el mismo estado activo o pausado.
  - Incluye botón de actualización manual inmediata.
  - Incluye **auto-apagado por inactividad** configurable (`5`, `10`, `15` o `30` minutos) que desactiva automáticamente las llamadas periódicas si no se registran cálculos ni acciones reales.

## Tecnologías

- **Backend**: Python, Flask, Requests, Threading, Decimal
- **Frontend**: HTML5, CSS3, JavaScript (Fetch API)

## Estructura del proyecto

```text
cs50x-Final/
├── app.py                  # Servidor Flask, rutas, caché global e hilo de actualización
├── confi.py                # Consulta a la API de Binance P2P y cálculos monetarios
├── requirements.txt        # Dependencias del proyecto
├── templates/
│   ├── layout.html         # Plantilla base y barra de navegación
│   └── index.html          # Secciones Convertir, USDT y Ajustes
└── static/
    ├── favicon/            # Iconos y manifiesto web
    ├── scripts/
    │   ├── script.js       # Lógica de formularios, validaciones y sincronización de ajustes
    │   └── btn.js          # Animación e interacción de botones deslizantes
    └── styles/
        └── styles.css      # Estilos responsivos
```

## Instalación y uso local

1. Clonar el repositorio y entrar al directorio del proyecto:

```bash
git clone <url-del-repositorio>
cd cs50x-Final
```

2. Crear y activar un entorno virtual e instalar las dependencias:

```bash
python -m venv .venv
# En Windows (PowerShell):
.venv\Scripts\Activate.ps1
# En Linux/macOS:
# source .venv/bin/activate

pip install -r requirements.txt
```

3. Ejecutar la aplicación:

```bash
python app.py
```

La aplicación estará disponible en `http://127.0.0.1:5000`.

### Nota para despliegue en producción

Como los precios y el estado de los ajustes viven en memoria dentro del proceso de Python (`DATOS_GLOBALES`), en producción se debe ejecutar con **un solo worker y múltiples hilos** para que todos los usuarios compartan la misma memoria y no se duplique el hilo de actualización cada 30 segundos:

```bash
gunicorn -w 1 --threads 4 app:app
```

## Rutas de la API interna

- `GET /` — Renderiza la interfaz principal.
- `POST /` — Recibe `{ "FA", "FB", "monto" }` y devuelve la conversión estimada entre divisas fíat.
- `POST /USDT` — Recibe `{ "Tipo", "Fiat", "Por", "Monto" }` y devuelve el cálculo de compra o venta de USDT.
- `GET /ajustes` — Devuelve el estado global actual de actualización automática, tiempo restante de auto-apagado y divisas en caché.
- `POST /ajustes` — Actualiza el estado compartido (`activo`, `tiempo_auto_apagado` o `accion: "actualizar_ahora"`).

## Limitaciones

- La aplicación no ejecuta operaciones reales de compra o venta ni se conecta a cuentas de Binance.
- Los resultados son estimaciones basadas en los anuncios públicos disponibles al momento de la consulta y utilizan comisiones fijas de referencia (`0.07` en USDT y `0.14` en conversión fíat a fíat).
- Al almacenarse en memoria, los precios en caché y el estado de ajustes se reinician si el servidor se detiene o reinicia.

## Uso de herramientas de IA

Durante el desarrollo del proyecto se utilizaron herramientas de IA (Gemini y ChatGPT) como apoyo para consultas sobre la estructura de peticiones a la API, propiedades CSS y controladores de interacción en JavaScript.
