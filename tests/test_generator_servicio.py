"""Qué texto acompaña al TAG (título de la ficha, índice del admin, T-Card).

En DEXCO todas las fichas dicen SERVICIO = "Pretratamiento de agua residual no
doméstica (ARnD)"; lo que distingue a cada equipo es el título de la ficha.
"""
import excel_migrator as em


def _item(title, servicio="Pretratamiento de agua residual no doméstica (ARnD)"):
    return em.Item(tag="100-PS-01", category="EQUIPOS", title=title,
                   properties={"SERVICIO": servicio, "TIPO": "Tamiz estático"})


def test_servicio_usa_el_titulo_de_la_ficha():
    assert _item("TAMIZ ESTÁTICO TIPO J").servicio == "TAMIZ ESTÁTICO TIPO J"


def test_servicio_sin_titulo_usa_la_columna_servicio():
    # Plantillas sin título (FANALCA): el título vale el TAG
    assert _item("100-PS-01", servicio="Tamizado").servicio == "Tamizado"


def test_titulo_de_la_pagina_lleva_el_titulo_de_la_ficha():
    assert _item("TAMIZ ESTÁTICO TIPO J").display_title == "100-PS-01 - TAMIZ ESTÁTICO TIPO J"


def test_indice_del_admin_usa_el_titulo_para_servicio_y_auto_asignar():
    html = em.render_admin_page([_item("TAMIZ ESTÁTICO TIPO J")], {"url": "", "anon_key": ""})
    assert '"servicio": "TAMIZ ESTÁTICO TIPO J"' in html
    texto = html.split('"texto": "')[1].split('"')[0]
    assert "TAMIZ ESTÁTICO TIPO J" in texto
