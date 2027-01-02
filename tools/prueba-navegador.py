#!/usr/bin/env python3
"""Pruebas de navegador real (Firefox + geckodriver) para DatherX Academia.

No sustituye la validación estática (`tools/valida-web.py`): la complementa
con flujos reales, almacenamiento local, descargas, portapapeles, foco,
contraste y movimiento reducido. Solo usa la biblioteca estándar de Python y
requiere Firefox y geckodriver instalados en el sistema (no los descarga).

Uso:
    GECKODRIVER=/ruta/a/geckodriver python3 tools/prueba-navegador.py \
        --json ~/.local/state/datherx/auditoria/navegador.json

Si falta Firefox o geckodriver, termina con código 2 y lo marca como BLOQUEADO
en lugar de dar la prueba por aprobada.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
import traceback
import urllib.error
import urllib.request
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
WEB = RAIZ / "web"
ELEMENT_KEY = "element-6066-11e4-a52e-4f735466cecf"
MAX_RESPALDO = 2 * 1024 * 1024
CLAVES_RESPALDO = [
    "datherx_academy_cuaderno_v1",
    "datherx_academy_investigaciones_v1",
    "datherx_academy_laboratorios_v1",
    "datherx_academy_rutas_v1",
    "datherx_academia_wiki_notas_v1",
    "datherx_academia_wiki_borradores_v1",
    "datherx_codice_v1",
]
# Rutas inexistentes que la prueba de 404 pide a propósito (HTTP 404 esperado).
RUTAS_404_ESPERADAS = {
    "/datherx/academia/no-existe-x",
    "/datherx/academia/no/existe/mas",
    "/datherx/academy/no-existe-x",
    "/datherx/academia/arquitectura.html",
    "/datherx/academy/arquitectura.html",
    "/datherx/no-existe-x",
}


class ErrorWebDriver(Exception):
    pass


class ManejadorWeb(SimpleHTTPRequestHandler):
    """Sirve web/ bajo /datherx/ para imitar la ruta base de GitHub Pages."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB), **kwargs)

    def translate_path(self, path):
        if path.startswith("/datherx/"):
            path = path[len("/datherx"):]
        elif path == "/datherx":
            path = "/"
        return super().translate_path(path)

    def log_message(self, *args):
        pass

    def send_response(self, code, message=None):
        super().send_response(code, message)
        self.server.registro_peticiones.append((self.command, self.path, code))

    def send_head(self):
        # GitHub Pages sirve su 404.html (web/404.html) con estado 404 en
        # cualquier ruta inexistente; se imita aquí para probar la delegación.
        if not Path(self.translate_path(self.path)).exists():
            return self._servir_404()
        return super().send_head()

    def _servir_404(self):
        cuerpo = (WEB / "404.html").read_bytes()
        self.send_response(404, "File not found")
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(cuerpo)
        return None


class ServidorWeb:
    def __init__(self):
        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), ManejadorWeb)
        self.httpd.registro_peticiones = []
        self.puerto = self.httpd.server_address[1]
        self.hilo = threading.Thread(target=self.httpd.serve_forever, daemon=True)

    def iniciar(self):
        self.hilo.start()
        return self

    def detener(self):
        self.httpd.shutdown()
        self.httpd.server_close()

    @property
    def registro(self):
        return self.httpd.registro_peticiones

    def fallos_http(self):
        return [r for r in self.registro if r[2] >= 400]


class Gecko:
    def __init__(self, ruta: str, tmpdir: Path):
        self.ruta = ruta
        self.tmpdir = tmpdir
        self.puerto = self._puerto_libre()
        self.log_path = tmpdir / "geckodriver.log"
        self.log_fp = self.log_path.open("w", encoding="utf-8")
        env = dict(os.environ, MOZ_REMOTE_ALLOW_SYSTEM_ACCESS="1")
        self.proc = subprocess.Popen(
            [ruta, "--port", str(self.puerto), "--log", "warn"],
            stdout=self.log_fp,
            stderr=subprocess.STDOUT,
            env=env,
        )
        self.base = f"http://127.0.0.1:{self.puerto}"

    @staticmethod
    def _puerto_libre() -> int:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind(("127.0.0.1", 0))
            return s.getsockname()[1]

    def iniciar(self, timeout=15.0):
        limite = time.monotonic() + timeout
        ultimo = ""
        while time.monotonic() < limite:
            try:
                with urllib.request.urlopen(self.base + "/status", timeout=2) as r:
                    if r.status == 200:
                        return self
            except Exception as e:  # todavía arrancando
                ultimo = str(e)
                time.sleep(0.2)
        raise ErrorWebDriver(f"geckodriver no respondió: {ultimo}")

    def peticion(self, method: str, path: str, body=None, timeout: float = 60.0):
        data = None if body is None else json.dumps(body).encode("utf-8")
        req = urllib.request.Request(
            self.base + path,
            data=data,
            method=method,
            headers={"Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                crudo = resp.read() or b"{}"
                try:
                    datos = json.loads(crudo)
                except json.JSONDecodeError:
                    raise ErrorWebDriver(f"respuesta no JSON: {crudo[:200]!r}")
                return datos.get("value")
        except urllib.error.HTTPError as e:
            crudo = e.read() or b"{}"
            try:
                datos = json.loads(crudo).get("value", {})
            except Exception:
                datos = {"message": crudo.decode("utf-8", "replace")[:300]}
            if isinstance(datos, dict):
                raise ErrorWebDriver(f"{datos.get('error', e.code)}: {datos.get('message', e.reason)}")
            raise ErrorWebDriver(str(datos))

    def cerrar(self):
        try:
            self.proc.terminate()
            self.proc.wait(timeout=5)
        except Exception:
            try:
                self.proc.kill()
            except Exception:
                pass
        self.log_fp.close()


class Sesion:
    def __init__(self, gecko: Gecko, base_url: str, dl_dir: Path, prefs: dict | None = None):
        self.gecko = gecko
        self.base_url = base_url
        self.dl_dir = dl_dir
        prefs_base = {
            "browser.download.folderList": 2,
            "browser.download.dir": str(dl_dir),
            "browser.download.useDownloadDir": True,
            "browser.download.manager.showWhenStarting": False,
            "browser.download.always_ask_before_handling_new_types": False,
            "browser.helperApps.neverAsk.saveToDisk": "application/json,text/plain,text/markdown",
            "browser.download.alwaysOpenPanel": False,
            "browser.aboutwelcome.enabled": False,
        }
        if prefs:
            prefs_base.update(prefs)
        caps = {
            "capabilities": {
                "alwaysMatch": {
                    "browserName": "firefox",
                    "moz:firefoxOptions": {"args": ["-headless"], "prefs": prefs_base},
                }
            }
        }
        valor = gecko.peticion("POST", "/session", caps, timeout=90)
        self.sid = valor["sessionId"]
        self._consola_vista: set[str] = set()
        self.window(1280, 900)

    def _r(self, method: str, path: str, body=None, timeout: float = 60.0):
        return self.gecko.peticion(method, f"/session/{self.sid}{path}", body, timeout=timeout)

    def cerrar(self):
        try:
            self._r("DELETE", "", timeout=15)
        except Exception:
            pass

    def url(self, rel: str):
        self._r("POST", "/url", {"url": self.base_url + rel})

    def js(self, script: str, args=None):
        return self._r("POST", "/execute/sync", {"script": script, "args": args or []})

    def js_async(self, script: str, args=None):
        return self._r("POST", "/execute/async", {"script": script, "args": args or []})

    def find(self, css: str):
        valor = self._r("POST", "/element", {"using": "css selector", "value": css})
        return valor[ELEMENT_KEY]

    def click(self, css: str):
        eid = self.find(css)
        # Centra el elemento antes del clic de WebDriver para que la barra
        # superior pegajosa no lo tape cuando el navegador hace scroll.
        self.js(
            "const el = document.querySelector(arguments[0]);"
            "if (el && typeof el.scrollIntoView === 'function')"
            "  el.scrollIntoView({ block: 'center', inline: 'nearest', behavior: 'instant' });"
            "return true;",
            [css],
        )
        self._r("POST", f"/element/{eid}/click", {})

    def send_keys(self, css: str, texto: str):
        eid = self.find(css)
        self._r("POST", f"/element/{eid}/value", {"text": str(texto), "value": list(str(texto))})

    def clear(self, css: str):
        eid = self.find(css)
        self._r("POST", f"/element/{eid}/clear", {})

    def subir_archivo(self, css: str, ruta: Path):
        self.send_keys(css, str(ruta))

    def set_valor(self, selector: str, valor: str, eventos=("input", "change")):
        self.js(
            """
            const el = document.querySelector(arguments[0]);
            if (!el) throw new Error('no existe ' + arguments[0]);
            el.value = arguments[1];
            for (const ev of arguments[2]) el.dispatchEvent(new Event(ev, {bubbles: true}));
            return el.value;
            """,
            [selector, valor, list(eventos)],
        )

    def valor(self, selector: str):
        return self.js(
            "const el=document.querySelector(arguments[0]); return el ? el.value : null;", [selector]
        )

    def texto(self, selector: str):
        return self.js(
            "const el=document.querySelector(arguments[0]); return el ? (el.innerText||el.textContent||'').trim() : null;",
            [selector],
        )

    def esperar(self, script: str, args=None, timeout: float = 6.0):
        limite = time.monotonic() + timeout
        while True:
            try:
                r = self.js(script, args)
                if r:
                    return r
            except ErrorWebDriver:
                pass
            if time.monotonic() > limite:
                raise AssertionError(f"tiempo agotado esperando: {script[:100]}")
            time.sleep(0.1)

    def esperar_texto(self, selector: str, contiene: str, timeout: float = 5.0):
        self.esperar(
            "const t=document.querySelector(arguments[0]); return t && (t.innerText||t.textContent||'').includes(arguments[1]);",
            [selector, contiene],
            timeout,
        )

    def window(self, ancho: int, alto: int):
        self._r("POST", "/window/rect", {"width": ancho, "height": alto, "x": 0, "y": 0})

    def tecla(self, valor: str):
        self._r(
            "POST",
            "/actions",
            {"actions": [{"type": "key", "id": "teclado", "actions": [
                {"type": "keyDown", "value": valor}, {"type": "keyUp", "value": valor}
            ]}]},
        )
        try:
            self._r("DELETE", "/actions")
        except Exception:
            pass

    def limpiar_estado(self, rel: str):
        self.url(rel)
        self.js("localStorage.clear(); sessionStorage.clear();")
        self.url(rel)

    def limpiar_descargas(self):
        for p in self.dl_dir.iterdir():
            if p.is_file():
                p.unlink()

    def esperar_descarga(self, nombre: str, timeout: float = 6.0) -> Path:
        limite = time.monotonic() + timeout
        objetivo = self.dl_dir / nombre
        while time.monotonic() < limite:
            if objetivo.is_file() and objetivo.stat().st_size > 0:
                time.sleep(0.15)
                return objetivo
            time.sleep(0.1)
        existentes = [p.name for p in self.dl_dir.iterdir()]
        raise AssertionError(f"no se descargó {nombre}; hay {existentes}")

    def leer_consola(self) -> list[str]:
        self._r("POST", "/moz/context", {"context": "chrome"})
        try:
            mensajes = self.js(
                """
                const arr = Services.console.getMessageArray();
                const out = [];
                for (const m of arr) {
                  let msg = '';
                  try { msg = String(m.message !== undefined ? m.message : m); } catch (e) { msg = String(m); }
                  if (msg.includes('127.0.0.1:')) out.push(msg.slice(0, 400));
                }
                return out;
                """
            )
        finally:
            self._r("POST", "/moz/context", {"context": "content"})
        nuevos = []
        for m in mensajes or []:
            if m not in self._consola_vista:
                self._consola_vista.add(m)
                nuevos.append(m)
        return nuevos


class Runner:
    def __init__(self):
        self.resultados: list[dict] = []
        self.consola: list[str] = []
        self.inicio = time.monotonic()

    def prueba(self, nombre: str, fn):
        t0 = time.monotonic()
        try:
            detalle = fn()
            self.resultados.append(
                {"nombre": nombre, "estado": "OK", "detalle": detalle or "", "segundos": round(time.monotonic() - t0, 2)}
            )
            print(f"OK   {nombre}" + (f" — {detalle}" if detalle else ""))
        except Exception as e:
            if isinstance(e, AssertionError):
                detalle = str(e)
            else:
                detalle = f"{type(e).__name__}: {e}"
            self.resultados.append(
                {
                    "nombre": nombre,
                    "estado": "FALLO",
                    "detalle": detalle,
                    "segundos": round(time.monotonic() - t0, 2),
                    "traza": traceback.format_exc()[-1200:] if not isinstance(e, AssertionError) else "",
                }
            )
            print(f"FALLO {nombre}: {detalle}")

    def exigir(self, cond, mensaje):
        if not cond:
            raise AssertionError(mensaje)

    def capturar_consola(self, sesion: Sesion):
        try:
            self.consola.extend(sesion.leer_consola())
        except Exception as e:
            self.consola.append(f"[no se pudo leer consola: {e}]")


PAGE_A11Y_JS = r"""
const cur = new URL(location.href); cur.hash = ''; cur.search = '';
const norm = p => p.endsWith('/index.html') ? p.slice(0, -10) : p;
const curNorm = norm(cur.pathname);
const aNorm = href => { try { const u = new URL(href, location.href); return norm(u.pathname); } catch (e) { return ''; } };

function nombreAccesible(el) {
  if (el.getAttribute('aria-label')) return el.getAttribute('aria-label').trim();
  const ref = el.getAttribute('aria-labelledby');
  if (ref) {
    const t = ref.split(/\s+/).map(id => { const n = document.getElementById(id); return n ? (n.textContent || '') : ''; }).join(' ').trim();
    if (t) return t;
  }
  if (el.labels && el.labels.length) {
    const t = Array.from(el.labels).map(l => l.textContent || '').join(' ').trim();
    if (t) return t;
  }
  if (el.tagName === 'INPUT' && ['submit', 'button', 'reset'].includes((el.type || '').toLowerCase())) {
    return (el.value || '').trim() || (el.getAttribute('title') || '').trim();
  }
  if (el.tagName === 'BUTTON') {
    const t = (el.innerText || el.textContent || '').trim();
    if (t) return t;
  }
  if (el.tagName === 'A') {
    const t = (el.innerText || el.textContent || '').trim();
    if (t) return t;
    const img = el.querySelector('img[alt]');
    if (img && (img.getAttribute('alt') || '').trim()) return img.alt.trim();
  }
  if (el.tagName === 'IMG') return (el.getAttribute('alt') || '').trim();
  return (el.getAttribute('title') || '').trim();
}

const visibles = el => {
  const cs = getComputedStyle(el);
  if (cs.display === 'none' || cs.visibility === 'hidden') return false;
  const r = el.getBoundingClientRect();
  return r.width > 0 && r.height > 0;
};

const controles = Array.from(document.querySelectorAll('input:not([type="hidden"]), select, textarea, button, a[href]'))
  .filter(visibles);
const sinNombre = [];
for (const el of controles) {
  if (!nombreAccesible(el)) {
    sinNombre.push((el.tagName + '#' + (el.id || '') + '.' + (el.className || '')).slice(0, 90));
  }
}

const imgsSinAlt = Array.from(document.querySelectorAll('img')).filter(i => !i.hasAttribute('alt')).map(i => i.getAttribute('src'));

const encabezados = Array.from(document.querySelectorAll('h1,h2,h3,h4,h5,h6')).map(h => Number(h.tagName.slice(1)));
let saltos = [];
for (let i = 1; i < encabezados.length; i++) {
  if (encabezados[i] > encabezados[i - 1] + 1) saltos.push(encabezados[i - 1] + '->' + encabezados[i]);
}

const nav = Array.from(document.querySelectorAll('#menu-principal a[href]'))
  .filter(a => !(a.getAttribute('href') || '').trim().startsWith('#'));
const navPropios = nav.filter(a => aNorm(a.href) === curNorm).length;
const actuales = Array.from(document.querySelectorAll('[aria-current="page"]'));
const ariaMal = actuales.filter(a => aNorm(a.href) !== curNorm).map(a => (a.textContent || '').trim() + ' -> ' + a.getAttribute('href'));
const esquemasMalos = Array.from(document.querySelectorAll('[href],[src]'))
  .map(e => e.getAttribute('href') || e.getAttribute('src') || '')
  .filter(u => /^\s*(javascript|vbscript|data|blob):/i.test(u));

return {
  title: (document.title || '').trim(),
  lang: document.documentElement.getAttribute('lang') || '',
  h1: document.querySelectorAll('h1').length,
  imgsSinAlt,
  sinNombre,
  saltos,
  ariaTotal: actuales.length,
  ariaEsperado: navPropios,
  ariaMal,
  esquemasMalos,
  main: !!document.querySelector('main'),
  salto: !!document.querySelector('a.salto'),
  tieneMenu: !!document.querySelector('#menu-principal'),
  enlaces: document.querySelectorAll('a[href]').length,
};
"""

CONTRASTE_JS = r"""
function parseColor(str) {
  const m = String(str || '').match(/rgba?\(([^)]+)\)/);
  if (!m) return null;
  const p = m[1].split(/[\s,\/]+/).filter(Boolean).map(Number);
  if (p.length < 3 || p.some(v => Number.isNaN(v))) return null;
  return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 };
}
function esVisible(el) {
  const cs = getComputedStyle(el);
  if (cs.display === 'none' || cs.visibility === 'hidden') return false;
  const r = el.getBoundingClientRect();
  return r.width > 0 && r.height > 0;
}
function componer(fg, bg) {
  const a = fg.a;
  return { r: fg.r * a + bg.r * (1 - a), g: fg.g * a + bg.g * (1 - a), b: fg.b * a + bg.b * (1 - a), a: 1 };
}
function luminancia(c) {
  const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
  return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b);
}
function contraste(a, b) {
  const l1 = luminancia(a), l2 = luminancia(b);
  const hi = Math.max(l1, l2), lo = Math.min(l1, l2);
  return (hi + 0.05) / (lo + 0.05);
}
function fondoDe(el) {  const cadena = [];
  let n = el;
  while (n && n.nodeType === 1) {
    const cs = getComputedStyle(n);
    if (cs.backgroundImage && cs.backgroundImage !== 'none') return null;
    const c = parseColor(cs.backgroundColor);
    if (c && c.a > 0) cadena.push(c);
    n = n.parentElement;
  }
  let bg = { r: 255, g: 255, b: 255, a: 1 };
  for (let i = cadena.length - 1; i >= 0; i--) bg = componer(cadena[i], bg);
  return bg;
}
const faltas = [];
const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
let nodo;
while ((nodo = walker.nextNode())) {
  const texto = (nodo.nodeValue || '').trim();
  if (!texto) continue;
  const el = nodo.parentElement;
  if (!el) continue;
  if (/^(SCRIPT|STYLE|NOSCRIPT|TEMPLATE)$/.test(el.tagName)) continue;
  if (el.closest('[hidden],[aria-hidden="true"],.oculto')) continue;
  const cs = getComputedStyle(el);
  if (cs.display === 'none' || cs.visibility === 'hidden' || Number(cs.opacity) === 0) continue;
  if (el.closest('button:disabled,input:disabled,select:disabled,textarea:disabled')) continue;
  const r = el.getBoundingClientRect();
  if (r.width === 0 || r.height === 0) continue;
  if (r.right <= 0 || r.bottom <= 0) continue;
  const fg = parseColor(cs.color);
  const bg = fondoDe(el);
  if (!fg || !bg) continue;
  const fgC = componer(fg, bg);
  const tam = parseFloat(cs.fontSize);
  const peso = parseInt(cs.fontWeight, 10) || 400;
  const grande = tam >= 24 || (tam >= 18.66 && peso >= 700);
  const minimo = grande ? 3 : 4.5;
  const ratio = contraste(fgC, bg);
  if (ratio + 0.01 < minimo) {
    faltas.push({
      texto: texto.slice(0, 45),
      tag: el.tagName + (el.className ? '.' + String(el.className).split(/\s+/)[0] : ''),
      color: cs.color, fondo: 'rgb(' + Math.round(bg.r) + ',' + Math.round(bg.g) + ',' + Math.round(bg.b) + ')',
      ratio: Math.round(ratio * 100) / 100, minimo, tam: Math.round(tam * 10) / 10
    });
  }
}
// Placeholders visibles
for (const el of Array.from(document.querySelectorAll('input[placeholder], textarea[placeholder]'))) {
  if (!esVisible(el)) continue;
  const ph = getComputedStyle(el, '::placeholder').color;
  const fg = parseColor(ph);
  const bg = fondoDe(el);
  if (!fg || !bg) continue;
  const ratio = contraste(componer(fg, bg), bg);
  if (ratio + 0.01 < 4.5) {
    faltas.push({ texto: 'placeholder:' + (el.getAttribute('placeholder') || '').slice(0, 25), tag: el.tagName + '#' + el.id, color: ph, ratio: Math.round(ratio * 100) / 100, minimo: 4.5, tam: 14 });
  }
}
const vistos = new Set();
const unicas = [];
for (const f of faltas) {
  const k = JSON.stringify([f.texto, f.color, f.fondo, f.ratio]);
  if (!vistos.has(k)) { vistos.add(k); unicas.push(f); }
}
return { faltas: unicas.slice(0, 20), total: unicas.length };
"""


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Pruebas de navegador real para DatherX Academia (Firefox).")
    parser.add_argument("--geckodriver", default=os.environ.get("GECKODRIVER", "geckodriver"))
    parser.add_argument("--firefox", default=os.environ.get("FIREFOX", ""))
    parser.add_argument("--json", metavar="ARCHIVO", help="guarda el informe JSON de las pruebas")
    parser.add_argument("--solo", metavar="TEXTO", help="ejecuta solo pruebas cuyo nombre contenga este texto")
    args = parser.parse_args(argv)

    gecko_bin = shutil.which(args.geckodriver) or (args.geckodriver if Path(args.geckodriver).is_file() else None)
    firefox_bin = args.firefox or shutil.which("firefox") or shutil.which("firefox-esr")
    bloqueos = []
    if not gecko_bin:
        bloqueos.append("geckodriver no encontrado (usa --geckodriver o GECKODRIVER)")
    if not firefox_bin:
        bloqueos.append("Firefox no encontrado (usa --firefox o FIREFOX)")
    if bloqueos:
        print("BLOQUEADO: " + "; ".join(bloqueos))
        if args.json:
            Path(args.json).parent.mkdir(parents=True, exist_ok=True)
            Path(args.json).write_text(
                json.dumps({"estado": "BLOQUEADO", "motivos": bloqueos, "navegador": "firefox"}, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
        return 2

    tmpdir = Path(tempfile.mkdtemp(prefix="datherx-navegador-"))
    dl_dir = tmpdir / "descargas"
    dl_dir.mkdir()
    server = ServidorWeb().iniciar()
    base_url = f"http://127.0.0.1:{server.puerto}/datherx/"
    gecko = Gecko(gecko_bin, tmpdir).iniciar()
    runner = Runner()
    runner.info = {
        "firefox": firefox_bin,
        "geckodriver": gecko_bin,
        "servidor": base_url,
        "fecha": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }

    try:
        sesion = Sesion(gecko, base_url, dl_dir)
    except Exception as e:
        gecko.cerrar()
        server.detener()
        print(f"BLOQUEADO: no se pudo iniciar Firefox/geckodriver: {e}")
        return 2

    def solo(nombre: str) -> bool:
        return not args.solo or args.solo.lower() in nombre.lower()

    def prueba(nombre, fn):
        if not solo(nombre):
            return
        runner.prueba(nombre, fn)
        runner.capturar_consola(sesion)

    archivos_html = sorted(p for p in WEB.rglob("*.html") if p.relative_to(WEB).parts[0] != "academy")

    # ------------------------------------------------------------------ páginas
    def t_paginas():
        fallos = []
        total_actuales = 0
        for p in archivos_html:
            rel = p.relative_to(WEB).as_posix()
            sesion.url(rel)
            info = sesion.js(PAGE_A11Y_JS)
            if not info["title"]:
                fallos.append(f"{rel}: sin título")
            if not info["lang"]:
                fallos.append(f"{rel}: sin lang")
            if info["h1"] != 1:
                fallos.append(f"{rel}: h1={info['h1']}")
            if info["imgsSinAlt"]:
                fallos.append(f"{rel}: imágenes sin alt {info['imgsSinAlt'][:3]}")
            if not info["main"]:
                fallos.append(f"{rel}: sin main")
            if info["tieneMenu"] and not info["salto"]:
                fallos.append(f"{rel}: sin enlace de salto")
            if info["sinNombre"]:
                fallos.append(f"{rel}: controles sin nombre accesible {info['sinNombre'][:5]}")
            if info["saltos"]:
                fallos.append(f"{rel}: saltos de encabezado {info['saltos'][:5]}")
            if info["ariaMal"]:
                fallos.append(f"{rel}: aria-current erróneo {info['ariaMal'][:4]}")
            if info["ariaTotal"] != info["ariaEsperado"]:
                fallos.append(f"{rel}: aria-current page={info['ariaTotal']} esperados={info['ariaEsperado']}")
            if info["esquemasMalos"]:
                fallos.append(f"{rel}: esquemas peligrosos {info['esquemasMalos'][:4]}")
            total_actuales += info["ariaEsperado"]
        runner.exigir(
            not fallos,
            f"{len(fallos)} fallo(s) en {len(archivos_html)} páginas: " + " | ".join(fallos[:8]),
        )
        return f"{len(archivos_html)} páginas, {total_actuales} enlaces aria-current válidos, sin esquemas peligrosos"

    prueba("Páginas: estructura, nombres accesibles, encabezados y aria-current", t_paginas)

    # ----------------------------------------------------------- redirecciones
    def t_redirecciones():
        casos = [
            ("academy/index.html?origen=1#buscador", "/datherx/academia/", "?origen=1", "#buscador"),
            ("academy/circulacion-y-corazon.html?utm=1#cuaderno-ficha", "/datherx/academia/circulacion-y-corazon.html", "?utm=1", "#cuaderno-ficha"),
            ("academy/aprender.html", "/datherx/academia/aprender.html", "", ""),
        ]
        for origen, ruta_esperada, query, hash_esperado in casos:
            sesion.url(origen)
            sesion.esperar(
                "return location.pathname === arguments[0] && location.search === arguments[1] && location.hash === arguments[2];",
                [ruta_esperada, query, hash_esperado],
            )
            info = sesion.js(
                "return {ruta: location.pathname, query: location.search, hash: location.hash, title: document.title};"
            )
            runner.exigir(
                info["ruta"] == ruta_esperada and info["query"] == query and info["hash"] == hash_esperado,
                f"redirección {origen} terminó en {info}",
            )
        # La antigua Wiki con hash pasa por la redirección y por el stub a la mesa unificada.
        sesion.url("academy/wiki.html#notas")
        sesion.esperar(
            "return location.pathname.endsWith('/datherx/academia/investigar.html') && location.hash === '#mesa-investigacion';"
        )
        return f"{len(casos)} redirecciones de ruta antigua conservan ruta, consulta y ancla; wiki# pasa a la mesa"

    prueba("Redirecciones: /datherx/academy/ lleva a /datherx/academia/", t_redirecciones)

    # ------------------------------------------------------------------- 404
    def t_404():
        def datos_404():
            return sesion.js(
                """
                return {
                  titulo: document.title,
                  lang: document.documentElement.lang,
                  h1: document.querySelectorAll('h1').length,
                  textoH1: (document.querySelector('h1') || {}).textContent || '',
                  main: !!document.querySelector('main#contenido.error-404'),
                  bodyClass: document.body.className,
                  robots: (document.querySelector('meta[name="robots"]') || {}).content || '',
                  canonical: !!document.querySelector('link[rel="canonical"]'),
                  icono: (document.querySelector('.error-404-marca img') || {}).naturalWidth || 0,
                  imgsOk: Array.from(document.images).length > 0 && Array.from(document.images).every(i => i.complete && i.naturalWidth > 0),
                  fondo: getComputedStyle(document.body).backgroundImage,
                  fuente: getComputedStyle(document.querySelector('h1')).fontFamily,
                  portada: !!document.querySelector('a.boton[href="/datherx/academia/"]'),
                  practicas: !!document.querySelector('.error-404-acciones a[href="/datherx/academia/practicas.html"]'),
                  enlaces: Array.from(document.querySelectorAll('main a[href]')).map(a => a.getAttribute('href')),
                  ruta: location.pathname,
                  query: location.search,
                  hash: location.hash,
                  scrollW: document.documentElement.scrollWidth,
                  innerW: window.innerWidth
                };
                """
            )

        def revisar_404(info, ruta, query, hash, contexto):
            runner.exigir(info["titulo"] == "Página no encontrada — DatherX Academia", f"{contexto}: título {info['titulo']!r}")
            runner.exigir(info["lang"] == "es-MX", f"{contexto}: lang {info['lang']!r}")
            runner.exigir(info["h1"] == 1 and "no existe" in info["textoH1"].lower(), f"{contexto}: h1 inesperado {info['textoH1']!r}")
            runner.exigir(info["main"], f"{contexto}: falta main#contenido.error-404")
            runner.exigir("pagina-404" in info["bodyClass"], f"{contexto}: body sin clase pagina-404")
            runner.exigir("noindex" in info["robots"], f"{contexto}: robots inesperado {info['robots']!r}")
            runner.exigir(not info["canonical"], f"{contexto}: una 404 no debe llevar canonical")
            runner.exigir(info["icono"] > 0 and info["imgsOk"], f"{contexto}: el isotipo no cargó")
            runner.exigir("radial-gradient" in info["fondo"], f"{contexto}: academy.css no se aplicó")
            runner.exigir("Space Grotesk" in info["fuente"], f"{contexto}: fuente inesperada {info['fuente']!r}")
            runner.exigir(info["portada"] and info["practicas"], f"{contexto}: faltan enlaces principales")
            runner.exigir(info["ruta"] == ruta and info["query"] == query and info["hash"] == hash,
                          f"{contexto}: URL cambió a {info['ruta']}{info['query']}{info['hash']}")
            esperados = {
                "/datherx/academia/",
                "/datherx/academia/aprender.html",
                "/datherx/academia/investigar.html",
                "/datherx/academia/practicas.html",
                "/datherx/academia/laboratorios.html",
                "/datherx/academia/cambios.html",
                "/datherx/",
                "https://datherx.github.io/",
                "https://datherx.github.io/monarca/",
                "https://datherx.github.io/codice/",
            }
            faltan = sorted(esperados - set(info["enlaces"]))
            runner.exigir(not faltan, f"{contexto}: faltan enlaces {faltan}")
            for enlace in info["enlaces"]:
                runner.exigir(enlace.startswith(("/datherx/", "https://")), f"{contexto}: enlace no absoluto {enlace!r}")
            runner.exigir(info["scrollW"] <= info["innerW"] + 1, f"{contexto}: desborde horizontal {info['scrollW']} > {info['innerW']}")

        casos = [
            ("academia/no-existe-x", "/datherx/academia/no-existe-x", "", ""),
            ("academia/no/existe/mas?origen=1#detalle", "/datherx/academia/no/existe/mas", "?origen=1", "#detalle"),
            ("academy/no-existe-x", "/datherx/academy/no-existe-x", "", ""),
            ("academia/arquitectura.html", "/datherx/academia/arquitectura.html", "", ""),
            ("academy/arquitectura.html", "/datherx/academy/arquitectura.html", "", ""),
        ]
        for rel, ruta, query, hash in casos:
            inicio = len(server.registro)
            sesion.url(rel)
            sesion.esperar(
                "return document.readyState === 'complete' && document.title === 'Página no encontrada — DatherX Academia';",
                timeout=5.0,
            )
            info = datos_404()
            revisar_404(info, ruta, query, hash, rel)
            nuevos = server.registro[inicio:]
            esperada404 = [r for r in nuevos if r[0] == "GET" and r[1].split("?")[0] == ruta and r[2] == 404]
            runner.exigir(bool(esperada404), f"{rel}: la ruta inexistente no respondió HTTP 404")
            delega = [r for r in nuevos if r[0] == "GET" and r[1].split("?")[0] == "/datherx/academia/404.html" and r[2] == 200]
            runner.exigir(bool(delega), f"{rel}: no se solicitó la 404 de Academia con HTTP 200")
            fallos = [
                r for r in nuevos
                if r[2] >= 400 and not (r[0] == "GET" and r[1].split("?")[0] == ruta and r[2] == 404)
            ]
            runner.exigir(not fallos, f"{rel}: recursos con error {fallos[:5]}")

        # Acceso directo a la 404 de Academia: HTTP 200 y sin delegación.
        inicio = len(server.registro)
        sesion.url("academia/404.html")
        sesion.esperar("return document.readyState === 'complete' && document.title === 'Página no encontrada — DatherX Academia';")
        revisar_404(datos_404(), "/datherx/academia/404.html", "", "", "academia/404.html directo")
        directo = server.registro[inicio:]
        runner.exigir(all(r[2] < 400 for r in directo), f"academia/404.html directo: respuestas con error {directo[:5]}")
        runner.exigir(
            not any(r[1].split("?")[0] == "/datherx/academia/404.html" and r[0] == "GET" for r in directo[1:]),
            "academia/404.html directo no debe volver a pedirse por fetch",
        )

        # La 404 de DatherX OS sigue intacta para rutas fuera de Academia.
        inicio = len(server.registro)
        sesion.url("no-existe-x")
        sesion.esperar("return document.readyState === 'complete' && document.title === 'Página no encontrada — DatherX OS';")
        os404 = sesion.js(
            "return {titulo: document.title, ruta: location.pathname, main: document.querySelectorAll('main').length, estilo: !!document.querySelector('.caja')};"
        )
        runner.exigir(os404["titulo"] == "Página no encontrada — DatherX OS", f"OS 404 alterada: {os404}")
        runner.exigir(os404["ruta"] == "/datherx/no-existe-x" and os404["main"] == 1 and os404["estilo"], f"OS 404 inesperada: {os404}")
        nuevos = server.registro[inicio:]
        runner.exigir(
            not any(r[1].split("?")[0] == "/datherx/academia/404.html" for r in nuevos),
            "la 404 de OS no debe pedir la de Academia fuera de sus rutas",
        )
        runner.exigir(
            any(r[1].split("?")[0] == "/datherx/no-existe-x" and r[2] == 404 for r in nuevos),
            "la ruta inexistente de OS debe responder HTTP 404",
        )

        # Móvil 500 px: sin desborde y objetivos táctiles ≥44 px.
        sesion.window(500, 930)
        sesion.url("academia/no-existe-x")
        sesion.esperar(
            "return document.readyState === 'complete' && document.title === 'Página no encontrada — DatherX Academia';",
            timeout=5.0,
        )
        movil = datos_404()
        runner.exigir(movil["scrollW"] <= movil["innerW"] + 1, f"404 con desborde a 500 px: {movil['scrollW']} > {movil['innerW']}")
        minimos = sesion.js(
            """
            const malos = [];
            document.querySelectorAll('main a[href], main button').forEach(function (el) {
              const r = el.getBoundingClientRect();
              if (r.width > 0 && r.height > 0 && (r.width < 44 || r.height < 44)) {
                malos.push((el.textContent || '').trim().slice(0, 30));
              }
            });
            return malos;
            """
        )
        runner.exigir(not minimos, f"objetivos táctiles menores de 44 px en la 404: {minimos}")
        sesion.window(1280, 900)
        return f"{len(casos)} rutas de Academia (incluidas antiguas y anidadas) muestran la 404 propia con HTTP 404; directo 200; OS intacta; móvil 500 px OK"

    prueba("404: página propia de Academia, delegación desde OS y rutas antiguas", t_404)

    # -------------------------------------------------------------- contraste
    def t_contraste():
        páginas = [
            "academia/index.html", "academia/aprender.html", "academia/investigar.html",
            "academia/practicas.html", "academia/laboratorios.html", "academia/cambios.html",
            "academia/mi-aprendizaje.html", "academia/agentes-y-busqueda-en-ia.html",
            "academia/academy-sin-backend.html", "academia/como-usar-academy.html",
            "academia/circulacion-y-corazon.html", "academia/ruta-de-entrada.html", "index.html",
            "academia/explorar.html", "academia/wiki.html", "academia/linea-temporal.html",
            "academia/404.html",
        ]
        fallos = []
        for rel in páginas:
            sesion.url(rel)
            res = sesion.js(CONTRASTE_JS)
            if res["total"]:
                mu = "; ".join(
                    f"{x['texto']!r} {x['color']} sobre {x.get('fondo', '?')} ({x['ratio']}<{x['minimo']})"
                    for x in res["faltas"][:4]
                )
                fallos.append(f"{rel}: {res['total']} ({mu})")
        runner.exigir(not fallos, "contraste insuficiente: " + " | ".join(fallos[:8]))
        return f"{len(páginas)} páginas sin texto ni placeholder por debajo de WCAG AA (4.5/3)"

    prueba("Contraste WCAG AA de texto y placeholders", t_contraste)

    # --------------------------------------------------------------- teclado
    def t_teclado_escritorio():
        sesion.window(1280, 900)
        sesion.url("academia/index.html")
        secuencia = []
        for i in range(8):
            sesion.tecla("\ue004")
            datos = sesion.js(
                """
                const a = document.activeElement;
                if (!a) return null;
                const cs = getComputedStyle(a);
                const r = a.getBoundingClientRect();
                return {
                  tag: a.tagName, id: a.id || '', clase: String(a.className || '').slice(0, 40),
                  texto: (a.innerText || a.textContent || '').trim().slice(0, 35),
                  outline: cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) >= 1,
                  sombra: cs.boxShadow && cs.boxShadow !== 'none',
                  visible: r.width > 0 && r.height > 0 && r.right > 0 && r.left < window.innerWidth,
                  esBody: a === document.body
                };
                """
            )
            runner.exigir(datos and not datos["esBody"], f"el foco se perdió en el tabulador {i + 1}")
            runner.exigir(datos["visible"], f"elemento enfocado no visible: {datos}")
            runner.exigir(datos["outline"] or datos["sombra"], f"sin indicador de foco visible: {datos}")
            secuencia.append(f"{datos['tag']}#{datos['id'] or datos['clase']}:{datos['texto'][:18]}")
        runner.exigir(secuencia[0].startswith("A#salto"), f"primer Tab no llega al enlace de salto: {secuencia[0]}")
        runner.exigir(len(set(secuencia)) >= 7, f"secuencia de Tab repetida o atascada: {secuencia}")
        # Activar el enlace de salto con Enter
        sesion.url("academia/index.html")
        sesion.tecla("\ue004")
        sesion.tecla("\ue007")
        sesion.esperar("return location.hash === '#contenido';")
        return "8 tabuladores con foco visible; salto con Enter → #contenido"

    prueba("Teclado: orden de foco, indicador visible y enlace de salto", t_teclado_escritorio)

    def t_teclado_menu():
        sesion.window(390, 800)
        sesion.url("academia/index.html")
        visible = sesion.js(
            """
            const b = document.querySelector('.menu-btn');
            if (!b) return false;
            const r = b.getBoundingClientRect();
            return getComputedStyle(b).display !== 'none' && r.width > 0 && r.height > 0;
            """
        )
        runner.exigir(visible, "el botón de menú móvil no es visible a 390 px")
        sesion.js("document.querySelector('.menu-btn').focus();")
        sesion.tecla("\ue007")
        sesion.esperar(
            "const b=document.querySelector('.menu-btn'); const n=document.getElementById('menu-principal'); "
            "return n && n.classList.contains('abierto') && b.getAttribute('aria-expanded') === 'true';"
        )
        sesion.tecla("\ue00c")
        sesion.esperar(
            "const b=document.querySelector('.menu-btn'); const n=document.getElementById('menu-principal'); "
            "return !n.classList.contains('abierto') && b.getAttribute('aria-expanded') === 'false';"
        )
        sesion.window(1280, 900)
        return "menú móvil abre con Enter y cierra con Escape (aria-expanded correcto)"

    prueba("Teclado: menú móvil con Enter/Escape", t_teclado_menu)

    def t_atajo_busqueda():
        sesion.window(1280, 900)
        sesion.url("academia/index.html")
        sesion.js("document.activeElement && document.activeElement.blur();")
        sesion.tecla("/")
        foco = sesion.js("return document.activeElement && document.activeElement.id;")
        runner.exigir(foco == "buscador-fichas", f"la tecla / no enfocó el buscador: {foco}")
        sesion.set_valor("#buscador-fichas", "corazón", eventos=("input",))
        sesion.esperar("return document.querySelectorAll('#buscador-resultados .articulo-card').length > 0;")
        sesion.tecla("\ue00c")
        valor = sesion.valor("#buscador-fichas")
        runner.exigir(valor == "", f"Escape no limpió el buscador: {valor!r}")
        runner.exigir(
            sesion.js("return document.querySelectorAll('#buscador-resultados .articulo-card').length === 0;"),
            "Escape no limpió los resultados del buscador",
        )
        return "tecla / enfoca el buscador de portada y Escape limpia texto y resultados"

    prueba("Teclado: atajo / y Escape en búsqueda", t_atajo_busqueda)

    # ------------------------------------------------------ filtros y cuaderno
    def t_portada_disciplinas():
        sesion.limpiar_estado("academia/index.html")
        tarjetas = sesion.js(
            "return Array.from(document.querySelectorAll('.rejilla-disciplinas .disc-card')).map(c => ({"
            " titulo: (c.querySelector('h3')||{}).textContent || '',"
            " desc: (c.querySelector('.disc-desc')||{}).textContent || '',"
            " href: (c.querySelector('a.disc-enlace')||{}).getAttribute ? c.querySelector('a.disc-enlace').getAttribute('href') : '',"
            " listas: c.querySelectorAll('.disc-lista, details').length }));"
        )
        runner.exigir(len(tarjetas) == 15, f"portada: se esperaban 15 tarjetas de disciplina, hay {len(tarjetas)}")
        runner.exigir(
            all(t["titulo"] and t["desc"] and t["href"] for t in tarjetas),
            "portada: alguna tarjeta no tiene título, definición o enlace",
        )
        runner.exigir(all(t["listas"] == 0 for t in tarjetas), "portada: una tarjeta de disciplina aún lista fichas")
        sesion.click(".rejilla-disciplinas .disc-card a.disc-enlace")
        sesion.esperar("return location.pathname.endsWith('disc-metodologia-de-la-investigacion.html') && document.querySelectorAll('#fichas-disciplina .articulo-card').length === 8;")
        sesion.url("academia/index.html")
        sesion.click("#disc-informatica a.disc-enlace")
        sesion.esperar("return location.pathname.endsWith('disc-informatica.html') && document.querySelectorAll('#fichas-disciplina .articulo-card').length === 78;")
        nuevas = {
            "disc-historia.html": "Historia",
            "disc-filosofia.html": "Filosofía",
            "disc-arquitectura.html": "Arquitectura",
            "disc-economia.html": "Economía",
            "disc-astronomia.html": "Astronomía",
            "disc-psicologia.html": "Psicología",
            "disc-lengua-y-literatura.html": "Lengua y Literatura",
        }
        for pagina, disciplina in nuevas.items():
            sesion.url(f"academia/{pagina}")
            sesion.esperar(
                "const h=document.querySelector('.cabecera-seccion h1'); "
                "return h && document.querySelectorAll('#fichas-disciplina .articulo-card').length === 8;"
            )
            titulo = sesion.texto(".cabecera-seccion h1")
            runner.exigir(titulo == disciplina, f"{pagina}: título {titulo!r} != {disciplina!r}")
        return "portada: 15 tarjetas con disciplina+definición y enlaces a páginas de disciplina (8 por disciplina; 78 en Informática y 11 en Matemáticas)"

    prueba("Portada: tarjetas de disciplina y páginas propias", t_portada_disciplinas)

    def t_buscador_portada():
        sesion.limpiar_estado("academia/index.html")
        inicial = sesion.js(
            "return {contador: document.getElementById('buscador-contador').textContent,"
            " tarjetas: document.querySelectorAll('#buscador-resultados .articulo-card').length,"
            " ayuda: document.getElementById('buscador-ayuda').classList.contains('oculto'),"
            " controles: document.getElementById('buscador-controles').classList.contains('oculto')};"
        )
        runner.exigir(inicial["contador"] == "193 fichas", f"contador inicial inesperado: {inicial}")
        runner.exigir(inicial["tarjetas"] == 0, "el buscador pinta tarjetas antes de filtrar")
        runner.exigir(not inicial["ayuda"], "la ayuda del buscador debería verse al inicio")
        runner.exigir(not inicial["controles"], "los controles del buscador no se mostraron")
        # Filtro por texto
        sesion.set_valor("#buscador-fichas", "corazón", eventos=("input",))
        sesion.esperar("return document.querySelectorAll('#buscador-resultados .articulo-card').length > 0;")
        texto = sesion.js(
            "return {n: document.querySelectorAll('#buscador-resultados .articulo-card').length,"
            " contador: document.getElementById('buscador-contador').textContent,"
            " ayuda: document.getElementById('buscador-ayuda').classList.contains('oculto'),"
            " vacio: document.getElementById('buscador-vacio').classList.contains('oculto'),"
            " primero: (document.querySelector('#buscador-resultados .articulo-card h3 a')||{}).getAttribute ? document.querySelector('#buscador-resultados .articulo-card h3 a').getAttribute('href') : ''};"
        )
        runner.exigir(0 < texto["n"] < 193, f"filtro de texto no redujo resultados: {texto}")
        runner.exigir(f"{texto['n']} de 193 fichas" in texto["contador"], f"contador de texto inesperado: {texto['contador']!r}")
        runner.exigir(texto["ayuda"] and texto["vacio"], "la ayuda o el estado vacío no se ocultaron al buscar")
        runner.exigir(texto["primero"].endswith(".html"), f"la tarjeta de resultado no enlaza a una ficha: {texto['primero']!r}")
        sesion.click("#buscador-resultados .articulo-card h3 a")
        sesion.esperar("return location.pathname.endsWith('.html') && !location.pathname.endsWith('index.html');")
        sesion.url("academia/index.html")
        # Limpiar
        sesion.click("#btn-limpiar-buscador")
        runner.exigir(sesion.valor("#buscador-fichas") == "", "limpiar no vació el texto")
        runner.exigir(sesion.texto("#buscador-contador") == "193 fichas", "limpiar no restauró el contador")
        runner.exigir(
            sesion.js("return document.querySelectorAll('#buscador-resultados .articulo-card').length === 0;"),
            "limpiar no vació los resultados",
        )
        # Filtro por disciplina
        sesion.set_valor("#buscador-disciplina", "Historia", eventos=("change",))
        sesion.esperar("return document.querySelectorAll('#buscador-resultados .articulo-card').length === 8;")
        runner.exigir(
            "8 de 193 fichas" in sesion.texto("#buscador-contador"),
            f"contador por disciplina inesperado: {sesion.texto('#buscador-contador')!r}",
        )
        # Combinación sin resultados
        sesion.set_valor("#buscador-fichas", "zzzz-sin-resultados", eventos=("input",))
        sesion.esperar("return !document.getElementById('buscador-vacio').classList.contains('oculto');")
        runner.exigir(
            sesion.js("return document.querySelectorAll('#buscador-resultados .articulo-card').length === 0;"),
            "la búsqueda sin resultados dejó tarjetas",
        )
        runner.exigir("No hay fichas" in sesion.texto("#buscador-vacio"), "estado vacío sin mensaje claro")
        sesion.click("#btn-limpiar-buscador")
        runner.exigir(sesion.valor("#buscador-disciplina") == "", "limpiar no restauró la disciplina")
        runner.exigir(sesion.texto("#buscador-contador") == "193 fichas", "limpiar no restauró el total final")
        return f"buscador de portada: texto ({texto['n']} de 193), disciplina (8), vacío, limpiar y navegación a ficha"

    prueba("Buscador de portada: texto, disciplina, vacío y limpiar", t_buscador_portada)

    def t_navegacion_d013():
        sesion.limpiar_estado("academia/index.html")
        menu = sesion.js(
            "return Array.from(document.querySelectorAll('#menu-principal a:not(.etiqueta)')).map(a => ({texto: a.textContent.trim(), href: a.getAttribute('href')}));"
        )
        esperado = ["Inicio", "Aprender", "Investigar", "Prácticas", "Laboratorios", "Mi aprendizaje"]
        runner.exigir([m["texto"] for m in menu] == esperado, f"menú principal inesperado: {menu}")
        retiradas = ["explorar.html", "wiki.html", "genealogia.html", "conexiones.html", "linea-temporal.html"]
        enlaces = sesion.js(
            "return Array.from(document.querySelectorAll('a[href]')).map(a => a.getAttribute('href') || '');"
        )
        malos = [h for h in enlaces if any(h.split('#')[0].endswith(r) for r in retiradas)]
        runner.exigir(not malos, f"la portada enlaza direcciones retiradas: {malos[:5]}")
        runner.exigir(
            sesion.js("return !!document.querySelector('#buscador') && !!document.querySelector('#disciplinas') && /Códice/.test(document.body.textContent);"),
            "la portada no muestra buscador, disciplinas y tarjeta de Códice",
        )
        # Cada página retirada es un aviso noindex con enlace visible y fuera del sitemap.
        stubs = {
            "explorar.html": "index.html",
            "wiki.html": "investigar.html#mesa-investigacion",
            "genealogia.html": "aprender.html",
            "conexiones.html": "index.html",
            "linea-temporal.html": "cambios.html",
        }
        sitemap = (Path(__file__).resolve().parent.parent / "web" / "sitemap.xml").read_text(encoding="utf-8")
        for stub, destino in stubs.items():
            runner.exigir(stub not in sitemap, f"{stub} sigue en el sitemap")
            sesion.url(f"academia/{stub}")
            info = sesion.js(
                "return {robots: (document.querySelector('meta[name=robots]')||{}).content || '',"
                " canonical: (document.querySelector('link[rel=canonical]')||{}).href || '',"
                " enlaces: Array.from(document.querySelectorAll('main a[href]')).map(a => a.getAttribute('href')),"
                " h1: (document.querySelector('h1')||{}).textContent || ''};"
            )
            runner.exigir("noindex" in info["robots"], f"{stub} no es noindex: {info['robots']!r}")
            runner.exigir(info["canonical"].startswith("https://datherx.github.io/datherx/academia/"), f"{stub} canonical inválido: {info['canonical']!r}")
            runner.exigir(destino in info["enlaces"], f"{stub} no enlaza a {destino}: {info['enlaces']}")
            runner.exigir(info["h1"], f"{stub} sin título visible")
        # wiki.html con hash redirige a la mesa unificada
        sesion.url("academia/wiki.html#notas")
        sesion.esperar("return location.pathname.endsWith('investigar.html') && location.hash === '#mesa-investigacion';")
        # Prácticas tiene su propia página con cuaderno y seguridad
        sesion.url("academia/practicas.html")
        runner.exigir(
            sesion.js("return !!document.querySelector('#form-laboratorio') && !!document.querySelector('#cuaderno-practicas') && !!document.querySelector('#seguridad') && document.querySelectorAll('#practicas .tarjeta').length === 61;"),
            "Prácticas no reúne el formulario, el cuaderno, la seguridad y las 61 prácticas",
        )
        sesion.url("academia/laboratorios.html")
        lab = sesion.js(
            "return {menu: document.querySelectorAll('#menu-principal a:not(.etiqueta)').length,"
            " actual: (document.querySelector('#menu-principal a[aria-current]')||{}).textContent || '',"
            " h1: (document.querySelector('h1')||{}).textContent || '',"
            " enlaces: Array.from(document.querySelectorAll('main a[href]')).map(a => a.getAttribute('href')),"
            " texto: document.body.textContent};"
        )
        runner.exigir(lab["menu"] == 6, f"Laboratorios no muestra las 6 entradas del menú: {lab['menu']}")
        runner.exigir(lab["actual"].strip() == "Laboratorios", f"Laboratorios no marca su entrada activa: {lab['actual']!r}")
        runner.exigir("en construcción" not in lab["h1"].lower(), f"el título de Laboratorios sigue en construcción: {lab['h1']!r}")
        runner.exigir("https://datherx.github.io/codice/" in lab["enlaces"], "Laboratorios no enlaza a DatherX Códice publicado")
        runner.exigir("16 ejercicios" in lab["texto"] and "datherx_codice_v1" in lab["texto"], "Laboratorios no describe los 16 ejercicios y la clave local de Códice")
        return "menú INICIO/APRENDER/INVESTIGAR/PRÁCTICAS/LABORATORIOS/MI APRENDIZAJE, 5 stubs noindex fuera del sitemap, wiki#→mesa, Prácticas con cuaderno y Laboratorios enlazando a Códice"

    prueba("Navegación D-013: menú, stubs noindex y páginas nuevas", t_navegacion_d013)

    def t_movil_320():
        sesion.window(1280, 900)
        sesion.url("academia/index.html")
        paginas = [
            "index.html", "aprender.html", "investigar.html", "practicas.html",
            "laboratorios.html", "cambios.html", "mi-aprendizaje.html",
            "agentes-y-busqueda-en-ia.html", "circulacion-y-corazon.html", "disc-informatica.html",
            "como-usar-academy.html", "explorar.html", "wiki.html", "linea-temporal.html",
            "404.html",
        ]
        fallos = []
        for rel in paginas:
            res = sesion.js_async(
                """
                const done = arguments[arguments.length - 1];
                const url = arguments[0];
                const previo = document.getElementById('__marco_movil');
                if (previo) previo.remove();
                const f = document.createElement('iframe');
                f.id = '__marco_movil';
                f.style.cssText = 'width:320px;height:800px;border:0;position:absolute;left:-9999px;top:0';
                f.src = url;
                f.onload = function () {
                  try {
                    const d = f.contentDocument;
                    const w = Math.max(d.documentElement.scrollWidth, d.body ? d.body.scrollWidth : 0);
                    const c = f.clientWidth;
                    const anchos = [];
                    if (w > c + 1) {
                      d.querySelectorAll('body *').forEach(function (el) {
                        const r = el.getBoundingClientRect();
                        if (r.right > c + 1 && r.width > 0 && anchos.length < 5) {
                          anchos.push((el.tagName.toLowerCase()) + (el.id ? '#' + el.id : '') + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\\s+/).join('.') : '') + ' (' + Math.round(r.right) + ')');
                        }
                      });
                    }
                    done({w: w, c: c, excede: w > c + 1, anchos: anchos});
                  } catch (e) { done({error: String(e)}); }
                };
                document.body.appendChild(f);
                """,
                [base_url + "academia/" + rel],
            )
            if res.get("error"):
                fallos.append(f"{rel}: {res['error']}")
            elif res["excede"]:
                fallos.append(f"{rel}: scrollWidth {res['w']} > 320 {res['anchos']}")
        runner.exigir(not fallos, "desborde horizontal a 320 px: " + " | ".join(fallos[:6]))
        return f"{len(paginas)} páginas sin desborde horizontal en un marco de 320 px"

    prueba("Móvil 320 px: sin desborde horizontal", t_movil_320)

    def t_cuaderno_persistencia_resumen():
        sesion.limpiar_estado("academia/circulacion-y-corazon.html")
        runner.exigir(
            sesion.js("return !document.getElementById('cuaderno-ficha').classList.contains('oculto');"),
            "el cuaderno de ficha no se muestra",
        )
        sesion.set_valor("#cuaderno-progreso", "explicado", eventos=("change",))
        sesion.set_valor("#cuaderno-nota", "Nota local de prueba", eventos=("input",))
        sesion.esperar(
            "const c=JSON.parse(localStorage.getItem('datherx_academy_cuaderno_v1')||'{}'); const r=c.fichas && c.fichas['circulacion-y-corazon']; return r && r.progreso==='explicado' && r.nota==='Nota local de prueba';"
        )
        sesion.url("academia/circulacion-y-corazon.html")
        runner.exigir(sesion.valor("#cuaderno-progreso") == "explicado", "el progreso no persistió al recargar")
        runner.exigir(sesion.valor("#cuaderno-nota") == "Nota local de prueba", "la nota no persistió al recargar")

        sesion.url("academia/index.html")
        sesion.esperar("return !document.getElementById('cuaderno-resumen').classList.contains('oculto');")
        runner.exigir(
            "1 ficha" in sesion.texto("#cuaderno-conteo"),
            f"el resumen de portada no cuenta la ficha: {sesion.texto('#cuaderno-conteo')!r}",
        )
        runner.exigir(
            sesion.js("return !!document.querySelector('#cuaderno-resumen a[href=\"mi-aprendizaje.html\"]');"),
            "el resumen de portada no enlaza a Mi aprendizaje",
        )
        runner.exigir(
            sesion.js("return !document.getElementById('btn-exportar') && !document.getElementById('btn-importar') && !document.getElementById('input-importar');"),
            "la portada conserva botones sueltos de exportar/importar",
        )
        return "cuaderno de ficha persiste; la portada resume el conteo y remite al respaldo único en Mi aprendizaje"

    prueba("Cuaderno: persistencia en ficha y resumen en portada", t_cuaderno_persistencia_resumen)

    def t_respaldo_completo_rechazos():
        sesion.limpiar_estado("academia/mi-aprendizaje.html")
        sesion.js(
            "localStorage.setItem('datherx_academy_investigaciones_v1', JSON.stringify([{id:'original',pregunta:'Original'}]));"
            "window.__marcaPrueba='viva';"
        )
        casos = [
            ("roto.json", b"{esto no es json", "no es JSON válido"),
            ("null.json", b"null", "debe ser un objeto JSON"),
            ("array.json", b"[]", "debe ser un objeto JSON"),
            ("incompleto.json", b'{"version":1}', "vacío o incompleto"),
            ("version.json", b'{"version":3,"cuaderno":{"version":1,"fichas":{}}}', "Versión de respaldo no compatible"),
            ("extra.json", b'{"version":1,"extra":true,"cuaderno":{"version":1,"fichas":{}}}', "campo desconocido"),
            ("ficha.json", b'{"version":1,"cuaderno":{"version":1,"fichas":{"slug":{"progreso":"inventado"}}}}', "progreso inválido"),
            ("fecha.json", b'{"version":1,"cuaderno":{"version":1,"fichas":{"slug":{"actualizado":"2026-02-30"}}}}', "fecha inválida"),
            ("grande.json", b'{"version":1,"cuaderno":{"version":1,"fichas":{}}}' + b" " * MAX_RESPALDO, "supera el límite de 2 MiB"),
            ("codice-extra.json", b'{"version":2,"codice":{"esquema":"datherx_codice_v1","version":1,"preferencias":{"reducirMovimiento":false},"ejercicios":{},"extra":1}}', "codice: campo desconocido"),
            ("codice-esquema.json", b'{"version":2,"codice":{"esquema":"otro","version":1,"preferencias":{"reducirMovimiento":false},"ejercicios":{}}}', "codice: esquema no compatible"),
            ("codice-version.json", b'{"version":2,"codice":{"esquema":"datherx_codice_v1","version":2,"preferencias":{"reducirMovimiento":false},"ejercicios":{}}}', "codice: versión no compatible"),
            ("codice-pref.json", b'{"version":2,"codice":{"esquema":"datherx_codice_v1","version":1,"preferencias":{"reducirMovimiento":"no"},"ejercicios":{}}}', "codice: preferencias inválidas"),
            ("codice-estado.json", b'{"version":2,"codice":{"esquema":"datherx_codice_v1","version":1,"preferencias":{"reducirMovimiento":false},"ejercicios":{"inf-n1-001":{"estado":"inventado","respuesta":"x","pistas":0}}}}', "codice: estado de ejercicio inválido"),
            ("codice-pistas.json", b'{"version":2,"codice":{"esquema":"datherx_codice_v1","version":1,"preferencias":{"reducirMovimiento":false},"ejercicios":{"inf-n1-001":{"estado":"resuelto","respuesta":"x","pistas":-1}}}}', "codice: pistas inválidas"),
            ("codice-id.json", b'{"version":2,"codice":{"esquema":"datherx_codice_v1","version":1,"preferencias":{"reducirMovimiento":false},"ejercicios":{"Inf-N1":{"estado":"resuelto","respuesta":"x","pistas":0}}}}', "codice: id de ejercicio inválido"),
            ("codice-proto.json", b'{"version":2,"codice":{"esquema":"datherx_codice_v1","version":1,"preferencias":{"reducirMovimiento":false},"ejercicios":{"__proto__":{"estado":"resuelto","respuesta":"x","pistas":0}}}}', "codice: ejercicios inválidos"),
            ("codice-grande.json", json.dumps({"version": 2, "codice": {"esquema": "datherx_codice_v1", "version": 1, "preferencias": {"reducirMovimiento": False}, "ejercicios": {"inf-n1-%03d" % i: {"estado": "resuelto", "respuesta": "x" * 1000, "pistas": 0} for i in range(200)}}}).encode("utf-8"), "codice: supera el tamaño máximo de 100 KB"),
        ]
        for nombre, contenido, esperado in casos:
            f = tmpdir / nombre
            f.write_bytes(contenido)
            sesion.subir_archivo("#input-importar-todo", f)
            sesion.esperar_texto("#estado-respaldo", esperado)
            runner.exigir(
                sesion.js(
                    "const inv=JSON.parse(localStorage.getItem('datherx_academy_investigaciones_v1')||'[]'); return Array.isArray(inv) && inv.length===1 && inv[0].id==='original';"
                ),
                f"{nombre} alteró el estado local",
            )
            runner.exigir(
                sesion.js("return window.__marcaPrueba === 'viva';"),
                f"{nombre} recargó la página pese a ser inválido",
            )
        return f"{len(casos)} respaldos inválidos rechazados sin tocar el estado"

    prueba("Respaldo: rechazo de corrupto/null/array/incompleto/versión/campos/tamaño", t_respaldo_completo_rechazos)

    backup_valido = {
        "version": 1,
        "exportado": "2026-12-18T00:00:00Z",
        "cuaderno": {
            "version": 1,
            "fichas": {
                "circulacion-y-corazon": {
                    "progreso": "verificado",
                    "nota": "nota importada",
                    "actualizado": "2026-12-18",
                }
            },
        },
        "investigaciones": [
            {
                "id": "inv-1",
                "pregunta": "Pregunta importada",
                "campo": "Biología",
                "estado": "investigado",
                "fuentes": "Fuente de prueba 2026",
                "creado": "2026-12-18",
                "actualizado": "2026-12-18",
            }
        ],
        "laboratorios": [
            {"id": "lab-1", "titulo": "Lab importado", "fecha": "2026-12-18", "disciplina": "Química"}
        ],
        "rutas": {"conocidos": {"ruta-de-entrada": True}, "objetivo": "circulacion-y-corazon"},
        "wikiNotas": [
            {"id": "nota-1", "titulo": "Nota importada", "texto": "Texto de nota", "creado": "2026-12-18", "actualizado": "2026-12-18"}
        ],
        "wikiBorradores": [
            {
                "id": "bor-1",
                "titulo": "Borrador importado",
                "slug": "borrador-importado",
                "estado": "propuesta",
                "resumen": "Resumen",
                "creado": "2026-12-18",
                "actualizado": "2026-12-18",
            }
        ],
        "codice": {
            "esquema": "datherx_codice_v1",
            "version": 1,
            "preferencias": {"reducirMovimiento": False},
            "ejercicios": {
                "inf-n1-001": {"estado": "resuelto", "respuesta": "42", "pistas": 1},
                "inf-n1-006": {"estado": "en_progreso", "respuesta": "print('hola')\n", "pistas": 0},
            },
        },
    }

    def t_respaldo_valido():
        sesion.limpiar_estado("academia/mi-aprendizaje.html")
        f = tmpdir / "respaldo-valido.json"
        f.write_text(json.dumps(backup_valido, ensure_ascii=False), encoding="utf-8")
        sesion.subir_archivo("#input-importar-todo", f)
        sesion.esperar_texto("#estado-respaldo", "Respaldo validado e importado", timeout=5)
        sesion.esperar("return document.readyState === 'complete' && localStorage.getItem('datherx_academy_investigaciones_v1') !== null;", timeout=6)
        sesion.esperar(
            "const l=document.querySelector('#lista-investigaciones-personal'); return l && l.textContent.includes('Pregunta importada');", timeout=6
        )
        datos = sesion.js(
            """
            const g = k => localStorage.getItem(k);
            return {
              cuaderno: JSON.parse(g('datherx_academy_cuaderno_v1') || '{}'),
              inv: JSON.parse(g('datherx_academy_investigaciones_v1') || '[]'),
              lab: JSON.parse(g('datherx_academy_laboratorios_v1') || '[]'),
              rutas: JSON.parse(g('datherx_academy_rutas_v1') || '{}'),
              notas: JSON.parse(g('datherx_academia_wiki_notas_v1') || '[]'),
              borradores: JSON.parse(g('datherx_academia_wiki_borradores_v1') || '[]'),
              codice: JSON.parse(g('datherx_codice_v1') || 'null'),
              textoLabs: (document.querySelector('#lista-laboratorios-personal') || {}).textContent || '',
              textoWiki: (document.querySelector('#lista-wiki-personal') || {}).textContent || ''
            };
            """
        )
        runner.exigir(datos["cuaderno"]["fichas"]["circulacion-y-corazon"]["progreso"] == "verificado", "cuaderno no importado")
        runner.exigir(datos["inv"] and datos["inv"][0]["pregunta"] == "Pregunta importada", "investigaciones no importadas")
        runner.exigir(datos["lab"] and datos["lab"][0]["titulo"] == "Lab importado", "laboratorios no importados")
        runner.exigir(datos["rutas"]["objetivo"] == "circulacion-y-corazon", "rutas no importadas")
        runner.exigir(datos["notas"] and datos["notas"][0]["titulo"] == "Nota importada", "notas no importadas")
        runner.exigir(datos["borradores"] and datos["borradores"][0]["slug"] == "borrador-importado", "borradores no importados")
        runner.exigir("Lab importado" in datos["textoLabs"] and "Nota importada" in datos["textoWiki"], "el panel no refrescó las listas")
        cod = datos["codice"] or {}
        runner.exigir(
            cod.get("esquema") == "datherx_codice_v1"
            and cod.get("ejercicios", {}).get("inf-n1-001", {}).get("estado") == "resuelto"
            and cod.get("ejercicios", {}).get("inf-n1-006", {}).get("pistas") == 0,
            f"el avance de Códice no se importó en datherx_codice_v1: {cod!r}",
        )
        return "respaldo completo válido importado en las siete secciones (incluido Códice) y reflejado en el panel"

    prueba("Respaldo: importación válida de las siete secciones", t_respaldo_valido)

    def t_respaldo_rollback():
        sesion.limpiar_estado("academia/mi-aprendizaje.html")
        originales = {
            CLAVES_RESPALDO[0]: json.dumps({"version": 1, "fichas": {"x": {"progreso": "consultado", "nota": "previa"}}}),
            CLAVES_RESPALDO[1]: json.dumps([{"id": "prev", "pregunta": "Previa"}]),
            CLAVES_RESPALDO[2]: json.dumps([{"id": "lab-prev", "titulo": "Lab previo"}]),
            CLAVES_RESPALDO[3]: json.dumps({"conocidos": {}, "objetivo": ""}),
            CLAVES_RESPALDO[4]: json.dumps([{"id": "n-prev", "titulo": "Nota previa"}]),
            CLAVES_RESPALDO[5]: json.dumps([{"id": "b-prev", "titulo": "Borrador previo"}]),
            CLAVES_RESPALDO[6]: json.dumps({"esquema": "datherx_codice_v1", "version": 1, "preferencias": {"reducirMovimiento": True}, "ejercicios": {}}),
        }
        sesion.js(
            "for (const [k,v] of Object.entries(arguments[0])) localStorage.setItem(k, v); return true;",
            [originales],
        )
        res = sesion.js(
            """
            const datos = arguments[0];
            const antes = arguments[1];
            const orig = Storage.prototype.setItem;
            let fallos = 0;
            Storage.prototype.setItem = function(k, v) {
              if (k === 'datherx_academy_laboratorios_v1' && fallos === 0) {
                fallos = 1;
                throw new DOMException('cuota simulada', 'QuotaExceededError');
              }
              return orig.call(this, k, v);
            };
            let resultado;
            try { resultado = window.DatherxAcademia.importarRespaldo(datos); }
            finally { Storage.prototype.setItem = orig; }
            const iguales = Object.keys(antes).every(k => localStorage.getItem(k) === antes[k]);
            return {resultado, iguales};
            """,
            [backup_valido, originales],
        )
        runner.exigir(res["resultado"].get("ok") is False, f"importación con fallo devolvió ok: {res}")
        runner.exigir(res["resultado"].get("rollbackOk") is True, f"rollback no reportó éxito: {res}")
        runner.exigir(res["iguales"] is True, "el estado local no quedó idéntico tras el rollback")

        # Segundo caso: el rollback también falla (almacenamiento bloqueado de forma persistente).
        res2 = sesion.js(
            """
            const datos = arguments[0];
            const orig = Storage.prototype.setItem;
            let fase = 0;
            Storage.prototype.setItem = function(k, v) {
              if (fase === 0 && k === 'datherx_academy_laboratorios_v1') {
                fase = 1;
                throw new DOMException('cuota simulada', 'QuotaExceededError');
              }
              if (fase === 1) throw new DOMException('cuota simulada 2', 'QuotaExceededError');
              return orig.call(this, k, v);
            };
            let resultado;
            try { resultado = window.DatherxAcademia.importarRespaldo(datos); }
            finally { Storage.prototype.setItem = orig; }
            return resultado;
            """,
            [backup_valido],
        )
        runner.exigir(
            res2.get("ok") is False and res2.get("rollbackOk") is False and "rollback no pudo completarse" in res2.get("error", ""),
            f"rollback interrumpido no se reportó como tal: {res2}",
        )
        # restaurar estado limpio
        sesion.js("localStorage.clear();")
        sesion.url("academia/mi-aprendizaje.html")
        return "fallo a mitad de escritura restaura las 7 claves; fallo también en rollback se informa (rollbackOk=false)"

    prueba("Respaldo: rollback ante fallo y rollback interrumpido", t_respaldo_rollback)

    def t_validador_respaldo_api():
        sesion.limpiar_estado("academia/mi-aprendizaje.html")
        res = sesion.js(
            """
            const V = window.DatherxAcademia.validarRespaldo;
            const v2 = Object.assign({}, arguments[0], {version: 2});
            return {
              valido: V(arguments[0]),
              v2: V(v2),
              prototipo: V(JSON.parse('{"version":1,"cuaderno":{"version":1,"fichas":{"__proto__":{"progreso":"verificado"}}}}')),
              futuro: V({version:1, exportado:'2099-01-01T00:00:00Z', cuaderno:{version:1,fichas:{}}}),
              nulo: V(null)
            };
            """,
            [backup_valido],
        )
        runner.exigir(res["valido"]["ok"] is True, f"respaldo válido rechazado: {res['valido']}")
        runner.exigir(res["v2"]["ok"] is True, f"respaldo v2 rechazado: {res['v2']}")
        runner.exigir(res["nulo"]["ok"] is False, "null aceptado")
        return "API validarRespaldo acepta respaldos v1 y v2, y rechaza null"

    prueba("Respaldo: API validarRespaldo", t_validador_respaldo_api)

    def t_respaldo_exporta_codice():
        sesion.limpiar_estado("academia/mi-aprendizaje.html")
        sesion.limpiar_descargas()
        sesion.js(
            "localStorage.setItem('datherx_codice_v1', JSON.stringify({esquema:'datherx_codice_v1',version:1,preferencias:{reducirMovimiento:false},ejercicios:{'inf-n1-002':{estado:'en_progreso',respuesta:'abc',pistas:1}}})); return true;"
        )
        sesion.click("#btn-exportar-todo")
        archivo = sesion.esperar_descarga("datherx-academy-respaldo.json", timeout=8)
        datos = json.loads(archivo.read_text(encoding="utf-8"))
        runner.exigir(datos.get("version") == 2, f"el respaldo exportado no es versión 2: {datos.get('version')!r}")
        runner.exigir(
            datos.get("codice", {}).get("ejercicios", {}).get("inf-n1-002", {}).get("respuesta") == "abc",
            f"el respaldo no incluyó el avance válido de Códice: {datos.get('codice')!r}",
        )
        # Estado inválido de Códice: se omite la sección y el resto se exporta igual.
        sesion.limpiar_descargas()
        sesion.js("localStorage.setItem('datherx_codice_v1', '{roto'); return true;")
        sesion.click("#btn-exportar-todo")
        archivo2 = sesion.esperar_descarga("datherx-academy-respaldo.json", timeout=8)
        datos2 = json.loads(archivo2.read_text(encoding="utf-8"))
        runner.exigir("codice" not in datos2, "se exportó un estado inválido de Códice")
        runner.exigir("cuaderno" in datos2, "sin Códice válido no se exportó el resto del respaldo")
        # Estado con campos extra: también se omite.
        sesion.limpiar_descargas()
        sesion.js(
            "localStorage.setItem('datherx_codice_v1', JSON.stringify({esquema:'datherx_codice_v1',version:1,preferencias:{reducirMovimiento:false},ejercicios:{},extra:1})); return true;"
        )
        sesion.click("#btn-exportar-todo")
        archivo3 = sesion.esperar_descarga("datherx-academy-respaldo.json", timeout=8)
        datos3 = json.loads(archivo3.read_text(encoding="utf-8"))
        runner.exigir("codice" not in datos3, "se exportó un estado de Códice con campos extra")
        return "el respaldo v2 incluye Códice válido y omite estados inválidos sin romper la exportación"

    prueba("Respaldo: exportación incluye Códice válido y omite inválido", t_respaldo_exporta_codice)

    def t_descarga_grande():
        sesion.limpiar_estado("academia/mi-aprendizaje.html")
        sesion.limpiar_descargas()
        sesion.js(
            "const nota = 'x'.repeat(300000); localStorage.setItem('datherx_academia_wiki_notas_v1', JSON.stringify([{id:'n1',titulo:'Grande',texto:nota,creado:'2026-12-18',actualizado:'2026-12-18'}])); return nota.length;"
        )
        sesion.click("#btn-exportar-todo")
        archivo = sesion.esperar_descarga("datherx-academy-respaldo.json", timeout=8)
        datos = json.loads(archivo.read_text(encoding="utf-8"))
        runner.exigir(len(datos["wikiNotas"][0]["texto"]) == 300000, "la descarga grande llegó incompleta")
        runner.exigir(datos.get("version") == 2, f"el respaldo exportado no es versión 2: {datos.get('version')!r}")
        return f"descarga de {archivo.stat().st_size} bytes íntegra tras exportación grande"

    prueba("Descargas: exportación grande (blob) no se cancela", t_descarga_grande)

    def t_copiar_portapapeles():
        sesion.limpiar_estado("academia/algoritmos-y-pseudocodigo.html")
        runner.exigir(
            sesion.js("return document.querySelectorAll('.copiar').length > 0;"),
            "la página de ejemplo no tiene botones de copiar",
        )
        resultado = sesion.js_async(
            """
            const done = arguments[arguments.length - 1];
            const btn = document.querySelector('.copiar');
            const origExec = document.execCommand;
            let llamadas = [];
            Object.defineProperty(navigator, 'clipboard', {
              configurable: true,
              value: { writeText: function () { return Promise.reject(new Error('sin permiso')); } }
            });
            document.execCommand = function (cmd) { llamadas.push(cmd); return false; };
            btn.click();
            setTimeout(function () {
              const fallo = btn.textContent;
              document.execCommand = function (cmd) { llamadas.push(cmd); return true; };
              btn.click();
              setTimeout(function () {
                const exito = btn.textContent;
                document.execCommand = origExec;
                done({fallo, exito, llamadas});
              }, 300);
            }, 300);
            """,
            [],
        )
        runner.exigir(resultado["fallo"] == "No se pudo copiar", f"fallo de copia mal reportado: {resultado}")
        runner.exigir(resultado["exito"] == "Copiado", f"éxito de copia mal reportado: {resultado}")
        return "respaldo de portapapeles distingue fallo (execCommand=false) y éxito (true)"

    prueba("Portapapeles: fallback informa éxito y fallo reales", t_copiar_portapapeles)

    # --------------------------------------------------------------- formularios
    def t_validacion_investigacion():
        sesion.limpiar_estado("academia/investigar.html")
        # La mesa abre el editor al crear una investigación desde un tema.
        sesion.set_valor("#tema-pregunta", "fuentes independientes", eventos=("input",))
        sesion.click("#btn-buscar-tema")
        sesion.esperar("return !document.getElementById('btn-crear-investigacion-tema').disabled;")
        sesion.click("#btn-crear-investigacion-tema")
        sesion.esperar("return !document.getElementById('editor-investigacion-wiki').classList.contains('oculto');")
        sesion.set_valor("#inv-wiki-pregunta", "¿Prueba de fuentes independientes?", eventos=("input",))
        sesion.set_valor("#inv-wiki-estado", "contrastado", eventos=("change",))
        sesion.set_valor("#inv-wiki-fuentes", "https://ejemplo.org/uno Artículo primero 2026\nhttps://ejemplo.org/uno Artículo primero 2026", eventos=("input",))
        sesion.click("#btn-guardar-inv-wiki")
        txt = sesion.texto("#estado-inv-wiki")
        runner.exigir("repetidas" in txt or "repetida" in txt.lower(), f"no detectó fuentes repetidas: {txt!r}")
        runner.exigir(sesion.js("return !localStorage.getItem('datherx_academy_investigaciones_v1');"), "guardó investigación inválida por duplicado")

        sesion.set_valor("#inv-wiki-fuentes", "https://ejemplo.org/uno Artículo primero 2026\nhttps://ejemplo.org/dos Artículo segundo 2026", eventos=("input",))
        sesion.set_valor("#inv-wiki-conclusiones", "Conclusión provisional", eventos=("input",))
        sesion.click("#btn-guardar-inv-wiki")
        txt = sesion.texto("#estado-inv-wiki")
        runner.exigir("dominios distintos" in txt, f"no detectó mismo dominio: {txt!r}")
        runner.exigir(sesion.js("return !localStorage.getItem('datherx_academy_investigaciones_v1');"), "guardó investigación con un solo dominio")

        sesion.set_valor("#inv-wiki-fuentes", "https://ejemplo.org/uno Artículo primero 2026\nhttps://ejemplo.org/uno Artículo segundo 2026", eventos=("input",))
        sesion.click("#btn-guardar-inv-wiki")
        txt = sesion.texto("#estado-inv-wiki")
        runner.exigir("URL repetida" in txt, f"no detectó URL repetida: {txt!r}")

        sesion.set_valor("#inv-wiki-fuentes", "https://fuente-a.org/articulo-1 Estudio A 2026\nhttps://fuente-b.org/articulo-2 Estudio B 2026", eventos=("input",))
        sesion.set_valor("#inv-wiki-fundamentos", "Fundamento con ruta /home/ejemplo/secreto", eventos=("input",))
        sesion.click("#btn-guardar-inv-wiki")
        txt = sesion.texto("#estado-inv-wiki")
        runner.exigir("dato sensible" in txt or "ruta personal" in txt, f"no bloqueó ruta sensible: {txt!r}")
        runner.exigir(sesion.js("return !localStorage.getItem('datherx_academy_investigaciones_v1');"), "guardó investigación con dato sensible")

        sesion.set_valor("#inv-wiki-fundamentos", "Fundamento limpio", eventos=("input",))
        sesion.set_valor("#inv-wiki-estado", "verificado", eventos=("change",))
        sesion.click("#btn-guardar-inv-wiki")
        sesion.esperar_texto("#estado-inv-wiki", "Investigación guardada")
        datos = sesion.js(
            "const l=JSON.parse(localStorage.getItem('datherx_academy_investigaciones_v1')||'[]'); return {n:l.length, estado:l[0] && l[0].estado, lista:document.getElementById('lista-investigaciones').textContent, sin:document.getElementById('sin-investigaciones').classList.contains('oculto')};"
        )
        runner.exigir(datos["n"] == 1 and datos["estado"] == "verificado", f"no guardó investigación válida: {datos}")
        runner.exigir("¿Prueba de fuentes independientes?" in datos["lista"], "la lista no muestra la investigación")
        runner.exigir(datos["sin"] is True, "el estado vacío sigue visible con una investigación guardada")

        # La investigación persiste y se puede editar desde la lista.
        sesion.url("academia/investigar.html")
        sesion.esperar("return document.getElementById('lista-investigaciones').textContent.includes('¿Prueba de fuentes independientes?');")
        sesion.js(
            "const btn=Array.from(document.querySelectorAll('#lista-investigaciones button')).find(b=>b.textContent.includes('Editar')); if(!btn) throw new Error('sin botón Editar'); btn.click(); return true;"
        )
        sesion.esperar("return !document.getElementById('editor-investigacion-wiki').classList.contains('oculto') && document.getElementById('inv-wiki-pregunta').value.includes('Prueba de fuentes');")
        sesion.set_valor("#inv-wiki-pregunta", "¿Prueba editada?", eventos=("input",))
        sesion.click("#btn-guardar-inv-wiki")
        sesion.esperar(
            "const l=JSON.parse(localStorage.getItem('datherx_academy_investigaciones_v1')||'[]'); return l.length===1 && l[0].pregunta==='¿Prueba editada?';"
        )
        return "mesa: rechaza duplicados/URL repetida/mismo dominio/dato sensible; guarda, lista, persiste y edita válida"

    prueba("Investigar: validación de fuentes, datos sensibles, guardar, listar y editar", t_validacion_investigacion)

    def t_laboratorio():
        sesion.limpiar_estado("academia/practicas.html")
        sesion.click("#btn-guardar-laboratorio")
        runner.exigir(sesion.js("return !localStorage.getItem('datherx_academy_laboratorios_v1');"), "guardó práctica sin título")
        sesion.set_valor("#lab-titulo", "Práctica de prueba", eventos=("input",))
        sesion.set_valor("#lab-fecha", "2026-12-18", eventos=("input",))
        sesion.set_valor("#lab-disciplina", "Química", eventos=("input",))
        sesion.click("#btn-guardar-laboratorio")
        sesion.esperar_texto("#estado-laboratorio", "Registro guardado")
        datos = sesion.js(
            "const l=JSON.parse(localStorage.getItem('datherx_academy_laboratorios_v1')||'[]'); return {n:l.length, titulo:l[0]&&l[0].titulo, lista:document.getElementById('lista-laboratorios').textContent, sin:document.getElementById('sin-laboratorios').classList.contains('oculto')};"
        )
        runner.exigir(datos["n"] == 1 and datos["titulo"] == "Práctica de prueba", f"práctica no guardada: {datos}")
        runner.exigir("Práctica de prueba" in datos["lista"], "la lista no muestra la práctica")
        runner.exigir(datos["sin"] is True, "el estado vacío sigue visible con una práctica guardada")
        return "prácticas: exige título, guarda y lista en su cuaderno"

    prueba("Prácticas: formulario local en su cuaderno", t_laboratorio)

    def t_aprender_ruta():
        sesion.limpiar_estado("academia/aprender.html")
        opciones = sesion.js(
            "return Array.from(document.getElementById('objetivo-ruta').options).map(o=>o.value).filter(Boolean);"
        )
        runner.exigir(bool(opciones), "el selector de rutas está vacío")
        runner.exigir(
            sesion.js("return !!document.getElementById('btn-construir-ruta');") is False,
            "Aprender conserva un botón redundante para construir la ruta",
        )
        slug = opciones[-1]
        sesion.set_valor("#objetivo-ruta", slug, eventos=("change",))
        sesion.esperar("return document.querySelectorAll('#resultado-ruta .ruta-paso').length > 0;")
        pasos = sesion.js("return document.querySelectorAll('#resultado-ruta .ruta-paso').length;")
        guardado = sesion.js("const r=JSON.parse(localStorage.getItem('datherx_academy_rutas_v1')||'{}'); return r.objetivo;")
        runner.exigir(guardado == slug, f"objetivo de ruta no persistió: {guardado!r} != {slug!r}")
        sesion.set_valor("#objetivo-ruta", "", eventos=("change",))
        sesion.esperar(
            "const r=JSON.parse(localStorage.getItem('datherx_academy_rutas_v1')||'{}'); return r.objetivo === '' && document.getElementById('resultado-ruta').classList.contains('oculto');"
        )
        runner.exigir(
            sesion.js("const r=JSON.parse(localStorage.getItem('datherx_academy_rutas_v1')||'{}'); return r.objetivo === '';"),
            "vaciar el objetivo no limpió la ruta guardada",
        )
        sesion.set_valor("#objetivo-ruta", slug, eventos=("change",))
        sesion.esperar("return document.querySelectorAll('#resultado-ruta .ruta-paso').length > 0;")
        sesion.js("document.querySelector('#resultado-ruta .ruta-paso input[type=checkbox]').click();")
        sesion.esperar(
            "const r=JSON.parse(localStorage.getItem('datherx_academy_rutas_v1')||'{}'); return r.conocidos && Object.keys(r.conocidos).length === 1;"
        )
        sesion.url("academia/aprender.html")
        sesion.esperar(
            "return document.querySelector('#resultado-ruta .ruta-paso input[type=checkbox]') && document.querySelector('#resultado-ruta .ruta-paso input[type=checkbox]').checked;"
        )
        runner.exigir(sesion.valor("#objetivo-ruta") == slug, "la ruta no se restauró al recargar")
        return f"ruta de {pasos} paso(s) para {slug} sin botón, marca de conocimiento persistente y vaciado del objetivo"

    prueba("Aprender: selector de objetivo y persistencia", t_aprender_ruta)

    def t_wiki_flujo():
        sesion.limpiar_estado("academia/investigar.html")
        sesion.set_valor("#tema-pregunta", "pulso", eventos=("input",))
        sesion.click("#btn-buscar-tema")
        sesion.esperar("return document.querySelectorAll('#resultado-tema-wiki .item-resultado').length > 0;")
        runner.exigir(
            sesion.js("return location.protocol === 'http:' || location.protocol === 'https:';"),
            "URI inesperada",
        )
        sesion.click("#btn-crear-investigacion-tema")
        sesion.esperar("return !document.getElementById('editor-investigacion-wiki').classList.contains('oculto');")
        runner.exigir(sesion.valor("#inv-wiki-pregunta") == "pulso", "la pregunta del tema no llegó al editor")
        sesion.set_valor("#inv-wiki-campo", "Biología", eventos=("input",))
        sesion.click("#btn-guardar-inv-wiki")
        sesion.esperar_texto("#estado-inv-wiki", "Investigación guardada")
        runner.exigir(
            sesion.js("const l=JSON.parse(localStorage.getItem('datherx_academy_investigaciones_v1')||'[]'); return l.length===1 && l[0].origen==='wiki';"),
            "la investigación de Wiki no se guardó con origen wiki",
        )
        sesion.click("#btn-borrador-inv-wiki")
        sesion.esperar("return document.getElementById('bor-titulo').value.length > 0;")
        runner.exigir(sesion.valor("#bor-estado") == "propuesta", f"estado de borrador no es propuesta: {sesion.valor('#bor-estado')}")
        preview = sesion.valor("#preview-borrador")
        runner.exigir(preview.startswith("---\n") and "titulo:" in preview, f"la vista previa no parece Markdown de ficha: {preview[:60]!r}")
        sesion.limpiar_descargas()
        sesion.click("#btn-descargar-borrador")
        archivo = sesion.esperar_descarga("pulso.md")
        contenido = archivo.read_text(encoding="utf-8")
        runner.exigir(contenido.startswith("---\n") and "titulo:" in contenido, "el .md descargado no tiene frontmatter con título")
        return "tema → búsqueda → investigación local → borrador propuesta → descarga .md"

    prueba("Investigar: flujo tema → investigación → borrador → descarga .md", t_wiki_flujo)

    def t_ia_consentimiento():
        sesion.limpiar_estado("academia/investigar.html")
        antes = sesion.js(
            "return {boton: document.getElementById('btn-propuesta-ia').classList.contains('oculto'), etiqueta: document.getElementById('etiqueta-consentimiento-ia').classList.contains('oculto')};"
        )
        runner.exigir(antes["boton"] and antes["etiqueta"], "sin proveedor la UI de IA debería estar oculta")
        sesion.set_valor("#tema-pregunta", "Prueba IA", eventos=("input",))
        sesion.click("#btn-buscar-tema")
        sesion.esperar("return !document.getElementById('btn-crear-investigacion-tema').disabled;")
        sesion.click("#btn-crear-investigacion-tema")
        sesion.esperar("return !document.getElementById('editor-investigacion-wiki').classList.contains('oculto');")
        sesion.set_valor("#inv-wiki-pregunta", "¿Prueba IA?", eventos=("input",))
        sesion.set_valor("#inv-wiki-campo", "Física", eventos=("input",))
        sesion.set_valor("#inv-wiki-estado", "investigado", eventos=("change",))
        sesion.set_valor("#inv-wiki-fuentes", "https://fuente-a.org/articulo-ia (2026)", eventos=("input",))
        sesion.set_valor("#inv-wiki-fundamentos", "Fundamento con /home/ejemplo/secreto", eventos=("input",))
        sesion.set_valor("#inv-wiki-conclusiones", "Conclusión breve", eventos=("input",))
        sesion.set_valor("#inv-wiki-pendientes", "Pendiente abierto", eventos=("input",))
        # Campos que NO deben enviarse
        sesion.set_valor("#inv-wiki-motivo", "MOTIVO_SECRETO", eventos=("input",))
        sesion.set_valor("#inv-wiki-hipotesis", "HIPOTESIS_SECRETA", eventos=("input",))
        sesion.set_valor("#inv-wiki-conocimientos", "CONOCIMIENTO_SECRETO", eventos=("input",))
        sesion.set_valor("#inv-wiki-acuerdos", "ACUERDO_SECRETO", eventos=("input",))
        sesion.set_valor("#inv-wiki-contradicciones", "CONTRADICCION_SECRETA", eventos=("input",))
        sesion.set_valor("#inv-wiki-explicacion", "EXPLICACION_SECRETA", eventos=("input",))
        sesion.js(
            """
            window.__llamadasIA = [];
            window.DatherxAcademia.registrarProveedorIA({
              id: 'falso', nombre: 'Proveedor Falso',
              proponer: function (peticion) {
                window.__llamadasIA.push(peticion);
                return {
                  titulo: 'Título IA', resumen: 'Resumen IA', fundamentos: 'Fundamento IA',
                  fuentes: 'https://fuente-ia.org Artículo', limites: 'Límite IA', notas: 'Nota IA',
                  contenido: '# Contenido IA', estado: 'verificado', extra: 'ignorar'
                };
              }
            });
            return true;
            """
        )
        runner.exigir(
            sesion.js(
                "return !document.getElementById('btn-propuesta-ia').classList.contains('oculto') && !document.getElementById('etiqueta-consentimiento-ia').classList.contains('oculto');"
            ),
            "la UI de IA no apareció al registrar proveedor",
        )
        runner.exigir("Proveedor Falso" in sesion.texto("#estado-ia-wiki"), "el estado no muestra el proveedor")
        # Sin consentimiento no se llama al proveedor
        sesion.click("#btn-propuesta-ia")
        aviso = sesion.texto("#aviso-propuesta-ia")
        runner.exigir("consentimiento" in aviso, f"no exigió consentimiento: {aviso!r}")
        runner.exigir(sesion.js("return window.__llamadasIA.length === 0;"), "llamó al proveedor sin consentimiento")
        runner.exigir(
            sesion.js("return document.activeElement && document.activeElement.id === 'consentimiento-ia-wiki';"),
            "no llevó el foco a la casilla de consentimiento",
        )
        # Con consentimiento
        sesion.click("#consentimiento-ia-wiki")
        runner.exigir(sesion.js("return document.getElementById('consentimiento-ia-wiki').checked === true;"), "no se marcó el consentimiento")
        sesion.click("#btn-propuesta-ia")
        sesion.esperar("return window.__llamadasIA.length === 1;")
        sesion.esperar("return document.getElementById('bor-titulo').value === 'Título IA';")
        datos = sesion.js(
            """
            const p = window.__llamadasIA[0];
            return {
              claves: Object.keys(p).sort(),
              peticion: p,
              marcada: document.getElementById('consentimiento-ia-wiki').checked,
              estado: document.getElementById('bor-estado').value,
              notas: document.getElementById('bor-notas').value,
              titulo: document.getElementById('bor-titulo').value,
              contenido: document.getElementById('bor-contenido').value,
              aviso: document.getElementById('aviso-propuesta-ia').textContent,
              guardados: localStorage.getItem('datherx_academia_wiki_borradores_v1')
            };
            """
        )
        esperadas = ["aviso", "campo", "conclusiones", "fuentes", "fundamentos", "pendientes", "pregunta", "tarea"]
        runner.exigir(datos["claves"] == esperadas, f"campos enviados no coinciden: {datos['claves']!r} vs {esperadas!r} (tipo {type(datos['claves']).__name__})")
        texto_peticion = json.dumps(datos["peticion"], ensure_ascii=False)
        for secreto in ["MOTIVO_SECRETO", "HIPOTESIS_SECRETA", "CONOCIMIENTO_SECRETO", "ACUERDO_SECRETO", "CONTRADICCION_SECRETA", "EXPLICACION_SECRETA", "/home/ejemplo"]:
            runner.exigir(secreto not in texto_peticion, f"se filtró al proveedor: {secreto}")
        runner.exigir("[dato filtrado]" in datos["peticion"]["fundamentos"], "no se marcó el dato sensible filtrado")
        runner.exigir(datos["marcada"] is False, "el consentimiento no se reinició tras enviar")
        runner.exigir(datos["estado"] == "propuesta", f"el estado del borrador no quedó en propuesta: {datos['estado']}")
        runner.exigir("Propuesta asistida por IA" in datos["notas"], "falta el aviso de propuesta asistida por IA")
        runner.exigir(datos["titulo"] == "Título IA" and datos["contenido"] == "# Contenido IA", "la propuesta no se cargó en el borrador")
        runner.exigir("filtraron" in datos["aviso"].lower() or "sensibles" in datos["aviso"].lower(), f"el aviso no informa del filtrado: {datos['aviso']!r}")
        runner.exigir(datos["guardados"] in (None, "[]"), "se guardó el borrador automáticamente sin pedirlo")

        # Fallo del proveedor
        sesion.js(
            """
            window.DatherxAcademia.registrarProveedorIA({
              id: 'falso2', nombre: 'Proveedor Fallón',
              proponer: function () { throw new Error('fallo simulado'); }
            });
            return true;
            """
        )
        sesion.click("#consentimiento-ia-wiki")
        sesion.click("#btn-propuesta-ia")
        sesion.esperar_texto("#aviso-propuesta-ia", "falló")
        # Quitar proveedor
        sesion.js("window.DatherxAcademia.quitarProveedorIA();")
        runner.exigir(
            sesion.js("return document.getElementById('btn-propuesta-ia').classList.contains('oculto') && document.getElementById('estado-ia-wiki').textContent.includes('Sin proveedor');"),
            "quitar el proveedor no ocultó la UI",
        )
        return "consentimiento obligatorio, solo 6 campos + metadatos, filtrado, estado propuesta, fallo controlado"

    prueba("IA opcional: consentimiento, minimización, filtrado y fallo", t_ia_consentimiento)

    # --------------------------------------------------------- movimiento reducido
    def t_movimiento_reducido():
        sesion.window(1280, 900)
        sesion.limpiar_estado("academia/investigar.html")
        normal = sesion.js(
            "return {reducido: matchMedia('(prefers-reduced-motion: reduce)').matches, scroll: getComputedStyle(document.documentElement).scrollBehavior, boton: getComputedStyle(document.querySelector('.boton') || document.body).transitionDuration};"
        )
        runner.exigir(normal["reducido"] is False, "la sesión normal informa movimiento reducido")
        # capturar opciones de scroll en sesión normal
        sesion.js(
            "window.__scrolls=[]; Element.prototype.scrollIntoView=function(o){ window.__scrolls.push(o||null); };"
            "document.getElementById('tema-pregunta').value='pulso'; document.getElementById('btn-buscar-tema').click();"
            "document.getElementById('btn-crear-investigacion-tema').click(); return true;"
        )
        normal_scroll = sesion.js("return window.__scrolls[window.__scrolls.length-1];")
        runner.exigir(normal_scroll and normal_scroll.get("behavior") == "smooth", f"scroll normal no es smooth: {normal_scroll}")

        dir_reducido = tmpdir / "reducido"
        dir_reducido.mkdir(exist_ok=True)
        gecko_reducido = Gecko(gecko_bin, dir_reducido).iniciar()
        try:
            reducido = Sesion(
                gecko_reducido,
                base_url,
                dl_dir,
                prefs={"ui.prefersReducedMotion": 1},
            )
            reducido.url("academia/investigar.html")
            info = reducido.js(
                "return {reducido: matchMedia('(prefers-reduced-motion: reduce)').matches, scroll: getComputedStyle(document.documentElement).scrollBehavior, boton: getComputedStyle(document.querySelector('.boton') || document.body).transitionDuration};"
            )
            runner.exigir(info["reducido"] is True, "la preferencia de movimiento reducido no se aplicó")
            runner.exigir(info["scroll"] == "auto", f"scroll-behavior no es auto con movimiento reducido: {info['scroll']}")
            runner.exigir(info["boton"] in ("0s", "0s, 0s", "0.0s"), f"transiciones activas con movimiento reducido: {info['boton']}")
            reducido.js(
                "window.__scrolls=[]; Element.prototype.scrollIntoView=function(o){ window.__scrolls.push(o||null); };"
                "document.getElementById('tema-pregunta').value='pulso'; document.getElementById('btn-buscar-tema').click();"
                "document.getElementById('btn-crear-investigacion-tema').click(); return true;"
            )
            reducido_scroll = reducido.js("return window.__scrolls[window.__scrolls.length-1];")
            runner.exigir(
                reducido_scroll and reducido_scroll.get("behavior") == "auto",
                f"scroll JS no respeta movimiento reducido: {reducido_scroll}",
            )
        finally:
            try:
                reducido.cerrar()
            except Exception:
                pass
            gecko_reducido.cerrar()
        return "prefers-reduced-motion: CSS desactiva scroll/transiciones y JS usa behavior auto"

    prueba("Movimiento reducido: CSS y scroll JS", t_movimiento_reducido)

    def t_sin_javascript():
        dir_nojs = tmpdir / "sin-js"
        dir_nojs.mkdir(exist_ok=True)
        gecko_nojs = Gecko(gecko_bin, dir_nojs).iniciar()
        try:
            nojs = Sesion(gecko_nojs, base_url, dl_dir, prefs={"javascript.enabled": False})
            nojs.url("academia/circulacion-y-corazon.html")
            fuente = nojs._r("GET", "/source")
            runner.exigir("El corazón y la circulación" in fuente, "sin JS no se sirve el artículo")
            runner.exigir('id="cuaderno-ficha"' in fuente, "sin JS falta el cuaderno estático")
            nojs.url("academia/investigar.html")
            fuente = nojs._r("GET", "/source")
            runner.exigir("De una pregunta a una explicación con fuentes" in fuente, "sin JS no se sirve Investigar")
            runner.exigir('id="mesa-investigacion"' in fuente and 'id="mesa-wiki" class="oculto"' in fuente, "sin JS la mesa debería estar oculta y el proceso visible")
            nojs.url("academia/wiki.html")
            fuente = nojs._r("GET", "/source")
            runner.exigir("Dirección retirada" in fuente and "noindex" in fuente, "sin JS el stub de wiki no avisa la dirección retirada")
            runner.exigir('href="investigar.html#mesa-investigacion"' in fuente, "el stub de wiki no ofrece enlace visible a Investigar")
            nojs.click('a[href="investigar.html#mesa-investigacion"]')
            actual = str(nojs._r("GET", "/url"))
            runner.exigir("investigar.html#mesa-investigacion" in actual, f"sin JS el enlace del stub no llevó a la mesa: {actual}")
            nojs.url("academia/index.html")
            fuente = nojs._r("GET", "/source")
            runner.exigir(
                fuente.count('<a href="laboratorios.html"') >= 1 and "Laboratorios" in fuente,
                "sin JS el menú no incluye Laboratorios",
            )
            nojs.click('#menu-principal a[href="investigar.html"]')
            actual = str(nojs._r("GET", "/url"))
            runner.exigir(actual.endswith("/academia/investigar.html"), f"sin JS el enlace del menú no llevó a Investigar: {actual}")
            nojs.url("academia/laboratorios.html")
            fuente = nojs._r("GET", "/source")
            runner.exigir(
                'href="https://datherx.github.io/codice/"' in fuente,
                "sin JS Laboratorios no enlaza a DatherX Códice",
            )
            nojs.url("academia/404.html")
            fuente = nojs._r("GET", "/source")
            runner.exigir(
                "Página no encontrada — DatherX Academia" in fuente and "Error 404" in fuente,
                "sin JS la 404 propia de Academia no se sirve directo",
            )
            nojs.url("academia/no-existe-x")
            fuente = nojs._r("GET", "/source")
            runner.exigir(
                "Página no encontrada — DatherX OS" in fuente,
                "sin JS una ruta inexistente de Academia cae a la 404 de OS",
            )
        finally:
            try:
                nojs.cerrar()
            except Exception:
                pass
            gecko_nojs.cerrar()
        return "sin JavaScript: artículo, cuaderno, Investigar, stub con enlace visible, Laboratorios con Códice, menú de 6 entradas y 404 funcionan"

    prueba("Sin JavaScript: lectura y navegación básica", t_sin_javascript)

    # ------------------------------------------------------------- red local
    def t_sin_errores_consola_y_red():
        runner.capturar_consola(sesion)
        fallos_http = [
            r for r in server.fallos_http()
            if not r[1].startswith("/favicon.ico")
            and not (r[2] == 404 and r[0] == "GET" and r[1].split("?")[0] in RUTAS_404_ESPERADAS)
        ]
        runner.exigir(not runner.consola, f"errores de consola/JS: {runner.consola[:5]}")
        runner.exigir(not fallos_http, f"peticiones HTTP >=400: {fallos_http[:8]}")
        return f"{len(server.registro)} peticiones locales, 0 errores HTTP inesperados y 0 errores JS"

    prueba("Red y consola: sin errores HTTP ni excepciones JS", t_sin_errores_consola_y_red)

    sesion.cerrar()
    gecko.cerrar()
    server.detener()

    fallos = [r for r in runner.resultados if r["estado"] != "OK"]
    resumen = {
        "estado": "OK" if not fallos else "FALLO",
        "info": runner.info,
        "total": len(runner.resultados),
        "ok": len(runner.resultados) - len(fallos),
        "fallos": len(fallos),
        "consola": runner.consola,
        "resultados": runner.resultados,
        "segundos": round(time.monotonic() - runner.inicio, 1),
        "limitaciones": [
            "Solo Firefox real (headless). Chromium y WebKit no se ejecutan en este entorno.",
            "Las pruebas de lector de pantalla y navegación por voz requieren herramientas externas no disponibles.",
        ],
    }
    print(f"\nResumen: {resumen['ok']}/{resumen['total']} OK, {resumen['fallos']} fallo(s), {resumen['segundos']} s")
    if args.json:
        destino = Path(args.json).expanduser()
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(json.dumps(resumen, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Informe escrito en {destino}")
    try:
        shutil.rmtree(tmpdir)
    except Exception:
        pass
    return 0 if not fallos else 1


if __name__ == "__main__":
    raise SystemExit(main())
