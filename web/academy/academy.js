/* DatherX Academy — mejoras progresivas en el navegador.
 * El sitio funciona al 100 % sin JavaScript: esto solo añade filtros locales,
 * botón de copiar y un cuaderno personal guardado únicamente en este dispositivo.
 */
(function () {
  var STORAGE_KEY = 'datherx_academy_cuaderno_v1';

  // 1. Menú móvil y sombra del header.
  var btnMenu = document.querySelector('.menu-btn');
  var nav = document.getElementById('menu-principal');
  if (btnMenu && nav) {
    function cerrarMenu() {
      nav.classList.remove('abierto');
      btnMenu.setAttribute('aria-expanded', 'false');
      btnMenu.setAttribute('aria-label', 'Abrir menú');
    }
    btnMenu.addEventListener('click', function () {
      var abierto = nav.classList.toggle('abierto');
      btnMenu.setAttribute('aria-expanded', String(abierto));
      btnMenu.setAttribute('aria-label', abierto ? 'Cerrar menú' : 'Abrir menú');
    });
    nav.addEventListener('click', function (e) {
      if (e.target.closest('a')) cerrarMenu();
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') cerrarMenu();
    });
    window.addEventListener('resize', function () {
      if (window.innerWidth > 1040) cerrarMenu();
    });
  }

  var barra = document.querySelector('header.barra');
  if (barra) {
    function pintarSombra() {
      barra.style.boxShadow = window.scrollY > 8 ? '0 10px 30px rgba(0,0,0,.35)' : 'none';
    }
    window.addEventListener('scroll', pintarSombra, { passive: true });
    pintarSombra();
  }

  // 2. Botón «Copiar» en bloques <pre>.
  function copiarTexto(texto, btn) {
    function listo() {
      var antes = btn.textContent;
      btn.textContent = 'Copiado';
      setTimeout(function () { btn.textContent = antes; }, 1600);
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(texto).then(listo, function () { respaldoCopiar(texto, listo); });
    } else {
      respaldoCopiar(texto, listo);
    }
  }
  function respaldoCopiar(texto, listo) {
    var ta = document.createElement('textarea');
    ta.value = texto;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed';
    ta.style.left = '-9999px';
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand('copy'); listo(); } catch (e) {}
    ta.remove();
  }
  document.querySelectorAll('pre').forEach(function (pre) {
    var code = pre.querySelector('code');
    var texto = (code || pre).textContent.replace(/\s+$/, '');
    var caja = document.createElement('div');
    caja.className = 'codigo';
    pre.parentNode.insertBefore(caja, pre);
    caja.appendChild(pre);
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'copiar';
    btn.textContent = 'Copiar';
    btn.addEventListener('click', function () { copiarTexto(texto, btn); });
    caja.appendChild(btn);
  });

  // 3. Cuaderno personal local (localStorage, sin cookies ni servidores).
  function leerCuaderno() {
    try {
      var raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return { version: 1, fichas: {} };
      var parsed = JSON.parse(raw);
      if (!parsed || typeof parsed !== 'object' || typeof parsed.fichas !== 'object') {
        return { version: 1, fichas: {} };
      }
      return parsed;
    } catch (e) {
      return { version: 1, fichas: {} };
    }
  }
  function guardarCuaderno(data) {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(data));
      return true;
    } catch (e) {
      return false;
    }
  }

  var etiquetasEstado = {
    '': 'Sin marcar',
    'consultado': '1 · Información consultada',
    'explicado': '2 · Concepto comprendido',
    'ejercitado': '3 · Ejercicio realizado',
    'verificado': '4 · Resultado verificado'
  };

  function normalizar(s) {
    return (s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
  }

  // En portada: búsqueda sobre las tarjetas de disciplina + resumen del cuaderno local.
  var rejillaDisc = document.querySelector('.rejilla-disciplinas');
  if (rejillaDisc) {
    var fDisc = document.getElementById('filtro-disciplinas');
    var contador = document.getElementById('contador-fichas');
    var controles = document.getElementById('controles-disciplinas');
    var sinResultados = document.getElementById('sin-resultados');
    if (controles && fDisc) controles.classList.remove('oculto');

    var tarjetas = Array.prototype.slice.call(rejillaDisc.querySelectorAll('.disc-card'));
    var items = Array.prototype.slice.call(rejillaDisc.querySelectorAll('.disc-lista li[data-slug]'));
    var totalItems = items.length;

    function filtrar() {
      var q = normalizar(fDisc ? fDisc.value.trim() : '');
      var visibles = 0;
      tarjetas.forEach(function (card) {
        var h3 = card.querySelector('h3');
        var desc = card.querySelector('.disc-desc');
        var casa = q && normalizar((h3 ? h3.textContent : '') + ' ' + (desc ? desc.textContent : '')).indexOf(q) !== -1;
        var enCard = 0;
        var detalles = card.querySelector('details.disc-detalles');
        var hayEnDetalles = false;
        var enTotal = 0;
        Array.prototype.slice.call(card.querySelectorAll('.disc-lista li[data-slug]')).forEach(function (li) {
          enTotal++;
          var ok = !q || casa || normalizar(li.textContent).indexOf(q) !== -1;
          li.classList.toggle('oculto', !ok);
          if (ok) {
            enCard++;
            visibles++;
            if (detalles && detalles.contains(li)) hayEnDetalles = true;
          }
        });
        card.classList.toggle('oculto', q !== '' && enCard === 0);
        Array.prototype.slice.call(card.querySelectorAll('.disc-lista')).forEach(function (ul) {
          var hay = Array.prototype.slice.call(ul.querySelectorAll('li[data-slug]')).some(function (li) {
            return !li.classList.contains('oculto');
          });
          ul.classList.toggle('oculto', !hay);
        });
        if (detalles) {
          detalles.open = q !== '' && hayEnDetalles;
          detalles.classList.toggle('oculto', q !== '' && !hayEnDetalles);
          var resumen = detalles.querySelector('summary');
          if (resumen) {
            var nRes = q ? enCard : enTotal;
            resumen.textContent = q
              ? nRes + (nRes === 1 ? ' coincidencia' : ' coincidencias')
              : 'Ver las ' + enTotal + ' fichas';
          }
        }
        if (contador) {
          var cuenta = card.querySelector('.disc-cuenta');
          if (cuenta) {
            var n = q ? enCard : enTotal;
            cuenta.textContent = n + (n === 1 ? ' ficha' : ' fichas');
          }
        }
      });
      if (contador) {
        contador.textContent = q
          ? visibles + ' de ' + totalItems + ' fichas'
          : totalItems + ' fichas en ' + tarjetas.length + ' disciplinas';
      }
      if (sinResultados) sinResultados.classList.toggle('oculto', !(q && visibles === 0));
    }
    if (fDisc) {
      fDisc.addEventListener('input', filtrar);
      fDisc.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && fDisc.value) {
          fDisc.value = '';
          filtrar();
        }
      });
      document.addEventListener('keydown', function (e) {
        if (e.key !== '/' || e.ctrlKey || e.metaKey || e.altKey) return;
        var t = e.target;
        if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) return;
        if (controles && controles.classList.contains('oculto')) return;
        e.preventDefault();
        fDisc.focus();
        fDisc.select();
      });
    }
    filtrar();

    // Mostrar estado local en las fichas si existe y activar exportar/importar.
    var cuadernoBox = document.getElementById('cuaderno-resumen');
    if (cuadernoBox) {
      cuadernoBox.classList.remove('oculto');
      function pintarResumen() {
        var cuaderno = leerCuaderno();
        var conteo = 0;
        items.forEach(function (li) {
          var slug = li.dataset.slug;
          var marca = li.querySelector('.marca-local');
          var reg = cuaderno.fichas[slug];
          if (reg && (reg.progreso || reg.nota)) {
            conteo++;
            if (marca) {
              marca.textContent = reg.progreso ? etiquetasEstado[reg.progreso] || reg.progreso : 'Con nota local';
            }
          } else if (marca) {
            marca.textContent = '';
          }
        });
        var txt = document.getElementById('cuaderno-conteo');
        if (txt) {
          txt.textContent = conteo === 0
            ? 'Todavía no guardas notas ni avances en este navegador.'
            : 'Tienes ' + conteo + ' ficha(s) con progreso o notas guardadas solo en este navegador.';
        }
      }
      pintarResumen();

      var btnExp = document.getElementById('btn-exportar');
      if (btnExp) {
        btnExp.addEventListener('click', function () {
          var blob = new Blob([JSON.stringify(leerCuaderno(), null, 2)], { type: 'application/json' });
          var url = URL.createObjectURL(blob);
          var a = document.createElement('a');
          a.href = url;
          a.download = 'datherx-academy-cuaderno.json';
          document.body.appendChild(a);
          a.click();
          a.remove();
          URL.revokeObjectURL(url);
        });
      }

      var inputImp = document.getElementById('input-importar');
      var btnImp = document.getElementById('btn-importar');
      if (btnImp && inputImp) {
        btnImp.addEventListener('click', function () { inputImp.click(); });
        inputImp.addEventListener('change', function () {
          var archivo = inputImp.files && inputImp.files[0];
          if (!archivo) return;
          var reader = new FileReader();
          reader.onload = function () {
            try {
              var datos = JSON.parse(String(reader.result || ''));
              if (!datos || typeof datos.fichas !== 'object') throw new Error('formato');
              guardarCuaderno({ version: 1, fichas: datos.fichas });
              pintarResumen();
            } catch (err) {
              alert('El archivo no tiene el formato de cuaderno de DatherX Academy.');
            }
          };
          reader.readAsText(archivo);
          inputImp.value = '';
        });
      }
    }
  }

  // En ficha individual: panel de seguimiento personal en localStorage.
  var cajaFicha = document.getElementById('cuaderno-ficha');
  if (cajaFicha && cajaFicha.dataset.slug) {
    cajaFicha.classList.remove('oculto');
    var slugFicha = cajaFicha.dataset.slug;
    var selProg = document.getElementById('cuaderno-progreso');
    var txtNota = document.getElementById('cuaderno-nota');
    var msgEstado = document.getElementById('cuaderno-estado');
    var datosActuales = leerCuaderno();
    var reg = datosActuales.fichas[slugFicha] || {};
    if (selProg) selProg.value = reg.progreso || '';
    if (txtNota) txtNota.value = reg.nota || '';

    function salvarFicha() {
      var db = leerCuaderno();
      var p = selProg ? selProg.value : '';
      var n = txtNota ? txtNota.value : '';
      if (!p && !n.trim()) {
        delete db.fichas[slugFicha];
      } else {
        db.fichas[slugFicha] = {
          progreso: p,
          nota: n,
          actualizado: new Date().toISOString().slice(0, 10)
        };
      }
      if (guardarCuaderno(db) && msgEstado) {
        msgEstado.textContent = 'Guardado solo en este navegador (' + new Date().toLocaleTimeString() + ').';
      }
    }

    if (selProg) selProg.addEventListener('change', salvarFicha);
    if (txtNota) {
      var timer = null;
      txtNota.addEventListener('input', function () {
        if (msgEstado) msgEstado.textContent = 'Escribiendo…';
        clearTimeout(timer);
        timer = setTimeout(salvarFicha, 450);
      });
    }
  }

  // En conexiones: filtros por tipo y texto de relación (mejora progresiva).
  var listaTiposRel = document.getElementById('lista-tipos-rel');
  var filtroTipoRel = document.getElementById('filtro-tipo-rel');
  var filtroTextoRel = document.getElementById('filtro-texto-rel');
  var wrapTipoRel = document.getElementById('filtro-tipo-rel-wrap');
  var sinResultadosRel = document.getElementById('sin-resultados-rel');
  if (listaTiposRel && filtroTipoRel) {
    if (wrapTipoRel) wrapTipoRel.classList.remove('oculto');
    var tarjetasRel = Array.prototype.slice.call(listaTiposRel.querySelectorAll('[data-tipo-rel]'));
    var conteoTipoRel = document.getElementById('conteo-tipo-rel');
    function filtrarRel() {
      var v = filtroTipoRel.value;
      var q = normalizar(filtroTextoRel ? filtroTextoRel.value.trim() : '');
      var visibles = 0;
      tarjetasRel.forEach(function (card) {
        var okTipo = !v || card.dataset.tipoRel === v;
        var okTexto = !q || normalizar(card.textContent).indexOf(q) !== -1;
        var ok = okTipo && okTexto;
        card.classList.toggle('oculto', !ok);
        if (ok) visibles++;
      });
      if (conteoTipoRel) {
        conteoTipoRel.textContent = (v || q)
          ? (visibles + ' de ' + tarjetasRel.length + ' tipos')
          : (tarjetasRel.length + ' tipos');
      }
      if (sinResultadosRel) sinResultadosRel.classList.toggle('oculto', visibles !== 0);
    }
    filtroTipoRel.addEventListener('change', filtrarRel);
    if (filtroTextoRel) filtroTextoRel.addEventListener('input', filtrarRel);
    Array.prototype.slice.call(document.querySelectorAll('.filtros a[href^="#tipo-"]')).forEach(function (a) {
      a.addEventListener('click', function () {
        if (filtroTipoRel.value || (filtroTextoRel && filtroTextoRel.value.trim())) {
          filtroTipoRel.value = '';
          if (filtroTextoRel) filtroTextoRel.value = '';
          filtrarRel();
        }
      });
    });
    filtrarRel();
  }

  // Índice de ficha: resaltar la sección visible.
  var indiceFicha = document.querySelector('.indice-ficha');
  if (indiceFicha && 'IntersectionObserver' in window) {
    var enlacesIndice = Array.prototype.slice.call(indiceFicha.querySelectorAll('a[href^="#"]'));
    var porId = {};
    var seccionesObs = [];
    enlacesIndice.forEach(function (a) {
      var id = decodeURIComponent((a.getAttribute('href') || '').slice(1));
      var el = id ? document.getElementById(id) : null;
      if (el) { porId[id] = a; seccionesObs.push(el); }
    });
    if (seccionesObs.length) {
      var observador = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          enlacesIndice.forEach(function (a) { a.removeAttribute('aria-current'); });
          var act = porId[entry.target.id];
          if (act) act.setAttribute('aria-current', 'location');
        });
      }, { rootMargin: '-92px 0px -70% 0px', threshold: 0 });
      seccionesObs.forEach(function (s) { observador.observe(s); });
    }
  }

  // Imprimir / guardar PDF (botones opcionales) y abrir detalles al imprimir.
  Array.prototype.slice.call(document.querySelectorAll('[data-imprimir]')).forEach(function (btn) {
    btn.classList.remove('oculto');
    btn.addEventListener('click', function () { window.print(); });
  });
  window.addEventListener('beforeprint', function () {
    Array.prototype.slice.call(document.querySelectorAll('details.disc-detalles')).forEach(function (d) {
      d.dataset.estabaAbierto = d.open ? '1' : '0';
      d.open = true;
    });
  });
  window.addEventListener('afterprint', function () {
    Array.prototype.slice.call(document.querySelectorAll('details.disc-detalles')).forEach(function (d) {
      if (d.dataset.estabaAbierto === '0') d.open = false;
      delete d.dataset.estabaAbierto;
    });
  });

  // ===== Utilidades para las secciones nuevas =====
  var KEY_INV = 'datherx_academy_investigaciones_v1';
  var KEY_LAB = 'datherx_academy_laboratorios_v1';
  var KEY_RUTAS = 'datherx_academy_rutas_v1';

  function leerJSON(key, porDefecto) {
    try {
      var raw = localStorage.getItem(key);
      if (!raw) return porDefecto;
      var data = JSON.parse(raw);
      return data === null || data === undefined ? porDefecto : data;
    } catch (e) {
      return porDefecto;
    }
  }
  function guardarJSON(key, datos) {
    try {
      localStorage.setItem(key, JSON.stringify(datos));
      return true;
    } catch (e) {
      return false;
    }
  }
  function nuevoId() {
    return 'id-' + Date.now().toString(36) + '-' + Math.random().toString(36).slice(2, 8);
  }
  function descargarJSON(nombre, datos) {
    var blob = new Blob([JSON.stringify(datos, null, 2)], { type: 'application/json' });
    var url = URL.createObjectURL(blob);
    var a = document.createElement('a');
    a.href = url;
    a.download = nombre;
    document.body.appendChild(a);
    a.click();
    a.remove();
    URL.revokeObjectURL(url);
  }
  function crear(tag, clase, texto) {
    var n = document.createElement(tag);
    if (clase) n.className = clase;
    if (texto !== undefined && texto !== null && texto !== '') n.textContent = texto;
    return n;
  }
  function fechaHoy() {
    return new Date().toISOString().slice(0, 10);
  }

  // ===== Explorar: filtros locales =====
  var listaExplorar = document.getElementById('lista-explorar');
  if (listaExplorar) {
    var wrapExplorar = document.getElementById('controles-explorar');
    if (wrapExplorar) wrapExplorar.classList.remove('oculto');
    var fTextoExp = document.getElementById('filtro-explorar');
    var fDiscExp = document.getElementById('filtro-disciplina-explorar');
    var fTipoExp = document.getElementById('filtro-tipo-explorar');
    var fNivelExp = document.getElementById('filtro-nivel-explorar');
    var contExp = document.getElementById('contador-explorar');
    var vacioExp = document.getElementById('sin-resultados-explorar');
    var tarjetasExp = Array.prototype.slice.call(listaExplorar.querySelectorAll('.articulo-card'));
    function filtrarExplorar() {
      var q = normalizar(fTextoExp ? fTextoExp.value.trim() : '');
      var disc = fDiscExp ? fDiscExp.value : '';
      var tipo = fTipoExp ? fTipoExp.value : '';
      var nivel = fNivelExp ? fNivelExp.value : '';
      var visibles = 0;
      tarjetasExp.forEach(function (card) {
        var ok = (!disc || card.dataset.disciplina === disc)
          && (!tipo || card.dataset.tipo === tipo)
          && (!nivel || card.dataset.nivel === nivel)
          && (!q || normalizar(card.dataset.texto || card.textContent).indexOf(q) !== -1);
        card.classList.toggle('oculto', !ok);
        if (ok) visibles++;
      });
      if (contExp) contExp.textContent = visibles + ' de ' + tarjetasExp.length + ' artículos';
      if (vacioExp) vacioExp.classList.toggle('oculto', visibles !== 0);
    }
    [fTextoExp, fDiscExp, fTipoExp, fNivelExp].forEach(function (c) {
      if (!c) return;
      c.addEventListener('input', filtrarExplorar);
      c.addEventListener('change', filtrarExplorar);
    });
    filtrarExplorar();
  }

  // ===== Wiki: filtros de la tabla =====
  var cuerpoWiki = document.querySelector('.tabla-wiki tbody');
  if (cuerpoWiki) {
    var wrapWiki = document.getElementById('controles-wiki');
    if (wrapWiki) wrapWiki.classList.remove('oculto');
    var fTextoWiki = document.getElementById('filtro-wiki');
    var fDiscWiki = document.getElementById('filtro-disciplina-wiki');
    var fTipoWiki = document.getElementById('filtro-tipo-wiki');
    var fEstadoWiki = document.getElementById('filtro-estado-wiki');
    var contWiki = document.getElementById('contador-wiki');
    var vacioWiki = document.getElementById('sin-resultados-wiki');
    var filasWiki = Array.prototype.slice.call(cuerpoWiki.querySelectorAll('tr'));
    function filtrarWiki() {
      var q = normalizar(fTextoWiki ? fTextoWiki.value.trim() : '');
      var disc = fDiscWiki ? fDiscWiki.value : '';
      var tipo = fTipoWiki ? fTipoWiki.value : '';
      var estado = fEstadoWiki ? fEstadoWiki.value : '';
      var visibles = 0;
      filasWiki.forEach(function (tr) {
        var ok = (!disc || tr.dataset.disciplina === disc)
          && (!tipo || tr.dataset.tipo === tipo)
          && (!estado || tr.dataset.estado === estado)
          && (!q || normalizar(tr.dataset.texto || tr.textContent).indexOf(q) !== -1);
        tr.classList.toggle('fila-oculta', !ok);
        if (ok) visibles++;
      });
      if (contWiki) contWiki.textContent = visibles + ' de ' + filasWiki.length + ' artículos';
      if (vacioWiki) vacioWiki.classList.toggle('oculto', visibles !== 0);
    }
    [fTextoWiki, fDiscWiki, fTipoWiki, fEstadoWiki].forEach(function (c) {
      if (!c) return;
      c.addEventListener('input', filtrarWiki);
      c.addEventListener('change', filtrarWiki);
    });
    filtrarWiki();
  }

  // ===== Aprender: constructor de rutas =====
  var datosRutasEl = document.getElementById('datos-rutas');
  var selObjetivo = document.getElementById('objetivo-ruta');
  if (datosRutasEl && selObjetivo) {
    var datosRutas = {};
    try { datosRutas = JSON.parse(datosRutasEl.textContent || '{}'); } catch (e) { datosRutas = {}; }
    var estadoRutas = leerJSON(KEY_RUTAS, { conocidos: {}, objetivo: '' });
    if (!estadoRutas.conocidos || typeof estadoRutas.conocidos !== 'object') estadoRutas.conocidos = {};
    var btnRuta = document.getElementById('btn-construir-ruta');
    var resRuta = document.getElementById('resultado-ruta');
    var msgRuta = document.getElementById('estado-ruta');
    var wrapOcultar = document.getElementById('wrap-ocultar-conocidos');
    var chkOcultar = document.getElementById('ocultar-conocidos');
    var etiquetasNivel = { inicial: 'Inicial', intermedio: 'Intermedio', profundo: 'Profundo' };
    var etiquetasEstado = { verificado: 'Verificado', experiencia: 'Experiencia', simulacion: 'Simulación', propuesta: 'Propuesta' };

    function aplicarOcultarConocidos() {
      if (!resRuta) return;
      var ocultar = chkOcultar && chkOcultar.checked;
      Array.prototype.slice.call(resRuta.querySelectorAll('.ruta-paso')).forEach(function (paso) {
        var conocido = paso.classList.contains('paso-conocido');
        paso.style.display = ocultar && conocido ? 'none' : '';
      });
    }

    function guardarEstadoRutas() {
      guardarJSON(KEY_RUTAS, estadoRutas);
    }

    function construirRuta() {
      var slug = selObjetivo.value;
      if (!resRuta) return;
      resRuta.innerHTML = '';
      if (!slug) {
        resRuta.classList.add('oculto');
        if (wrapOcultar) wrapOcultar.classList.add('oculto');
        if (msgRuta) msgRuta.textContent = 'Elige un artículo para calcular su ruta.';
        return;
      }
      var objetivo = null;
      (datosRutas.objetivos || []).forEach(function (o) {
        if (o.slug === slug) objetivo = o;
      });
      if (!objetivo) {
        resRuta.classList.add('oculto');
        if (msgRuta) msgRuta.textContent = 'Ese artículo no está en rutas.json. Regenera el sitio.';
        return;
      }
      estadoRutas.objetivo = slug;
      guardarEstadoRutas();

      resRuta.appendChild(crear('h3', null, 'Ruta sugerida para: ' + objetivo.titulo));
      var intro = crear('p', 'muted', 'Orden calculado solo con prerrequisitos declarados. Marca lo que ya conoces; la marca se guarda en este navegador.');
      resRuta.appendChild(intro);

      (objetivo.pasos || []).forEach(function (p, idx) {
        var paso = crear('div', 'ruta-paso');
        paso.dataset.slug = p.slug;
        if (estadoRutas.conocidos[p.slug]) paso.classList.add('paso-conocido');

        var chk = document.createElement('input');
        chk.type = 'checkbox';
        chk.checked = !!estadoRutas.conocidos[p.slug];
        chk.id = 'conocido-' + p.slug;
        chk.setAttribute('aria-label', 'Marcar como conocido: ' + p.titulo);
        chk.addEventListener('change', function () {
          if (chk.checked) {
            estadoRutas.conocidos[p.slug] = true;
            paso.classList.add('paso-conocido');
          } else {
            delete estadoRutas.conocidos[p.slug];
            paso.classList.remove('paso-conocido');
          }
          guardarEstadoRutas();
          aplicarOcultarConocidos();
        });

        var cuerpo = crear('div');
        var h4 = crear('h4');
        var enlace = crear('a', 'enlace', (idx + 1) + '. ' + p.titulo);
        enlace.href = p.slug + '.html';
        h4.appendChild(enlace);
        cuerpo.appendChild(h4);
        var meta = crear('span', 'muted',
          p.disciplina + ' · ' + (etiquetasNivel[p.nivel] || p.nivel) + ' · ' + (etiquetasEstado[p.estado] || p.estado));
        cuerpo.appendChild(meta);

        paso.appendChild(chk);
        paso.appendChild(cuerpo);
        resRuta.appendChild(paso);
      });

      resRuta.classList.remove('oculto');
      if (wrapOcultar) wrapOcultar.classList.remove('oculto');
      if (msgRuta) msgRuta.textContent = 'Ruta calculada con ' + (objetivo.pasos || []).length + ' paso(s).';
      aplicarOcultarConocidos();
    }

    if (estadoRutas.objetivo) selObjetivo.value = estadoRutas.objetivo;
    if (btnRuta) btnRuta.addEventListener('click', construirRuta);
    selObjetivo.addEventListener('change', construirRuta);
    if (chkOcultar) chkOcultar.addEventListener('change', aplicarOcultarConocidos);
    if (estadoRutas.objetivo) construirRuta();
  }

  // ===== Investigar: registro local =====
  var formInv = document.getElementById('form-investigacion');
  if (formInv) {
    var listaInv = document.getElementById('lista-investigaciones');
    var sinInv = document.getElementById('sin-investigaciones');
    var msgInv = document.getElementById('estado-investigacion');
    var editandoInv = null;
    var estadosInv = {
      descubierto: 'Descubierto',
      investigado: 'Investigado',
      contrastado: 'Contrastado',
      verificado: 'Verificado',
      publicado: 'Publicado (propuesta)'
    };

    function campoInv(id) { return document.getElementById(id); }

    function pintarInv() {
      if (!listaInv) return;
      var items = leerListaSegura(KEY_INV);
      listaInv.innerHTML = '';
      if (sinInv) sinInv.classList.toggle('oculto', items.length !== 0);
      items.slice().reverse().forEach(function (item) {
        var caja = crear('article', 'item-guardado');
        caja.appendChild(crear('h4', null, item.pregunta || 'Investigación sin pregunta'));
        var meta = crear('div', 'item-meta',
          (item.campo || 'Sin campo') + ' · ' + (estadosInv[item.estado] || item.estado || 'Descubierto') +
          ' · guardado ' + (item.actualizado || item.creado || ''));
        caja.appendChild(meta);
        if (item.conocimientos) {
          var p1 = crear('p', null, 'Lo que ya sé: ' + item.conocimientos);
          caja.appendChild(p1);
        }
        if (item.hipotesis) caja.appendChild(crear('p', null, 'Hipótesis: ' + item.hipotesis));
        if (item.fuentes) {
          caja.appendChild(crear('p', 'muted', 'Fuentes:'));
          var ul = document.createElement('ul');
          String(item.fuentes).split(/\r?\n/).forEach(function (linea) {
            if (linea.trim()) ul.appendChild(crear('li', null, linea.trim()));
          });
          caja.appendChild(ul);
        }
        if (item.conclusiones) caja.appendChild(crear('p', null, 'Conclusiones: ' + item.conclusiones));
        if (item.pendientes) caja.appendChild(crear('p', null, 'Preguntas abiertas: ' + item.pendientes));

        var acciones = crear('div', 'item-acciones');
        var btnEditar = crear('button', 'boton secundario chico', 'Editar');
        btnEditar.type = 'button';
        btnEditar.addEventListener('click', function () {
          editandoInv = item.id;
          campoInv('inv-pregunta').value = item.pregunta || '';
          campoInv('inv-campo').value = item.campo || '';
          campoInv('inv-estado').value = item.estado || 'descubierto';
          campoInv('inv-conocimientos').value = item.conocimientos || '';
          campoInv('inv-hipotesis').value = item.hipotesis || '';
          campoInv('inv-fuentes').value = item.fuentes || '';
          campoInv('inv-conclusiones').value = item.conclusiones || '';
          campoInv('inv-pendientes').value = item.pendientes || '';
          formInv.scrollIntoView({ behavior: 'smooth', block: 'start' });
        });
        var btnBorrar = crear('button', 'boton secundario chico', 'Eliminar');
        btnBorrar.type = 'button';
        btnBorrar.addEventListener('click', function () {
          if (!window.confirm('¿Eliminar esta investigación del navegador?')) return;
          var restantes = leerListaSegura(KEY_INV).filter(function (x) { return x.id !== item.id; });
          guardarListaSegura(KEY_INV, restantes);
          pintarInv();
        });
        acciones.appendChild(btnEditar);
        acciones.appendChild(btnBorrar);
        caja.appendChild(acciones);
        listaInv.appendChild(caja);
      });
    }

    formInv.addEventListener('submit', function (e) {
      e.preventDefault();
      var pregunta = campoInv('inv-pregunta').value.trim();
      if (!pregunta) return;
      var datos = leerListaSegura(KEY_INV);
      var ahora = fechaHoy();
      var registro = {
        id: editandoInv || nuevoId(),
        pregunta: pregunta,
        campo: campoInv('inv-campo').value,
        estado: campoInv('inv-estado').value,
        conocimientos: campoInv('inv-conocimientos').value.trim(),
        hipotesis: campoInv('inv-hipotesis').value.trim(),
        fuentes: campoInv('inv-fuentes').value.trim(),
        conclusiones: campoInv('inv-conclusiones').value.trim(),
        pendientes: campoInv('inv-pendientes').value.trim(),
        creado: ahora,
        actualizado: ahora
      };
      if (editandoInv) {
        datos = datos.map(function (x) {
          if (x.id !== editandoInv) return x;
          registro.creado = x.creado || ahora;
          return registro;
        });
        editandoInv = null;
        if (msgInv) msgInv.textContent = 'Investigación actualizada en este navegador.';
      } else {
        datos.push(registro);
        if (msgInv) msgInv.textContent = 'Investigación guardada solo en este navegador.';
      }
      guardarListaSegura(KEY_INV, datos);
      formInv.reset();
      pintarInv();
    });

    var btnExpInv = document.getElementById('btn-exportar-investigaciones');
    if (btnExpInv) {
      btnExpInv.addEventListener('click', function () {
        descargarJSON('datherx-academy-investigaciones.json', leerListaSegura(KEY_INV));
      });
    }
    pintarInv();
  }

  // ===== Laboratorios: registro local =====
  var formLab = document.getElementById('form-laboratorio');
  if (formLab) {
    var listaLab = document.getElementById('lista-laboratorios');
    var sinLab = document.getElementById('sin-laboratorios');
    var msgLab = document.getElementById('estado-laboratorio');
    var editandoLab = null;
    var campoLab = function (id) { return document.getElementById(id); };

    function pintarLab() {
      if (!listaLab) return;
      var items = leerListaSegura(KEY_LAB);
      listaLab.innerHTML = '';
      if (sinLab) sinLab.classList.toggle('oculto', items.length !== 0);
      items.slice().reverse().forEach(function (item) {
        var caja = crear('article', 'item-guardado');
        caja.appendChild(crear('h4', null, item.titulo || 'Práctica sin título'));
        caja.appendChild(crear('div', 'item-meta',
          (item.fecha || 'sin fecha') + ' · ' + (item.disciplina || 'Sin disciplina')));
        if (item.hipotesis) caja.appendChild(crear('p', null, 'Hipótesis: ' + item.hipotesis));
        if (item.materiales) caja.appendChild(crear('p', null, 'Materiales: ' + item.materiales));
        if (item.procedimiento) caja.appendChild(crear('p', null, 'Procedimiento: ' + item.procedimiento));
        if (item.observaciones) caja.appendChild(crear('p', null, 'Observaciones: ' + item.observaciones));
        if (item.conclusion) caja.appendChild(crear('p', null, 'Conclusión: ' + item.conclusion));
        var acciones = crear('div', 'item-acciones');
        var btnEditar = crear('button', 'boton secundario chico', 'Editar');
        btnEditar.type = 'button';
        btnEditar.addEventListener('click', function () {
          editandoLab = item.id;
          campoLab('lab-titulo').value = item.titulo || '';
          campoLab('lab-fecha').value = item.fecha || '';
          campoLab('lab-disciplina').value = item.disciplina || '';
          campoLab('lab-hipotesis').value = item.hipotesis || '';
          campoLab('lab-materiales').value = item.materiales || '';
          campoLab('lab-procedimiento').value = item.procedimiento || '';
          campoLab('lab-observaciones').value = item.observaciones || '';
          campoLab('lab-conclusion').value = item.conclusion || '';
          formLab.scrollIntoView({ behavior: 'smooth', block: 'start' });
        });
        var btnBorrar = crear('button', 'boton secundario chico', 'Eliminar');
        btnBorrar.type = 'button';
        btnBorrar.addEventListener('click', function () {
          if (!window.confirm('¿Eliminar este registro de laboratorio?')) return;
          var restantes = leerListaSegura(KEY_LAB).filter(function (x) { return x.id !== item.id; });
          guardarListaSegura(KEY_LAB, restantes);
          pintarLab();
        });
        acciones.appendChild(btnEditar);
        acciones.appendChild(btnBorrar);
        caja.appendChild(acciones);
        listaLab.appendChild(caja);
      });
    }

    formLab.addEventListener('submit', function (e) {
      e.preventDefault();
      var titulo = campoLab('lab-titulo').value.trim();
      if (!titulo) return;
      var datos = leerListaSegura(KEY_LAB);
      var ahora = fechaHoy();
      var registro = {
        id: editandoLab || nuevoId(),
        titulo: titulo,
        fecha: campoLab('lab-fecha').value || ahora,
        disciplina: campoLab('lab-disciplina').value,
        hipotesis: campoLab('lab-hipotesis').value.trim(),
        materiales: campoLab('lab-materiales').value.trim(),
        procedimiento: campoLab('lab-procedimiento').value.trim(),
        observaciones: campoLab('lab-observaciones').value.trim(),
        conclusion: campoLab('lab-conclusion').value.trim(),
        creado: ahora,
        actualizado: ahora
      };
      if (editandoLab) {
        datos = datos.map(function (x) {
          if (x.id !== editandoLab) return x;
          registro.creado = x.creado || ahora;
          return registro;
        });
        editandoLab = null;
        if (msgLab) msgLab.textContent = 'Registro actualizado en este navegador.';
      } else {
        datos.push(registro);
        if (msgLab) msgLab.textContent = 'Registro guardado solo en este navegador.';
      }
      guardarListaSegura(KEY_LAB, datos);
      formLab.reset();
      pintarLab();
    });

    var btnExpLab = document.getElementById('btn-exportar-laboratorios');
    if (btnExpLab) {
      btnExpLab.addEventListener('click', function () {
        descargarJSON('datherx-academy-laboratorios.json', leerListaSegura(KEY_LAB));
      });
    }
    pintarLab();
  }

  function leerListaSegura(key) {
    var data = leerJSON(key, []);
    return Array.isArray(data) ? data : [];
  }
  function guardarListaSegura(key, lista) {
    return guardarJSON(key, lista);
  }

  // ===== Mi aprendizaje: panel local =====
  var datosCatalogoEl = document.getElementById('datos-catalogo');
  if (datosCatalogoEl && document.getElementById('resumen-personal')) {
    var catalogo = [];
    try { catalogo = JSON.parse(datosCatalogoEl.textContent || '[]'); } catch (e) { catalogo = []; }
    var mapaCat = {};
    catalogo.forEach(function (a) { mapaCat[a.slug] = a; });
    var etiquetasProg = {
      '': 'Sin marcar',
      consultado: '1 · Información consultada',
      explicado: '2 · Concepto comprendido',
      ejercitado: '3 · Ejercicio realizado',
      verificado: '4 · Resultado verificado'
    };
    var estadosInv = {
      descubierto: 'Descubierto',
      investigado: 'Investigado',
      contrastado: 'Contrastado',
      verificado: 'Verificado',
      publicado: 'Publicado (propuesta)'
    };

    function pintarResumen() {
      var cuaderno = leerCuaderno();
      var fichas = cuaderno.fichas || {};
      var slugsConDatos = Object.keys(fichas).filter(function (s) {
        var r = fichas[s];
        return r && (r.progreso || r.nota);
      });
      var invs = leerListaSegura(KEY_INV);
      var labs = leerListaSegura(KEY_LAB);
      var rutas = leerJSON(KEY_RUTAS, { conocidos: {} });
      var conocidos = rutas && rutas.conocidos ? Object.keys(rutas.conocidos) : [];

      var stA = document.getElementById('stat-articulos');
      var stI = document.getElementById('stat-investigaciones');
      var stL = document.getElementById('stat-laboratorios');
      var stR = document.getElementById('stat-rutas');
      if (stA) stA.textContent = String(slugsConDatos.length);
      if (stI) stI.textContent = String(invs.length);
      if (stL) stL.textContent = String(labs.length);
      if (stR) stR.textContent = String(rutas && rutas.objetivo ? 1 : 0);

      var vacio = document.getElementById('resumen-vacio');
      var hay = slugsConDatos.length || invs.length || labs.length || conocidos.length || (rutas && rutas.objetivo);
      if (vacio) vacio.classList.toggle('oculto', !!hay);

      // Progreso por disciplina
      var contProg = document.getElementById('progreso-disciplinas');
      if (contProg) {
        contProg.innerHTML = '';
        var porDisc = {};
        catalogo.forEach(function (a) {
          if (!porDisc[a.disciplina]) porDisc[a.disciplina] = { total: 0, marcados: [] };
          porDisc[a.disciplina].total++;
          var reg = fichas[a.slug];
          if (reg && (reg.progreso || reg.nota)) porDisc[a.disciplina].marcados.push({ art: a, reg: reg });
        });
        var discConDatos = Object.keys(porDisc).filter(function (d) { return porDisc[d].marcados.length > 0; });
        if (!discConDatos.length) {
          contProg.appendChild(crear('p', 'estado-vacio', 'Aún no has marcado progreso en ningún artículo. Abre un artículo y usa su cuaderno local.'));
        } else {
          discConDatos.sort().forEach(function (d) {
            var info = porDisc[d];
            var caja = crear('div', 'progreso-disciplina');
            var h3 = crear('h3');
            h3.appendChild(crear('span', null, d));
            h3.appendChild(crear('span', null, info.marcados.length + ' de ' + info.total + ' artículos'));
            caja.appendChild(h3);
            var barra = crear('div', 'barra-progreso');
            var relleno = document.createElement('span');
            relleno.style.width = Math.round((info.marcados.length / info.total) * 100) + '%';
            barra.appendChild(relleno);
            caja.appendChild(barra);
            var ul = document.createElement('ul');
            info.marcados.forEach(function (m) {
              var li = document.createElement('li');
              var a = crear('a', 'enlace', m.art.titulo);
              a.href = m.art.slug + '.html';
              li.appendChild(a);
              var detalle = ' — ' + (etiquetasProg[m.reg.progreso] || 'Con nota');
              if (m.reg.nota) detalle += ' · ' + m.reg.nota.slice(0, 120) + (m.reg.nota.length > 120 ? '…' : '');
              li.appendChild(document.createTextNode(detalle));
              ul.appendChild(li);
            });
            caja.appendChild(ul);
            contProg.appendChild(caja);
          });
        }
      }

      // Lista de artículos con progreso
      var listaProg = document.getElementById('lista-progreso');
      if (listaProg) {
        listaProg.innerHTML = '';
        if (slugsConDatos.length) {
          slugsConDatos.sort().forEach(function (slug) {
            var reg = fichas[slug];
            var art = mapaCat[slug];
            var caja = crear('article', 'item-guardado');
            caja.appendChild(crear('h4', null, art ? art.titulo : slug));
            caja.appendChild(crear('div', 'item-meta',
              (art ? art.disciplina : 'Sin disciplina') + ' · ' + (etiquetasProg[reg.progreso] || 'Con nota') +
              (reg.actualizado ? ' · ' + reg.actualizado : '')));
            if (art) {
              var enlace = crear('a', 'enlace', 'Abrir artículo →');
              enlace.href = art.slug + '.html';
              caja.appendChild(enlace);
            }
            if (reg.nota) caja.appendChild(crear('p', null, reg.nota));
            listaProg.appendChild(caja);
          });
        }
      }

      // Investigaciones
      var listaI = document.getElementById('lista-investigaciones-personal');
      if (listaI) {
        listaI.innerHTML = '';
        if (!invs.length) listaI.appendChild(crear('p', 'estado-vacio', 'No hay investigaciones guardadas.'));
        invs.slice().reverse().forEach(function (item) {
          var caja = crear('article', 'item-guardado');
          caja.appendChild(crear('h4', null, item.pregunta || 'Investigación sin pregunta'));
          caja.appendChild(crear('div', 'item-meta',
            (item.campo || 'Sin campo') + ' · ' + (estadosInv[item.estado] || item.estado || '') + ' · ' + (item.actualizado || '')));
          if (item.conclusiones) caja.appendChild(crear('p', null, 'Conclusiones: ' + item.conclusiones));
          if (item.pendientes) caja.appendChild(crear('p', null, 'Preguntas abiertas: ' + item.pendientes));
          listaI.appendChild(caja);
        });
      }

      // Laboratorios
      var listaL = document.getElementById('lista-laboratorios-personal');
      if (listaL) {
        listaL.innerHTML = '';
        if (!labs.length) listaL.appendChild(crear('p', 'estado-vacio', 'No hay registros de laboratorio guardados.'));
        labs.slice().reverse().forEach(function (item) {
          var caja = crear('article', 'item-guardado');
          caja.appendChild(crear('h4', null, item.titulo || 'Práctica sin título'));
          caja.appendChild(crear('div', 'item-meta',
            (item.fecha || 'sin fecha') + ' · ' + (item.disciplina || 'Sin disciplina')));
          if (item.observaciones) caja.appendChild(crear('p', null, 'Observaciones: ' + item.observaciones));
          if (item.conclusion) caja.appendChild(crear('p', null, 'Conclusión: ' + item.conclusion));
          listaL.appendChild(caja);
        });
      }
    }

    var btnExpTodo = document.getElementById('btn-exportar-todo');
    if (btnExpTodo) {
      btnExpTodo.addEventListener('click', function () {
        descargarJSON('datherx-academy-respaldo.json', {
          version: 1,
          exportado: new Date().toISOString(),
          cuaderno: leerCuaderno(),
          investigaciones: leerListaSegura(KEY_INV),
          laboratorios: leerListaSegura(KEY_LAB),
          rutas: leerJSON(KEY_RUTAS, { conocidos: {}, objetivo: '' })
        });
        var st = document.getElementById('estado-respaldo');
        if (st) st.textContent = 'Respaldo exportado.';
      });
    }

    var btnImpTodo = document.getElementById('btn-importar-todo');
    var inputImpTodo = document.getElementById('input-importar-todo');
    if (btnImpTodo && inputImpTodo) {
      btnImpTodo.addEventListener('click', function () { inputImpTodo.click(); });
      inputImpTodo.addEventListener('change', function () {
        var archivo = inputImpTodo.files && inputImpTodo.files[0];
        if (!archivo) return;
        var reader = new FileReader();
        reader.onload = function () {
          var st = document.getElementById('estado-respaldo');
          try {
            var datos = JSON.parse(String(reader.result || ''));
            if (!datos || typeof datos !== 'object') throw new Error('formato');
            if (datos.cuaderno && typeof datos.cuaderno.fichas === 'object') {
              guardarJSON(STORAGE_KEY, { version: 1, fichas: datos.cuaderno.fichas });
            }
            if (Array.isArray(datos.investigaciones)) guardarListaSegura(KEY_INV, datos.investigaciones);
            if (Array.isArray(datos.laboratorios)) guardarListaSegura(KEY_LAB, datos.laboratorios);
            if (datos.rutas && typeof datos.rutas === 'object') guardarJSON(KEY_RUTAS, datos.rutas);
            if (st) st.textContent = 'Respaldo importado. Recargando…';
            pintarResumen();
            setTimeout(function () { window.location.reload(); }, 500);
          } catch (err) {
            if (st) st.textContent = 'El archivo no tiene el formato de respaldo de Academy.';
          }
        };
        reader.readAsText(archivo);
        inputImpTodo.value = '';
      });
    }

    var btnBorrarTodo = document.getElementById('btn-borrar-todo');
    if (btnBorrarTodo) {
      btnBorrarTodo.addEventListener('click', function () {
        if (!window.confirm('¿Borrar todo el estado local de Academy en este navegador? No se puede deshacer sin respaldo.')) return;
        try {
          localStorage.removeItem(STORAGE_KEY);
          localStorage.removeItem(KEY_INV);
          localStorage.removeItem(KEY_LAB);
          localStorage.removeItem(KEY_RUTAS);
        } catch (e) {}
        pintarResumen();
        var st = document.getElementById('estado-respaldo');
        if (st) st.textContent = 'Estado local borrado.';
      });
    }

    pintarResumen();
  }
})();
