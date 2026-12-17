# Documentación técnica

Detalles técnicos de arquitectura, estructura, rutas y despliegue de **Convertidor P2P**.

## Tecnologías

- **Backend**: Python, Flask, Requests, Threading, Decimal
- **Frontend**: HTML5, CSS3, JavaScript (Fetch API)

## Estructura del proyecto

```text
cs50x-Final/
├── app.py                  # Servidor Flask, rutas, caché global e hilo de actualización
├── confi.py                # Consulta a la API de Binance P2P y cálculos monetarios
├── requirements.txt        # Dependencias del proyecto
├── README.md               # Resumen e instalación del proyecto
├── DOCS.md                 # Documentación técnica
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

## Rutas de la API interna

- `GET /` — Renderiza la interfaz principal.
- `POST /` — Recibe `{ "FA", "FB", "monto" }` y devuelve la conversión estimada entre divisas fíat.
- `POST /USDT` — Recibe `{ "Tipo", "Fiat", "Por", "Monto" }` y devuelve el cálculo de compra o venta de USDT.
- `GET /ajustes` — Devuelve el estado global actual de actualización automática, tiempo restante de auto-apagado y divisas en caché.
- `POST /ajustes` — Actualiza el estado compartido (`activo`, `tiempo_auto_apagado` o `accion: "actualizar_ahora"`).

## Notas técnicas y despliegue

### Caché global y concurrencia

- Los precios y la configuración compartida viven en el diccionario global `DATOS_GLOBALES` dentro de `app.py`, protegido con `threading.Lock`.
- Cuando la opción de actualización cada 30 segundos está activa, un hilo en segundo plano actualiza todas las divisas (`BUY` y `SELL`) usando hasta 4 peticiones concurrentes.
- El auto-apagado por inactividad solo se reinicia con acciones reales del usuario (`POST /`, `POST /USDT`, cambios en `POST /ajustes` o actualización manual); la lectura periódica de estado (`GET /ajustes`) no reinicia el temporizador.

### Despliegue en producción

Como `DATOS_GLOBALES` reside en la memoria del proceso de Python, en producción se debe ejecutar con **un solo worker y múltiples hilos** para que todos los usuarios compartan el mismo estado y no se duplique el hilo de actualización cada 30 segundos:

```bash
gunicorn -w 1 --threads 4 app:app
```

### Limitaciones

- La aplicación no ejecuta operaciones reales de compra o venta ni se conecta a cuentas de Binance.
- Los resultados son estimaciones basadas en los anuncios públicos disponibles al momento de la consulta y utilizan comisiones fijas de referencia (`0.07` en USDT y `0.14` en conversión fíat a fíat).
- Al almacenarse en memoria, los precios en caché y el estado de ajustes se reinician si el servidor se detiene o reinicia.

### Uso de herramientas de IA

Durante el desarrollo del proyecto se utilizaron herramientas de IA (Gemini y ChatGPT) como apoyo para consultas sobre la estructura de peticiones a la API, propiedades CSS y controladores de interacción en JavaScript.
