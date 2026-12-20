/*
 * DatherX Academia — mejoras progresivas en el navegador.
 * El sitio funciona al 100 % sin JavaScript: esto solo añade filtros locales,
 * botones de copiar, atajos y cuadernos personales guardados únicamente en
 * este dispositivo (localStorage). El núcleo no envía datos a ningún servidor;
 * un proveedor de IA opcional, si se registra, solo se usa al pulsar el botón
 * y con consentimiento explícito.
 */
(function () {
  'use strict';
  var STORAGE_KEY = 'datherx_academy_cuaderno_v1';
  var KEY_INV = 'datherx_academy_investigaciones_v1';
  var KEY_LAB = 'datherx_academy_laboratorios_v1';
  var KEY_RUTAS = 'datherx_academy_rutas_v1';
  var KEY_WIKI_NOTAS = 'datherx_academia_wiki_notas_v1';
  var KEY_WIKI_BORRADORES = 'datherx_academia_wiki_borradores_v1';
  var TIPOS_RELACION_WIKI = [
    'prerrequisito', 'parte_de', 'deriva_de', 'fundamenta', 'evidencia_de',
    'aplicacion_de', 'analogia_con', 'contradice', 'relacionado_con',
    'amplia', 'sustituye', 'revisa'
  ];
  var PATRONES_SENSIBLES = [
    /(?<![\w.-])\/home\/[A-Za-z0-9._-]+\b/,
    /(?<![\w.-])\/run\/media\/[A-Za-z0-9._-]+\b/,
    /\b(?:gho|ghp|ghs|ghu|ghr|github_pat)_[A-Za-z0-9_]{10,}/,
    /\bobsidiana\s*20\d{2}\b/i,
    /\b(?:contrase(?:ña|na)|password|passwd|clave|pin|token|secret)\s*[:=]\s*["']?[A-Za-z0-9][^\s"'`*]{3,}/i
  ];

  // ===== Contrato opcional de IA (algorithm-first, AI-optional) =====
  // El núcleo no carga ningún proveedor ni hace peticiones externas por sí solo.
  // Un proveedor intercambiable se registra con:
  //   window.DatherxAcademia.registrarProveedorIA({
  //     id: 'mi-proveedor', nombre: 'Mi proveedor',
  //     proponer: function (peticion) { return { resumen, fundamentos, ... }; }
  //   });
  // Solo puede proponer un borrador en estado «propuesta»; la página lo marca
  // como no verificado, filtra datos sensibles antes de llamar y nunca publica.
  var proveedorIA = null;
  var DatherxAcademia = window.DatherxAcademia = window.DatherxAcademia || {};
  DatherxAcademia.version = '1';
  DatherxAcademia.contieneDatosSensibles = function (texto) {
    return PATRONES_SENSIBLES.some(function (rx) { return rx.test(String(texto || '')); });
  };
  DatherxAcademia.sanitizarParaIA = function (texto) {
    var s = String(texto === undefined || texto === null ? '' : texto);
    PATRONES_SENSIBLES.forEach(function (rx) {
      s = s.replace(new RegExp(rx.source, rx.flags.indexOf('g') === -1 ? rx.flags + 'g' : rx.flags), '[dato filtrado]');
    });
    return s;
  };
  function avisarProveedorIA() {
    try {
      document.dispatchEvent(new CustomEvent('datherx-academia:ia', {
        detail: proveedorIA ? { id: proveedorIA.id, nombre: proveedorIA.nombre || proveedorIA.id } : null
      }));
    } catch (e) {}
  }
  DatherxAcademia.registrarProveedorIA = function (proveedor) {
    if (!proveedor || typeof proveedor !== 'object' || !proveedor.id || typeof proveedor.proponer !== 'function') {
      throw new Error('Proveedor de IA inválido: requiere id y proponer(peticion).');
    }
    proveedorIA = proveedor;
    avisarProveedorIA();
    return proveedor;
  };
  DatherxAcademia.quitarProveedorIA = function () {
    proveedorIA = null;
    avisarProveedorIA();
  };
  DatherxAcademia.proveedorIA = function () { return proveedorIA; };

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
  function copiarTexto(texto, btn, alListo, alFallar) {
    var antes = btn ? btn.textContent : '';
    function listo() {
      if (btn) {
        btn.textContent = 'Copiado';
        setTimeout(function () { btn.textContent = antes; }, 1600);
      }
      if (typeof alListo === 'function') alListo();
    }
    function fallo() {
      if (btn) {
        btn.textContent = 'No se pudo copiar';
        setTimeout(function () { btn.textContent = antes; }, 2200);
      }
      if (typeof alFallar === 'function') alFallar();
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(texto).then(listo, function () { respaldoCopiar(texto, listo, fallo); });
    } else {
      respaldoCopiar(texto, listo, fallo);
    }
  }
  function respaldoCopiar(texto, listo, fallo) {
    var ta = document.createElement('textarea');
    ta.value = texto;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed';
    ta.style.left = '-9999px';
    document.body.appendChild(ta);
    ta.select();
    var ok = false;
    try { ok = document.execCommand('copy') === true; } catch (e) { ok = false; }
    ta.remove();
    if (ok) listo(); else fallo();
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
  function instalarAtajoBusqueda(input, habilitado) {
    if (!input) return;
    document.addEventListener('keydown', function (e) {
      if (e.key !== '/' || e.ctrlKey || e.metaKey || e.altKey) return;
      var t = e.target;
      if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) return;
      if (habilitado && !habilitado()) return;
      e.preventDefault();
      input.focus();
      input.select();
    });
    input.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && input.value) {
        input.value = '';
        input.dispatchEvent(new Event('input', { bubbles: true }));
      }
    });
  }
  function etiquetaCuaderno(reg) {
    if (!reg) return '';
    var partes = [];
    if (reg.progreso) partes.push(etiquetasEstado[reg.progreso] || reg.progreso);
    if (reg.nota) partes.push('Con nota local');
    return partes.join(' · ');
  }
  function pintarMarcasLocales(contenedor) {
    if (!contenedor) return 0;
    var cuaderno = leerCuaderno();
    var conteo = 0;
    Array.prototype.slice.call(contenedor.querySelectorAll('.marca-local[data-slug]')).forEach(function (marca) {
      var reg = cuaderno.fichas[marca.dataset.slug];
      var texto = etiquetaCuaderno(reg);
      marca.textContent = texto;
      if (texto) conteo++;
    });
    return conteo;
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
      instalarAtajoBusqueda(fDisc, function () {
        return !controles || !controles.classList.contains('oculto');
      });
      var btnLimpiarDisc = document.getElementById('btn-limpiar-disciplinas');
      if (btnLimpiarDisc) {
        btnLimpiarDisc.addEventListener('click', function () {
          if (fDisc.value) {
            fDisc.value = '';
            filtrar();
          }
          fDisc.focus();
        });
      }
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
            if (marca) marca.textContent = etiquetaCuaderno(reg);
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
          descargarJSON('datherx-academia-cuaderno.json', leerCuaderno());
        });
      }

      var inputImp = document.getElementById('input-importar');
      var btnImp = document.getElementById('btn-importar');
      if (btnImp && inputImp) {
        btnImp.addEventListener('click', function () { inputImp.click(); });
        inputImp.addEventListener('change', function () {
          var archivo = inputImp.files && inputImp.files[0];
          if (!archivo) return;
          if (archivo.size > MAX_RESPALDO_BYTES) {
            alert('El archivo de cuaderno supera el límite de 2 MiB.');
            inputImp.value = '';
            return;
          }
          var reader = new FileReader();
          reader.onerror = function () {
            alert('No se pudo leer el archivo de cuaderno.');
            inputImp.value = '';
          };
          reader.onload = function () {
            try {
              var datos = JSON.parse(String(reader.result || ''));
              var validado = validarCuadernoBackup(datos);
              if (!validado.ok) throw new Error(validado.error || 'formato');
              if (!guardarCuaderno(validado.valor)) throw new Error('no se pudo guardar');
              pintarResumen();
            } catch (err) {
              alert('El archivo no tiene el formato de cuaderno de DatherX Academia.');
            }
            inputImp.value = '';
          };
          reader.readAsText(archivo);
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
  function descargarArchivo(nombre, contenido, tipo) {
    var blob = new Blob([contenido], { type: tipo || 'text/plain;charset=utf-8' });
    var url = URL.createObjectURL(blob);
    var a = document.createElement('a');
    a.href = url;
    a.download = nombre;
    document.body.appendChild(a);
    a.click();
    a.remove();
    // Algunos navegadores inician la descarga de forma asíncrona: revocar de
    // inmediato puede cancelarla antes de leer el blob. Se libera tras un margen.
    setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
  }
  function descargarJSON(nombre, datos) {
    descargarArchivo(nombre, JSON.stringify(datos, null, 2), 'application/json');
  }
  function botonChico(texto, accion) {
    var b = crear('button', 'boton secundario chico', texto);
    b.type = 'button';
    b.addEventListener('click', accion);
    return b;
  }
  function slugifyWiki(texto) {
    var s = normalizar(texto).replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').replace(/-{2,}/g, '-');
    if (s.length > 64) s = s.slice(0, 64).replace(/-+$/g, '');
    return s;
  }
  function unaLinea(texto) {
    return String(texto || '').replace(/\s*\r?\n\s*/g, ' ').trim();
  }
  function lineasTexto(texto) {
    return String(texto || '').split(/\r?\n/).map(function (x) { return x.trim(); }).filter(Boolean);
  }
  function recortar(texto, max) {
    var s = unaLinea(texto);
    return s.length > max ? s.slice(0, max - 1).replace(/\s+\S*$/, '') + '…' : s;
  }
  function crear(tag, clase, texto) {
    var n = document.createElement(tag);
    if (clase) n.className = clase;
    if (texto !== undefined && texto !== null && texto !== '') n.textContent = texto;
    return n;
  }
  function fechaHoy() {
    var d = new Date();
    var mes = String(d.getMonth() + 1);
    var dia = String(d.getDate());
    if (mes.length < 2) mes = '0' + mes;
    if (dia.length < 2) dia = '0' + dia;
    return d.getFullYear() + '-' + mes + '-' + dia;
  }
  function textoDeCampo(valor) {
    if (Array.isArray(valor)) return valor.map(function (x) { return String(x || '').trim(); }).filter(Boolean).join('\n');
    if (valor === undefined || valor === null) return '';
    return String(valor);
  }

  // Allowlist de URLs para enlaces construidos desde datos locales.
  function urlSegura(url) {
    var u = String(url || '').trim();
    if (!u) return '';
    if (/[\u0000-\u001f\u007f]/.test(u)) return '';
    if (u.indexOf('//') === 0 || u.charAt(0) === '\\') return '';
    var m = /^([A-Za-z][A-Za-z0-9+.-]*):/.exec(u);
    if (m) {
      var esquema = m[1].toLowerCase();
      return (esquema === 'http' || esquema === 'https') ? u : '';
    }
    return u;
  }
  function asignarHrefSeguro(a, url, respaldo) {
    if (!a) return false;
    var segura = urlSegura(url);
    if (!segura && respaldo) segura = urlSegura(respaldo);
    if (!segura) {
      a.removeAttribute('href');
      return false;
    }
    a.setAttribute('href', segura);
    return true;
  }

  function fechaISOValida(s) {
    if (typeof s !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(s)) return false;
    var y = Number(s.slice(0, 4)), m = Number(s.slice(5, 7)), d = Number(s.slice(8, 10));
    if (y < 1900 || y > 2100 || m < 1 || m > 12 || d < 1 || d > 31) return false;
    var dt = new Date(Date.UTC(y, m - 1, d));
    return dt.getUTCFullYear() === y && dt.getUTCMonth() === m - 1 && dt.getUTCDate() === d;
  }
  function fechaHoraValida(s) {
    if (typeof s !== 'string' || s.length > 40) return false;
    if (fechaISOValida(s)) return true;
    var m = /^(\d{4}-\d{2}-\d{2})T(\d{2}):(\d{2}):(\d{2})(?:\.\d{1,3})?Z$/.exec(s);
    if (!m || !fechaISOValida(m[1])) return false;
    return Number(m[2]) < 24 && Number(m[3]) < 60 && Number(m[4]) < 60;
  }
  function preferirMenosMovimiento() {
    try { return !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches); }
    catch (e) { return false; }
  }
  function desplazarA(el) {
    if (!el || typeof el.scrollIntoView !== 'function') return;
    el.scrollIntoView({ behavior: preferirMenosMovimiento() ? 'auto' : 'smooth', block: 'start' });
  }

  var MAX_RESPALDO_BYTES = 2 * 1024 * 1024;
  var MAX_LISTA_RESPALDO = 500;
  var MAX_TEXTO_RESPALDO = 60000;
  var PROGRESOS_VALIDOS = ['', 'consultado', 'explicado', 'ejercitado', 'verificado'];
  var ESTADOS_INV_VALIDOS = ['descubierto', 'investigado', 'contrastado', 'verificado', 'publicado', 'propuesta'];
  var CAMPOS_LISTA_RESPALDO = {
    investigaciones: ['id', 'pregunta', 'campo', 'estado', 'motivo', 'conocimientos', 'hipotesis', 'fundamentos', 'fuentes', 'acuerdos', 'contradicciones', 'explicacion', 'conclusiones', 'pendientes', 'origen', 'creado', 'actualizado'],
    laboratorios: ['id', 'titulo', 'fecha', 'disciplina', 'hipotesis', 'materiales', 'procedimiento', 'observaciones', 'conclusion', 'creado', 'actualizado'],
    wikiNotas: ['id', 'titulo', 'texto', 'creado', 'actualizado'],
    wikiBorradores: ['id', 'titulo', 'slug', 'tipo', 'disciplina', 'tema', 'nivel', 'estado', 'resumen', 'fundamentos', 'prerrequisitos', 'fuentes', 'limites', 'relaciones', 'notas', 'contenido', 'proyecto', 'version', 'commit', 'origen', 'destino', 'fecha_revision', 'creado', 'actualizado']
  };

  function esObjetoPlano(v) {
    if (!v || typeof v !== 'object' || Array.isArray(v)) return false;
    if (Object.prototype.hasOwnProperty.call(v, '__proto__') ||
        Object.prototype.hasOwnProperty.call(v, 'constructor') ||
        Object.prototype.hasOwnProperty.call(v, 'prototype')) return false;
    return true;
  }
  function slugSeguro(s) {
    return typeof s === 'string' && s.length > 0 && s.length <= 80 && /^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(s);
  }
  function validarCuadernoBackup(datos) {
    if (!esObjetoPlano(datos)) return { ok: false, error: 'cuaderno: se esperaba un objeto' };
    if (datos.version !== 1) return { ok: false, error: 'cuaderno: versión no compatible' };
    if (!esObjetoPlano(datos.fichas)) return { ok: false, error: 'cuaderno: falta el objeto fichas' };
    var claves = Object.keys(datos.fichas);
    if (claves.length > MAX_LISTA_RESPALDO) return { ok: false, error: 'cuaderno: demasiadas fichas' };
    var fichas = {};
    for (var i = 0; i < claves.length; i++) {
      var slug = claves[i];
      if (!slugSeguro(slug)) return { ok: false, error: 'cuaderno: slug inválido' };
      var reg = datos.fichas[slug];
      if (!esObjetoPlano(reg)) return { ok: false, error: 'cuaderno: ficha inválida' };
      var campos = Object.keys(reg);
      for (var j = 0; j < campos.length; j++) {
        if (['progreso', 'nota', 'actualizado'].indexOf(campos[j]) === -1) {
          return { ok: false, error: 'cuaderno: campo desconocido en ficha' };
        }
      }
      var limpio = {};
      if (reg.progreso !== undefined) {
        if (typeof reg.progreso !== 'string' || PROGRESOS_VALIDOS.indexOf(reg.progreso) === -1) {
          return { ok: false, error: 'cuaderno: progreso inválido' };
        }
        limpio.progreso = reg.progreso;
      }
      if (reg.nota !== undefined) {
        if (typeof reg.nota !== 'string' || reg.nota.length > MAX_TEXTO_RESPALDO) {
          return { ok: false, error: 'cuaderno: nota inválida' };
        }
        limpio.nota = reg.nota;
      }
      if (reg.actualizado !== undefined) {
        if (!fechaHoraValida(reg.actualizado)) return { ok: false, error: 'cuaderno: fecha inválida' };
        limpio.actualizado = reg.actualizado;
      }
      fichas[slug] = limpio;
    }
    return { ok: true, valor: { version: 1, fichas: fichas } };
  }
  function validarListaBackup(lista, tipo) {
    if (!Array.isArray(lista)) return { ok: false, error: tipo + ': se esperaba una lista' };
    if (lista.length > MAX_LISTA_RESPALDO) return { ok: false, error: tipo + ': demasiados elementos' };
    var permitidos = CAMPOS_LISTA_RESPALDO[tipo];
    var salida = [];
    for (var i = 0; i < lista.length; i++) {
      var item = lista[i];
      if (!esObjetoPlano(item)) return { ok: false, error: tipo + ': elemento inválido' };
      var claves = Object.keys(item);
      for (var j = 0; j < claves.length; j++) {
        if (permitidos.indexOf(claves[j]) === -1) return { ok: false, error: tipo + ': campo desconocido ' + claves[j] };
      }
      var limpio = {};
      for (var k = 0; k < permitidos.length; k++) {
        var campo = permitidos[k];
        if (!Object.prototype.hasOwnProperty.call(item, campo)) continue;
        var valor = item[campo];
        if (typeof valor !== 'string' || valor.length > MAX_TEXTO_RESPALDO) {
          return { ok: false, error: tipo + ': campo ' + campo + ' inválido' };
        }
        if ((campo === 'creado' || campo === 'actualizado' || campo === 'fecha_revision' || campo === 'fecha') &&
            valor && !fechaHoraValida(valor)) {
          return { ok: false, error: tipo + ': fecha inválida en ' + campo };
        }
        if (tipo === 'investigaciones' && campo === 'estado' && ESTADOS_INV_VALIDOS.indexOf(valor) === -1) {
          return { ok: false, error: tipo + ': estado inválido' };
        }
        limpio[campo] = valor;
      }
      salida.push(limpio);
    }
    return { ok: true, valor: salida };
  }
  function validarRutasBackup(datos) {
    if (!esObjetoPlano(datos)) return { ok: false, error: 'rutas: se esperaba un objeto' };
    var claves = Object.keys(datos);
    for (var i = 0; i < claves.length; i++) {
      if (['conocidos', 'objetivo'].indexOf(claves[i]) === -1) return { ok: false, error: 'rutas: campo desconocido' };
    }
    var salida = { conocidos: {}, objetivo: '' };
    if (datos.conocidos !== undefined) {
      if (!esObjetoPlano(datos.conocidos)) return { ok: false, error: 'rutas: conocidos inválido' };
      var slugs = Object.keys(datos.conocidos);
      if (slugs.length > MAX_LISTA_RESPALDO) return { ok: false, error: 'rutas: demasiados conocidos' };
      for (var j = 0; j < slugs.length; j++) {
        if (!slugSeguro(slugs[j]) || datos.conocidos[slugs[j]] !== true) {
          return { ok: false, error: 'rutas: conocido inválido' };
        }
        salida.conocidos[slugs[j]] = true;
      }
    }
    if (datos.objetivo !== undefined) {
      if (typeof datos.objetivo !== 'string' || (datos.objetivo && !slugSeguro(datos.objetivo))) {
        return { ok: false, error: 'rutas: objetivo inválido' };
      }
      salida.objetivo = datos.objetivo;
    }
    return { ok: true, valor: salida };
  }
  function validarRespaldo(datos) {
    if (!esObjetoPlano(datos)) return { ok: false, error: 'El respaldo debe ser un objeto JSON.' };
    if (datos.version !== 1) return { ok: false, error: 'Versión de respaldo no compatible (se espera 1).' };
    var conocidas = ['version', 'exportado', 'cuaderno', 'investigaciones', 'laboratorios', 'rutas', 'wikiNotas', 'wikiBorradores'];
    var claves = Object.keys(datos);
    for (var i = 0; i < claves.length; i++) {
      if (conocidas.indexOf(claves[i]) === -1) return { ok: false, error: 'El respaldo contiene un campo desconocido: ' + claves[i] };
    }
    if (datos.exportado !== undefined && (typeof datos.exportado !== 'string' || !fechaHoraValida(datos.exportado))) {
      return { ok: false, error: 'La fecha de exportación del respaldo no es válida.' };
    }
    var valor = {};
    var secciones = 0;
    if (Object.prototype.hasOwnProperty.call(datos, 'cuaderno')) {
      var rc = validarCuadernoBackup(datos.cuaderno);
      if (!rc.ok) return rc;
      valor.cuaderno = rc.valor; secciones++;
    }
    var tiposLista = ['investigaciones', 'laboratorios', 'wikiNotas', 'wikiBorradores'];
    for (var t = 0; t < tiposLista.length; t++) {
      var tipo = tiposLista[t];
      if (!Object.prototype.hasOwnProperty.call(datos, tipo)) continue;
      var rl = validarListaBackup(datos[tipo], tipo);
      if (!rl.ok) return rl;
      valor[tipo] = rl.valor; secciones++;
    }
    if (Object.prototype.hasOwnProperty.call(datos, 'rutas')) {
      var rr = validarRutasBackup(datos.rutas);
      if (!rr.ok) return rr;
      valor.rutas = rr.valor; secciones++;
    }
    if (!secciones) return { ok: false, error: 'El respaldo está vacío o incompleto.' };
    return { ok: true, valor: valor };
  }
  function importarRespaldo(datos) {
    var validacion = validarRespaldo(datos);
    if (!validacion.ok) return validacion;
    var mapa = {
      cuaderno: STORAGE_KEY,
      investigaciones: KEY_INV,
      laboratorios: KEY_LAB,
      rutas: KEY_RUTAS,
      wikiNotas: KEY_WIKI_NOTAS,
      wikiBorradores: KEY_WIKI_BORRADORES
    };
    var plan = [];
    Object.keys(mapa).forEach(function (seccion) {
      if (Object.prototype.hasOwnProperty.call(validacion.valor, seccion)) {
        plan.push([mapa[seccion], JSON.stringify(validacion.valor[seccion])]);
      }
    });
    var clavesEstado = [STORAGE_KEY, KEY_INV, KEY_LAB, KEY_RUTAS, KEY_WIKI_NOTAS, KEY_WIKI_BORRADORES];
    var antes = {};
    try {
      clavesEstado.forEach(function (k) { antes[k] = localStorage.getItem(k); });
    } catch (e) {
      return { ok: false, error: 'El almacenamiento local no está disponible.' };
    }
    try {
      plan.forEach(function (par) {
        localStorage.setItem(par[0], par[1]);
        if (localStorage.getItem(par[0]) !== par[1]) throw new Error('lectura de verificación distinta');
      });
      return { ok: true };
    } catch (err) {
      var rollbackOk = true;
      // Primero liberar las seis claves; si no, restaurar una clave grande
      // podría fallar por cuota mientras las claves nuevas siguen ocupando espacio.
      clavesEstado.forEach(function (k) {
        try { localStorage.removeItem(k); } catch (e2) { rollbackOk = false; }
      });
      clavesEstado.forEach(function (k) {
        try {
          if (antes[k] !== null && antes[k] !== undefined) localStorage.setItem(k, antes[k]);
        } catch (e3) { rollbackOk = false; }
      });
      clavesEstado.forEach(function (k) {
        try {
          var actual = localStorage.getItem(k);
          var esperado = (antes[k] === null || antes[k] === undefined) ? null : antes[k];
          if (actual !== esperado) rollbackOk = false;
        } catch (e4) { rollbackOk = false; }
      });
      return {
        ok: false,
        error: 'No se pudo guardar el respaldo; ' + (rollbackOk ? 'se restauró el estado anterior.' : 'el rollback no pudo completarse.'),
        rollbackOk: rollbackOk
      };
    }
  }
  DatherxAcademia.validarRespaldo = function (datos) {
    var r = validarRespaldo(datos);
    return { ok: r.ok, error: r.error || '' };
  };
  DatherxAcademia.importarRespaldo = importarRespaldo;

  function hostsDeFuentes(fuentes) {
    var hosts = [];
    fuentes.forEach(function (linea) {
      var m = /https?:\/\/([^\s/?#)]+)/i.exec(linea);
      if (!m) return;
      var host = m[1].toLowerCase().replace(/^www\./, '').replace(/:\d+$/, '');
      if (host && hosts.indexOf(host) === -1) hosts.push(host);
    });
    return hosts;
  }
  function urlsDeTexto(texto) {
    var urls = [];
    String(texto || '').replace(/https?:\/\/[^\s<>"')]+/gi, function (u) {
      urls.push(u.replace(/[.,;:]+$/, '').replace(/\/+$/, '').toLowerCase());
      return u;
    });
    return urls;
  }
  function validarInvestigacion(d) {
    var avisos = [];
    var fuentesBrutas = lineasTexto(d.fuentes);
    var fuentes = [];
    var vistas = {};
    var urlsVistas = {};
    var repetidas = 0;
    var urlsRepetidas = 0;
    fuentesBrutas.forEach(function (linea) {
      var clave = linea.toLowerCase().replace(/\s+/g, ' ');
      if (vistas[clave]) { repetidas++; return; }
      vistas[clave] = true;
      fuentes.push(linea);
      urlsDeTexto(linea).forEach(function (u) {
        if (urlsVistas[u]) urlsRepetidas++;
        urlsVistas[u] = true;
      });
    });
    var estado = d.estado || 'descubierto';
    if (!String(d.pregunta || '').trim()) {
      avisos.push('Escribe una pregunta de investigación.');
    }
    if (ESTADOS_INV_VALIDOS.indexOf(estado) === -1) {
      avisos.push('El estado de la investigación no es válido.');
    }
    if (repetidas > 0) {
      avisos.push('Hay fuentes repetidas; cada fuente debe ser una referencia distinta.');
    }
    if (urlsRepetidas > 0) {
      avisos.push('Hay una URL repetida; no cuenta como fuente independiente.');
    }
    var cortas = fuentes.filter(function (linea) { return linea.length < 12; }).length;
    if (cortas > 0) {
      avisos.push('Hay ' + cortas + ' fuente(s) demasiado corta(s); incluye autor, título, fecha o URL.');
    }
    if (estado !== 'descubierto' && fuentes.length < 1) {
      avisos.push('Para marcar como «' + estado + '» necesitas al menos una fuente en Fuentes consultadas.');
    }
    var necesitaDos = estado === 'contrastado' || estado === 'verificado' || estado === 'publicado';
    if (necesitaDos && fuentes.length < 2) {
      avisos.push('Para «' + estado + '» hacen falta al menos dos fuentes independientes (tienes ' + fuentes.length + ').');
    }
    var hosts = hostsDeFuentes(fuentes);
    var conUrl = fuentes.filter(function (linea) { return /https?:\/\//i.test(linea); }).length;
    if (necesitaDos && fuentes.length >= 2 && conUrl >= 2 && hosts.length < 2) {
      avisos.push('Las fuentes deben ser independientes: usa al menos dos dominios distintos, no dos páginas del mismo sitio.');
    }
    if ((estado === 'verificado' || estado === 'publicado') && !String(d.conclusiones || '').trim()) {
      avisos.push('Para «' + estado + '» escribe también tus conclusiones provisionales.');
    }
    var texto = [
      d.pregunta, d.motivo, d.conocimientos, d.hipotesis, d.fundamentos,
      d.fuentes, d.acuerdos, d.contradicciones, d.explicacion, d.conclusiones, d.pendientes
    ].join('\n');
    if (DatherxAcademia.contieneDatosSensibles(texto)) {
      avisos.push('Parece incluir una ruta personal o un dato sensible; quítalo antes de guardarlo.');
    }
    return avisos;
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
    var btnLimpiarExp = document.getElementById('btn-limpiar-explorar');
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
    if (btnLimpiarExp) {
      btnLimpiarExp.addEventListener('click', function () {
        if (fTextoExp) fTextoExp.value = '';
        if (fDiscExp) fDiscExp.value = '';
        if (fTipoExp) fTipoExp.value = '';
        if (fNivelExp) fNivelExp.value = '';
        filtrarExplorar();
        if (fTextoExp) fTextoExp.focus();
      });
    }
    instalarAtajoBusqueda(fTextoExp, function () {
      return !wrapExplorar || !wrapExplorar.classList.contains('oculto');
    });
    pintarMarcasLocales(listaExplorar);
    filtrarExplorar();
  }

  // ===== Wiki: filtros, orden y marcas locales de la tabla =====
  var cuerpoWiki = document.querySelector('.tabla-wiki tbody');
  var slugsCatalogoWiki = {};
  if (cuerpoWiki) {
    var wrapWiki = document.getElementById('controles-wiki');
    if (wrapWiki) wrapWiki.classList.remove('oculto');
    var fTextoWiki = document.getElementById('filtro-wiki');
    var fDiscWiki = document.getElementById('filtro-disciplina-wiki');
    var fTipoWiki = document.getElementById('filtro-tipo-wiki');
    var fEstadoWiki = document.getElementById('filtro-estado-wiki');
    var fNivelWiki = document.getElementById('filtro-nivel-wiki');
    var fOrdenWiki = document.getElementById('orden-wiki');
    var btnLimpiarWiki = document.getElementById('btn-limpiar-wiki');
    var contWiki = document.getElementById('contador-wiki');
    var vacioWiki = document.getElementById('sin-resultados-wiki');
    var btnInvestigarFiltro = document.getElementById('btn-investigar-tema-filtro');
    var filasWiki = Array.prototype.slice.call(cuerpoWiki.querySelectorAll('tr'));
    filasWiki.forEach(function (tr, i) {
      tr.dataset.indice = String(i);
      if (tr.dataset.slug) slugsCatalogoWiki[tr.dataset.slug] = true;
    });

    function compararFilasWiki(a, b) {
      var orden = fOrdenWiki ? fOrdenWiki.value : 'catalogo';
      var res = 0;
      if (orden === 'titulo') {
        res = String(a.dataset.titulo || '').localeCompare(String(b.dataset.titulo || ''), 'es', { sensitivity: 'base' });
      } else if (orden === 'reciente') {
        res = String(b.dataset.fecha || '').localeCompare(String(a.dataset.fecha || ''));
      } else if (orden === 'antigua') {
        res = String(a.dataset.fecha || '').localeCompare(String(b.dataset.fecha || ''));
      } else if (orden === 'relaciones') {
        res = Number(b.dataset.relaciones || 0) - Number(a.dataset.relaciones || 0);
      } else if (orden === 'fuentes') {
        res = Number(b.dataset.fuentes || 0) - Number(a.dataset.fuentes || 0);
      }
      if (res === 0) res = Number(a.dataset.indice || 0) - Number(b.dataset.indice || 0);
      return res;
    }
    function ordenarWiki() {
      var orden = fOrdenWiki ? fOrdenWiki.value : 'catalogo';
      var ordenadas = filasWiki.slice();
      if (orden !== 'catalogo') ordenadas.sort(compararFilasWiki);
      ordenadas.forEach(function (tr) { cuerpoWiki.appendChild(tr); });
    }
    function filtrarWiki() {
      var q = normalizar(fTextoWiki ? fTextoWiki.value.trim() : '');
      var disc = fDiscWiki ? fDiscWiki.value : '';
      var tipo = fTipoWiki ? fTipoWiki.value : '';
      var estado = fEstadoWiki ? fEstadoWiki.value : '';
      var nivel = fNivelWiki ? fNivelWiki.value : '';
      var visibles = 0;
      filasWiki.forEach(function (tr) {
        var ok = (!disc || tr.dataset.disciplina === disc)
          && (!tipo || tr.dataset.tipo === tipo)
          && (!estado || tr.dataset.estado === estado)
          && (!nivel || tr.dataset.nivel === nivel)
          && (!q || normalizar(tr.dataset.texto || tr.textContent).indexOf(q) !== -1);
        tr.classList.toggle('fila-oculta', !ok);
        if (ok) visibles++;
      });
      if (contWiki) contWiki.textContent = visibles + ' de ' + filasWiki.length + ' artículos';
      if (vacioWiki) vacioWiki.classList.toggle('oculto', visibles !== 0);
      if (btnInvestigarFiltro) btnInvestigarFiltro.classList.toggle('oculto', !(visibles === 0 && q));
    }
    function aplicarWiki() {
      ordenarWiki();
      filtrarWiki();
    }
    [fTextoWiki, fDiscWiki, fTipoWiki, fEstadoWiki, fNivelWiki].forEach(function (c) {
      if (!c) return;
      c.addEventListener('input', filtrarWiki);
      c.addEventListener('change', filtrarWiki);
    });
    if (fOrdenWiki) fOrdenWiki.addEventListener('change', ordenarWiki);
    if (btnLimpiarWiki) {
      btnLimpiarWiki.addEventListener('click', function () {
        if (fTextoWiki) fTextoWiki.value = '';
        if (fDiscWiki) fDiscWiki.value = '';
        if (fTipoWiki) fTipoWiki.value = '';
        if (fEstadoWiki) fEstadoWiki.value = '';
        if (fNivelWiki) fNivelWiki.value = '';
        if (fOrdenWiki) fOrdenWiki.value = 'catalogo';
        aplicarWiki();
        if (fTextoWiki) fTextoWiki.focus();
      });
    }
    if (btnInvestigarFiltro) {
      btnInvestigarFiltro.addEventListener('click', function () {
        var consulta = fTextoWiki ? fTextoWiki.value.trim() : '';
        var campo = fDiscWiki ? fDiscWiki.value : '';
        document.dispatchEvent(new CustomEvent('datherx-academia:buscar-tema', {
          detail: { pregunta: consulta, campo: campo }
        }));
      });
    }
    instalarAtajoBusqueda(fTextoWiki, function () {
      return !wrapWiki || !wrapWiki.classList.contains('oculto');
    });
    pintarMarcasLocales(cuerpoWiki);
    aplicarWiki();
  }

  // ===== Wiki: mesa de trabajo (notas libres, borradores y Markdown) =====
  var mesaWiki = document.getElementById('mesa-wiki');
  if (mesaWiki) {
    mesaWiki.classList.remove('oculto');

    // --- Notas libres ---
    var formNota = document.getElementById('form-nota-wiki');
    var notaTitulo = document.getElementById('nota-titulo');
    var notaTexto = document.getElementById('nota-texto');
    var btnCancelarNota = document.getElementById('btn-cancelar-nota');
    var estadoNota = document.getElementById('estado-nota-wiki');
    var listaNotas = document.getElementById('lista-notas-wiki');
    var sinNotas = document.getElementById('sin-notas-wiki');
    var editandoNotaId = null;

    function mensajeNota(texto) {
      if (estadoNota) estadoNota.textContent = texto || '';
    }
    function reiniciarNotaForm() {
      editandoNotaId = null;
      if (formNota) formNota.reset();
      if (btnCancelarNota) btnCancelarNota.classList.add('oculto');
      var btn = formNota ? formNota.querySelector('button[type="submit"]') : null;
      if (btn) btn.textContent = 'Guardar nota';
    }
    function pintarNotasWiki() {
      if (!listaNotas) return;
      var notas = leerListaSegura(KEY_WIKI_NOTAS);
      if (sinNotas) sinNotas.classList.toggle('oculto', notas.length !== 0);
      listaNotas.innerHTML = '';
      notas.slice().reverse().forEach(function (nota) {
        var caja = crear('article', 'item-guardado');
        caja.appendChild(crear('h4', null, nota.titulo || 'Nota sin título'));
        caja.appendChild(crear('div', 'item-meta',
          'Nota libre · actualizada ' + (nota.actualizado || nota.creado || '')));
        if (nota.texto) caja.appendChild(crear('p', 'item-texto', nota.texto));
        var acciones = crear('div', 'item-acciones');
        acciones.appendChild(botonChico('Usar en borrador', function () {
          if (borTitulo && !borTitulo.value.trim()) borTitulo.value = nota.titulo || '';
          if (borNotas) {
            var previo = borNotas.value.trim();
            borNotas.value = previo
              ? previo + '\n\n' + (nota.texto || '')
              : (nota.texto || '');
          }
          if (borTitulo && !slugEditadoWiki) {
            if (borSlug) borSlug.value = slugifyWiki(borTitulo.value);
          }
          actualizarPreviewWiki();
          if (estadoBorrador) estadoBorrador.textContent = 'Nota añadida al borrador. Revisa y completa los campos antes de guardarlo.';
          desplazarA(formBorrador);
        }));
        acciones.appendChild(botonChico('Editar', function () {
          editandoNotaId = nota.id;
          if (notaTitulo) notaTitulo.value = nota.titulo || '';
          if (notaTexto) notaTexto.value = nota.texto || '';
          if (btnCancelarNota) btnCancelarNota.classList.remove('oculto');
          var btn = formNota ? formNota.querySelector('button[type="submit"]') : null;
          if (btn) btn.textContent = 'Actualizar nota';
          mensajeNota('Editando nota: «' + (nota.titulo || '') + '».');
          desplazarA(formNota);
          if (notaTitulo) notaTitulo.focus({ preventScroll: true });
        }));
        acciones.appendChild(botonChico('Eliminar', function () {
          if (!window.confirm('¿Eliminar esta nota libre del navegador?')) return;
          var restantes = leerListaSegura(KEY_WIKI_NOTAS).filter(function (x) { return x.id !== nota.id; });
          if (!guardarListaSegura(KEY_WIKI_NOTAS, restantes)) {
            mensajeNota('No se pudo eliminar la nota (almacenamiento bloqueado).');
            return;
          }
          if (editandoNotaId === nota.id) reiniciarNotaForm();
          pintarNotasWiki();
          mensajeNota('Nota eliminada de este navegador.');
        }));
        caja.appendChild(acciones);
        listaNotas.appendChild(caja);
      });
    }
    if (formNota) {
      formNota.addEventListener('submit', function (e) {
        e.preventDefault();
        if (!notaTitulo) return;
        var titulo = notaTitulo.value.trim();
        if (!titulo) {
          mensajeNota('Escribe un título para la nota.');
          notaTitulo.focus();
          return;
        }
        var ahora = fechaHoy();
        var lista = leerListaSegura(KEY_WIKI_NOTAS);
        var registro = {
          id: editandoNotaId || nuevoId(),
          titulo: titulo,
          texto: notaTexto ? notaTexto.value.trim() : '',
          actualizado: ahora
        };
        if (editandoNotaId) {
          var encontrada = false;
          lista = lista.map(function (x) {
            if (x.id !== editandoNotaId) return x;
            encontrada = true;
            registro.creado = x.creado || ahora;
            return registro;
          });
          if (!encontrada) {
            registro.creado = ahora;
            lista.push(registro);
          }
          mensajeNota('Nota actualizada en este navegador.');
        } else {
          registro.creado = ahora;
          lista.push(registro);
          mensajeNota('Nota guardada solo en este navegador.');
        }
        if (!guardarListaSegura(KEY_WIKI_NOTAS, lista)) {
          mensajeNota('No se pudo guardar: almacenamiento lleno o bloqueado.');
          return;
        }
        reiniciarNotaForm();
        pintarNotasWiki();
      });
    }
    if (btnCancelarNota) {
      btnCancelarNota.addEventListener('click', function () {
        reiniciarNotaForm();
        mensajeNota('Edición de nota cancelada.');
      });
    }

    // --- Partir de una investigación guardada ---
    var selImportarInv = document.getElementById('importar-investigacion');
    var btnImportarInv = document.getElementById('btn-importar-investigacion');
    var estadoImportarWiki = document.getElementById('estado-importar-wiki');
    function poblarImportarWiki() {
      if (!selImportarInv) return;
      var invs = leerListaSegura(KEY_INV);
      selImportarInv.innerHTML = '';
      var vacio = document.createElement('option');
      vacio.value = '';
      vacio.textContent = invs.length ? 'Elige una investigación…' : 'No hay investigaciones guardadas';
      selImportarInv.appendChild(vacio);
      invs.slice().reverse().forEach(function (item) {
        var opt = document.createElement('option');
        opt.value = String(invs.indexOf(item));
        var etiqueta = item.pregunta || 'Sin pregunta';
        if (etiqueta.length > 84) etiqueta = etiqueta.slice(0, 83) + '…';
        opt.textContent = etiqueta + (item.campo ? ' · ' + item.campo : '');
        selImportarInv.appendChild(opt);
      });
      selImportarInv.disabled = invs.length === 0;
      if (btnImportarInv) btnImportarInv.disabled = invs.length === 0;
    }
    if (btnImportarInv && selImportarInv) {
      btnImportarInv.addEventListener('click', function () {
        if (!selImportarInv.value) {
          if (estadoImportarWiki) estadoImportarWiki.textContent = 'Elige primero una investigación guardada.';
          return;
        }
        var invs = leerListaSegura(KEY_INV);
        var item = invs[Number(selImportarInv.value)];
        if (!item) {
          if (estadoImportarWiki) estadoImportarWiki.textContent = 'No se encontró esa investigación. Recarga la página.';
          return;
        }
        llenarBorradorDesdeInvestigacion(item);
        if (estadoImportarWiki) estadoImportarWiki.textContent = 'Investigación cargada en el borrador. Revisa fuentes y límites antes de guardarlo.';
      });
    }

    // --- Borrador de artículo ---
    var formBorrador = document.getElementById('form-borrador-wiki');
    var borTitulo = document.getElementById('bor-titulo');
    var borSlug = document.getElementById('bor-slug');
    var borDisciplina = document.getElementById('bor-disciplina');
    var borTema = document.getElementById('bor-tema');
    var borTipo = document.getElementById('bor-tipo');
    var borNivel = document.getElementById('bor-nivel');
    var borEstado = document.getElementById('bor-estado');
    var borResumen = document.getElementById('bor-resumen');
    var borFundamentos = document.getElementById('bor-fundamentos');
    var borPrerrequisitos = document.getElementById('bor-prerrequisitos');
    var borFuentes = document.getElementById('bor-fuentes');
    var borLimites = document.getElementById('bor-limites');
    var borRelaciones = document.getElementById('bor-relaciones');
    var borNotas = document.getElementById('bor-notas');
    var borContenido = document.getElementById('bor-contenido');
    var borProyecto = document.getElementById('bor-proyecto');
    var borVersion = document.getElementById('bor-version');
    var borCommit = document.getElementById('bor-commit');
    var borOrigen = document.getElementById('bor-origen');
    var borDestino = document.getElementById('bor-destino');
    var borCamposCaso = document.getElementById('bor-campos-caso');
    var borCamposConexion = document.getElementById('bor-campos-conexion');
    var estadoBorrador = document.getElementById('estado-borrador-wiki');
    var previewBorrador = document.getElementById('preview-borrador');
    var avisosBorrador = document.getElementById('avisos-borrador');
    var btnVaciarBorrador = document.getElementById('btn-vaciar-borrador');
    var btnCopiarBorrador = document.getElementById('btn-copiar-borrador');
    var btnDescargarBorrador = document.getElementById('btn-descargar-borrador');
    var btnExportarWiki = document.getElementById('btn-exportar-wiki');
    var listaBorradores = document.getElementById('lista-borradores-wiki');
    var sinBorradores = document.getElementById('sin-borradores-wiki');
    var editandoBorradorId = null;
    var slugEditadoWiki = false;

    function campoBorrador(id) {
      var el = document.getElementById(id);
      return el ? String(el.value || '').trim() : '';
    }
    function leerFormularioBorrador() {
      return {
        titulo: campoBorrador('bor-titulo'),
        slug: campoBorrador('bor-slug'),
        tipo: campoBorrador('bor-tipo') || 'fundamento',
        disciplina: campoBorrador('bor-disciplina'),
        tema: campoBorrador('bor-tema'),
        nivel: campoBorrador('bor-nivel') || 'inicial',
        estado: campoBorrador('bor-estado') || 'propuesta',
        resumen: campoBorrador('bor-resumen'),
        fundamentos: campoBorrador('bor-fundamentos'),
        prerrequisitos: campoBorrador('bor-prerrequisitos'),
        fuentes: campoBorrador('bor-fuentes'),
        limites: campoBorrador('bor-limites'),
        relaciones: campoBorrador('bor-relaciones'),
        notas: campoBorrador('bor-notas'),
        contenido: campoBorrador('bor-contenido'),
        proyecto: campoBorrador('bor-proyecto'),
        version: campoBorrador('bor-version'),
        commit: campoBorrador('bor-commit'),
        origen: campoBorrador('bor-origen'),
        destino: campoBorrador('bor-destino')
      };
    }
    function asignarCampo(id, valor) {
      var el = document.getElementById(id);
      if (el) el.value = valor === undefined || valor === null ? '' : String(valor);
    }
    function sincronizarTipoBorrador() {
      if (!borTipo) return;
      var tipo = borTipo.value;
      if (borCamposCaso) borCamposCaso.classList.toggle('oculto', tipo !== 'caso');
      if (borCamposConexion) borCamposConexion.classList.toggle('oculto', tipo !== 'conexion');
    }
    function construirMarkdown(b) {
      var out = ['---'];
      function simple(clave, valor) {
        out.push(clave + ': ' + unaLinea(valor));
      }
      function lista(clave, crudo) {
        out.push(clave + ':');
        lineasTexto(crudo).forEach(function (item) {
          out.push('  - ' + unaLinea(item));
        });
      }
      simple('titulo', b.titulo);
      simple('slug', b.slug);
      simple('tipo', b.tipo);
      simple('disciplina', b.disciplina);
      simple('tema', b.tema);
      simple('nivel', b.nivel);
      simple('estado', b.estado);
      simple('fecha_revision', fechaHoy());
      simple('resumen', b.resumen);
      lista('prerrequisitos', b.prerrequisitos);
      lista('fundamentos', b.fundamentos);
      lista('fuentes', b.fuentes);
      lista('limites', b.limites);
      if (b.tipo === 'caso') {
        simple('proyecto', b.proyecto);
        simple('version', b.version);
        simple('commit', b.commit);
      }
      if (b.tipo === 'conexion') {
        simple('origen', b.origen);
        simple('destino', b.destino);
      }
      if (lineasTexto(b.relaciones).length) lista('relaciones', b.relaciones);
      out.push('---');

      var cuerpo = String(b.contenido || '').trim();
      if (!cuerpo) {
        var partes = [];
        partes.push('## Qué vas a encontrar aquí');
        partes.push('');
        partes.push(unaLinea(b.resumen) || '[Escribe un resumen claro de lo que permite comprender esta ficha.]');
        partes.push('');
        if (String(b.notas || '').trim()) {
          partes.push('## Notas de investigación');
          partes.push('');
          partes.push(String(b.notas).trim());
          partes.push('');
        }
        partes.push('## Desarrollo paso a paso');
        partes.push('');
        var fund = lineasTexto(b.fundamentos);
        if (fund.length) {
          fund.forEach(function (f, i) { partes.push((i + 1) + '. ' + f); });
        } else {
          partes.push('1. [Desarrolla el primer fundamento con un ejemplo concreto.]');
        }
        partes.push('');
        if (b.tipo === 'practica') {
          partes.push('## Materiales y nivel de riesgo');
          partes.push('');
          partes.push('- Materiales: [por completar]');
          partes.push('- Nivel de riesgo: [bajo, medio o alto; por qué]');
          partes.push('- Condiciones y límites para hacerla en un entorno aislado.');
          partes.push('');
        } else if (b.tipo === 'caso') {
          partes.push('## Contexto original y qué se puede transferir');
          partes.push('');
          partes.push('[Describe qué pertenece al caso original y qué puede transferirse a otras disciplinas.]');
          partes.push('');
        } else if (b.tipo === 'conexion') {
          partes.push('## Qué ilumina la analogía, diferencias y límites');
          partes.push('');
          partes.push('[Explica la analogía, sus diferencias reales y dónde deja de ser válida.]');
          partes.push('');
        }
        partes.push('## Cómo comprobar lo aprendido');
        partes.push('');
        partes.push('- [Pregunta o ejercicio verificable, no solo leer.]');
        partes.push('');
        partes.push('## Preguntas para seguir explorando');
        partes.push('');
        partes.push('- ¿Qué pasaría si...?');
        partes.push('- ¿Con qué otra disciplina se relaciona esto y por qué?');
        cuerpo = partes.join('\n');
      }
      return out.join('\n') + '\n\n' + cuerpo + '\n';
    }
    function avisosDeBorrador(b, md) {
      var avisos = [];
      var faltan = [];
      if (!b.titulo) faltan.push('título');
      if (!b.slug) faltan.push('slug');
      if (!b.disciplina) faltan.push('disciplina');
      if (!b.tema) faltan.push('tema');
      if (!b.resumen) faltan.push('resumen');
      if (faltan.length) avisos.push('Faltan campos: ' + faltan.join(', '));
      if (b.slug && !/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(b.slug)) {
        avisos.push('Slug inválido: usa minúsculas, números y guiones');
      }
      var listasFaltan = [];
      if (!lineasTexto(b.prerrequisitos).length) listasFaltan.push('prerrequisitos');
      if (!lineasTexto(b.fundamentos).length) listasFaltan.push('fundamentos');
      if (!lineasTexto(b.fuentes).length) listasFaltan.push('fuentes');
      if (!lineasTexto(b.limites).length) listasFaltan.push('limites');
      if (listasFaltan.length) avisos.push('Faltan listas: ' + listasFaltan.join(', '));
      lineasTexto(b.relaciones).forEach(function (rel) {
        var partes = rel.split(':');
        var tipo = (partes[0] || '').trim();
        var destino = (partes[1] || '').trim();
        if (!tipo || !destino) {
          avisos.push('Relación incompleta: ' + rel + ' (usa tipo:slug)');
          return;
        }
        if (TIPOS_RELACION_WIKI.indexOf(tipo) === -1) avisos.push('Tipo de relación desconocido: ' + tipo);
        if (!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(destino)) avisos.push('Destino de relación inválido: ' + destino);
        else if (!slugsCatalogoWiki[destino]) avisos.push('Destino «' + destino + '» no existe en el catálogo actual');
        if (tipo === 'prerrequisito' && destino === b.slug) avisos.push('Un artículo no puede ser prerrequisito de sí mismo');
      });
      if (b.tipo === 'caso') {
        if (!b.proyecto || !b.version || !b.commit) avisos.push('Tipo caso requiere proyecto, versión y commit');
        else if (!/^[0-9a-fA-F]{7,40}$/.test(b.commit)) avisos.push('El commit debe ser un hash hexadecimal de 7 a 40 caracteres');
      }
      if (b.tipo === 'conexion' && (!b.origen || !b.destino)) avisos.push('Tipo conexión requiere origen y destino');
      var fin = md.indexOf('\n---\n', 4);
      var cuerpo = fin !== -1 ? md.slice(fin + 5).trim() : md.trim();
      if (cuerpo.length < 80) avisos.push('El cuerpo es demasiado corto (mínimo 80 caracteres)');
      if (DatherxAcademia.contieneDatosSensibles(md)) {
        avisos.push('Parece incluir una ruta personal o dato sensible; quítalo antes de publicar');
      }
      if (normalizar(b.disciplina).indexOf('salud') !== -1 || normalizar(b.disciplina).indexOf('medicina') !== -1) {
        var lim = normalizar(b.limites);
        if (lim.indexOf('diagnostico') === -1 && lim.indexOf('profesional') === -1) {
          avisos.push('Tema de salud: aclara en límites que es educación general y no diagnóstico ni tratamiento profesional');
        }
      }
      return avisos;
    }
    function actualizarPreviewWiki() {
      if (!formBorrador) return;
      var b = leerFormularioBorrador();
      var md = construirMarkdown(b);
      if (previewBorrador) previewBorrador.value = md;
      if (avisosBorrador) {
        var avisos = avisosDeBorrador(b, md);
        if (avisos.length) {
          avisosBorrador.textContent = 'Revisa antes de proponerlo (' + avisos.length + '): ' + avisos.join(' · ');
          avisosBorrador.classList.add('con-avisos');
        } else {
          avisosBorrador.textContent = 'Sin avisos automáticos. Aun así, ejecuta python3 tools/genera-academy.py --check antes de proponerlo.';
          avisosBorrador.classList.remove('con-avisos');
        }
      }
    }
    function llenarFormularioBorrador(b) {
      asignarCampo('bor-titulo', b.titulo);
      asignarCampo('bor-slug', b.slug);
      asignarCampo('bor-tipo', b.tipo || 'fundamento');
      asignarCampo('bor-disciplina', b.disciplina);
      asignarCampo('bor-tema', b.tema);
      asignarCampo('bor-nivel', b.nivel || 'inicial');
      asignarCampo('bor-estado', b.estado || 'propuesta');
      asignarCampo('bor-resumen', b.resumen);
      asignarCampo('bor-fundamentos', b.fundamentos);
      asignarCampo('bor-prerrequisitos', b.prerrequisitos);
      asignarCampo('bor-fuentes', b.fuentes);
      asignarCampo('bor-limites', b.limites);
      asignarCampo('bor-relaciones', b.relaciones);
      asignarCampo('bor-notas', b.notas);
      asignarCampo('bor-contenido', b.contenido);
      asignarCampo('bor-proyecto', b.proyecto);
      asignarCampo('bor-version', b.version);
      asignarCampo('bor-commit', b.commit);
      asignarCampo('bor-origen', b.origen);
      asignarCampo('bor-destino', b.destino);
      sincronizarTipoBorrador();
    }
    function llenarBorradorDesdeInvestigacion(item) {
      if (!formBorrador) return;
      var titulo = unaLinea(item.pregunta || '');
      asignarCampo('bor-titulo', titulo);
      slugEditadoWiki = false;
      asignarCampo('bor-slug', slugifyWiki(titulo));
      asignarCampo('bor-tipo', 'fundamento');
      asignarCampo('bor-disciplina', item.campo && item.campo !== 'Otra' ? item.campo : '');
      asignarCampo('bor-tema', item.tema || '');
      asignarCampo('bor-nivel', 'inicial');
      asignarCampo('bor-estado', 'propuesta');
      var resumenBase = item.conclusiones || item.explicacion || item.hipotesis || item.conocimientos || item.pregunta || '';
      asignarCampo('bor-resumen', recortar(resumenBase, 280));
      var fund = lineasTexto(item.fundamentos);
      if (!fund.length) fund = lineasTexto(item.conocimientos);
      asignarCampo('bor-fundamentos', fund.join('\n'));
      asignarCampo('bor-prerrequisitos', '');
      asignarCampo('bor-fuentes', lineasTexto(item.fuentes).join('\n'));
      var limites = [];
      lineasTexto(item.pendientes).forEach(function (x) {
        limites.push(x.indexOf('Pendiente') === 0 ? x : 'Pendiente de verificar: ' + x);
      });
      lineasTexto(item.contradicciones).forEach(function (x) {
        limites.push(x.indexOf('Contradicción') === 0 ? x : 'Contradicción o laguna: ' + x);
      });
      if (item.estado && item.estado !== 'descubierto') {
        limites.push('Investigación en estado ' + item.estado + '; un borrador en estado propuesta no está verificado.');
      } else {
        limites.push('Borrador en estado propuesta a partir de una investigación local; no verificado ni publicado.');
      }
      asignarCampo('bor-limites', limites.join('\n'));
      asignarCampo('bor-relaciones', '');
      var notas = [];
      if (item.pregunta) notas.push('Pregunta de investigación: ' + unaLinea(item.pregunta));
      if (item.motivo) notas.push('Para qué: ' + unaLinea(item.motivo));
      if (item.conocimientos) notas.push('Lo que ya sabía: ' + unaLinea(item.conocimientos));
      if (item.hipotesis) notas.push('Hipótesis inicial: ' + unaLinea(item.hipotesis));
      if (item.fundamentos) notas.push('Fundamentos necesarios: ' + unaLinea(item.fundamentos));
      if (item.acuerdos) notas.push('Acuerdos entre fuentes: ' + unaLinea(item.acuerdos));
      if (item.contradicciones) notas.push('Contradicciones o lagunas: ' + unaLinea(item.contradicciones));
      if (item.explicacion) notas.push('Explicación fundamentada: ' + unaLinea(item.explicacion));
      if (item.conclusiones) notas.push('Conclusiones provisionales: ' + unaLinea(item.conclusiones));
      if (item.pendientes) notas.push('Preguntas abiertas: ' + unaLinea(item.pendientes));
      asignarCampo('bor-notas', notas.join('\n\n'));
      asignarCampo('bor-contenido', '');
      asignarCampo('bor-proyecto', '');
      asignarCampo('bor-version', '');
      asignarCampo('bor-commit', '');
      asignarCampo('bor-origen', '');
      asignarCampo('bor-destino', '');
      editandoBorradorId = null;
      sincronizarTipoBorrador();
      actualizarPreviewWiki();
      desplazarA(formBorrador);
    }

    function reiniciarBorradorWiki(mostrarMensaje) {
      if (formBorrador) formBorrador.reset();
      editandoBorradorId = null;
      slugEditadoWiki = false;
      asignarCampo('bor-tipo', 'fundamento');
      asignarCampo('bor-nivel', 'inicial');
      asignarCampo('bor-estado', 'propuesta');
      sincronizarTipoBorrador();
      actualizarPreviewWiki();
      if (mostrarMensaje && estadoBorrador) estadoBorrador.textContent = 'Formulario vaciado. Puedes empezar otro borrador.';
    }
    function pintarBorradoresWiki() {
      if (!listaBorradores) return;
      var borradores = leerListaSegura(KEY_WIKI_BORRADORES);
      if (sinBorradores) sinBorradores.classList.toggle('oculto', borradores.length !== 0);
      listaBorradores.innerHTML = '';
      var nombresTipo = {
        fundamento: 'Fundamento', caso: 'Caso', disciplina: 'Disciplina',
        conexion: 'Conexión', practica: 'Práctica'
      };
      var nombresEstado = {
        verificado: 'Verificado', experiencia: 'Experiencia',
        simulacion: 'Simulación', propuesta: 'Propuesta'
      };
      borradores.slice().reverse().forEach(function (item) {
        var caja = crear('article', 'item-guardado');
        caja.appendChild(crear('h4', null, item.titulo || 'Borrador sin título'));
        caja.appendChild(crear('div', 'item-meta', [
          nombresTipo[item.tipo] || item.tipo || 'Fundamento',
          item.disciplina || 'Sin disciplina',
          nombresEstado[item.estado] || item.estado || 'Propuesta',
          'actualizado ' + (item.actualizado || '')
        ].join(' · ')));
        if (item.slug) caja.appendChild(crear('div', 'item-meta', 'Archivo: ' + item.slug + '.md'));
        if (item.resumen) caja.appendChild(crear('p', null, item.resumen));
        var acciones = crear('div', 'item-acciones');
        acciones.appendChild(botonChico('Editar', function () {
          llenarFormularioBorrador(item);
          editandoBorradorId = item.id || null;
          slugEditadoWiki = !!(item.slug && item.slug.trim());
          actualizarPreviewWiki();
          if (estadoBorrador) estadoBorrador.textContent = 'Editando borrador: «' + (item.titulo || '') + '».';
          desplazarA(formBorrador);
          if (borTitulo) borTitulo.focus({ preventScroll: true });
        }));
        acciones.appendChild(botonChico('Descargar .md', function () {
          var md = construirMarkdown(item);
          var nombre = (item.slug && /^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(item.slug)) ? item.slug : 'borrador';
          descargarArchivo(nombre + '.md', md, 'text/markdown;charset=utf-8');
          if (estadoBorrador) estadoBorrador.textContent = 'Archivo ' + nombre + '.md descargado.';
        }));
        acciones.appendChild(botonChico('Eliminar', function () {
          if (!window.confirm('¿Eliminar este borrador del navegador?')) return;
          var restantes = leerListaSegura(KEY_WIKI_BORRADORES).filter(function (x) { return x.id !== item.id; });
          if (!guardarListaSegura(KEY_WIKI_BORRADORES, restantes)) {
            if (estadoBorrador) estadoBorrador.textContent = 'No se pudo eliminar (almacenamiento bloqueado).';
            return;
          }
          if (editandoBorradorId === item.id) reiniciarBorradorWiki(false);
          pintarBorradoresWiki();
          if (estadoBorrador) estadoBorrador.textContent = 'Borrador eliminado de este navegador.';
        }));
        caja.appendChild(acciones);
        listaBorradores.appendChild(caja);
      });
    }

    if (formBorrador) {
      if (borTitulo) {
        borTitulo.addEventListener('input', function () {
          if (!slugEditadoWiki && borSlug) borSlug.value = slugifyWiki(borTitulo.value);
        });
      }
      if (borSlug) {
        borSlug.addEventListener('input', function () {
          slugEditadoWiki = borSlug.value.trim() !== '';
        });
      }
      formBorrador.addEventListener('input', function () { actualizarPreviewWiki(); });
      formBorrador.addEventListener('change', function () {
        sincronizarTipoBorrador();
        actualizarPreviewWiki();
      });
      formBorrador.addEventListener('submit', function (e) {
        e.preventDefault();
        var datos = leerFormularioBorrador();
        if (!datos.titulo) {
          if (estadoBorrador) estadoBorrador.textContent = 'Escribe al menos un título para guardar el borrador.';
          if (borTitulo) borTitulo.focus();
          return;
        }
        var lista = leerListaSegura(KEY_WIKI_BORRADORES);
        var ahora = fechaHoy();
        var registro = datos;
        registro.id = editandoBorradorId || nuevoId();
        registro.fecha_revision = ahora;
        registro.actualizado = ahora;
        if (editandoBorradorId) {
          var encontrado = false;
          lista = lista.map(function (x) {
            if (x.id !== editandoBorradorId) return x;
            encontrado = true;
            registro.creado = x.creado || ahora;
            return registro;
          });
          if (!encontrado) {
            registro.creado = ahora;
            lista.push(registro);
          }
          if (estadoBorrador) estadoBorrador.textContent = 'Borrador actualizado en este navegador.';
        } else {
          registro.creado = ahora;
          lista.push(registro);
          editandoBorradorId = registro.id;
          if (estadoBorrador) estadoBorrador.textContent = 'Borrador guardado solo en este navegador.';
        }
        if (!guardarListaSegura(KEY_WIKI_BORRADORES, lista)) {
          if (estadoBorrador) estadoBorrador.textContent = 'No se pudo guardar: almacenamiento lleno o bloqueado.';
          return;
        }
        pintarBorradoresWiki();
      });

      if (btnVaciarBorrador) {
        btnVaciarBorrador.addEventListener('click', function () { reiniciarBorradorWiki(true); });
      }
      if (btnCopiarBorrador) {
        btnCopiarBorrador.addEventListener('click', function () {
          if (!previewBorrador || !previewBorrador.value) {
            if (estadoBorrador) estadoBorrador.textContent = 'Todavía no hay Markdown que copiar.';
            return;
          }
          copiarTexto(previewBorrador.value, btnCopiarBorrador, function () {
            if (estadoBorrador) estadoBorrador.textContent = 'Markdown copiado al portapapeles.';
          }, function () {
            if (estadoBorrador) estadoBorrador.textContent = 'No se pudo copiar al portapapeles. Selecciona el texto y cópialo manualmente.';
          });
        });
      }
      if (btnDescargarBorrador) {
        btnDescargarBorrador.addEventListener('click', function () {
          if (!previewBorrador || !previewBorrador.value) return;
          var slug = (borSlug && borSlug.value.trim()) || slugifyWiki(borTitulo ? borTitulo.value : '');
          if (!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(slug)) slug = 'borrador';
          descargarArchivo(slug + '.md', previewBorrador.value, 'text/markdown;charset=utf-8');
          if (estadoBorrador) estadoBorrador.textContent = 'Archivo ' + slug + '.md descargado.';
        });
      }
      if (btnExportarWiki) {
        btnExportarWiki.addEventListener('click', function () {
          descargarJSON('datherx-academia-wiki.json', {
            version: 1,
            exportado: new Date().toISOString(),
            notas: leerListaSegura(KEY_WIKI_NOTAS),
            borradores: leerListaSegura(KEY_WIKI_BORRADORES)
          });
          if (estadoBorrador) estadoBorrador.textContent = 'Notas y borradores exportados en JSON.';
        });
      }
      if (borEstado) borEstado.value = 'propuesta';
      sincronizarTipoBorrador();
      actualizarPreviewWiki();
    }

    // --- Investigar un tema: índice local → investigación local → borrador propuesto ---
    var formTema = document.getElementById('form-tema-wiki');
    var temaPregunta = document.getElementById('tema-pregunta');
    var temaCampo = document.getElementById('tema-campo');
    var btnCrearInvTema = document.getElementById('btn-crear-investigacion-tema');
    var estadoTema = document.getElementById('estado-tema-wiki');
    var resultadoTema = document.getElementById('resultado-tema-wiki');
    var panelTema = document.getElementById('panel-tema-wiki');
    var editorInvWiki = document.getElementById('editor-investigacion-wiki');
    var formInvWiki = document.getElementById('form-investigacion-wiki');
    var metaInvWiki = document.getElementById('meta-investigacion-wiki');
    var estadoInvWiki = document.getElementById('estado-inv-wiki');
    var btnBorradorInvWiki = document.getElementById('btn-borrador-inv-wiki');
    var btnCerrarInvWiki = document.getElementById('btn-cerrar-inv-wiki');
    var btnPegarNotasWiki = document.getElementById('btn-pegar-notas-wiki');
    var btnPegarFuenteWiki = document.getElementById('btn-pegar-fuente-wiki');
    var enlacesFuentesWiki = document.getElementById('enlaces-fuentes-wiki');
    var estadoIA = document.getElementById('estado-ia-wiki');
    var btnPropuestaIA = document.getElementById('btn-propuesta-ia');
    var etiquetaConsentimientoIA = document.getElementById('etiqueta-consentimiento-ia');
    var consentimientoIA = document.getElementById('consentimiento-ia-wiki');
    var avisoPropuestaIA = document.getElementById('aviso-propuesta-ia');
    var indiceWiki = [];
    try {
      var indiceElJS = document.getElementById('indice-wiki');
      if (indiceElJS) {
        var indiceJSON = JSON.parse(indiceElJS.textContent || '{}');
        if (indiceJSON && Array.isArray(indiceJSON.articulos)) indiceWiki = indiceJSON.articulos;
      }
    } catch (e) { indiceWiki = []; }
    var editandoInvWiki = null;
    var ultimoTema = { pregunta: '', campo: '' };
    var CAMPOS_INV_WIKI = {
      pregunta: 'inv-wiki-pregunta',
      campo: 'inv-wiki-campo',
      estado: 'inv-wiki-estado',
      motivo: 'inv-wiki-motivo',
      conocimientos: 'inv-wiki-conocimientos',
      hipotesis: 'inv-wiki-hipotesis',
      fundamentos: 'inv-wiki-fundamentos',
      fuentes: 'inv-wiki-fuentes',
      acuerdos: 'inv-wiki-acuerdos',
      contradicciones: 'inv-wiki-contradicciones',
      explicacion: 'inv-wiki-explicacion',
      conclusiones: 'inv-wiki-conclusiones',
      pendientes: 'inv-wiki-pendientes'
    };
    function leerDatosInvWiki() {
      var d = {};
      Object.keys(CAMPOS_INV_WIKI).forEach(function (k) {
        var el = document.getElementById(CAMPOS_INV_WIKI[k]);
        d[k] = el ? String(el.value || '').trim() : '';
      });
      if (!d.estado) d.estado = 'descubierto';
      return d;
    }
    function llenarCamposInvWiki(item) {
      Object.keys(CAMPOS_INV_WIKI).forEach(function (k) {
        var el = document.getElementById(CAMPOS_INV_WIKI[k]);
        if (!el) return;
        var valor = item && item[k] !== undefined && item[k] !== null ? item[k] : '';
        if (k === 'estado' && !valor) valor = 'descubierto';
        el.value = String(valor);
      });
    }
    function mensajeInvWiki(texto, conAviso) {
      if (!estadoInvWiki) return;
      estadoInvWiki.textContent = texto || '';
      estadoInvWiki.classList.toggle('con-avisos', !!conAviso);
    }
    function buscarEnIndiceTema(q, campo) {
      var qn = normalizar(q);
      if (!qn) return [];
      var cn = normalizar(campo || '');
      var res = indiceWiki.filter(function (a) {
        var texto = normalizar(a.busqueda || [a.titulo, a.resumen, a.tema, a.disciplina].join(' '));
        return texto.indexOf(qn) !== -1;
      });
      res.sort(function (a, b) {
        var am = cn && normalizar(a.disciplina || '').indexOf(cn) !== -1 ? 0 : 1;
        var bm = cn && normalizar(b.disciplina || '').indexOf(cn) !== -1 ? 0 : 1;
        if (am !== bm) return am - bm;
        return String(a.titulo || '').localeCompare(String(b.titulo || ''), 'es', { sensitivity: 'base' });
      });
      return res;
    }
    function pintarResultadosTema(resultados, q, campo) {
      if (!resultadoTema) return;
      resultadoTema.innerHTML = '';
      var hay = resultados.length > 0;
      var resumen = crear('p', hay ? 'muted' : 'nota',
        hay
          ? 'Coincidencias en el índice local (' + resultados.length + '). Una coincidencia documentada no responde por sí sola tu pregunta: abre el artículo o inicia una investigación si falta evidencia.'
          : 'No hay artículos documentados sobre «' + q + '» en el índice local. Una búsqueda local no equivale a una verificación; puedes crear una investigación local para registrar y contrastar fuentes.');
      resultadoTema.appendChild(resumen);
      if (!hay) return;
      var lista = crear('div', 'lista-resultados-tema');
      resultados.slice(0, 12).forEach(function (a) {
        var item = crear('article', 'item-resultado');
        var h4 = crear('h4');
        var enlace = crear('a', 'enlace', a.titulo || a.slug || 'Artículo');
        asignarHrefSeguro(enlace, a.url, (a.slug && slugSeguro(a.slug)) ? a.slug + '.html' : '');
        h4.appendChild(enlace);
        item.appendChild(h4);
        var meta = [a.disciplina, a.tema, a.estado ? ('estado: ' + a.estado) : ''].filter(Boolean).join(' · ');
        if (meta) item.appendChild(crear('p', 'item-meta', meta));
        if (a.resumen) item.appendChild(crear('p', 'item-texto', a.resumen));
        lista.appendChild(item);
      });
      resultadoTema.appendChild(lista);
      if (resultados.length > 12) {
        resultadoTema.appendChild(crear('p', 'muted', 'Se muestran 12 de ' + resultados.length + '. Afina la búsqueda o usa los filtros de la tabla de la Wiki.'));
      }
    }
    function actualizarEnlacesFuentes() {
      if (!enlacesFuentesWiki) return;
      var q = temaPregunta ? temaPregunta.value.trim() : '';
      enlacesFuentesWiki.innerHTML = '';
      if (!q) {
        enlacesFuentesWiki.appendChild(crear('span', 'muted', 'Escribe un tema o pregunta para armar las búsquedas externas.'));
        return;
      }
      var enc = encodeURIComponent(q);
      [
        ['Google Académico', 'https://scholar.google.com/scholar?q=' + enc],
        ['Internet Archive', 'https://archive.org/search?query=' + enc],
        ['Wikipedia en español', 'https://es.wikipedia.org/w/index.php?search=' + enc]
      ].forEach(function (f) {
        var a = crear('a', 'boton secundario chico', f[0]);
        asignarHrefSeguro(a, f[1]);
        a.target = '_blank';
        a.rel = 'noopener noreferrer';
        a.title = 'Abre una búsqueda externa en otra pestaña; no es una fuente verificada hasta que revises autor, fecha y procedencia';
        enlacesFuentesWiki.appendChild(a);
      });
    }
    function ejecutarBusquedaTema() {
      var q = temaPregunta ? temaPregunta.value.trim() : '';
      var campo = temaCampo ? temaCampo.value.trim() : '';
      if (!q) {
        if (estadoTema) estadoTema.textContent = 'Escribe un tema o una pregunta para buscar.';
        if (btnCrearInvTema) btnCrearInvTema.disabled = true;
        if (resultadoTema) resultadoTema.innerHTML = '';
        if (temaPregunta) temaPregunta.focus();
        return;
      }
      var resultados = buscarEnIndiceTema(q, campo);
      ultimoTema = { pregunta: q, campo: campo };
      if (estadoTema) {
        estadoTema.textContent = resultados.length
          ? 'Se encontraron ' + resultados.length + ' artículo(s) en el índice local. Revisa si responden tu pregunta; si falta evidencia, puedes crear una investigación local.'
          : 'Sin artículos documentados en el índice local para «' + q + '». Puedes crear una investigación local; recuerda que buscar no es verificar.';
      }
      pintarResultadosTema(resultados, q, campo);
      if (btnCrearInvTema) btnCrearInvTema.disabled = false;
      actualizarEnlacesFuentes();
    }
    function abrirEditorInvestigacion(prefill) {
      if (!editorInvWiki) return;
      if (prefill) {
        editandoInvWiki = null;
        llenarCamposInvWiki({
          pregunta: prefill.pregunta || '',
          campo: prefill.campo || '',
          estado: 'descubierto'
        });
        if (metaInvWiki) metaInvWiki.textContent = 'Investigación local nueva · estado: descubierto · se guardará solo en este navegador.';
        mensajeInvWiki('Completa los pasos 1 a 9 de Investigar. Una búsqueda no equivale a una verificación: registra solo fuentes que hayas consultado.', false);
      }
      editorInvWiki.classList.remove('oculto');
      actualizarEnlacesFuentes();
      desplazarA(editorInvWiki);
      var campoPreg = document.getElementById('inv-wiki-pregunta');
      if (campoPreg) campoPreg.focus({ preventScroll: true });
    }
    function guardarInvestigacionWiki(mostrarMensaje) {
      if (!formInvWiki) return null;
      var d = leerDatosInvWiki();
      var avisos = validarInvestigacion(d);
      if (avisos.length) {
        mensajeInvWiki('No se guardó: ' + avisos.join(' · '), true);
        return null;
      }
      var lista = leerListaSegura(KEY_INV);
      var ahora = fechaHoy();
      var eraEdicion = !!editandoInvWiki;
      var registro = {
        id: editandoInvWiki || nuevoId(),
        pregunta: d.pregunta,
        campo: d.campo,
        estado: d.estado,
        motivo: d.motivo,
        conocimientos: d.conocimientos,
        hipotesis: d.hipotesis,
        fundamentos: d.fundamentos,
        fuentes: d.fuentes,
        acuerdos: d.acuerdos,
        contradicciones: d.contradicciones,
        explicacion: d.explicacion,
        conclusiones: d.conclusiones,
        pendientes: d.pendientes,
        origen: 'wiki',
        creado: ahora,
        actualizado: ahora
      };
      if (editandoInvWiki) {
        var encontrada = false;
        lista = lista.map(function (x) {
          if (x.id !== editandoInvWiki) return x;
          encontrada = true;
          registro.creado = x.creado || ahora;
          if (x.origen) registro.origen = x.origen;
          return registro;
        });
        if (!encontrada) lista.push(registro);
      } else {
        lista.push(registro);
        editandoInvWiki = registro.id;
      }
      if (!guardarListaSegura(KEY_INV, lista)) {
        mensajeInvWiki('No se pudo guardar: almacenamiento lleno o bloqueado.', true);
        return null;
      }
      if (mostrarMensaje !== false) {
        mensajeInvWiki((eraEdicion ? 'Investigación actualizada' : 'Investigación guardada') +
          ' solo en este navegador · estado: ' + registro.estado + ' · ' + ahora + '.', false);
      } else {
        mensajeInvWiki('', false);
      }
      if (metaInvWiki) {
        metaInvWiki.textContent = 'Investigación local guardada · estado: ' + registro.estado +
          ' · actualizada ' + ahora + ' · solo en este navegador.';
      }
      poblarImportarWiki();
      return registro;
    }
    function pegarPortapapelesEn(destinoId) {
      var campo = document.getElementById(destinoId);
      if (!campo) return;
      function aplicar(texto) {
        var limpio = String(texto || '').trim();
        if (!limpio) {
          mensajeInvWiki('El portapapeles está vacío.', false);
          return;
        }
        if (DatherxAcademia.contieneDatosSensibles(limpio)) {
          mensajeInvWiki('El texto pegado contiene una ruta personal o un dato sensible; quítalo antes de guardarlo. No se añadió al campo.', true);
          return;
        }
        campo.value = campo.value.trim() ? campo.value.trim() + '\n' + limpio : limpio;
        mensajeInvWiki('Texto pegado en el campo. Revisa que la fuente tenga autor, fecha, procedencia y fecha de consulta.', false);
      }
      if (navigator.clipboard && navigator.clipboard.readText) {
        navigator.clipboard.readText().then(aplicar, function () {
          mensajeInvWiki('No se pudo leer el portapapeles; pega el texto manualmente con Ctrl+V en el campo.', true);
        });
      } else {
        mensajeInvWiki('Este navegador no permite leer el portapapeles; pega el texto manualmente con Ctrl+V en el campo.', true);
      }
    }
    function actualizarEstadoIA() {
      var prov = DatherxAcademia.proveedorIA && DatherxAcademia.proveedorIA();
      if (prov && prov.id) {
        if (etiquetaConsentimientoIA) etiquetaConsentimientoIA.classList.remove('oculto');
        if (btnPropuestaIA) btnPropuestaIA.classList.remove('oculto');
        if (estadoIA) {
          estadoIA.textContent = 'Proveedor registrado: ' + (prov.nombre || prov.id) +
            '. Es opcional e intercambiable; solo puede proponer un borrador en estado «propuesta» sin verificar. Marca la casilla y pulsa el botón para enviar solo los seis campos indicados.';
        }
      } else {
        if (etiquetaConsentimientoIA) etiquetaConsentimientoIA.classList.add('oculto');
        if (consentimientoIA) consentimientoIA.checked = false;
        if (btnPropuestaIA) btnPropuestaIA.classList.add('oculto');
        if (estadoIA) {
          estadoIA.textContent = 'Sin proveedor de IA registrado. La mesa funciona completa sin IA; si se registra un proveedor intercambiable, solo podrá proponer un borrador en estado «propuesta» para revisión.';
        }
        if (avisoPropuestaIA) avisoPropuestaIA.textContent = '';
      }
    }
    function textoPropuestaIA(valor) {
      var s = textoDeCampo(valor).trim();
      return DatherxAcademia.sanitizarParaIA(s);
    }
    function aplicarPropuestaIA(propuesta, prov, filtrado, datosPropuesta) {
      if (!propuesta || typeof propuesta !== 'object') {
        if (avisoPropuestaIA) avisoPropuestaIA.textContent = 'El proveedor no devolvió una propuesta válida (objeto esperado).';
        return;
      }
      var registro = guardarInvestigacionWiki(false);
      var base = registro || datosPropuesta;
      if (!base) return;
      llenarBorradorDesdeInvestigacion(base);
      var mapa = {
        titulo: 'bor-titulo',
        resumen: 'bor-resumen',
        fundamentos: 'bor-fundamentos',
        fuentes: 'bor-fuentes',
        limites: 'bor-limites',
        notas: 'bor-notas',
        contenido: 'bor-contenido'
      };
      var huboFiltroRespuesta = false;
      Object.keys(mapa).forEach(function (clave) {
        if (propuesta[clave] === undefined || propuesta[clave] === null) return;
        var textoCrudo = textoDeCampo(propuesta[clave]);
        if (!textoCrudo.trim()) return;
        if (DatherxAcademia.contieneDatosSensibles(textoCrudo)) huboFiltroRespuesta = true;
        var texto = DatherxAcademia.sanitizarParaIA(textoCrudo).trim();
        var el = document.getElementById(mapa[clave]);
        if (!el) return;
        if (clave === 'titulo' || clave === 'resumen' || clave === 'contenido') {
          el.value = texto;
        } else {
          var previo = el.value.trim();
          el.value = previo ? previo + '\n' + texto : texto;
        }
      });
      if (borEstado) borEstado.value = 'propuesta';
      if (borNotas) {
        var avisoIA = 'Propuesta asistida por IA (' + (prov.nombre || prov.id) +
          '): no verificada; se propone en estado propuesta para revisión humana.';
        var actuales = borNotas.value.trim();
        borNotas.value = actuales ? avisoIA + '\n\n' + actuales : avisoIA;
      }
      if (borTitulo && borSlug && !slugEditadoWiki) borSlug.value = slugifyWiki(borTitulo.value);
      actualizarPreviewWiki();
      if (estadoBorrador) {
        estadoBorrador.textContent = 'Propuesta de IA cargada en el borrador (estado propuesta, sin verificar). Revisa fuentes, afirmaciones y límites antes de guardar o proponer.';
      }
      if (avisoPropuestaIA) {
        avisoPropuestaIA.textContent = (filtrado || huboFiltroRespuesta ? 'Se filtraron datos sensibles antes de enviar o al recibir. ' : '') +
          'Propuesta recibida y cargada abajo en estado propuesta. No es una verificación.';
      }
      desplazarA(formBorrador);
    }

    if (formTema) {
      formTema.addEventListener('submit', function (e) {
        e.preventDefault();
        ejecutarBusquedaTema();
      });
    }
    if (temaPregunta) temaPregunta.addEventListener('input', actualizarEnlacesFuentes);
    if (btnCrearInvTema) {
      btnCrearInvTema.addEventListener('click', function () {
        var q = temaPregunta ? temaPregunta.value.trim() : ultimoTema.pregunta;
        var campo = temaCampo ? temaCampo.value.trim() : ultimoTema.campo;
        if (!q) {
          if (estadoTema) estadoTema.textContent = 'Escribe un tema o una pregunta para crear la investigación.';
          if (temaPregunta) temaPregunta.focus();
          return;
        }
        abrirEditorInvestigacion({ pregunta: q, campo: campo });
      });
    }
    document.addEventListener('datherx-academia:buscar-tema', function (e) {
      var detalle = e && e.detail ? e.detail : {};
      if (temaPregunta) temaPregunta.value = detalle.pregunta || '';
      if (temaCampo) temaCampo.value = detalle.campo || '';
      ejecutarBusquedaTema();
      desplazarA(panelTema);
      if (temaPregunta) temaPregunta.focus({ preventScroll: true });
    });
    if (formInvWiki) {
      formInvWiki.addEventListener('submit', function (e) {
        e.preventDefault();
        guardarInvestigacionWiki(true);
      });
    }
    if (btnBorradorInvWiki) {
      btnBorradorInvWiki.addEventListener('click', function () {
        var registro = guardarInvestigacionWiki(false);
        if (!registro) return;
        llenarBorradorDesdeInvestigacion(registro);
        mensajeInvWiki('Borrador propuesto cargado en la mesa (estado propuesta). Revisa fuentes y límites antes de guardarlo o publicarlo.', false);
        if (estadoBorrador) {
          estadoBorrador.textContent = 'Borrador cargado desde la investigación «' + recortar(registro.pregunta, 60) +
            '». Estado fijado en propuesta; completa y revisa antes de guardar.';
        }
        desplazarA(formBorrador);
      });
    }
    if (btnCerrarInvWiki) {
      btnCerrarInvWiki.addEventListener('click', function () {
        if (editorInvWiki) editorInvWiki.classList.add('oculto');
        if (estadoTema) estadoTema.textContent = 'Investigación cerrada. Si la guardaste, puedes recuperarla en Investigar o desde «Partir de una investigación».';
      });
    }
    if (btnPegarNotasWiki) {
      btnPegarNotasWiki.addEventListener('click', function () {
        pegarPortapapelesEn('inv-wiki-conocimientos');
      });
    }
    if (btnPegarFuenteWiki) {
      btnPegarFuenteWiki.addEventListener('click', function () {
        pegarPortapapelesEn('inv-wiki-fuentes');
      });
    }
    if (btnPropuestaIA) {
      btnPropuestaIA.addEventListener('click', function () {
        var prov = DatherxAcademia.proveedorIA && DatherxAcademia.proveedorIA();
        if (!prov) {
          if (avisoPropuestaIA) avisoPropuestaIA.textContent = 'No hay proveedor de IA registrado.';
          return;
        }
        if (!consentimientoIA || !consentimientoIA.checked) {
          if (avisoPropuestaIA) avisoPropuestaIA.textContent = 'Marca la casilla de consentimiento para enviar la investigación al proveedor.';
          if (consentimientoIA) consentimientoIA.focus();
          return;
        }
        var d = leerDatosInvWiki();
        var avisos = validarInvestigacion(d).filter(function (a) {
          return a.indexOf('Parece incluir') !== 0;
        });
        if (avisos.length) {
          if (avisoPropuestaIA) avisoPropuestaIA.textContent = 'Completa la investigación antes de pedir una propuesta: ' + avisos.join(' · ');
          return;
        }
        var filtrado = false;
        function limpiar(valor) {
          var s = String(valor === undefined || valor === null ? '' : valor);
          if (DatherxAcademia.contieneDatosSensibles(s)) filtrado = true;
          return DatherxAcademia.sanitizarParaIA(s);
        }
        var peticion = {
          tarea: 'borrador-articulo',
          aviso: 'Propón un borrador en estado propuesta. No afirmes haber verificado fuentes; cita solo las fuentes dadas y marca lo no verificado.',
          pregunta: limpiar(d.pregunta),
          campo: limpiar(d.campo),
          fundamentos: limpiar(d.fundamentos),
          fuentes: limpiar(d.fuentes),
          conclusiones: limpiar(d.conclusiones),
          pendientes: limpiar(d.pendientes)
        };
        var datosPropuesta = {
          pregunta: peticion.pregunta,
          campo: peticion.campo,
          estado: d.estado,
          fundamentos: peticion.fundamentos,
          fuentes: peticion.fuentes,
          conclusiones: peticion.conclusiones,
          pendientes: peticion.pendientes
        };
        consentimientoIA.checked = false;
        if (avisoPropuestaIA) {
          avisoPropuestaIA.textContent = 'Solicitando propuesta a ' + (prov.nombre || prov.id) +
            (filtrado ? ' (con datos sensibles filtrados)' : '') + '…';
        }
        var resultado;
        try {
          resultado = prov.proponer(peticion);
        } catch (err) {
          if (avisoPropuestaIA) {
            avisoPropuestaIA.textContent = 'El proveedor falló: ' + String((err && err.message) || err);
          }
          return;
        }
        Promise.resolve(resultado).then(function (propuesta) {
          aplicarPropuestaIA(propuesta, prov, filtrado, datosPropuesta);
        }, function (err) {
          if (avisoPropuestaIA) {
            avisoPropuestaIA.textContent = 'El proveedor falló: ' + String((err && err.message) || err);
          }
        });
      });
    }
    document.addEventListener('datherx-academia:ia', actualizarEstadoIA);
    actualizarEstadoIA();
    actualizarEnlacesFuentes();

    pintarNotasWiki();
    pintarBorradoresWiki();
    poblarImportarWiki();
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
        asignarHrefSeguro(enlace, slugSeguro(p.slug) ? p.slug + '.html' : '');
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
    var btnGuardarInv = document.getElementById('btn-guardar-investigacion');
    var btnCancelarInv = document.getElementById('btn-cancelar-investigacion');
    var estadosInv = {
      descubierto: 'Descubierto',
      investigado: 'Investigado',
      contrastado: 'Contrastado',
      verificado: 'Verificado',
      publicado: 'Publicado (propuesta)'
    };

    function campoInv(id) { return document.getElementById(id); }
    function salirEdicionInv() {
      editandoInv = null;
      formInv.reset();
      if (btnCancelarInv) btnCancelarInv.classList.add('oculto');
      if (btnGuardarInv) btnGuardarInv.textContent = 'Guardar investigación';
    }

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
          (item.origen === 'wiki' ? ' · desde Wiki' : '') +
          ' · guardado ' + (item.actualizado || item.creado || ''));
        caja.appendChild(meta);
        if (item.motivo) caja.appendChild(crear('p', 'muted', 'Para qué: ' + item.motivo));
        if (item.conocimientos) {
          var p1 = crear('p', null, 'Lo que ya sé: ' + item.conocimientos);
          caja.appendChild(p1);
        }
        if (item.hipotesis) caja.appendChild(crear('p', null, 'Hipótesis: ' + item.hipotesis));
        if (item.fundamentos) caja.appendChild(crear('p', null, 'Fundamentos necesarios: ' + item.fundamentos));
        if (item.fuentes) {
          caja.appendChild(crear('p', 'muted', 'Fuentes:'));
          var ul = document.createElement('ul');
          String(item.fuentes).split(/\r?\n/).forEach(function (linea) {
            if (linea.trim()) ul.appendChild(crear('li', null, linea.trim()));
          });
          caja.appendChild(ul);
        }
        if (item.acuerdos) caja.appendChild(crear('p', null, 'Acuerdos entre fuentes: ' + item.acuerdos));
        if (item.contradicciones) caja.appendChild(crear('p', null, 'Contradicciones o lagunas: ' + item.contradicciones));
        if (item.explicacion) caja.appendChild(crear('p', null, 'Explicación fundamentada: ' + item.explicacion));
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
          campoInv('inv-motivo').value = item.motivo || '';
          campoInv('inv-conocimientos').value = item.conocimientos || '';
          campoInv('inv-hipotesis').value = item.hipotesis || '';
          campoInv('inv-fundamentos').value = item.fundamentos || '';
          campoInv('inv-fuentes').value = item.fuentes || '';
          campoInv('inv-acuerdos').value = item.acuerdos || '';
          campoInv('inv-contradicciones').value = item.contradicciones || '';
          campoInv('inv-explicacion').value = item.explicacion || '';
          campoInv('inv-conclusiones').value = item.conclusiones || '';
          campoInv('inv-pendientes').value = item.pendientes || '';
          if (btnCancelarInv) btnCancelarInv.classList.remove('oculto');
          if (btnGuardarInv) btnGuardarInv.textContent = 'Actualizar investigación';
          if (msgInv) {
            msgInv.textContent = 'Editando investigación. Usa «Cancelar edición» para registrar una nueva.';
            msgInv.classList.remove('con-avisos');
          }
          desplazarA(formInv);
        });
        var btnBorrar = crear('button', 'boton secundario chico', 'Eliminar');
        btnBorrar.type = 'button';
        btnBorrar.addEventListener('click', function () {
          if (!window.confirm('¿Eliminar esta investigación del navegador?')) return;
          var restantes = leerListaSegura(KEY_INV).filter(function (x) { return x.id !== item.id; });
          guardarListaSegura(KEY_INV, restantes);
          if (editandoInv === item.id) salirEdicionInv();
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
      var previo = null;
      if (editandoInv) {
        datos.some(function (x) { if (x.id === editandoInv) { previo = x; return true; } return false; });
      }
      var registro = {
        id: editandoInv || nuevoId(),
        pregunta: pregunta,
        campo: campoInv('inv-campo').value,
        estado: campoInv('inv-estado').value,
        motivo: campoInv('inv-motivo').value.trim(),
        conocimientos: campoInv('inv-conocimientos').value.trim(),
        hipotesis: campoInv('inv-hipotesis').value.trim(),
        fundamentos: campoInv('inv-fundamentos').value.trim(),
        fuentes: campoInv('inv-fuentes').value.trim(),
        acuerdos: campoInv('inv-acuerdos').value.trim(),
        contradicciones: campoInv('inv-contradicciones').value.trim(),
        explicacion: campoInv('inv-explicacion').value.trim(),
        conclusiones: campoInv('inv-conclusiones').value.trim(),
        pendientes: campoInv('inv-pendientes').value.trim(),
        origen: previo && previo.origen ? previo.origen : 'investigar',
        creado: ahora,
        actualizado: ahora
      };
      var avisos = validarInvestigacion(registro);
      if (avisos.length) {
        if (msgInv) {
          msgInv.textContent = 'No se guardó: ' + avisos.join(' · ');
          msgInv.classList.add('con-avisos');
        }
        return;
      }
      if (msgInv) msgInv.classList.remove('con-avisos');
      if (editandoInv) {
        var encontradaInv = false;
        datos = datos.map(function (x) {
          if (x.id !== editandoInv) return x;
          encontradaInv = true;
          registro.creado = x.creado || ahora;
          return registro;
        });
        if (!encontradaInv) datos.push(registro);
        if (msgInv) msgInv.textContent = 'Investigación actualizada en este navegador.';
      } else {
        datos.push(registro);
        if (msgInv) msgInv.textContent = 'Investigación guardada solo en este navegador.';
      }
      if (!guardarListaSegura(KEY_INV, datos)) {
        if (msgInv) {
          msgInv.textContent = 'No se pudo guardar: almacenamiento lleno o bloqueado.';
          msgInv.classList.add('con-avisos');
        }
        return;
      }
      salirEdicionInv();
      pintarInv();
    });

    if (btnCancelarInv) {
      btnCancelarInv.addEventListener('click', function () {
        salirEdicionInv();
        if (msgInv) msgInv.textContent = 'Edición de investigación cancelada.';
      });
    }
    var btnExpInv = document.getElementById('btn-exportar-investigaciones');
    if (btnExpInv) {
      btnExpInv.addEventListener('click', function () {
        descargarJSON('datherx-academia-investigaciones.json', leerListaSegura(KEY_INV));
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
    var btnGuardarLab = document.getElementById('btn-guardar-laboratorio');
    var btnCancelarLab = document.getElementById('btn-cancelar-laboratorio');
    var campoLab = function (id) { return document.getElementById(id); };
    function salirEdicionLab() {
      editandoLab = null;
      formLab.reset();
      if (btnCancelarLab) btnCancelarLab.classList.add('oculto');
      if (btnGuardarLab) btnGuardarLab.textContent = 'Guardar registro';
    }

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
          if (btnCancelarLab) btnCancelarLab.classList.remove('oculto');
          if (btnGuardarLab) btnGuardarLab.textContent = 'Actualizar registro';
          if (msgLab) msgLab.textContent = 'Editando registro de laboratorio. Usa «Cancelar edición» para registrar uno nuevo.';
          desplazarA(formLab);
        });
        var btnBorrar = crear('button', 'boton secundario chico', 'Eliminar');
        btnBorrar.type = 'button';
        btnBorrar.addEventListener('click', function () {
          if (!window.confirm('¿Eliminar este registro de laboratorio?')) return;
          var restantes = leerListaSegura(KEY_LAB).filter(function (x) { return x.id !== item.id; });
          guardarListaSegura(KEY_LAB, restantes);
          if (editandoLab === item.id) salirEdicionLab();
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
        var encontradoLab = false;
        datos = datos.map(function (x) {
          if (x.id !== editandoLab) return x;
          encontradoLab = true;
          registro.creado = x.creado || ahora;
          return registro;
        });
        if (!encontradoLab) datos.push(registro);
        if (msgLab) msgLab.textContent = 'Registro actualizado en este navegador.';
      } else {
        datos.push(registro);
        if (msgLab) msgLab.textContent = 'Registro guardado solo en este navegador.';
      }
      if (!guardarListaSegura(KEY_LAB, datos)) {
        if (msgLab) msgLab.textContent = 'No se pudo guardar: almacenamiento lleno o bloqueado.';
        return;
      }
      salirEdicionLab();
      pintarLab();
    });

    if (btnCancelarLab) {
      btnCancelarLab.addEventListener('click', function () {
        salirEdicionLab();
        if (msgLab) msgLab.textContent = 'Edición de laboratorio cancelada.';
      });
    }
    var btnExpLab = document.getElementById('btn-exportar-laboratorios');
    if (btnExpLab) {
      btnExpLab.addEventListener('click', function () {
        descargarJSON('datherx-academia-laboratorios.json', leerListaSegura(KEY_LAB));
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
      var notasWiki = leerListaSegura(KEY_WIKI_NOTAS);
      var borradoresWiki = leerListaSegura(KEY_WIKI_BORRADORES);

      var stA = document.getElementById('stat-articulos');
      var stI = document.getElementById('stat-investigaciones');
      var stL = document.getElementById('stat-laboratorios');
      var stR = document.getElementById('stat-rutas');
      var stW = document.getElementById('stat-wiki');
      if (stA) stA.textContent = String(slugsConDatos.length);
      if (stI) stI.textContent = String(invs.length);
      if (stL) stL.textContent = String(labs.length);
      if (stR) stR.textContent = String(rutas && rutas.objetivo ? 1 : 0);
      if (stW) stW.textContent = String(notasWiki.length + borradoresWiki.length);

      var vacio = document.getElementById('resumen-vacio');
      var hay = slugsConDatos.length || invs.length || labs.length || conocidos.length || (rutas && rutas.objetivo) || notasWiki.length || borradoresWiki.length;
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
              asignarHrefSeguro(a, slugSeguro(m.art.slug) ? m.art.slug + '.html' : '');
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
              asignarHrefSeguro(enlace, slugSeguro(art.slug) ? art.slug + '.html' : '');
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

      // Wiki local
      var listaW = document.getElementById('lista-wiki-personal');
      if (listaW) {
        listaW.innerHTML = '';
        if (!notasWiki.length && !borradoresWiki.length) {
          listaW.appendChild(crear('p', 'estado-vacio', 'No hay notas ni borradores de la Wiki guardados.'));
        }
        borradoresWiki.slice().reverse().forEach(function (item) {
          var caja = crear('article', 'item-guardado');
          caja.appendChild(crear('h4', null, 'Borrador: ' + (item.titulo || 'Sin título')));
          caja.appendChild(crear('div', 'item-meta', [
            item.disciplina || 'Sin disciplina',
            item.slug ? item.slug + '.md' : 'sin slug',
            'actualizado ' + (item.actualizado || '')
          ].join(' · ')));
          if (item.resumen) caja.appendChild(crear('p', null, item.resumen));
          listaW.appendChild(caja);
        });
        notasWiki.slice().reverse().forEach(function (nota) {
          var caja = crear('article', 'item-guardado');
          caja.appendChild(crear('h4', null, 'Nota: ' + (nota.titulo || 'Sin título')));
          caja.appendChild(crear('div', 'item-meta', 'Nota libre · actualizada ' + (nota.actualizado || '')));
          if (nota.texto) caja.appendChild(crear('p', null, nota.texto));
          listaW.appendChild(caja);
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
          rutas: leerJSON(KEY_RUTAS, { conocidos: {}, objetivo: '' }),
          wikiNotas: leerListaSegura(KEY_WIKI_NOTAS),
          wikiBorradores: leerListaSegura(KEY_WIKI_BORRADORES)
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
        var st = document.getElementById('estado-respaldo');
        if (!archivo) return;
        if (archivo.size > MAX_RESPALDO_BYTES) {
          if (st) st.textContent = 'El respaldo supera el límite de 2 MiB y no se importó.';
          inputImpTodo.value = '';
          return;
        }
        var reader = new FileReader();
        reader.onerror = function () {
          if (st) st.textContent = 'No se pudo leer el archivo de respaldo; no se importó nada.';
          inputImpTodo.value = '';
        };
        reader.onload = function () {
          var datos;
          try {
            datos = JSON.parse(String(reader.result || ''));
          } catch (err) {
            if (st) st.textContent = 'El archivo no es JSON válido; no se importó nada.';
            inputImpTodo.value = '';
            return;
          }
          var resultado = importarRespaldo(datos);
          if (!resultado.ok) {
            if (st) st.textContent = 'No se importó el respaldo: ' + resultado.error;
            inputImpTodo.value = '';
            return;
          }
          if (st) st.textContent = 'Respaldo validado e importado. Recargando…';
          pintarResumen();
          inputImpTodo.value = '';
          setTimeout(function () { window.location.reload(); }, 500);
        };
        reader.readAsText(archivo);
      });
    }

    var btnBorrarTodo = document.getElementById('btn-borrar-todo');
    if (btnBorrarTodo) {
      btnBorrarTodo.addEventListener('click', function () {
        if (!window.confirm('¿Borrar todo el estado local de Academia en este navegador? No se puede deshacer sin respaldo.')) return;
        try {
          localStorage.removeItem(STORAGE_KEY);
          localStorage.removeItem(KEY_INV);
          localStorage.removeItem(KEY_LAB);
          localStorage.removeItem(KEY_RUTAS);
          localStorage.removeItem(KEY_WIKI_NOTAS);
          localStorage.removeItem(KEY_WIKI_BORRADORES);
        } catch (e) {}
        pintarResumen();
        var st = document.getElementById('estado-respaldo');
        if (st) st.textContent = 'Estado local borrado.';
      });
    }

    pintarResumen();
  }
})();
