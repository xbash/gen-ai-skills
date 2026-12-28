"""Genera BOARD.html, un Kanban para revisar en el navegador, junto al BOARD.md del proyecto.

Busca docs/seguimiento/BOARD.md y, si no existe, docs/BOARD.md. Solo lee ese archivo y el historial de Git; el HTML funciona sin red. Uso: python tablero.py [proyecto] [--abrir]
"""

import argparse
import html
import re
import subprocess
import sys
import webbrowser
from datetime import datetime
from pathlib import Path

# Sección de BOARD.md -> título visible, en el orden de las columnas
COLUMNAS = {"Bandeja": "Backlog", "Por hacer": "Pendientes", "En curso": "En proceso", "Bloqueadas": "Bloqueadas", "Terminado": "Terminadas"}
CAMPO = re.compile(r"(?:^|(?<=[.;)] ))(Cierre|Evidencia|Avance|Motivo|Requiere[^:.;]{0,30}):\s+")
EXIGE = {"En curso": ("Cierre", "el criterio de cierre"), "Por hacer": ("Cierre", "el criterio de cierre"),
         "Bloqueadas": ("Motivo", "el motivo"), "Terminado": ("Evidencia", "la evidencia")}


def tarea(linea):
    m = re.match(r"(?:\[[ xX]\] )?(?:(T\d+)\b[.:]? *)?(.*)", linea, re.S)
    texto, *resto = CAMPO.split(m[2])
    return {"id": m[1] or "", "texto": texto.strip(), "campos": [(k, v.strip()) for k, v in zip(resto[::2], resto[1::2])]}


def leer(markdown):
    """Contenido del tablero. Lo que no calza con el formato se informa en `avisos`, no se descarta en silencio."""
    ciclo, cerrados, avisos, seccion, actual = None, [], [], None, None
    crudas = {k: [] for k in COLUMNAS}
    for linea in markdown.splitlines():
        texto = linea.strip()
        if not texto or re.match(r"# ", linea):
            continue
        if titulo := re.match(r"#{2,3} +(.*)", linea):
            seccion, actual = titulo[1].strip(), None
            if m := re.match(r"Ciclo (\d+): *(.*)", seccion):
                if ciclo:
                    avisos.append(f"Hay más de un ciclo abierto: {ciclo['numero']} y {m[1]}")
                ciclo, seccion = {"numero": m[1], "objetivo": m[2], "inicio": ""}, "ciclo"
            elif seccion not in COLUMNAS and seccion != "Ciclos cerrados":
                avisos.append(f"Sección no reconocida: «{seccion}»")
        elif re.fullmatch(r"(- )?Ningun[ao]\.?", texto):
            continue
        elif seccion == "ciclo" and texto.startswith("Inicio:"):
            ciclo["inicio"] = texto[7:].strip()
        elif seccion == "Ciclos cerrados" and re.match(r"\s+- ", linea) and cerrados:
            actual = cerrados[-1]["tareas"]
            actual.append(texto[2:])
        elif seccion == "Ciclos cerrados" and linea.startswith("- "):
            m = re.match(r"Ciclo (\d+) \(([^)]*)\): *(.*)", texto[2:])
            cerrados.append({"numero": m[1], "fecha": m[2], "resultado": m[3], "tareas": []} if m else
                            {"numero": "", "fecha": "", "resultado": texto[2:], "tareas": []})
            actual = None
        elif seccion in COLUMNAS and linea.startswith("- "):
            actual = crudas[seccion]
            actual.append(texto[2:])
        elif actual and linea[0].isspace():
            actual[-1] += " " + texto
        else:
            avisos.append(f"Línea fuera de formato: «{texto}»")
    columnas = {k: [tarea(x) for x in v] for k, v in crudas.items()}
    for c in cerrados:
        c["tareas"] = [tarea(x) for x in c["tareas"]]
    return {"ciclo": ciclo, "columnas": columnas, "cerrados": cerrados, "avisos": avisos + revisar(columnas, cerrados)}


def revisar(columnas, cerrados):
    avisos = []
    if (n := len(columnas["En curso"])) > 1:
        avisos.append(f"Hay {n} tareas en curso; la regla es una")
    if not n and columnas["Por hacer"]:
        avisos.append("Hay tareas pendientes y ninguna en curso")
    ids = [t["id"] for ts in [*columnas.values(), *(c["tareas"] for c in cerrados)] for t in ts if t["id"]]
    avisos += [f"{i}: número repetido" for i in sorted({i for i in ids if ids.count(i) > 1})]
    for seccion, (campo, nombre) in EXIGE.items():
        avisos += [f"{t['id'] or t['texto'][:40]}: falta {nombre}" for t in columnas[seccion] if campo not in dict(t["campos"])]
    return avisos


def contar(t):
    """Tareas por columna; Terminadas suma el detalle conservado de los ciclos cerrados."""
    n = {k: len(v) for k, v in t["columnas"].items()}
    n["Terminado"] += sum(len(c["tareas"]) for c in t["cerrados"])
    return n


def orden(raiz, *args):
    try:
        r = subprocess.run(["git", "-C", str(raiz), "-c", "core.quotepath=false", *args], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=30)
    except (OSError, subprocess.SubprocessError):
        return None
    return r.stdout if r.returncode == 0 else None


def leer_git(raiz, dia):
    """Commits del día en la rama actual y archivos sin commit, solo de esta carpeta; None si no hay Git."""
    cambios = orden(raiz, "status", "--short", "--", ".", ":(exclude)docs/BOARD.html", ":(exclude)docs/seguimiento/BOARD.html")
    if cambios is None:
        return None
    registro = orden(raiz, "log", f"--since={dia} 00:00:00", f"--until={dia} 23:59:59", "--date=format:%H:%M", "--format=%h%x09%cd%x09%s", "--", ".")
    return {"commits": [tuple(x.split("\t", 2)) for x in (registro or "").splitlines()], "cambios": [x[3:] for x in cambios.splitlines()]}


# ---------- HTML

CSS = """*{box-sizing:border-box}body{font:15px/1.45 "Segoe UI",system-ui,sans-serif;margin:0;padding:20px 24px;color:#1c2321;background:#e9ecea}
h1{font-size:1.35rem;margin:0}h2{font-size:1rem;margin:0 0 8px}h3{font-size:.85rem;margin:0 0 4px}p{margin:0 0 6px}ul{margin:0;padding-left:18px}
.sub{color:#4d5854;font-size:.85rem}.caja{background:#fff;border:1px solid #c9d0cc;padding:14px 16px;margin:14px 0}
.dia{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;font-size:.88rem}
progress{width:100%;height:10px;accent-color:#2f6b4f}.aviso{border-left:6px solid #b3261e}
.tablero{display:grid;grid-template-columns:repeat(5,minmax(230px,1fr));gap:12px;align-items:start;overflow-x:auto;padding-bottom:8px}
.columna{background:#dce1de;border-top:5px solid var(--c);padding:10px}.columna h2 span{float:right;color:#4d5854}
.tarjeta{background:#fff;border:1px solid #c9d0cc;padding:9px 11px;margin-bottom:8px;font-size:.87rem;overflow-wrap:anywhere}
.tarjeta dl{margin:6px 0 0;font-size:.8rem;color:#4d5854}.tarjeta dt{font-weight:600;color:#1c2321}.tarjeta dd{margin:0 0 4px}
.id{font-weight:700;color:var(--c)}code{font:.92em Consolas,monospace;background:#edf0ee;padding:0 3px}summary{cursor:pointer;font-size:.85rem;font-weight:600;padding:4px 0}
.c0{--c:#5d6b75}.c1{--c:#33658a}.c2{--c:#9a5b00}.c3{--c:#b3261e}.c4{--c:#2f6b4f}
@media(max-width:700px){body{padding:14px}.tablero{grid-template-columns:1fr}}
@media print{body{background:#fff}.tablero{overflow:visible}}"""


def e(texto):
    """Texto seguro para HTML, con `código` y **negrita** de Markdown."""
    seguro = re.sub(r"`([^`]+)`", r"<code>\1</code>", html.escape(str(texto)))
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", seguro)


def lista(elementos, vacio, visibles=None):
    """Lista HTML; si se indica `visibles`, el resto queda plegado."""
    if not elementos:
        return f'<p class="sub">{vacio}</p>'
    corte = visibles or len(elementos)
    ul = "<ul>" + "".join(f"<li>{x}</li>" for x in elementos[:corte]) + "</ul>"
    resto = elementos[corte:]
    return ul + (f"<details><summary>{len(resto)} anteriores</summary>{lista(resto, '')}</details>" if resto else "")


def tarjeta(t):
    campos = "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in t["campos"])
    numero = f'<span class="id">{t["id"]}</span> ' if t["id"] else ""
    return f'<article class="tarjeta">{numero}{e(t["texto"])}{f"<dl>{campos}</dl>" if campos else ""}</article>'


def sesion(t, git, dia):
    """Lo ocurrido en el día: tarea en curso, ciclos cerrados, terminadas del ciclo abierto y Git."""
    def nombre(x):
        return f"<b>{x['id']}</b> {e(x['texto'])}"

    ciclo = t["ciclo"]
    hechas = [nombre(x) for x in t["columnas"]["Terminado"]]
    for c in t["cerrados"]:
        if c["fecha"] == str(dia):
            hechas += [f"<b>Ciclo {e(c['numero'])} cerrado:</b> {e(c['resultado'])}", *map(nombre, c["tareas"])]
    desde = f" (ciclo abierto el {e(ciclo['inicio'])})" if ciclo and ciclo["inicio"] != str(dia) else ""
    partes = [("Ahora", lista([nombre(x) for x in t["columnas"]["En curso"]], "Ninguna tarea en curso.")),
              (f"Terminado{desde}", lista(hechas, "Nada todavía."))]
    if git is None:
        partes.append(("Commits", '<p class="sub">Sin historial de Git.</p>'))
    else:
        partes.append((f"Commits de hoy ({len(git['commits'])})", lista([f"{e(h)} <code>{e(c)}</code> {e(m)}" for c, h, m in git["commits"]], "Ninguno.", 5)))
        resto = [f"y {len(git['cambios']) - 8} más"] if len(git["cambios"]) > 8 else []
        partes.append((f"Sin commit ({len(git['cambios'])})", lista([f"<code>{html.escape(x)}</code>" for x in git["cambios"][:8]] + resto, "Todo confirmado.")))
    return "".join(f"<div><h3>{titulo}</h3>{cuerpo}</div>" for titulo, cuerpo in partes)


def pagina(proyecto, t, git, ahora):
    ciclo, columnas, cuenta = t["ciclo"], t["columnas"], contar(t)
    total, hechas = sum(len(v) for k, v in columnas.items() if k != "Bandeja"), len(columnas["Terminado"])
    objetivo = (f"<h2>Ciclo {ciclo['numero']}: {e(ciclo['objetivo'])}</h2><p>{hechas} de {total} tareas terminadas</p>"
                f'<progress max="{total or 1}" value="{hechas}" aria-label="Avance del ciclo"></progress>') if ciclo else "<h2>Sin ciclo abierto</h2>"
    historial = "".join(
        f"<details><summary>Ciclo {e(c['numero'])} · {e(c['fecha'])}</summary><p class=\"sub\">{e(c['resultado'])}</p>{''.join(map(tarjeta, c['tareas']))}</details>"
        for c in reversed(t["cerrados"]))
    tablero = "".join(
        f'<section class="columna c{i}"><h2>{titulo} <span>{cuenta[k]}</span></h2>'
        f'{"".join(map(tarjeta, columnas[k])) or "<p class=sub>Ninguna</p>"}{historial if k == "Terminado" else ""}</section>'
        for i, (k, titulo) in enumerate(COLUMNAS.items()))
    avisos = f'<div class="caja aviso"><h2>Avisos del tablero</h2>{lista([e(a) for a in t["avisos"]], "")}</div>' if t["avisos"] else ""
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Tablero · {html.escape(proyecto)}</title><style>{CSS}</style></head><body>
<h1>{html.escape(proyecto)}</h1>
<p class="sub">Generado el {ahora:%d-%m-%Y a las %H:%M} desde BOARD.md. Es una vista: los cambios se hacen en ese archivo.</p>
<div class="caja">{objetivo}</div>
<div class="caja"><h2>Sesión de hoy, {ahora:%d-%m-%Y}</h2><div class="dia">{sesion(t, git, ahora.date())}</div></div>
{avisos}<main class="tablero">{tablero}</main>
</body></html>
"""


def main():
    for flujo in (sys.stdout, sys.stderr):
        flujo.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("proyecto", nargs="?", default=".", help="carpeta raíz del proyecto (por omisión, la actual)")
    ap.add_argument("--abrir", action="store_true", help="abrir el resultado en el navegador")
    args = ap.parse_args()
    raiz = Path(args.proyecto).resolve()
    carpeta = raiz / "docs/seguimiento"
    if not (carpeta / "BOARD.md").is_file():
        carpeta = raiz / "docs"
    origen, salida = carpeta / "BOARD.md", carpeta / "BOARD.html"
    try:
        t = leer(origen.read_text(encoding="utf-8-sig"))
        ahora = datetime.now()
        salida.write_text(pagina(raiz.name, t, leer_git(raiz, ahora.date()), ahora), encoding="utf-8", newline="\n")
    except (OSError, UnicodeDecodeError) as error:
        print(f"No se pudo generar el tablero de {origen}: {error}", file=sys.stderr)
        sys.exit(2)
    print(salida)
    print(" · ".join(f"{titulo}: {contar(t)[k]}" for k, titulo in COLUMNAS.items()))
    for aviso in t["avisos"]:
        print(f"Aviso: {aviso}")
    if args.abrir:
        webbrowser.open(salida.as_uri())


if __name__ == "__main__":
    main()
