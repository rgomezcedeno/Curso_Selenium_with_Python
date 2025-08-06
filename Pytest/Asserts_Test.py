import pytest

@pytest.mark.validar_condicion
def test01_validar_condicion():
    nom1 = "Ramon"
    nom2 = "raMon"

    assert nom1 == nom2, "Los nombres no son iguales"


def test02_validar_parte_texto():
    nom2 = "raMon"
    dato = "ra"
    assert dato in nom2, "El dato esta dentro del nombre"



