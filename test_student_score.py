import pytest
from student_score import evaluar_estudiante

# ==========================
# 1 . Pruebas normales
# ==========================

def test_aprobado_normal():
    assert evaluar_estudiante(70, 1) == "APROBADO"

def test_reprobado_normal():
    assert evaluar_estudiante(59, 1) == "REPROBADO"


# ==========================
# 2 . Pruebas de borde
# ==========================

def test_borde_aprobado():
    assert evaluar_estudiante(60, 1) == "APROBADO"

def test_borde_sobresaliente():
    assert evaluar_estudiante(90, 1) == "SOBRESALIENTE"


# ==========================
# 3 . Pruebas de errores
# ==========================
def test_nota_negativa():
    with pytest.raises(ValueError):
        evaluar_estudiante(-10, 0)

def test_faltas_negativas():
    with pytest.raises(ValueError):
        evaluar_estudiante(70, -1)