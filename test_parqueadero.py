import pytest
from parqueadero import TarifadorParqueadero


@pytest.fixture
def tarifador():
    return TarifadorParqueadero(2.0)  # $2.00 la hora (números fáciles de calcular)


def test_primeros_15_minutos_gratis(tarifador):
    assert tarifador.calcular_monto(0) == 0.0
    assert tarifador.calcular_monto(15) == 0.0

def test_descuento_estudiante(tarifador):
    assert tarifador.calcular_monto(16, es_estudiante=True) == 1.6
    assert tarifador.calcular_monto(61, es_estudiante=True) == 3.2
    assert tarifador.calcular_monto(121, es_estudiante=True) == 4.8

def test_cobro_normal(tarifador):
    assert tarifador.calcular_monto(16) == 2.0
    assert tarifador.calcular_monto(61) == 4.0

def test_minutos_invalidos(tarifador):
    with pytest.raises(ValueError):
        tarifador.calcular_monto(-1)
    with pytest.raises(TypeError):
        tarifador.calcular_monto(" ")
    with pytest.raises(TypeError):
        tarifador.calcular_monto("")

def test_verificar_tarifa_hora():
    with pytest.raises(ValueError):
        TarifadorParqueadero(0)
    with pytest.raises(ValueError):
        TarifadorParqueadero(-5)
