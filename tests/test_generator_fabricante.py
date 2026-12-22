"""Botón "Ficha Técnica ↗" con la ficha del fabricante, por marca / modelo.

`fichas_fabricante.json` (raíz del repo) empareja el texto de la columna
MARCA / MODELO de la ficha con un PDF servido desde `docs/assets/fabricante/`.
Así el enlace sobrevive cuando la Action regenera la plantilla desde el Excel
(la columna "Ficha Técnica" de la plantilla se vacía en cada conversión).
"""
import json
from pathlib import Path

import openpyxl

import excel_migrator as em

REPO = Path(__file__).resolve().parent.parent


def _item(modelo=None, ficha=None, tag="100-P-04A"):
    props = {"SERVICIO": "Pretratamiento"}
    if modelo is not None:
        props["MARCA / MODELO"] = modelo
    return em.Item(tag=tag, category="EQUIPOS", title="BOMBA DE AGUA",
                   properties=props, ficha_tecnica_url=ficha)


def _pdf(out: Path, rel: str) -> str:
    f = out / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_bytes(b"%PDF-1.4\n")
    return rel


def test_modelo_coincide_sin_importar_mayusculas_ni_espacios(tmp_path):
    rel = _pdf(tmp_path, "assets/fabricante/barnes-ae-2-30.pdf")
    it = _item("barnes/AE 2  30")
    em.apply_manufacturer_datasheets([it], {"Barnes / AE 2 30": rel}, tmp_path)
    assert it.ficha_tecnica_url == rel


def test_modelo_distinto_no_recibe_ficha(tmp_path):
    rel = _pdf(tmp_path, "assets/fabricante/barnes-ae-2-30.pdf")
    it = _item("Barnes / AE 2 30-1")  # la versión monofásica es otro modelo
    em.apply_manufacturer_datasheets([it], {"Barnes / AE 2 30": rel}, tmp_path)
    assert it.ficha_tecnica_url is None


def test_enlace_de_la_plantilla_gana(tmp_path):
    rel = _pdf(tmp_path, "assets/fabricante/barnes-ae-2-30.pdf")
    it = _item("Barnes / AE 2 30", ficha="https://ejemplo.com/ficha.pdf")
    em.apply_manufacturer_datasheets([it], {"Barnes / AE 2 30": rel}, tmp_path)
    assert it.ficha_tecnica_url == "https://ejemplo.com/ficha.pdf"


def test_archivo_faltante_no_pone_boton_y_avisa(tmp_path):
    it = _item("Barnes / AE 2 30")
    avisos = em.apply_manufacturer_datasheets(
        [it], {"Barnes / AE 2 30": "assets/fabricante/no-existe.pdf"}, tmp_path)
    assert it.ficha_tecnica_url is None
    assert any("no-existe.pdf" in a for a in avisos)


def test_modelo_que_no_aparece_en_ningun_tag_avisa(tmp_path):
    rel = _pdf(tmp_path, "assets/fabricante/tsurumi.pdf")
    avisos = em.apply_manufacturer_datasheets(
        [_item("Barnes / AE 2 30")], {"Tsurumi / 50NHC22.2": rel}, tmp_path)
    assert any("Tsurumi / 50NHC22.2" in a for a in avisos)


def test_cuenta_los_tags_con_ficha(tmp_path):
    rel = _pdf(tmp_path, "assets/fabricante/barnes-ae-2-30.pdf")
    items = [_item("Barnes / AE 2 30", tag="100-P-04A"),
             _item("Barnes / AE 2 30", tag="100-P-04B"),
             _item(None, tag="100-TK-01")]
    em.apply_manufacturer_datasheets(items, {"Barnes / AE 2 30": rel}, tmp_path)
    assert [i.ficha_tecnica_url for i in items] == [rel, rel, None]


def test_boton_de_la_ficha_usa_ruta_relativa_a_la_raiz():
    html = em.render_item_page(_item("Barnes / AE 2 30",
                                     ficha="assets/fabricante/barnes-ae-2-30.pdf"))
    assert 'href="../assets/fabricante/barnes-ae-2-30.pdf"' in html
    assert "Ficha Técnica ↗" in html


def test_boton_con_url_externa_queda_igual():
    html = em.render_item_page(_item(ficha="https://ejemplo.com/ficha.pdf"))
    assert 'href="https://ejemplo.com/ficha.pdf"' in html


def test_cargar_mapa_ignora_comentarios_y_tolera_que_no_exista(tmp_path):
    f = tmp_path / "fichas_fabricante.json"
    f.write_text(json.dumps({"_nota": "x", "Barnes / AE 2 30": "assets/a.pdf"}), encoding="utf-8")
    assert em.load_manufacturer_datasheets(f) == {"Barnes / AE 2 30": "assets/a.pdf"}
    assert em.load_manufacturer_datasheets(tmp_path / "no.json") == {}


def test_mapa_real_cada_modelo_existe_en_la_plantilla_y_su_pdf_en_docs():
    mapa = em.load_manufacturer_datasheets(REPO / "fichas_fabricante.json")
    assert mapa, "fichas_fabricante.json vacío o inexistente"
    ws = openpyxl.load_workbook(REPO / "plantilla_sitio.xlsx", read_only=True).active
    rows = list(ws.iter_rows(values_only=True))
    col = list(rows[0]).index("MARCA / MODELO")
    modelos = {em.normalize_model(str(r[col])) for r in rows[1:] if r[col]}
    for modelo, rel in mapa.items():
        assert em.normalize_model(modelo) in modelos, modelo
        assert (REPO / "docs" / rel).is_file(), rel
