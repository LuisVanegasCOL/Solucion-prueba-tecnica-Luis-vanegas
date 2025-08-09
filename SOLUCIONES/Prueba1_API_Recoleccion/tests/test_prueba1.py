import os
import sys
import pytest

# Asegura que el directorio raíz de la prueba esté en sys.path para poder importar prueba1.py
ROOT_DIR = os.path.dirname(os.path.dirname(__file__))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from prueba1 import get_api_data


def test_api_test1_retorna_lista_de_tuplas():
    url = "https://invelonjobinterview.herokuapp.com/api/test1"
    resultado = get_api_data(url)

    assert isinstance(resultado, list)
    assert all(isinstance(par, tuple) and len(par) == 2 for par in resultado)


def test_api_test2_retorna_lista_de_tuplas():
    url = "https://invelonjobinterview.herokuapp.com/api/test2"
    resultado = get_api_data(url)

    assert isinstance(resultado, list)
    assert all(isinstance(par, tuple) and len(par) == 2 for par in resultado)


def test_url_invalida_retorna_lista_vacia():
    url = "https://dominio-que-no-existe-xyz-123.com/api"
    resultado = get_api_data(url)

    assert resultado == []
