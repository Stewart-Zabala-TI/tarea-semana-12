import pytest
from soporte import ColaSoporte

@pytest.fixture
def cola():
    return ColaSoporte()

def test_agregar_ticket_normal(cola):
    cola.agregar_ticket("T-01", "normal")

    assert cola.pendientes() == 1
    assert cola.atender_siguiente() == "T-01"
    assert cola.pendientes() == 0

def test_prioridad_invalida_lanza_error(cola):
    with pytest.raises(ValueError):
        cola.agregar_ticket("T-01", "urgente")

def test_atender_siguiente(cola):
    cola.agregar_ticket("T-01", "normal")
    cola.agregar_ticket("T-02", "alta")
    assert cola.atender_siguiente() == "T-02"
    assert cola.atender_siguiente() == "T-01"
    assert cola.pendientes() == 0

def test_codigo_invalido_lanza_error(cola):
    with pytest.raises(ValueError):
        cola.agregar_ticket("", "normal")
    with pytest.raises(ValueError):
        cola.agregar_ticket("   ", "normal")

def test_atender_cola_vacia_lanza_error(cola):
    with pytest.raises(IndexError):
        cola.atender_siguiente()
