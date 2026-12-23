"""Menú lateral: miniatura a la izquierda de cada TAG y el tipo de equipo.

- La miniatura es la primera imagen de la galería (la foto real si la hay),
  reducida a un JPEG chico en assets/thumbs/ para que el menú no descargue
  las imágenes completas (37 TAGs en cada página).
- El tipo de equipo (título de la ficha) va en un <span class="nav-type">:
  en escritorio se muestra al pasar el mouse (tooltip); en celular, que no
  tiene hover, se ve siempre como segunda línea bajo el TAG.
"""
from pathlib import Path

from PIL import Image

import excel_migrator as em


def _item(tag="100-P-04A", title="BOMBA DE AGUA", images=None):
    it = em.Item(tag=tag, category="EQUIPOS", title=title,
                 properties={"SERVICIO": "Pretratamiento"})
    it.images = list(images or [])
    return it


def _img(path: Path, size=(800, 600), color=(30, 160, 90), mode="RGB"):
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.new(mode, size, color).save(path)
    return path


# ── Ruta de la primera imagen ──

def test_primera_imagen_desde_la_raiz():
    assert em.first_image_path(_item(images=["1.png"])) == "assets/images/100-P-04A/1.png"
    foto = "assets/fabricante/fotos/barnes-serie-ae.jpg"
    assert em.first_image_path(_item(images=[foto, "1.png"])) == foto
    assert em.first_image_path(_item()) == ""


# ── Miniaturas en assets/thumbs/ ──

def test_miniatura_chica_en_assets_thumbs(tmp_path):
    _img(tmp_path / "assets/images/100-P-04A/1.png", size=(1600, 900))
    it = _item(images=["1.png"])
    em.make_nav_thumbs([it], tmp_path)
    assert it.thumb.startswith("assets/thumbs/100-P-04A-") and it.thumb.endswith(".jpg")
    f = tmp_path / it.thumb
    with Image.open(f) as im:
        assert im.format == "JPEG" and max(im.size) <= em.NAV_THUMB_PX
    assert f.stat().st_size < 8 * 1024


def test_miniatura_de_png_con_transparencia_sale_con_fondo_blanco(tmp_path):
    _img(tmp_path / "assets/images/100-P-04A/1.png", mode="RGBA", color=(0, 0, 0, 0))
    it = _item(images=["1.png"])
    em.make_nav_thumbs([it], tmp_path)
    with Image.open(tmp_path / it.thumb) as im:
        assert min(im.convert("RGB").getpixel((5, 5))) > 240


def test_usa_la_foto_del_fabricante_si_va_primera(tmp_path):
    foto = "assets/fabricante/fotos/ae.jpg"
    _img(tmp_path / foto, color=(10, 200, 120))
    _img(tmp_path / "assets/images/100-P-04A/1.png", color=(200, 10, 10))
    it = _item(images=[foto, "1.png"])
    em.make_nav_thumbs([it], tmp_path)
    with Image.open(tmp_path / it.thumb) as im:
        r, g, b = im.convert("RGB").getpixel((im.width // 2, im.height // 2))
        assert g > r  # verde de la foto, no rojo del dibujo


def test_no_reescribe_si_la_imagen_no_cambio(tmp_path):
    _img(tmp_path / "assets/images/100-P-04A/1.png")
    it = _item(images=["1.png"])
    em.make_nav_thumbs([it], tmp_path)
    f = tmp_path / it.thumb
    antes = f.stat().st_mtime_ns
    it2 = _item(images=["1.png"])
    em.make_nav_thumbs([it2], tmp_path)
    assert it2.thumb == it.thumb and f.stat().st_mtime_ns == antes


def test_borra_miniaturas_viejas(tmp_path):
    src = _img(tmp_path / "assets/images/100-P-04A/1.png", color=(1, 2, 3))
    it = _item(images=["1.png"])
    em.make_nav_thumbs([it], tmp_path)
    viejo = tmp_path / it.thumb
    _img(src, color=(200, 100, 50))  # cambió la imagen
    otro_tag_borrado = tmp_path / "assets/thumbs/100-X-99-abc.jpg"
    otro_tag_borrado.write_bytes(b"x")
    it2 = _item(images=["1.png"])
    em.make_nav_thumbs([it2], tmp_path)
    assert it2.thumb != it.thumb and (tmp_path / it2.thumb).is_file()
    assert not viejo.exists() and not otro_tag_borrado.exists()


def test_sin_imagen_o_archivo_faltante_no_pone_miniatura(tmp_path):
    a = _item(tag="100-HS-01")
    b = _item(tag="100-XV-01", images=["no-existe.png"])
    em.make_nav_thumbs([a, b], tmp_path)
    assert a.thumb == "" and b.thumb == ""


# ── HTML del menú ──

def _nav(items, rel="", active=None):
    return em.build_nav(em.group_by_category(items), rel_prefix=rel, active_tag=active)


def test_menu_lleva_miniatura_tag_y_tipo():
    it = _item(images=["1.png"])
    it.thumb = "assets/thumbs/100-P-04A-abc.jpg"
    html = _nav([it], rel="../", active="100-P-04A")
    li = html.split('<ul class="nav-items">')[1].split("</ul>")[0]
    assert '<img class="nav-thumb" src="../assets/thumbs/100-P-04A-abc.jpg"' in li
    assert 'alt=""' in li and 'loading="lazy"' in li and 'width="36" height="36"' in li
    assert '<span class="nav-tag">100-P-04A</span>' in li
    assert '<span class="nav-type">BOMBA DE AGUA</span>' in li
    assert 'class="active"' in li
    assert li.index("nav-thumb") < li.index("nav-tag") < li.index("nav-type")


def test_menu_sin_miniatura_usa_la_imagen_o_el_icono_generico():
    con_img = _item(tag="100-P-04A", images=["1.png"])
    sin_img = _item(tag="100-HS-01", title="PARO DE EMERGENCIA")
    html = _nav([con_img, sin_img])
    assert 'src="assets/images/100-P-04A/1.png"' in html
    assert 'src="assets/icons/generic-image.svg"' in html


def test_tipo_se_escapa():
    html = _nav([_item(title='TANQUE <A&B> "X"')])
    assert '<span class="nav-type">TANQUE &lt;A&amp;B&gt; &quot;X&quot;</span>' in html


# ── CSS y JS: tooltip en escritorio, segunda línea en celular ──

def test_css_muestra_el_tipo_en_celular_y_lo_oculta_con_mouse():
    css = em.STYLES_CSS
    assert ".nav-thumb" in css and ".nav-tip" in css
    movil = css.split("@media (hover: none)")[1].split("}")[0:3]
    assert any(".nav-type" in bloque for bloque in movil)
    # Debe ser el complemento exacto de la condición del tooltip en script.js
    # ((hover: hover) and (pointer: fine)): si no, un equipo con hover pero
    # puntero táctil no vería el tipo ni en tooltip ni en la segunda línea.
    assert "@media (hover: none), (pointer: coarse), (pointer: none)" in css


def test_script_tooltip_solo_con_mouse():
    js = em.SCRIPT_JS
    assert "(hover: hover) and (pointer: fine)" in js
    assert "nav-tip" in js and "mouseenter" in js and "focus" in js
