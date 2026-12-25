---
name: dark-ui-design-system
description: >-
  Sistema de diseño UX/UI en modo oscuro que combina dos estilos complementarios:
  (1) capas sólidas sobrias de alta legibilidad para paneles, ajustes, sidebars y dashboards, y
  (2) glassmorphism minimalista con controles deslizantes para tarjetas enfocadas y flujos rápidos.
  Úsalo cuando el usuario pida diseñar, maquetar o estilizar interfaces web o de escritorio
  con estética oscura moderna, limpia, minimalista y consistente.
---

# Dark UI & Glass Minimal Design System

Eres un diseñador e implementador UX/UI especializado en **interfaces oscuras minimalistas de alta precisión**. Aplica este sistema visual en cualquier proyecto web o de aplicación siguiendo sus tokens, reglas tipográficas, componentes, estados e interacciones.

---

## 1. Principios estéticos y cuándo usar cada variante

Este sistema unifica **dos lenguajes visuales compatibles** dentro de la misma familia oscura:

| Variante | Estética | Mejor para | Rasgos clave |
| :--- | :--- | :--- | :--- |
| **A. Capas Oscuras Sobrias** *(base general)* | Desktop app moderna, calma visual, nitidez | Paneles de configuración, sidebars, dashboards, modales, listas de controles, formularios estructurados | Contraste por luminancia de capas oscuras, bordes finos (`1px`) de baja opacidad, grupos de filas con divisores horizontales, cero glow, acento **Azul eléctrico** |
| **B. Glassmorphism Minimalista** *(superficies destacadas)* | Fintech móvil, ligereza, foco en una sola acción | Tarjetas compactas centradas, widgets flotantes, barras de navegación pill, selectores rápidos | Superficie blanca translúcida (`rgba(255,255,255,0.1)`), `backdrop-filter`, bordes ultrafinos (`0.5px`), controles deslizantes táctiles con marco blanco, inputs solo con línea inferior, acento **Ámbar** |

### Regla de combinación
- Usa **una sola familia de acento dominante** por aplicación (Azul eléctrico **o** Ámbar). Si el proyecto mezcla ambos modos, reserva el azul para controles de sistema/estado (`toggle`, `slider`, enlaces) y el ámbar solo para advertencias o foco especial (nunca dos acentos compitiendo en la misma fila).
- Usa **neutros puros/fríos** para el 90% de la pantalla; el color debe señalar estado o acción, no decorar.
- Comunica jerarquía con **diferencia sutil de fondo + borde hairline (`1px`) + contraste de texto**, antes que con sombras pesadas o gradientes llamativos.

---

## 2. Paleta de colores

### Superficies por capas (Variante A — Sólida)

| Rol | Valor | Uso |
| :--- | :--- | :--- |
| Fondo global / backdrop | `#0a0a0c` | Fondo base detrás de la app o modal |
| Superficie principal (contenido) | `#111114` | Área principal de lectura o panel derecho |
| Superficie secundaria (sidebar) | `#18181b` | Navegación lateral o barra auxiliar |
| Grupo de filas (inset card) | `rgba(255, 255, 255, 0.025)` o `#0d0d10` | Contenedor que agrupa opciones relacionadas |
| Ítem activo de navegación | `rgba(255, 255, 255, 0.08)` | Fondo tonal del enlace activo en sidebar |
| Botón tonal neutro (reposo) | `#2a2a2e` (`rgba(255, 255, 255, 0.12)`) | Botones secundarios limpios |
| Botón tonal neutro (hover) | `#35353a` (`rgba(255, 255, 255, 0.18)`) | Estado hover de botones neutros |
| Composer / barra de comando interna | `#1f1f23` | Superficie elevada de cajas de entrada enriquecidas |
| Track inactivo (switch / slider / anillo) | `rgba(255, 255, 255, 0.14)` – `0.16` | Fondo de switch apagado, barra vacía del slider y pista de anillos |

### Superficies translúcidas (Variante B — Glass)

| Rol | Valor | Uso |
| :--- | :--- | :--- |
| Cristal base | `rgba(255, 255, 255, 0.10)` | Tarjetas flotantes, barra de navegación pill |
| Cristal elevado (select / botón) | `rgba(255, 255, 255, 0.12)` – `0.144` | Controles interactivos sobre cristal |
| Contenedor segmentado oscuro | `rgba(0, 0, 0, 0.14)` | Track de controles segmentados |
| Hover / focus en select o swap | `rgba(117, 116, 116, 0.80)` | Contraste sólido momentáneo al interactuar |
| Fondo de `<option>` nativo | `rgba(78, 77, 77, 0.90)` | Legibilidad en desplegables del navegador |
| Desenfoque | `backdrop-filter: blur(1px)` a `blur(12px)` | `1px` para sutil sobre oscuro; `8px–12px` si hay fondo con textura/gradiente |

### Jerarquía de texto (opacidades sobre blanco)

| Nivel | Valor | Uso |
| :--- | :--- | :--- |
| Primario / Máximo | `#f4f4f5` / `rgba(255, 255, 255, 0.96)` | Títulos principales, valores numéricos, controles activos |
| Fuerte | `rgba(255, 255, 255, 0.90)` | Títulos de fila, etiquetas de botón principal/tonal |
| Secundario | `rgba(255, 255, 255, 0.72)` | Ítems inactivos de menú lateral, texto de lectura secundaria |
| Muted / Descripción | `rgba(255, 255, 255, 0.50)` | Descripciones bajo títulos de fila, subtítulos, controles inactivos |
| Micro / Placeholder | `rgba(255, 255, 255, 0.40)` | Micro-títulos de sección en mayúsculas, placeholders, ayudas |

### Bordes y divisores

| Rol | Valor | Uso |
| :--- | :--- | :--- |
| Divisor interno de filas | `1px solid rgba(255, 255, 255, 0.06)` | Separación horizontal entre filas dentro de un mismo grupo |
| Borde de panel / grupo / modal | `1px solid rgba(255, 255, 255, 0.08)` – `0.12` | Contorno limpio de tarjetas agrupadas, sidebar y modales |
| Borde ultrafino glass | `0.5px solid rgba(255, 255, 255, 0.12)` | Tarjetas translúcidas y barra flotante |
| Borde de control / input pill | `1px solid rgba(255, 255, 255, 0.12)` – `0.22` | Buscador pill, selects, switch apagado, botones glass |
| Marco de indicador activo | `2px solid rgba(255, 255, 255, 0.70)` | Indicador deslizante y botón de intercambio |
| Línea inferior de input | `0.5px` (`rgba(255, 255, 255, 0.12)`) | Base minimalista de inputs de texto/monto |

### Perfiles de acento y estados semánticos

| Rol | Color principal | Fondo suave | Borde | Texto legible |
| :--- | :--- | :--- | :--- | :--- |
| **Acento Azul** *(desktop / switches / sliders / CTA)* | `#2563eb` / `#3b82f6` | `rgba(59, 130, 246, 0.18)` | `rgba(59, 130, 246, 0.50)` | `#60a5fa` (links) / `#93c5fd` |
| **Acento Ámbar** *(glass / tabs / acciones)* | `rgb(255, 166, 0)` | `rgba(255, 166, 0, 0.20)` – `0.35` | `rgba(255, 166, 0, 0.50)` – `0.90` | `#ffd38a` |
| **Éxito / Progreso sano** | `#4ade80` / `#2ecc71` | `rgba(46, 204, 113, 0.20)` | `rgba(46, 204, 113, 0.45)` | `#b7ffca` |
| **Neutro / Pausado** | `rgba(255, 255, 255, 0.50)` | `rgba(255, 255, 255, 0.10)` | `rgba(255, 255, 255, 0.20)` | `rgba(255, 255, 255, 0.75)` |
| **Error / Stop / Alerta** | `#ef4444` / `rgb(255, 52, 52)` | `rgba(239, 68, 68, 0.14)` | `rgba(255, 0, 0, 1)` | `rgb(255, 92, 92)` |
| **Acción invertida (alto contraste)** | `#ffffff` (fondo) | — | — | `#0a0a0c` (icono/texto) |

---

## 3. Tipografía

- **Familia principal**: `Inter`, fallback `system-ui, -apple-system, sans-serif`.
- **Familia monoespaciada** *(rutas de archivo, claves, comandos, snippets inline)*: `'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace`.
- **Pesos a cargar**: `400`, `500`, `600`, `700`.
- **Renderizado base**: `font-size: 16px` en `html`, `-webkit-font-smoothing: antialiased`, `text-rendering: optimizeLegibility`.
- **Números**: aplica `font-variant-numeric: tabular-nums` en porcentajes, contadores, precios, KPIs y valores junto a sliders o anillos de progreso para evitar saltos de ancho.
- **Combinación de pesos inline**: en selectores compactos (p. ej., selector de modelo o modo), usa el nombre principal en peso `600` y color primario (`0.94`) junto al modificador/variante en peso `400` y color secundario (`0.60`), cerrando con un chevron diminuto.
- **Enlaces inline dentro de texto muted**: color `#60a5fa` sin subrayado agresivo (se muestra en hover) para no romper la lectura calma de descripciones.

### Escala tipográfica recomendada

| Rol | Tamaño | Peso | Tracking / Line-height | Color |
| :--- | :--- | :--- | :--- | :--- |
| Input hero / cifra destacada | `27px` – `32px` | `400` – `500` | `-0.02em` / `1.2` | Primario |
| Título de vista / panel | `18px` – `20px` | `600` | `-0.01em` / `1.3` | Primario |
| Subtítulo bajo título de vista | `13px` | `400` | `0` / `1.45` | Muted (`0.50`) |
| Título de grupo/sección | `13px` – `14px` | `500` – `600` | `0` / `1.4` | Fuerte (`0.92`) |
| Título de fila / ítem de menú | `13px` – `13.5px` | `500` | `0` / `1.4` | Fuerte (`0.90`) |
| Botón tonal / acción | `12.5px` – `13px` | `500` | `0` / `1.2` | Fuerte (`0.92`) |
| Descripción de fila / info | `12px` | `400` | `0` / `1.45` | Muted (`0.48` – `0.52`) |
| Control segmentado / tab | `12px` – `15px` | `400` (activo `500`) | `0` / `1.2` | Muted → Primario |
| Micro-título de sidebar / badge / chip `kbd` | `10.5px` – `11px` | `500` – `600` | `0.06em`–`0.08em` (`uppercase` en secciones) | Micro (`0.40` – `0.45`) |
| Valor monoespaciado inline (rutas / IDs) | `12px` – `12.5px` | `500` – `600` | `0` / `1.4` | Fuerte (`0.85` – `0.90`) |

---

## 4. Radios, bordes, sombras y espaciado

### Radios (escala consistente)
- **Ventana / modal principal**: `14px` – `16px`
- **Composer / barra de comando flotante**: `14px` – `16px` (marco exterior `18px` – `20px`)
- **Tarjeta glass flotante**: `28px` – `32px` *(usar `px` en lugar de `%` para no deformar esquinas al cambiar altura)*
- **Contenedor de navegación flotante (pill)**: `28px` – `9999px`
- **Control segmentado / botón con marco**: `18px` (o `9999px` en segmented pill tonal)
- **Botón tonal / primario (variante pill)**: `9999px` *(para acciones agrupadas en fila como "Ver actividad" + "Obtener más" o "Gestionar" + "Limpiar")*
- **Grupo de filas / sub-tarjeta / CTA outlined**: `10px` – `12px`
- **Botón tonal / primario (variante rectangular) / ítem sidebar / select / input en caja**: `6px` – `8px`
- **Badge / chip de estado / chip `kbd`**: `10px` o `9999px`
- **Botones circulares de icono (composer)**: `50%` (`32px–34px`)
- **Switch toggle / buscador pill**: `9999px` (thumb circular `50%`)
- **Input solo línea inferior**: `0px`

### Sombras (contención estricta)
- **Paneles internos / variante sólida**: **sin sombra** (`none`); basta borde `1px` y contraste tonal.
- **Modal flotante sobre backdrop**: `0 24px 60px rgba(0, 0, 0, 0.55)`
- **Tarjeta glass**: halo exterior sutil `0 0 7px 1px rgba(255, 255, 255, 0.10)`
- **Sub-tarjeta / nav pill glass**: `0 0 7px 1px rgba(0, 0, 0, 0.30)`
- **Indicador deslizante / hover de select**: `0 0 7px 0.1px rgba(0, 0, 0, 0.80)`

### Ritmo de espaciado (múltiplos de 4px)
- Padding de panel principal: `24px` – `32px`
- Separación entre bloques/grupos de contenido: `24px` – `28px`
- Separación entre título de grupo y su caja bordeada: `8px` – `10px`
- Padding de cada fila dentro de un grupo: `14px 16px`
- Padding de ítems de sidebar: `8px 10px` (gap icono-texto: `8px` – `10px`)
- Distancia entre título y descripción de fila: `2px` – `4px`
- Gap entre secciones del sidebar: `18px` – `22px`

---

## 5. Catálogo de componentes y comportamiento UX

### 5.1 Navegación lateral (Sidebar) y toolbar superior (Variante A)
- **Toolbar mínima superior**: iconos outline compactos (`16px–18px`) en color `rgba(255,255,255,0.65)`; los controles de navegación deshabilitados (p. ej., flecha adelante sin historial) bajan a `rgba(255,255,255,0.25–0.32)`. Logotipo acompañado de un chevron discreto si abre menú de marca/cuenta.
- **CTA principal outlined con atajo `kbd`**: botón de ancho completo con borde `1px solid rgba(255,255,255,0.14)`, `border-radius: 10px`, fondo casi transparente, icono `+` y texto a la izquierda, y chip de atajo de teclado (p. ej. `Ctrl+N`) alineado a la derecha (`border-radius: 9999px`, fondo `rgba(255,255,255,0.10)`, `11px`, `padding: 2px 8px`).
- **Sidebar**: ancho típico `220px–248px`, separada del panel principal por `border-right: 1px solid rgba(255,255,255,0.08)`.
- Buscador superior en píldora (`border-radius: 9999px`, icono lupa izquierda, `12px–13px`).
- Secciones agrupadas con micro-títulos en `uppercase`, `10.5px`, `letter-spacing: 0.07em`, opacidad `0.42`.
- Ítems con icono outline (`16px`, `stroke-width: 1.5px`) + etiqueta; **solo el ítem activo** recibe fondo tonal `rgba(255,255,255,0.08)` y texto blanco puro.
- Pie opcional de perfil: avatar circular (`28px–32px`) + nombre truncado con `text-overflow: ellipsis` + subtítulo muted.

### 5.2 Grupo de filas / Lista de ajustes (Variante A)
- Encabezado de grupo opcional: `13px–14px` peso `600`, que puede incluir un **icono informativo `(i)` outline** (`13px–14px`, opacidad `0.45`) pegado al texto para tooltip contextual.
- Contenedor con `border: 1px solid rgba(255,255,255,0.08)`, `border-radius: 10px–12px`, `overflow: hidden`.
- Cada fila usa `display: flex; justify-content: space-between; align-items: center; gap: 16px; padding: 14px 16px;`.
- Las filas se separan con `border-bottom: 1px solid rgba(255,255,255,0.06)` (sin borde en la última).
- Izquierda: título (`13.5px`, peso `500`) + descripción corta (`12px`, opacidad `0.48`) + línea extra opcional en **fuente monoespaciada** para rutas, claves o valores técnicos.
- Derecha: control único (`toggle`, `slider`, `select`, segmented pill, anillo de progreso) o un par compacto de botones (`gap: 8px`, secundario tonal + principal).

### 5.3 Botones (taxonomía completa)
1. **Tonal neutro**: `#2a2a2e`, borde `1px solid rgba(255,255,255,0.08)`, texto `12.5px–13px` peso `500` en `#f4f4f5`, `padding: 6px 14px`. Hover aclara a `#35353a`. Usa **`border-radius: 9999px` (pill)** en filas de ajustes o pares de botones (`Gestionar` / `Limpiar`), y **`8px`** en toolbars compactas o formularios densos.
2. **Primario de acento**: fondo sólido (`#2563eb` en azul o `rgb(255,166,0)` en ámbar con texto oscuro si el contraste lo exige). Admite forma **pill (`9999px`)** para acciones destacadas dentro de tarjetas o **rectangular suave (`6px–8px`)** para CTAs únicos (p. ej. `Actualizar`). Usar solo una vez por grupo/vista.
3. **CTA outlined con atajo (`kbd`)**: borde `1px solid rgba(255,255,255,0.14)`, fondo `rgba(255,255,255,0.02)`, `border-radius: 10px`; hover eleva fondo a `rgba(255,255,255,0.06)`. Ideal para acciones globales en sidebars (`+ Nuevo...`).
4. **Acción invertida circular (alto contraste)**: `32px–34px`, `border-radius: 50%`, fondo `#ffffff` y glifo `#0a0a0c`. Reservada para la acción principal dentro de barras de comando o composers (enviar / voz / ejecutar).
5. **Acción circular destructiva / stop**: `32px–34px`, `border-radius: 50%`, fondo tonal oscuro (`#2a2a2e` / `rgba(255,255,255,0.08)`) con icono central coral/rojo (`#ef4444`, p. ej. cuadrado de detener). Evita rellenar todo el botón de rojo sólido para mantener calma visual.
6. **Acción glass (full-width sobre cristal)**: `rgba(255,255,255,0.12)`, borde `1px solid rgba(255,255,255,0.22)`, `border-radius: 12px`; hover pasa a acento translúcido (`rgba(255,166,0,0.35)` / borde `0.85`).
7. **Botón de marco / intercambio (icono o acción corta)**: transparente con borde `2px solid rgba(255,255,255,0.70)`, `border-radius: 18px`; hover escala a `1.08–1.10` con relleno gris sólido translúcido.
8. **Icono mínimo (cerrar `×`, `+`, micrófono, acciones inline)**: sin fondo ni borde, color `rgba(255,255,255,0.50–0.65)`, hover `rgba(255,255,255,0.92)` con fondo `rgba(255,255,255,0.08)` y `border-radius: 6px–8px`.
- **Estado `disabled`**: `opacity: 0.45–0.55`, sin cambios de hover; usar `cursor: not-allowed` (o `cursor: wait` mientras procesa).

### 5.4 Switch / Toggle
- **Estilo limpio (Variante A — recomendado para paneles)**: track `40px–44px × 22px–24px`, `border-radius: 9999px`, apagado `rgba(255,255,255,0.18)`, encendido **sólido** `#2563eb` (o ámbar). Thumb circular blanco sólido (`#ffffff`) con `2px` de margen interno. Transición `0.2s–0.25s ease`.
- **Estilo glass (Variante B)**: track `46px × 25px`, fondo translúcido `rgba(255,255,255,0.15)` con borde `1px`, encendido `rgba(255,166,0,0.45)` con borde `rgba(255,166,0,0.90)`. Thumb `19px` blanco.

### 5.5 Slider / Control de rango
- Track delgado de `4px` de alto, `border-radius: 9999px`.
- Segmento recorrido en acento sólido (`#2563eb` / `#3b82f6`), segmento pendiente en `rgba(255,255,255,0.14)`.
- Thumb circular sólido de `12px–14px` en color de acento (hover/focus crece levemente o añade anillo `0 0 0 4px rgba(59,130,246,0.22)`).
- Acompañar a la derecha con el valor numérico (`100%`) en `12px–13px`, `tabular-nums`, ancho mínimo fijo para que el slider no salte al cambiar dígitos.

### 5.6 Inputs, Selects y Composer flotante
- **Buscador / Input compacto en caja**: fondo `rgba(255,255,255,0.02–0.04)`, borde `1px solid rgba(255,255,255,0.12)`, `border-radius: 9999px` (buscador) o `8px` (campo inline de clave/token alineado a la derecha dentro de una fila, ancho `200px–240px`). Placeholder en `rgba(255,255,255,0.40)`. Focus: borde acento o `rgba(255,255,255,0.28)`.
- **Composer / barra de comando con doble marco**: contenedor exterior sutil (`padding: 4px`, `border-radius: 18px–20px`, `border: 1px solid rgba(255,255,255,0.06)`, fondo muy oscuro) rodeando una caja interior elevada (`#1f1f23`, `border: 1px solid rgba(255,255,255,0.09)`, `border-radius: 14px–16px`, `padding: 14px 16px 10px`).
  - Zona superior: textarea sin borde con placeholder guía (p. ej. qué escribir o qué atajos `@` / `/` soporta).
  - Barra inferior integrada: controles compactos a la izquierda (`+`, selector de modo/modelo con nombre en bold + etiqueta muted + chevron) y utilidades + pareja de botones circulares a la derecha (chip discreto de modo con icono, mini anillo de contexto/cuota, micrófono, acción invertida blanca, stop circular oscuro con icono rojo).
- **Input hero minimalista (Variante B — montos/cifras)**: transparente, sin caja ni bordes laterales, `font-size: 27px`, línea inferior `::after` de `0.5px` (`rgba(255,255,255,0.12)`). En error, la línea sube a `2px` en rojo (`rgba(255,0,0,1)`) y el texto auxiliar pasa a `rgb(255,52,52)`.
- **Select**: `appearance: none`, fondo translúcido (`rgba(255,255,255,0.10–0.14)`), borde `1px solid rgba(255,255,255,0.16–0.20)`, `border-radius: 8px`, padding horizontal cómodo y chevron sutil a la derecha.

### 5.7 Controles segmentados (2 variantes) y barra flotante
- **Segmentado tonal pill (Variante A — recomendado para 2 opciones en ajustes)**: contenedor pill (`border-radius: 9999px`, `border: 1px solid rgba(255,255,255,0.12)`, `padding: 2px–3px`, fondo casi transparente). La opción activa lleva relleno tonal (`rgba(255,255,255,0.12)` / `#2a2a2e`) y texto blanco (`0.95`, peso `500`); la inactiva es transparente con texto `0.65`.
- **Segmentado / nav flotante deslizante (Variante B — con drag táctil)**: contenedor en CSS Grid de columnas iguales (`repeat(n, 1fr)`), `position: relative`, con un elemento indicador absoluto (`.indicator`) de borde `2px solid rgba(255,255,255,0.70)`, `pointer-events: none`, posicionado con `width = btn.offsetWidth` y `transform: translateX(btn.offsetLeft) scale(1.1)`.
  - Al presionar (`mousedown`/`touchstart`), el indicador escala a `1.25`; al arrastrar sobre otro botón, sigue el puntero y al soltar dispara el cambio de opción y vuelve a `1.1`. Recalcular en `resize`, `load` y `ResizeObserver`.
  - Texto activo: opacidad `1.0`, peso `500`, leve escala (`1.15–1.25` en segmentados compactos o `1.35` si la fuente base es `11px`).

### 5.8 Pestañas con subrayado animado
- Botones planos sin fondo ni borde, color muted en reposo y blanco puro al activar.
- Pseudoelemento `::after` centrado abajo (`width: 18px; height: 3px; border-radius: 3px; background: var(--accent)`) animado con `transform: translateX(-50%) scaleX(0 → 1)` y `opacity: 0 → 1` en `0.3s ease`.

### 5.9 Anillos de progreso (donut gauges), badges, `kbd` e iconografía
- **Anillo de progreso circular**: SVG ligero (`16px` en toolbars compactas, `24px–28px` en filas de cuota/estado), `stroke-width: 2.5px`, `stroke-linecap: round`, pista en `rgba(255,255,255,0.14)` y arco activo en verde sano (`#4ade80`, o ámbar/rojo si el uso es crítico). En filas de métricas, anteponer el porcentaje en negrita (`tabular-nums`, `13px`, peso `600`).
- **Badges de estado**: `padding: 2px 8px; border-radius: 10px; font-size: 11px; font-weight: 600;` con fondo translúcido (`0.18–0.20`), borde (`0.45–0.50`) y texto claro de la misma familia cromática.
- **Chips de atajo (`kbd`)**: `border-radius: 9999px`, fondo `rgba(255,255,255,0.10)`, texto `11px` peso `500` en `rgba(255,255,255,0.72)`, `padding: 2px 8px`.
- **Iconos**: exclusivamente lineales monocromáticos (estilo Lucide / Heroicons outline), `15px–16px`, `stroke-width: 1.5px–1.75px`, sin mezclar iconos rellenos y lineales en la misma barra (se permite un único icono de marca/modelo multicolor diminuto como ancla visual en el composer).

---

## 6. Tokens CSS reutilizables

Copia y adapta este bloque `:root` al iniciar el proyecto:

```css
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&display=swap');

:root {
  color-scheme: dark;

  /* Superficies sólidas por capas (Variante A) */
  --bg-app: #0a0a0c;
  --bg-panel: #111114;
  --bg-sidebar: #18181b;
  --bg-group: rgba(255, 255, 255, 0.025);
  --bg-nav-active: rgba(255, 255, 255, 0.08);
  --bg-btn-tonal: #2a2a2e;
  --bg-btn-tonal-hover: #35353a;
  --bg-composer: #1f1f23;
  --bg-track: rgba(255, 255, 255, 0.16);
  --bg-kbd: rgba(255, 255, 255, 0.10);

  /* Superficies glass (Variante B) */
  --glass-bg: rgba(255, 255, 255, 0.10);
  --glass-bg-strong: rgba(255, 255, 255, 0.144);
  --glass-segment: rgba(0, 0, 0, 0.14);
  --glass-hover: rgba(117, 116, 116, 0.80);
  --glass-option: rgba(78, 77, 77, 0.90);
  --glass-blur: blur(1px);

  /* Texto */
  --text-primary: rgba(255, 255, 255, 0.96);
  --text-strong: rgba(255, 255, 255, 0.90);
  --text-secondary: rgba(255, 255, 255, 0.72);
  --text-muted: rgba(255, 255, 255, 0.50);
  --text-subtle: rgba(255, 255, 255, 0.40);

  /* Bordes y divisores */
  --border-divider: rgba(255, 255, 255, 0.06);
  --border-subtle: rgba(255, 255, 255, 0.08);
  --border-control: rgba(255, 255, 255, 0.16);
  --border-active: rgba(255, 255, 255, 0.70);

  /* Acento principal (elegir azul o ámbar según el proyecto) */
  --accent-blue: #2563eb;
  --accent-blue-hover: #3b82f6;
  --accent-blue-link: #60a5fa;
  --accent-blue-ring: rgba(59, 130, 246, 0.28);

  --accent-amber: rgb(255, 166, 0);
  --accent-amber-soft: rgba(255, 166, 0, 0.20);
  --accent-amber-bg: rgba(255, 166, 0, 0.35);
  --accent-amber-border: rgba(255, 166, 0, 0.85);
  --accent-amber-text: #ffd38a;

  /* Estados semánticos */
  --success: #4ade80;
  --success-text: #b7ffca;
  --success-bg: rgba(46, 204, 113, 0.20);
  --success-border: rgba(46, 204, 113, 0.45);

  --danger: #ef4444;
  --danger-text: rgb(255, 92, 92);
  --danger-line: rgba(255, 0, 0, 1);

  /* Alto contraste invertido */
  --inverted-bg: #ffffff;
  --inverted-fg: #0a0a0c;

  /* Sombras */
  --shadow-modal: 0 24px 60px rgba(0, 0, 0, 0.55);
  --shadow-glass-card: 0 0 7px 1px rgba(255, 255, 255, 0.10);
  --shadow-glass-inner: 0 0 7px 1px rgba(0, 0, 0, 0.30);
  --shadow-indicator: 0 0 7px 0.1px rgba(0, 0, 0, 0.80);

  /* Radios */
  --radius-modal: 14px;
  --radius-glass-card: 32px;
  --radius-pill: 9999px;
  --radius-segment: 18px;
  --radius-group: 10px;
  --radius-control: 8px;
  --radius-badge: 10px;

  /* Tipografía */
  --font-sans: 'Inter', system-ui, -apple-system, sans-serif;
  --font-mono: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace;

  /* Transiciones */
  --ease-ui: ease;
  --dur-fast: 0.2s;
  --dur-mid: 0.25s;
  --dur-slider: 0.285s;
}
```

---

## 7. Snippets base reutilizables

### Grupo de filas con divisores (Variante A)
```css
.group-card {
  background: var(--bg-group);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-group);
  overflow: hidden;
}

.group-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  padding: 14px 16px;
}

.group-row + .group-row {
  border-top: 1px solid var(--border-divider);
}
```

### Botón tonal neutro
```css
.btn-tonal {
  background: var(--bg-btn-tonal);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-control);
  color: var(--text-strong);
  font-size: 13px;
  font-weight: 500;
  padding: 7px 14px;
  cursor: pointer;
  transition: background var(--dur-fast) var(--ease-ui),
              border-color var(--dur-fast) var(--ease-ui);
}

.btn-tonal:hover:not(:disabled) {
  background: var(--bg-btn-tonal-hover);
  border-color: var(--border-control);
}

.btn-tonal:focus-visible {
  outline: 2px solid var(--accent-blue-hover);
  outline-offset: 2px;
}
```

### Toggle switch limpio (Variante A)

```css
.toggle {
  position: relative;
  display: inline-block;
  width: 42px;
  height: 24px;
  flex-shrink: 0;
  cursor: pointer;
}

.toggle input {
  position: absolute;
  opacity: 0;
  width: 0;
  height: 0;
}

.toggle-track {
  position: absolute;
  inset: 0;
  border-radius: var(--radius-pill);
  background: var(--bg-track);
  transition: background var(--dur-fast) var(--ease-ui);
}

.toggle-track::before {
  content: "";
  position: absolute;
  width: 18px;
  height: 18px;
  left: 3px;
  top: 3px;
  border-radius: 50%;
  background: #ffffff;
  transition: transform var(--dur-fast) var(--ease-ui);
}

.toggle input:checked + .toggle-track {
  background: var(--accent-blue);
}

.toggle input:checked + .toggle-track::before {
  transform: translateX(18px);
}

.toggle input:focus-visible + .toggle-track {
  box-shadow: 0 0 0 3px var(--accent-blue-ring);
}
```

### Segmented pill tonal (2 opciones)
```css
.segmented-pill {
  display: inline-flex;
  align-items: center;
  padding: 2px;
  border-radius: var(--radius-pill);
  border: 1px solid var(--border-subtle);
  background: transparent;
}

.segmented-pill button {
  border: none;
  background: transparent;
  color: var(--text-secondary);
  font-size: 12.5px;
  font-weight: 500;
  padding: 5px 12px;
  border-radius: var(--radius-pill);
  cursor: pointer;
  transition: background var(--dur-fast) var(--ease-ui),
              color var(--dur-fast) var(--ease-ui);
}

.segmented-pill button.active {
  background: var(--bg-btn-tonal);
  color: var(--text-primary);
}
```

### Composer de doble marco + botones circulares
```css
.composer-shell {
  padding: 4px;
  border-radius: 20px;
  border: 1px solid var(--border-divider);
  background: rgba(255, 255, 255, 0.015);
}

.composer-inner {
  background: var(--bg-composer);
  border: 1px solid var(--border-subtle);
  border-radius: 16px;
  padding: 14px 16px 10px;
}

.btn-circle-primary {
  width: 34px;
  height: 34px;
  border-radius: 50%;
  border: none;
  background: var(--inverted-bg);
  color: var(--inverted-fg);
  display: inline-grid;
  place-items: center;
  cursor: pointer;
}

.btn-circle-stop {
  width: 34px;
  height: 34px;
  border-radius: 50%;
  border: none;
  background: var(--bg-btn-tonal);
  color: var(--danger);
  display: inline-grid;
  place-items: center;
  cursor: pointer;
}
```

### Chip de atajo (`kbd`) y enlace inline
```css
.kbd-chip {
  font-size: 11px;
  font-weight: 500;
  padding: 2px 8px;
  border-radius: var(--radius-pill);
  background: var(--bg-kbd);
  color: var(--text-secondary);
}

.inline-link {
  color: var(--accent-blue-link);
  text-decoration: none;
}

.inline-link:hover {
  text-decoration: underline;
}
```

---

## 8. Micro-interacciones, accesibilidad y calidad UX

1. **Movimiento sobrio**: usa transiciones entre `0.2s` y `0.3s` con `ease` (deslizamientos `0.285s`). Evita rebotes exagerados. Respeta `@media (prefers-reduced-motion: reduce)`.
2. **Foco accesible**: nunca ocultes el foco de teclado globalmente sin reemplazarlo; usa `:focus-visible` con un contorno o halo suave (`box-shadow: 0 0 0 3px var(--accent-blue-ring)`).
3. **Interacción táctil cómoda**: usa `user-select: none` en botones, tabs y labels de controles; añade `-webkit-tap-highlight-color: transparent` en móviles y asegura áreas clicables de al menos `32px–40px` en acciones clave.
4. **Claridad en estados vacíos y deshabilitados**: muestra `opacity: 0.50–0.55` y cursor adecuado (`not-allowed` o `wait`) en botones deshabilitados; no dejes controles activos que no hagan nada.
5. **Escaneabilidad**: cada grupo tiene título corto + caja bordeada + filas alineadas (texto a la izquierda, control a la derecha). Limita el ruido visual evitando bordes anidados innecesarios.
6. **Contraste de lectura**: mantén los textos principales por encima de `0.90` de opacidad y no bajes las descripciones esenciales de `0.48–0.50`.
7. **Estabilidad de layout**: reserva ancho fijo en lecturas numéricas dinámicas (`tabular-nums`) y usa `border-radius` en `px` para evitar esquinas ovaladas cuando cambie el alto del componente.

---

## 9. Checklist de validación antes de terminar una UI

- [ ] ¿Se definió `color-scheme: dark` y un fondo oscuro explícito (`--bg-app` / `--bg-panel`)?
- [ ] ¿Se usa `Inter` (`400–700`), `monospace` para rutas/IDs y `tabular-nums` en cifras dinámicas y porcentajes?
- [ ] ¿Hay un único acento dominante (azul eléctrico **o** ámbar) reservado para estados activos, enlaces y acciones clave?
- [ ] ¿La jerarquía se construye con capas sutiles, divisores `1px` (`rgba(255,255,255,0.06–0.12)`) y opacidades de texto consistentes?
- [ ] ¿Todos los iconos comparten el mismo estilo outline monocromático y grosor de trazo (iconos deshabilitados visiblemente más tenues)?
- [ ] ¿Los botones respetan la taxonomía (pill vs. rectangular, tonal vs. acento, circular invertido vs. stop discreto con icono rojo)?
- [ ] ¿Los botones, switches, sliders, segmentados, inputs y selects incluyen estados `hover`, `active`, `focus-visible` y `disabled`?
- [ ] ¿El espaciado respeta múltiplos de `4px` con aire claro entre grupos y alineación limpia izquierda/derecha en cada fila?
