"""Tests del convertidor de fichas (convert_fichas_to_template.py).

Casos tomados de las fichas reales de DEXCO (NP00044): la celda "TAG N°" trae
más información que el nombre de la hoja (pares A/B, listas, alias de otro tipo).
"""
import io
import json
from datetime import datetime

import pytest
from openpyxl import Workbook, load_workbook
from openpyxl.drawing.image import Image as XLImage
from PIL import Image

import convert_fichas_to_template as conv


# ── TAGs desde la celda "TAG N°" ──────────────────────────────────────────
def test_celda_con_par_ab_en_dos_lineas():
    assert conv.expand_tags_from_cell("100-P-01 A\n100-P-01 B") == ["100-P-01A", "100-P-01B"]


def test_celda_con_tres_pares_separados_por_barra():
    texto = "100-P-04 A / 100-P-04 B\n100-P-05 A / 100-P-05 B\n100-P-06 A / 100-P-06 B"
    assert conv.expand_tags_from_cell(texto) == [
        "100-P-04A", "100-P-04B", "100-P-05A", "100-P-05B", "100-P-06A", "100-P-06B"]


def test_celda_con_sufijo_a_b_pegado_y_punto_medio():
    texto = "100-PI-010 A/B · 100-PI-012 A/B\n100-PI-013 A/B · 100-PI-014 A/B"
    assert conv.expand_tags_from_cell(texto) == [
        "100-PI-010A", "100-PI-010B", "100-PI-012A", "100-PI-012B",
        "100-PI-013A", "100-PI-013B", "100-PI-014A", "100-PI-014B"]


def test_celda_con_lista_del_mismo_tipo():
    texto = "100-LT-010 / 100-LT-011\n100-LT-012 / 100-LT-013"
    assert conv.expand_tags_from_cell(texto) == ["100-LT-010", "100-LT-011", "100-LT-012", "100-LT-013"]


def test_celda_con_alias_de_otro_tipo_se_queda_con_el_primero():
    # FQI es la totalización del mismo caudalímetro; TT-03 es la temperatura del mismo sensor de pH
    assert conv.expand_tags_from_cell("100-FIT-03 / 100-FQI-03") == ["100-FIT-03"]
    assert conv.expand_tags_from_cell("100-AIT-03 / 100-TT-03") == ["100-AIT-03"]


def test_celda_con_un_tag_y_letra_separada():
    assert conv.expand_tags_from_cell("100-P-02 B") == ["100-P-02B"]
    assert conv.expand_tags_from_cell("100-PS-01") == ["100-PS-01"]


@pytest.mark.parametrize("texto", [None, "", "N/A", "Ver plano"])
def test_celda_sin_tags_devuelve_lista_vacia(texto):
    assert conv.expand_tags_from_cell(texto) == []


# ── Categorías de los tipos de DEXCO ──────────────────────────────────────
@pytest.mark.parametrize("tag,categoria", [
    ("100-SD-01", "EQUIPOS"),        # decantador centrífugo (máquina rotativa, no tanque)
    ("100-TW-01", "EQUIPOS"),        # torre de enfriamiento
    ("100-XV-01", "INSTRUMENTOS"),   # electroválvula
    ("100-TT-07", "INSTRUMENTOS"),   # transmisor de temperatura
    ("100-HS-01", "INSTRUMENTOS"),   # paro de emergencia
    ("100-PI-010A", "INSTRUMENTOS"), # manómetro
    ("100-TK-04", "TANQUES"),
])
def test_categoria_por_tipo(tag, categoria):
    assert conv.infer_category(tag) == categoria


# ── Libro sintético con el formato de las fichas de DEXCO ─────────────────
def _ficha(ws, titulo, tag_cell, props, con_imagen=False):
    ws.append(["Rev.", "Fecha", "Elaboró", "Revisó", "Aprobó"])
    ws.append([titulo, 1, datetime(2026, 11, 15), "JAG", "-"])
    ws.append(["PLANTA", "FICHA TÉCNICA"])
    ws.append(["GENERAL", "TAG N°", tag_cell])
    for label, value in props:
        ws.append([None, label, value])
    if con_imagen:
        buf = io.BytesIO()
        Image.new("RGB", (40, 30), (200, 30, 30)).save(buf, format="PNG")
        buf.seek(0)
        ws.add_image(XLImage(buf), "B12")


def _libro(path, fichas):
    wb = Workbook()
    wb.remove(wb.active)
    for nombre, args in fichas:
        _ficha(wb.create_sheet(nombre), *args)
    wb.save(path)
    return path


def test_process_workbook_toma_tags_de_la_celda_y_el_titulo(tmp_path):
    xlsx = _libro(tmp_path / "inst.xlsx", [
        ("100-PI", ("INDICADOR DE PRESIÓN",
                    "100-PI-010 A/B · 100-PI-012 A/B\n100-PI-013 A/B · 100-PI-014 A/B",
                    [("SERVICIO", "Pretratamiento"), ("RANGO", "0 - 60 psi")])),
        ("Hoja1", ("NADA", "", [("X", "y")])),
    ])
    rows, props = conv.process_workbook(xlsx)

    assert [r["TAG"] for r in rows] == [
        "100-PI-010A", "100-PI-010B", "100-PI-012A", "100-PI-012B",
        "100-PI-013A", "100-PI-013B", "100-PI-014A", "100-PI-014B"]
    assert {r["Categoría"] for r in rows} == {"INSTRUMENTOS"}
    assert {r["Título"] for r in rows} == {"INDICADOR DE PRESIÓN"}
    assert "INDICADOR DE PRESIÓN" not in props   # el título no es una propiedad
    assert rows[0]["RANGO"] == "0 - 60 psi"


def test_process_workbook_sin_celda_tag_usa_el_nombre_de_la_hoja(tmp_path):
    xlsx = _libro(tmp_path / "eq.xlsx", [
        ("100-P-01A-B", ("BOMBA DE AGUA", None, [("SERVICIO", "Trasiego")])),
    ])
    rows, _ = conv.process_workbook(xlsx)
    assert [r["TAG"] for r in rows] == ["100-P-01A", "100-P-01B"]


def test_process_workbook_avisa_si_la_celda_no_coincide_con_la_hoja(tmp_path, capsys):
    xlsx = _libro(tmp_path / "inst.xlsx", [
        ("100-XV-01", ("ELECTROVÁLVULA DE LAVADO", "100-SV-001", [("SERVICIO", "Lavado")])),
        ("100-P-04-05-06", ("BOMBA DE AGUA", "100-P-04 A / 100-P-04 B\n100-P-05 A / 100-P-05 B",
                            [("SERVICIO", "Trasiego")])),
    ])
    conv.process_workbook(xlsx)
    out = capsys.readouterr().out
    avisos = [l for l in out.splitlines() if "⚠️" in l]
    assert len(avisos) == 1                       # solo la válvula, no las bombas
    assert "100-XV-01" in avisos[0] and "100-SV-001" in avisos[0]


# ── Varios Excel en una corrida ───────────────────────────────────────────
@pytest.fixture
def salida(tmp_path, monkeypatch):
    out = tmp_path / "plantilla_sitio.xlsx"
    imgs = tmp_path / "images"
    monkeypatch.setattr(conv, "OUTPUT", out)
    monkeypatch.setattr(conv, "IMAGES_DIR", imgs)
    return out, imgs


def test_main_con_dos_excel_junta_tags_e_imagenes(tmp_path, salida):
    out, imgs = salida
    a = _libro(tmp_path / "equipos.xlsx", [
        ("100-PS-01", ("TAMIZ ESTÁTICO", "100-PS-01", [("SERVICIO", "Tamizado")], True)),
    ])
    b = _libro(tmp_path / "instrumentos.xlsx", [
        ("100-HS-01", ("PARO DE EMERGENCIA", "100-HS-01", [("SERVICIO", "Paro")], True)),
    ])

    conv.main([str(a), str(b)])

    ws = load_workbook(out).active
    tags = [ws.cell(row=r, column=1).value for r in range(2, ws.max_row + 1)]
    assert tags == ["100-PS-01", "100-HS-01"]
    manifest = json.loads((imgs / "manifest.json").read_text(encoding="utf-8"))
    assert set(manifest) == {"100-PS-01", "100-HS-01"}


def test_main_avisa_tags_repetidos_entre_archivos(tmp_path, salida, capsys):
    a = _libro(tmp_path / "a.xlsx", [("100-P-01A-B", ("BOMBA", "100-P-01 A\n100-P-01 B", [("SERVICIO", "x")]))])
    b = _libro(tmp_path / "b.xlsx", [("100-P-01A", ("BOMBA", "100-P-01 A", [("SERVICIO", "y")]))])

    conv.main([str(a), str(b)])

    avisos = [l for l in capsys.readouterr().out.splitlines() if "⚠️" in l and "repetido" in l]
    assert len(avisos) == 1 and "100-P-01A" in avisos[0]
    ws = load_workbook(salida[0]).active
    tags = [ws.cell(row=r, column=1).value for r in range(2, ws.max_row + 1)]
    assert tags == ["100-P-01A", "100-P-01B"]     # se queda la primera ficha, sin duplicar


# ── Rutas de las relaciones del zip ───────────────────────────────────────
def test_ruta_relativa_de_rels_se_resuelve_desde_la_carpeta_del_origen():
    assert conv._resolve_target("xl/worksheets/sheet1.xml", "../drawings/drawing1.xml") == "xl/drawings/drawing1.xml"


def test_ruta_absoluta_de_rels_se_resuelve_desde_la_raiz_del_paquete():
    # Así las escribe openpyxl (y otras herramientas): "/xl/media/image1.png"
    assert conv._resolve_target("xl/drawings/drawing1.xml", "/xl/media/image1.png") == "xl/media/image1.png"


def test_titulo_es_el_texto_de_la_fila_de_revision_aunque_sea_un_encabezado_ignorado(tmp_path):
    # Fichas de bombas de DEXCO: "BOMBA DE AGUA" está en IGNORE_LABELS y debajo viene
    # la UBICACIÓN ("BARBOSA, ANTIOQUIA"), que no es el título.
    wb = Workbook()
    ws = wb.active
    ws.title = "100-P-01A-B"
    ws["A1"] = "FICHA TÉCNICA"
    for col, v in zip("JKLMN", ["Rev.", "Fecha", "Elaboró", "Revisó", "Aprobó"]):
        ws[f"{col}6"] = v
    ws["F7"], ws["J7"], ws["K7"], ws["L7"], ws["M7"] = "BOMBA DE AGUA", 2, datetime(2026, 11, 16), "JAG", "-"
    ws["A8"], ws["A9"] = "UBICACIÓN", "BARBOSA, ANTIOQUIA"
    ws["A11"], ws["F11"] = "PLANTA", "FICHA TÉCNICA"
    ws["A12"], ws["B12"], ws["F12"] = "GENERAL", "TAG N°", "100-P-01 A\n100-P-01 B"
    ws["B13"], ws["F13"] = "SERVICIO", "Trasiego"
    wb.save(tmp_path / "eq.xlsx")

    rows, _ = conv.process_workbook(tmp_path / "eq.xlsx")

    assert {r["Título"] for r in rows} == {"BOMBA DE AGUA"}
