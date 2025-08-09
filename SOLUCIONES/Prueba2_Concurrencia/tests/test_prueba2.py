import os
import sys
import re

# Asegura que el directorio raíz de la prueba esté en sys.path para poder importar prueba2.py
ROOT_DIR = os.path.dirname(os.path.dirname(__file__))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from prueba2 import concurrency_with_coffee


def normalizar_espacios(s: str) -> str:
    # Colapsa espacios múltiples sólo para comparar con flexibilidad mínima si hace falta
    return re.sub(r"\s+", " ", s.strip())


def test_concurrency_with_coffee_output_exacto(capsys):
    concurrency_with_coffee()
    captured = capsys.readouterr().out

    # Salida esperada exacta según enunciado
    esperado = "- I'm tired, Bob! Do you know  that our bodies are made of coffee?  -Try drinking it! - You're right!\n"
    assert captured == esperado


def test_concurrency_with_coffee_formato_basico(capsys):
    concurrency_with_coffee()
    captured = capsys.readouterr().out

    # Validaciones básicas: contiene fragmentos clave en orden
    assert captured.startswith("- I'm tired, Bob! ")
    assert "Do you know" in captured
    assert " that our bodies " in captured
    assert "are made of coffee?" in captured
    assert "-Try drinking " in captured
    assert captured.rstrip().endswith("- You're right!")
