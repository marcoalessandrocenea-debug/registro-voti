import pytest
from registro.voti import media, voto_valido, esito, voto_massimo, voto_minimo


def test_media_normale():
    assert media([6, 8, 7]) == 7.0


def test_media_arrotondamento_due_decimali():
    assert media([7, 8, 8]) == 7.67


def test_media_lista_vuota_solleva_value_error():
    with pytest.raises(ValueError):
        media([])


def test_voto_valido_entro_range():
    assert voto_valido(6) is True
    assert voto_valido(1) is True
    assert voto_valido(10) is True


def test_voto_valido_fuori_range():
    assert voto_valido(0) is False
    assert voto_valido(11) is False
    assert voto_valido(-3) is False


def test_voto_valido_tipo_non_valido():
    assert voto_valido("8") is False
    assert voto_valido(None) is False
    assert voto_valido(True) is False


def test_esito_promosso():
    assert esito([6, 6, 6]) == "Promosso"


def test_esito_insufficiente():
    assert esito([5, 6, 5.5]) == "Insufficiente"


def test_esito_lista_vuota_solleva_value_error():
    with pytest.raises(ValueError):
        esito([])


def test_voto_massimo_normale():
    assert voto_massimo([4, 9, 7]) == 9


def test_voto_massimo_singolo_elemento():
    assert voto_massimo([8]) == 8


def test_voto_massimo_lista_vuota_solleva_value_error():
    with pytest.raises(ValueError):
        voto_massimo([])


def test_voto_minimo_normale():
    assert voto_minimo([4, 9, 7]) == 4


def test_voto_minimo_singolo_elemento():
    assert voto_minimo([5]) == 5


def test_voto_minimo_lista_vuota_solleva_value_error():
    with pytest.raises(ValueError):
        voto_minimo([])
