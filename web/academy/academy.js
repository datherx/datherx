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
      if (window.innerWidth > 860) cerrarMenu();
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
    }
    if (fDisc) fDisc.addEventListener('input', filtrar);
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

  // En conexiones: filtro por tipo de relación (mejora progresiva).
  var listaTiposRel = document.getElementById('lista-tipos-rel');
  var filtroTipoRel = document.getElementById('filtro-tipo-rel');
  var wrapTipoRel = document.getElementById('filtro-tipo-rel-wrap');
  if (listaTiposRel && filtroTipoRel) {
    if (wrapTipoRel) wrapTipoRel.classList.remove('oculto');
    var tarjetasRel = Array.prototype.slice.call(listaTiposRel.querySelectorAll('[data-tipo-rel]'));
    var conteoTipoRel = document.getElementById('conteo-tipo-rel');
    function filtrarRel() {
      var v = filtroTipoRel.value;
      var visibles = 0;
      tarjetasRel.forEach(function (card) {
        var ok = !v || card.dataset.tipoRel === v;
        card.classList.toggle('oculto', !ok);
        if (ok) visibles++;
      });
      if (conteoTipoRel) {
        conteoTipoRel.textContent = v ? (visibles + ' de ' + tarjetasRel.length + ' tipos') : (tarjetasRel.length + ' tipos');
      }
    }
    filtroTipoRel.addEventListener('change', filtrarRel);
    filtrarRel();
  }
})();
