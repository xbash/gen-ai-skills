"""Pruebas de tablero.py, sin dependencias: python probar_tablero.py"""

import subprocess
import sys
import tempfile
import unittest
from datetime import date, datetime
from pathlib import Path

import tablero

HOY = date(2026, 12, 27)
BUENO = """# Tablero

## Ciclo 2: la página <queda> lista: con `form`
Inicio: 2026-12-27

### En curso
- T3 Ver la **página**. Lo hace Ana. Cierre: capturas sin desbordes. Avance: 2 de 3

### Por hacer
- T4 Crear el formulario. Cierre: enlace entregado. Requiere autorización: commit
  y revisar el correo

### Bloqueadas
- T5 Publicar. Motivo: falta el dominio

### Terminado
- [x] T2 Confirmar dominios. Evidencia: `5a6f6b5`

## Bandeja
- Idea con <script>alert(1)</script>

## Ciclos cerrados
- Ciclo 1 (2026-12-27): quedó el piloto. 1 tareas terminadas
  - [x] T1 Commit. Evidencia: `abc1234`
"""


class Pruebas(unittest.TestCase):
    def test_lee_todas_las_columnas(self):
        t = tablero.leer(BUENO)
        self.assertEqual(t["ciclo"], {"numero": "2", "objetivo": "la página <queda> lista: con `form`", "inicio": "2026-12-27"})
        self.assertEqual({k: [x["id"] for x in v] for k, v in t["columnas"].items()},
                         {"Bandeja": [""], "Por hacer": ["T4"], "En curso": ["T3"], "Bloqueadas": ["T5"], "Terminado": ["T2"]})
        self.assertEqual(t["avisos"], [])

    def test_separa_los_campos_y_une_lineas_continuadas(self):
        t = tablero.leer(BUENO)["columnas"]
        self.assertEqual(t["En curso"][0]["texto"], "Ver la **página**. Lo hace Ana.")
        self.assertEqual(t["En curso"][0]["campos"], [("Cierre", "capturas sin desbordes."), ("Avance", "2 de 3")])
        self.assertEqual(t["Por hacer"][0]["campos"][1], ("Requiere autorización", "commit y revisar el correo"))

    def test_conserva_las_terminadas_de_ciclos_cerrados(self):
        c = tablero.leer(BUENO)["cerrados"][0]
        self.assertEqual((c["numero"], c["fecha"], [x["id"] for x in c["tareas"]]), ("1", "2026-12-27", ["T1"]))

    def test_ninguna_no_es_una_tarea(self):
        t = tablero.leer("## Ciclo 1: x\n### En curso\nNinguna.\n### Bloqueadas\n- Ninguna\n## Bandeja\nNinguna\n## Ciclos cerrados\nNinguno.\n")
        self.assertFalse(any(t["columnas"].values()) or t["cerrados"] or t["avisos"])

    def test_avisa_en_vez_de_perder_informacion(self):
        avisos = "\n".join(tablero.leer(
            "## Ciclo 1: x\n### En curso\n- T1 a\n- T1 b. Cierre: c\ntexto suelto\n### En revisión\n- T8 perdida\n"
            "### Bloqueadas\n- T6 z\n### Terminado\n- [x] T7 y\n")["avisos"])
        for esperado in ("2 tareas en curso", "T1: número repetido", "T1: falta el criterio de cierre", "texto suelto",
                         "En revisión", "T8 perdida", "T6: falta el motivo", "T7: falta la evidencia"):
            self.assertIn(esperado, avisos)

    def test_html_escapa_el_contenido(self):
        p = tablero.pagina("mi <proyecto>", tablero.leer(BUENO), {"commits": [("abc1234", "10:15", "fix: <b>")], "cambios": ["a&b.md"]}, datetime(2026, 12, 27, 10, 20))
        self.assertNotIn("<script>alert", p)
        self.assertNotIn("fix: <b>", p)
        self.assertIn("mi &lt;proyecto&gt;", p)
        self.assertIn("a&amp;b.md", p)
        self.assertIn("<code>5a6f6b5</code>", p)
        self.assertIn("<b>página</b>", p)

    def test_la_sesion_solo_incluye_lo_cerrado_hoy(self):
        t = tablero.leer(BUENO)
        hoy, manana = tablero.sesion(t, None, HOY), tablero.sesion(t, None, date(2026, 12, 28))
        self.assertIn("Ciclo 1 cerrado", hoy)
        self.assertIn("<b>T1</b> Commit.", hoy)
        self.assertNotIn("Ciclo 1 cerrado", manana)
        self.assertNotIn("<b>T1</b>", manana)

    def test_terminadas_cuenta_tambien_los_ciclos_cerrados(self):
        self.assertEqual(tablero.contar(tablero.leer(BUENO))["Terminado"], 2)

    def test_los_commits_antiguos_quedan_plegados(self):
        git = {"commits": [(f"c{i}", "10:00", "m") for i in range(7)], "cambios": []}
        abierto, plegado = tablero.sesion(tablero.leer(BUENO), git, HOY).split("<summary>2 anteriores</summary>")
        self.assertIn("c4", abierto)
        self.assertIn("c5", plegado)

    def test_ejecucion_completa(self):
        guion = str(Path(tablero.__file__))
        with tempfile.TemporaryDirectory() as d:
            r = subprocess.run([sys.executable, guion, d], capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(r.returncode, 2)
            self.assertIn("BOARD.md", r.stderr)
            (Path(d) / "docs").mkdir()
            origen = Path(d) / "docs/BOARD.md"
            origen.write_bytes(BUENO.encode())
            r = subprocess.run([sys.executable, guion, d], capture_output=True, text=True, encoding="utf-8")
            self.assertEqual((r.returncode, r.stderr), (0, ""))
            self.assertEqual(origen.read_bytes(), BUENO.encode())
            salida = (Path(d) / "docs/BOARD.html").read_bytes()
            self.assertNotIn(b"\r", salida)
            self.assertIn("Sin historial de Git", salida.decode())

    def test_tablero_en_seguimiento(self):
        with tempfile.TemporaryDirectory() as d:
            carpeta = Path(d) / "docs/seguimiento"
            carpeta.mkdir(parents=True)
            (carpeta / "BOARD.md").write_bytes(BUENO.encode())
            r = subprocess.run([sys.executable, str(Path(tablero.__file__)), d], capture_output=True, text=True, encoding="utf-8")
            self.assertEqual((r.returncode, r.stderr), (0, ""))
            self.assertTrue((carpeta / "BOARD.html").exists())
            self.assertFalse((Path(d) / "docs/BOARD.html").exists())


if __name__ == "__main__":
    unittest.main()
