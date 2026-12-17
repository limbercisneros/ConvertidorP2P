# Convertidor P2P

Aplicación web desarrollada con Python y Flask para estimar conversiones entre monedas fíat y cálculos de compra/venta de USDT utilizando precios en tiempo real del mercado P2P de Binance.

Repositorio: [limbercisneros/ConvertidorP2P](https://github.com/limbercisneros/ConvertidorP2P)
Video Demo (CS50x): [Ver Video](https://youtu.be/Fg7LUde0xG4)

## Características

- **Convertir**: Calcula el monto estimado al convertir entre monedas fíat (`ARS`, `BOB`, `COP`, `EUR`, `PEN`, `USD`, `VES`) aplicando las comisiones configuradas y evitando seleccionar la misma divisa de origen y destino.
- **USDT**: Calcula operaciones de compra o venta de USDT ingresando el monto en moneda fíat o en USDT.
- **Caché global en memoria**: Los precios y la configuración se almacenan en una única variable global en memoria (`DATOS_GLOBALES`) para responder de forma rápida sin base de datos en disco.
- **Ajustes compartidos cada 30s**: Permite activar o pausar las consultas automáticas cada 30 segundos a la API de Binance de forma compartida entre todos los usuarios, realizar una actualización manual inmediata y configurar un auto-apagado por inactividad (`5`, `10`, `15` o `30` minutos).

## Instalación y uso local

1. Clonar el repositorio y entrar al directorio del proyecto:

```bash
git clone https://github.com/limbercisneros/ConvertidorP2P.git
cd ConvertidorP2P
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

## Documentación adicional

Las rutas de la API, tecnologías, estructura del proyecto y notas técnicas y de despliegue se encuentran en [DOCS.md](DOCS.md).
