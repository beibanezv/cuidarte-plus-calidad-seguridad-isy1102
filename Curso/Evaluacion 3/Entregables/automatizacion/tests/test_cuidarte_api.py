"""
Cuidarte+ — Pruebas automatizadas de API (Evaluación 3, IL 3.3 / IE5).

Ejecutan contra el entorno Docker local (http://localhost:4444).
No crean ni modifican datos: las pruebas que llegan a INSERT usan RUT/email
que ya violan la restricción de unicidad (esperado 400) o apuntan a datos
existentes y de solo lectura.

Ejecutar:
    python -m pytest test_cuidarte_api.py -v --junitxml=resultados_automatizacion.xml
"""
import os
import uuid

import pytest
import requests

BASE = os.environ.get("CUIDARTE_BASE_URL", "http://localhost:4444")
TIMEOUT = 20  # GET /pacientes tiene delayMiddleware(5000)

ADMIN = ("admin", "admin")
MEDICO = ("medico", "medico")
PACIENTE = ("paciente", "paciente")
BENJAMIN = ("benjamin", "benjamin")  # rol paciente; su ficha es el paciente id 21


def _login(usuario, clave):
    r = requests.post(f"{BASE}/autenticacion/login",
                      json={"nombre_usuario": usuario, "password": clave},
                      timeout=TIMEOUT)
    return r


def _token(usuario, clave):
    r = _login(usuario, clave)
    assert r.status_code == 200, f"login {usuario} falló: {r.status_code} {r.text}"
    return r.json()["token"]


def _headers(token):
    return {"Authorization": f"Bearer {token}"}


def _paciente_valido(**overrides):
    body = {
        "rut": "12345678-5",
        "primer_nombre": "Prueba",
        "apellido_paterno": "Automatizada",
        "email": f"autotest-{uuid.uuid4().hex[:8]}@test.cl",
        "fecha_nacimiento": "1990-05-17",
        "sexo": "M",
    }
    body.update(overrides)
    return body


# ---------- Autenticación ----------

def test_login_admin_ok():
    r = _login(*ADMIN)
    assert r.status_code == 200
    assert "token" in r.json()


def test_login_password_incorrecta_401():
    r = _login("admin", "clave-equivocada")
    assert r.status_code == 401


def test_login_usuario_inexistente_401():
    r = _login("usuario-que-no-existe", "x")
    assert r.status_code == 401


# ---------- Autorización y validación en POST /pacientes ----------

def test_crear_paciente_sin_token_401():
    r = requests.post(f"{BASE}/pacientes", json=_paciente_valido(), timeout=TIMEOUT)
    assert r.status_code == 401


def test_crear_paciente_rol_paciente_403():
    token = _token(*PACIENTE)
    r = requests.post(f"{BASE}/pacientes", json=_paciente_valido(),
                      headers=_headers(token), timeout=TIMEOUT)
    assert r.status_code == 403


def test_crear_paciente_rut_formato_invalido_400():
    r = requests.post(f"{BASE}/pacientes", json=_paciente_valido(rut="no-es-un-rut"),
                      timeout=TIMEOUT)
    assert r.status_code == 400


def test_crear_paciente_nombre_muy_corto_400():
    r = requests.post(f"{BASE}/pacientes", json=_paciente_valido(primer_nombre="A"),
                      timeout=TIMEOUT)
    assert r.status_code == 400


def test_crear_paciente_fecha_nacimiento_futura_400():
    r = requests.post(f"{BASE}/pacientes", json=_paciente_valido(fecha_nacimiento="2099-01-01"),
                      timeout=TIMEOUT)
    assert r.status_code == 400


def test_crear_paciente_email_mayor_a_255_400():
    email_largo = "a" * 250 + "@test.cl"  # 258 > 255
    r = requests.post(f"{BASE}/pacientes", json=_paciente_valido(email=email_largo),
                      timeout=TIMEOUT)
    assert r.status_code == 400


def test_crear_paciente_rut_duplicado_400():
    token = _token(*ADMIN)
    r = requests.post(f"{BASE}/pacientes",
                      json=_paciente_valido(rut="11111111-1"),  # RUT semilla existente
                      headers=_headers(token), timeout=TIMEOUT)
    assert r.status_code == 400


# ---------- Autorización en GET /pacientes(/:id) ----------

def test_listar_pacientes_sin_token_401():
    r = requests.get(f"{BASE}/pacientes", timeout=TIMEOUT)
    assert r.status_code == 401


def test_listar_pacientes_rol_medico_200():
    token = _token(*MEDICO)
    r = requests.get(f"{BASE}/pacientes", headers=_headers(token), timeout=TIMEOUT)
    assert r.status_code == 200
    assert isinstance(r.json(), list)


def test_paciente_no_puede_ver_ficha_ajena_403():
    token = _token(*BENJAMIN)
    r = requests.get(f"{BASE}/pacientes/1", headers=_headers(token), timeout=TIMEOUT)
    assert r.status_code == 403


def test_paciente_puede_ver_ficha_propia_200():
    token = _token(*BENJAMIN)
    r = requests.get(f"{BASE}/pacientes/21", headers=_headers(token), timeout=TIMEOUT)
    assert r.status_code == 200
    assert r.json().get("id") == "21"  # el driver entrega bigint como string


# ---------- Hallazgo de seguridad: datos personales sin autenticación ----------

def test_buscar_rut_sin_token_devuelve_datos_personales_200():
    # Documenta el comportamiento ACTUAL del endpoint público GET /pacientes/buscar/rut/:rut:
    # sin token devuelve la ficha completa (nombre, RUT, email) del paciente.
    r = requests.get(f"{BASE}/pacientes/buscar/rut/11111111-1", timeout=TIMEOUT)
    assert r.status_code == 200
    body = r.json()
    assert body.get("rut") == "11111111-1"
    assert "email" in body
