# Triage de hallazgos — Evaluación 3 (F1, 11-11-2026)

Entorno: Docker local (frontend :3333, backend :4444, postgres :15442→5432), SonarQube :9000.
Nada de esto modifica código del repo. Evidencias en `../evidencias/`.

## 1. SAST (ya ejecutado en iteración 2)

- Fuente: `Grupo1_SonarQube_issues.json` (exportación oficial, verificada): **73 incidencias** = 8 CRITICAL (S3776, complejidad cognitiva) + 32 MAJOR + 32 MINOR + 1 INFO. Coincide con Informe EP2 §5.4 y Anexo B (SQ-01…SQ-25).
- Herramienta: SonarQube 9.9.8 (Docker, on-demand) — `docker-compose.sonar.yml`.
- Nota: `admin:admin` rechazado (401) en esta iteración → no se re-exportó; se reutiliza la exportación oficial. La calidad de análisis no depende del cambio de contraseña.

## 2. DAST — OWASP ZAP baseline 2.16 (`zaproxy/zap-stable`, passive only)

Comando: `zap-baseline.py -t <url> -I`. Backend `http://host.docker.internal:4444` (6 WARN-NEW, 0 FAIL, 62 PASS). Frontend `:3333` (10 WARN-NEW, 0 FAIL, 58 PASS). Reportes: `zap_backend_baseline.{html,md,json}`, `zap_frontend_baseline.{html,md,json}`, salidas `zap_*_salida.txt`, config `zap.yaml`.

| ID | Hallazgo | Origen | Riesgo ZAP | CWE | Instancias | Criticidad (escala EP2) | Remediación propuesta |
|---|---|---|---|---|---|---|---|
| SEG-ZAP-01 | Cross-Domain Misconfiguration (CORS abierto, `app.use(cors())` sin restricción) | backend | Medium (CWE 264) | 264 | 3 | GRAVE | Restringir `Access-Control-Allow-Origin` a orígenes conocidos (allowlist: http://localhost:3333); desactivar orígenes comodín en prod |
| SEG-ZAP-02 | CSP: Failure to Define Directive with No Fallback | backend | Medium (CWE 693) | 693 | 2 | MODERADO | Definir `default-src`/`script-src` en respuestas 404 y en la API (p. ej. helmet.js) |
| SEG-ZAP-03 | Permissions-Policy Header Not Set | backend | Low (CWE 693) | 693 | 2 | LEVE | Añadir `Permissions-Policy: geolocation=(), camera=(), microphone=()` (helmet) |
| SEG-ZAP-04 | Server Leaks Information via "X-Powered-By" | backend | Low (CWE 497) | 497 | 3 | LEVE | `app.disable('x-powered-by')` en Express |
| SEG-ZAP-05 | X-Content-Type-Options Header Missing | backend | Low (CWE 693) | 693 | 1 | LEVE | `X-Content-Type-Options: nosniff` en todas las respuestas |
| SEG-ZAP-06 | Storable and Cacheable Content | backend | Informational (CWE 524) | 524 | 3 | LEVE | `Cache-Control: no-store` solo en respuestas con datos personales; el resto puede cachear |
| SEG-ZAP-07 | CSP Header Not Set | frontend | Medium (CWE 693) | 693 | 3 | MODERADO | Añadir CSP en nginx (`add_header Content-Security-Policy …`) |
| SEG-ZAP-08 | Missing Anti-clickjacking / X-Frame-Options | frontend | Medium (CWE 1021) | 1021 | 3 | MODERADO | `X-Frame-Options: DENY` (+ `frame-ancestors 'none'` en CSP) |
| SEG-ZAP-09 | Sub Resource Integrity Attribute Missing | frontend | Medium (CWE 345) | 345 | 5 | MODERADO | Añadir `integrity="sha384-…"` a assets externos o servirlos desde el propio origen |
| SEG-ZAP-10 | Cross-Origin-Embedder-Policy missing | frontend | Low (CWE 693) | 693 | 3 | LEVE | `COEP: require-corp` si aplica aislamiento, si no, documentarlo |
| SEG-ZAP-11 | Cross-Origin-Opener-Policy missing | frontend | Low (CWE 693) | 693 | 3 | LEVE | `Cross-Origin-Opener-Policy: same-origin` |
| SEG-ZAP-12 | Cross-Origin-Resource-Policy missing | frontend | Low (CWE 693) | 693 | 5 | LEVE | `Cross-Origin-Resource-Policy: same-origin` (o cross-origin según CDN) |
| SEG-ZAP-13 | Permissions-Policy missing | frontend | Low (CWE 693) | 693 | 4 | LEVE | Añadir `Permissions-Policy` en nginx |
| SEG-ZAP-14 | Server Leaks Version Information (Server header) | frontend | Low (CWE 497) | 497 | 5 | LEVE | `server_tokens off;` en nginx |
| SEG-ZAP-15 | Timestamp Disclosure – Unix | frontend | Low (CWE 497) | 497 | 1 | LEVE | Confirmar que el timestamp del bundle JS no revela información explotable (calendario de build) |
| SEG-ZAP-16 | X-Content-Type-Options missing | frontend | Low (CWE 693) | 693 | 5 | LEVE | `add_header X-Content-Type-Options nosniff;` |
| SEG-ZAP-17 | Modern Web Application | frontend | Informational (CWE -1) | — | 3 | SIN ACCIÓN | Informativo; confirma SPA detectada |
| SEG-ZAP-18 | Storable and Cacheable Content | frontend | Informational (CWE 524) | 524 | 5 | LEVE | `Cache-Control` según contenido (assets con hash: long cache; HTML: no-store) |

Limitaciones declaradas: ZAP baseline es **pasivo** (spider + reglas pasivas); no ejecutó ataques activos ni fuzzing autenticado. Hallazgos de headers reflejan la configuración por defecto de Express/nginx, no fallos de explotación. La ausencia de FAIL-NEW no demuestra ausencia de vulnerabilidades (misma conclusión que SQ sin alertas).

## 3. Automatización funcional (F1.2) — pytest + requests contra la API real

Archivo: `../automatizacion/tests/test_cuidarte_api.py`. Runner: `python -m pytest --junitxml=…`. Resultados: **15/15 passed** (11,40 s). Evidencias: `resultados_automatizacion.xml`, `pytest_salida.txt`.

| ID | Prueba | Req. (ERS Caso B) | CP relacionado | Resultado |
|---|---|---|---|---|
| AUT-01 | login admin → 200 + JWT con expiración | RF-1.1 | CP005 | Pass |
| AUT-02 | login password incorrecta → 401 | RF-1.1 | CP005 | Pass |
| AUT-03 | login usuario inexistente → 401 | RF-1.1 | CP005 | Pass |
| AUT-04 | POST /pacientes sin token (body válido) → 401 | NFR-SEG-4 | CP001 | Pass |
| AUT-05 | POST /pacientes rol paciente → 403 | NFR-SEG-4 (RB-1) | CP001 | Pass |
| AUT-06 | POST /pacientes RUT con formato inválido → 400 | RF-2.2 | CP002 | Pass |
| AUT-07 | POST /pacientes primer_nombre 1 letra → 400 | RF-2.2 / NFR-USAB-3 | CP002 | Pass |
| AUT-08 | POST /pacientes fecha_nacimiento futura → 400 | RF-2.2 | CP002 | Pass |
| AUT-09 | POST /pacientes email >255 → 400 | RF-2.2 | CP002 | Pass |
| AUT-10 | POST /pacientes RUT duplicado (11111111-1) → 400 | RF-2.1/2.2 (unicidad) | CP003 | Pass |
| AUT-11 | GET /pacientes sin token → 401 | NFR-SEG-4 | CP001 | Pass |
| AUT-12 | GET /pacientes rol médico → 200 (5 s delay) | RF-2.4 / NFR-PERF-1 | CP007 | Pass |
| AUT-13 | GET /pacientes/1 (ficha ajena) como benjamin → 403 | NFR-SEG-4 (RB-1) | CP007 | Pass |
| AUT-14 | GET /pacientes/21 (propia) como benjamin → 200 | NFR-SEG-4 | CP007 | Pass |
| AUT-15 | GET /pacientes/buscar/rut/:rut **sin token** → 200 con datos (nombre, RUT, email) | NFR-SEG-7 / NFR-SEG-8 | — | Hallazgo H-08 |

## 4. Hallazgo nuevo de esta iteración

- **H-08 (GRAVE):** `GET /pacientes/buscar/rut/:rut` (`pacientes.js`, declarado tras `/:id`) es **público** y devuelve la ficha completa del paciente (primer_nombre, apellido_paterno, email, RUT, etc.) sin autenticación. Incumple NFR-SEG-7/NFR-SEG-8 y la Ley 19.628 (protección de datos personales, datos de salud). Detectado por AUT-15; no estaba en H-01…H-07 del informe EP2. Mitigación: exigir token + rol o restringir el payload; registrar en §6 del informe y en la presentación.

## 5. Pruebas no funcionales automatizadas ya ejecutadas (iteración 2/3)

- **JMeter 5.6.3** (Actividad 3.4.2, commiteada en `ecde7af`, informe en `Unidad 3/Entregables/3.4.2_JMeter_Stress/`): 3 escenarios (carga 10 usuarios 0% error; estrés 0→500/5 min, 48,97% error, quiebre ~150–175 usuarios; pico 200/10 s, 18,8% error). Veredicto: NO CERTIFICADO >150 usuarios concurrentes. Aplica como evidencia de automatización NO funcional (estrés) y como contexto de NFR-PERF-2/3.

## 6. Resumen para el informe (F2)

- Pruebas de seguridad ejecutadas: SAST SonarQube (73), DAST ZAP backend+frontend (16 alertas WARN: 2 Medium backend, 8 Medium frontend… conteo exacto en tabla §2), revisión manual CP001–CP008 (CP006 revocación JWT falla, H-02), y **H-08** nuevo (endpoint público PII).
- Automatización ejecutada: **15 pruebas pytest** (15/15 Pass), JMeter 3 escenarios, más CP001–CP008 manuales con evidencia CP###_*.png.
- Ninguna prueba falló por bug de la suite (el único fallo intermedio fue expectativa de tipo en el assert, corregido). Suite re-ejecutable: `python -m pytest …` idempotente (no muta datos).
- Trazabilidad: tabla ERS → RQ → CP (37 requisitos, 38 filas de matriz) se actualizará en F2 incorporando AUT-01…15 y SEG-ZAP-01…18 + H-08.
