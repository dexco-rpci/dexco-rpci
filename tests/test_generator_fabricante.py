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
    assert "📄 Ficha técnica ↗" in html


def test_boton_con_url_externa_queda_igual():
    html = em.render_item_page(_item(ficha="https://ejemplo.com/ficha.pdf"))
    assert 'href="https://ejemplo.com/ficha.pdf"' in html


def test_cargar_mapa_ignora_comentarios_y_tolera_que_no_exista(tmp_path):
    f = tmp_path / "fichas_fabricante.json"
    f.write_text(json.dumps({"_nota": "x", "Barnes / AE 2 30": "assets/a.pdf"}), encoding="utf-8")
    assert em.load_manufacturer_datasheets(f) == {"Barnes / AE 2 30": "assets/a.pdf"}
    assert em.load_manufacturer_datasheets(tmp_path / "no.json") == {}


def test_mapa_real_cada_clave_existe_en_la_plantilla_y_su_pdf_en_docs():
    mapa = em.load_manufacturer_datasheets(REPO / "fichas_fabricante.json")
    assert mapa, "fichas_fabricante.json vacío o inexistente"
    ws = openpyxl.load_workbook(REPO / "plantilla_sitio.xlsx", read_only=True).active
    rows = list(ws.iter_rows(values_only=True))
    col = list(rows[0]).index("MARCA / MODELO")
    modelos = {em.normalize_model(str(r[col])) for r in rows[1:] if r[col]}
    tags = {r[0] for r in rows[1:] if r[0]}
    for clave, valor in mapa.items():
        rel, _ = em.datasheet_entry(valor)
        assert clave in tags or em.normalize_model(clave) in modelos, clave
        assert rel or em.datasheet_photo(valor), f"{clave}: ni PDF ni foto"
        if rel:
            assert (REPO / "docs" / rel).is_file(), rel


def test_clave_por_tag_sirve_sin_marca_modelo(tmp_path):
    rel = _pdf(tmp_path, "assets/fabricante/eh-cm442.pdf")
    it = _item(None, tag="100-AIT-03")
    avisos = em.apply_manufacturer_datasheets([it], {"100-AIT-03": rel}, tmp_path)
    assert it.ficha_tecnica_url == rel and avisos == []


def test_clave_por_tag_gana_sobre_el_modelo(tmp_path):
    a = _pdf(tmp_path, "assets/fabricante/modelo.pdf")
    b = _pdf(tmp_path, "assets/fabricante/propio.pdf")
    it = _item("Barnes / AE 2 30", tag="100-P-04A")
    em.apply_manufacturer_datasheets([it], {"Barnes / AE 2 30": a, "100-P-04A": b}, tmp_path)
    assert it.ficha_tecnica_url == b


def test_etiqueta_propia_del_documento(tmp_path):
    rel = _pdf(tmp_path, "assets/fabricante/tk-01.pdf")
    it = _item(None, tag="100-TK-01")
    em.apply_manufacturer_datasheets(
        [it], {"100-TK-01": {"archivo": rel, "etiqueta": "Plano del tanque"}}, tmp_path)
    html = em.render_item_page(it)
    assert "📄 Plano del tanque ↗" in html and "Ficha técnica" not in html.split("external-links")[1]


# ── Pestañas de la ficha (no deben parecer botones que abren otro enlace) ──

def test_pestanas_de_la_ficha_con_nombres_de_pestana():
    html = em.render_item_page(_item("Barnes / AE 2 30"))
    tabs = html.split('<div class="view-toggle" role="tablist"')[1].split("</div>")[0]
    assert "📋 Datos del equipo" in tabs and "🛠 Mantenimientos" in tabs
    assert "Ver ficha técnica" not in html and "Ver/agregar historial" not in html
    # maintenance.js conmuta por estos ids
    assert 'id="btn-ver-ficha"' in tabs and 'id="btn-ver-historial"' in tabs


def test_botones_de_documento_llevan_icono_y_flecha():
    it = _item("Barnes / AE 2 30", ficha="https://ejemplo.com/f.pdf")
    it.resources = {"Specifications": "https://ejemplo.com/e.pdf",
                    "Maintenance": "https://ejemplo.com/m.pdf"}
    html = em.render_item_page(it)
    assert "📄 Ficha técnica ↗" in html
    assert "📄 Ficha técnica (PDF) ↗" in html and "📄 Mantenimiento ↗" in html


def test_ficha_del_mapa_dice_que_es_del_fabricante(tmp_path):
    rel = _pdf(tmp_path, "assets/fabricante/barnes-ae-2-30.pdf")
    it = _item("Barnes / AE 2 30")
    em.apply_manufacturer_datasheets([it], {"Barnes / AE 2 30": rel}, tmp_path)
    assert "📄 Ficha técnica del fabricante ↗" in em.render_item_page(it)


# ── Imágenes extra (extra-*) que no vienen del Excel ni del celular ──

def test_imagenes_extra_van_despues_de_las_del_manifest(tmp_path):
    d = tmp_path / "assets" / "images" / "100-PS-01"
    d.mkdir(parents=True)
    for n in ("1.png", "extra-plano-holly.png", "extra-a.png", "otra.png"):
        (d / n).write_bytes(b"x")
    it = _item(tag="100-PS-01")
    it.images = ["web-1.jpg", "1.png"]
    em.add_extra_images([it], tmp_path)
    assert it.images == ["web-1.jpg", "1.png", "extra-a.png", "extra-plano-holly.png"]


def test_imagenes_extra_sin_manifest_y_sin_duplicar(tmp_path):
    d = tmp_path / "assets" / "images" / "100-PS-01"
    d.mkdir(parents=True)
    (d / "extra-plano.png").write_bytes(b"x")
    it = _item(tag="100-PS-01")
    em.add_extra_images([it], tmp_path)
    em.add_extra_images([it], tmp_path)
    assert it.images == ["extra-plano.png"]


# ── Foto real del fabricante antes que los dibujos del Excel ──
# Las imágenes del Excel suelen ser esquemas/caricaturas: la foto real del
# producto (sacada de la ficha del fabricante) va primero y es la miniatura.
# Solo las fotos del celular (web-*) van antes: son el equipo instalado.

FOTO = "assets/fabricante/fotos/barnes-serie-ae.jpg"


def _foto(out: Path, rel: str = FOTO) -> str:
    f = out / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_bytes(b"\xff\xd8\xff")
    return rel


def _mapa(tmp_path, foto=FOTO):
    return {"Barnes / AE 2 30": {"archivo": _pdf(tmp_path, "assets/fabricante/ae.pdf"),
                                 "foto": foto}}


def test_foto_del_fabricante_va_antes_que_los_dibujos_del_excel(tmp_path):
    _foto(tmp_path)
    it = _item("Barnes / AE 2 30")
    it.images = ["1.png", "extra-plano.png"]
    avisos = em.apply_manufacturer_datasheets([it], _mapa(tmp_path), tmp_path)
    assert it.images == [FOTO, "1.png", "extra-plano.png"] and avisos == []


def test_fotos_del_celular_siguen_primero(tmp_path):
    _foto(tmp_path)
    it = _item("Barnes / AE 2 30")
    it.images = ["web-1.jpg", "web-2.jpg", "1.png"]
    em.apply_manufacturer_datasheets([it], _mapa(tmp_path), tmp_path)
    assert it.images == ["web-1.jpg", "web-2.jpg", FOTO, "1.png"]


def test_foto_sin_imagenes_del_excel(tmp_path):
    _foto(tmp_path)
    it = _item("Barnes / AE 2 30")
    em.apply_manufacturer_datasheets([it], _mapa(tmp_path), tmp_path)
    assert it.images == [FOTO]


def test_foto_faltante_avisa_y_no_se_agrega(tmp_path):
    it = _item("Barnes / AE 2 30")
    it.images = ["1.png"]
    avisos = em.apply_manufacturer_datasheets([it], _mapa(tmp_path), tmp_path)
    assert it.images == ["1.png"]
    assert any("barnes-serie-ae.jpg" in a for a in avisos)


def test_foto_no_se_duplica(tmp_path):
    _foto(tmp_path)
    it = _item("Barnes / AE 2 30")
    it.images = ["1.png"]
    mapa = _mapa(tmp_path)
    em.apply_manufacturer_datasheets([it], mapa, tmp_path)
    em.apply_manufacturer_datasheets([it], mapa, tmp_path)
    assert it.images == [FOTO, "1.png"]


def test_foto_se_agrega_aunque_la_plantilla_traiga_su_ficha(tmp_path):
    _foto(tmp_path)
    it = _item("Barnes / AE 2 30", ficha="https://ejemplo.com/ficha.pdf")
    em.apply_manufacturer_datasheets([it], _mapa(tmp_path), tmp_path)
    assert it.ficha_tecnica_url == "https://ejemplo.com/ficha.pdf"
    assert it.images == [FOTO]


def test_entrada_sin_foto_no_toca_la_galeria(tmp_path):
    rel = _pdf(tmp_path, "assets/fabricante/ae.pdf")
    it = _item("Barnes / AE 2 30")
    it.images = ["1.png"]
    em.apply_manufacturer_datasheets([it], {"Barnes / AE 2 30": rel}, tmp_path)
    assert it.images == ["1.png"]
    assert em.datasheet_photo(rel) == "" and em.datasheet_photo({"archivo": rel}) == ""


def test_galeria_usa_ruta_desde_la_raiz_para_la_foto_del_fabricante():
    it = _item("Barnes / AE 2 30")
    it.images = [FOTO, "1.png"]
    html = em.render_item_page(it)
    assert "&quot;../assets/fabricante/fotos/barnes-serie-ae.jpg&quot;" in html
    assert "&quot;../assets/images/100-P-04A/1.png&quot;" in html
    assert 'class="gallery-btn-thumb" src="../assets/fabricante/fotos/barnes-serie-ae.jpg"' in html
    assert "Ver 2 imágenes" in html


def test_mapa_real_fotos_existen_y_son_livianas():
    mapa = em.load_manufacturer_datasheets(REPO / "fichas_fabricante.json")
    fotos = {em.datasheet_photo(v) for v in mapa.values()} - {""}
    assert fotos, "ninguna entrada de fichas_fabricante.json trae foto"
    for rel in fotos:
        f = REPO / "docs" / rel
        assert f.is_file(), rel
        assert f.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"), rel
        assert f.stat().st_size < 300 * 1024, f"{rel} pesa más de 300 KB (se ve en celular)"


def test_entrada_solo_con_foto_sin_ficha(tmp_path):
    """Equipos sin ficha publicable (mezcladores Holly) igual pueden llevar foto."""
    _foto(tmp_path)
    it = _item("Wuxi Holly / Motorreductor + eje y hélices", tag="100-MX-01")
    it.images = ["1.jpeg"]
    avisos = em.apply_manufacturer_datasheets(
        [it], {"Wuxi Holly / Motorreductor + eje y hélices": {"foto": FOTO}}, tmp_path)
    assert it.images == [FOTO, "1.jpeg"]
    assert it.ficha_tecnica_url is None and avisos == []
    assert em.datasheet_entry({"foto": FOTO})[0] == ""
