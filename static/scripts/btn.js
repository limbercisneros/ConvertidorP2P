/* Codigo desarrollado con apoyo de IA (ChatGPT).
Utilizado para desarrollar la funcion de crearSliderBotones();
esta funcion se encarga de mover y posicionar el 
boton para que tenga un fecto de movimiento sobre el boton avtivo,
ademas gestiona el desplazamiento por raton y tactil */


function crearSliderBotones(
    selectorContenedor,
    selectorBotones,
    selectorIndicador,
    idBotonInicial,
    escalaNormal = 1.1,
    escalaPresionado = 1.27
) {
    const contenedor = document.querySelector(selectorContenedor);

    if (!contenedor) return;

    const indicador = contenedor.querySelector(selectorIndicador);
    const botones = contenedor.querySelectorAll(selectorBotones);

    if (!indicador || botones.length === 0) return;

    let botonActivoActual = null;
    let botonInicialArrastre = null;
    let arrastrando = false;
    let seMovio = false;
    let omitirProximoClick = null;
    let timerOmitirClick = null;
    let ultimoEventoTactil = 0;

    const limpiarOmitirClick = () => {
        omitirProximoClick = null;
        if (timerOmitirClick) {
            clearTimeout(timerOmitirClick);
            timerOmitirClick = null;
        }
    };

    contenedor.addEventListener(
        'click',
        e => {
            const boton = e.target.closest(selectorBotones);
            if (boton && boton === omitirProximoClick) {
                e.stopPropagation();
                e.preventDefault();
                limpiarOmitirClick();
            }
        },
        true
    );


    // --------------------------------------------------
    // MOVER INDICADOR Y RESALTAR BOTÓN
    // --------------------------------------------------

    function moverIndicadorA(boton, escala = escalaNormal) {
        if (!boton) return;

        const ancho = boton.offsetWidth;
        const izquierda = boton.offsetLeft;

        indicador.style.width = `${ancho}px`;
        indicador.style.transform =
            `translateX(${izquierda}px) scale(${escala})`;
    }

    function resaltarBotonArrastre(boton) {
        botones.forEach(b => {
            b.classList.toggle('activo-arrastre', b === boton);
        });
    }

    function limpiarArrastre() {
        contenedor.classList.remove('arrastrando');
        botones.forEach(b => {
            b.classList.remove('activo-arrastre');
        });
    }


    // --------------------------------------------------
    // BOTÓN INICIAL
    // --------------------------------------------------

    const primerBoton =
        contenedor.querySelector(idBotonInicial) || botones[0];

    if (primerBoton) {
        botonActivoActual = primerBoton;

        // Esperamos a que el navegador termine de calcular
        // el layout antes de obtener offsetWidth.
        requestAnimationFrame(() => {
            moverIndicadorA(primerBoton);
        });
    }


    // --------------------------------------------------
    // REACCIONAR A CAMBIOS DE TAMAÑO
    // --------------------------------------------------

    const actualizarIndicador = () => {
        if (botonActivoActual && !arrastrando) {
            moverIndicadorA(botonActivoActual);
        }
    };

    window.addEventListener('resize', actualizarIndicador);
    window.addEventListener('load', actualizarIndicador);

    if (window.ResizeObserver) {
        const observer = new ResizeObserver(() => {
            actualizarIndicador();
        });

        botones.forEach(boton => {
            observer.observe(boton);
        });
    }


    // --------------------------------------------------
    // EVENTOS DE LOS BOTONES
    // --------------------------------------------------

    botones.forEach(boton => {

        boton.addEventListener('click', () => {

            // Un click normal selecciona el botón.
            botonActivoActual = boton;

            moverIndicadorA(
                boton,
                escalaNormal
            );
        });


        const iniciarArrastre = (e) => {
            if (e.type === 'touchstart') {
                ultimoEventoTactil = Date.now();
            } else if (e.type === 'mousedown') {
                if (e.button !== 0 || Date.now() - ultimoEventoTactil < 500) {
                    return;
                }
            }

            limpiarOmitirClick();
            arrastrando = true;
            seMovio = false;

            botonInicialArrastre = boton;
            botonActivoActual = boton;

            contenedor.classList.add('arrastrando');
            resaltarBotonArrastre(boton);

            moverIndicadorA(
                boton,
                escalaPresionado
            );
        };


        boton.addEventListener(
            'mousedown',
            iniciarArrastre
        );

        boton.addEventListener(
            'touchstart',
            iniciarArrastre,
            { passive: true }
        );
    });


    // --------------------------------------------------
    // DETECTAR BOTÓN DEBAJO DEL CURSOR
    // --------------------------------------------------

    const obtenerBotonPorPosicion = (clientX) => {
        const rectContenedor = contenedor.getBoundingClientRect();
        const primero = botones[0];
        const ultimo = botones[botones.length - 1];

        const minX = primero.offsetLeft;
        const maxX = ultimo.offsetLeft + ultimo.offsetWidth - 1;
        const xRelativo = Math.min(
            Math.max(clientX - rectContenedor.left, minX),
            maxX
        );

        for (const boton of botones) {
            const inicio = boton.offsetLeft;
            const fin = inicio + boton.offsetWidth;

            if (xRelativo >= inicio && xRelativo <= fin) {
                return boton;
            }
        }

        return null;
    };

    const manejarMovimiento = (clientX) => {

        if (!arrastrando) return;

        const boton = obtenerBotonPorPosicion(clientX);
        if (!boton || boton === botonActivoActual) return;

        seMovio = true;
        botonActivoActual = boton;

        resaltarBotonArrastre(boton);

        moverIndicadorA(
            boton,
            escalaPresionado
        );
    };


    window.addEventListener(
        'mousemove',
        e => {
            manejarMovimiento(e.clientX);
        }
    );


    window.addEventListener(
        'touchmove',
        e => {

            if (e.touches.length > 0) {
                manejarMovimiento(
                    e.touches[0].clientX
                );
            }

        },
        { passive: true }
    );


    // --------------------------------------------------
    // FINALIZAR ARRASTRE
    // --------------------------------------------------

    const finalizarArrastre = () => {

        if (!arrastrando) return;

        arrastrando = false;

        const boton = botonActivoActual;
        const cambioDeBoton =
            seMovio &&
            boton &&
            boton !== botonInicialArrastre;

        if (boton) {
            // Volvemos a escala normal
            moverIndicadorA(
                boton,
                escalaNormal
            );

            if (cambioDeBoton || !boton.classList.contains('on')) {
                if (typeof boton.onclick === 'function') {
                    boton.onclick();
                }

                omitirProximoClick = boton;
                timerOmitirClick = setTimeout(limpiarOmitirClick, 400);
            }
        }

        limpiarArrastre();
        botonInicialArrastre = null;
        seMovio = false;
    };


    const cancelarArrastre = () => {
        if (!arrastrando) return;

        arrastrando = false;
        const botonActualOn = contenedor.querySelector('.on') || botonActivoActual;

        if (botonActualOn) {
            botonActivoActual = botonActualOn;
            moverIndicadorA(botonActualOn, escalaNormal);
        }

        limpiarArrastre();
        botonInicialArrastre = null;
        seMovio = false;
    };


    window.addEventListener(
        'mouseup',
        finalizarArrastre
    );

    window.addEventListener(
        'touchend',
        () => {
            ultimoEventoTactil = Date.now();
            finalizarArrastre();
        }
    );

    window.addEventListener(
        'touchcancel',
        () => {
            ultimoEventoTactil = Date.now();
            cancelarArrastre();
        }
    );

    window.addEventListener(
        'blur',
        cancelarArrastre
    );
}

/* Parametros para el boton de compra o venta */

crearSliderBotones(
    '.ustd-btns-compra-venta',
    '.btn-usdt',
    '.btn-on',
    '#btn-usdt-compra',
    1.1,
    1.25
);

/* Parametros para el boton de navegacion*/
crearSliderBotones(
    '.nav-btns',
    '.btn-nav',
    '.btn-on',
    '#btn-nav-1',
    1.1,
    1.25
);