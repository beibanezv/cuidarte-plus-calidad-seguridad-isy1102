# Guion de video — Examen Transversal (EFT), caso Cuidarte+

**Equipo:** Grupo 1, sección 003D — Benjamín Ibáñez y Gerardo Vera. Docente: Luis Yagi.
**Duración total:** 15:00 = exposición 00:00–10:00 + respuestas 10:00–15:00.
**Fuente:** `../info.md` (pauta oficial, rúbricas, tres preguntas y mensajes vigentes a 28-11-2026), `../info.md:44-55,66-70` y `../FEEDBACK_PARCIAL3.md:81-87`.

> **Gate antes de grabar (actualizado 28-11-2026).** Los placeholders P-01 a P-05 están resueltos: las tres preguntas están transcritas literalmente en §3, el ERS del examen no tiene códigos nuevos (§7 de la pauta) y las rúbricas oficiales están en §3–§4 de la pauta. No queda texto pendiente. Sí siguen vigentes los matices de evidencia de la §6: hablar de «no detectado por esta herramienta en este alcance», nunca de «sistema seguro».

---

## 1. Mapa temporal

| Bloque | Intervalo | Integrante | Puntos de `info.md:33-41` |
|--------|-----------|------------|---------------------------|
| 1 | 00:00–02:00 | Benjamín Ibáñez | (1) Contexto y cambios del sistema |
| 2 | 02:00–03:30 | Benjamín Ibáñez | (2) Ajustes al plan y a los casos de prueba |
| 3 | 03:30–05:00 | Benjamín Ibáñez | (3) Herramientas y justificación |
| 4 | 05:00–06:40 | Gerardo Vera | (4) Resultados y evidencias más relevantes |
| 5 | 06:40–08:20 | Gerardo Vera | (5) Incidentes funcionales, no funcionales, seguridad y normativo/legal |
| 6 | 08:20–10:00 | Gerardo Vera | (6) Propuestas de mejora y conclusión |
| 7 | 10:00–11:40 | Gerardo Vera | P1 — protección de datos y fichas clínicas (acceso autorizado vs. rechazado) |
| 8 | 11:40–13:20 | Gerardo Vera | P2 — qué demuestra la automatización (acciones vs. verificación) |
| 9 | 13:20–15:00 | Gerardo Vera | P3 — autorización con datos reales y plan de mantenimiento |

**Regla de identificación:** toda intervención empieza con nombre + sección/grupo, aunque el integrante ya haya hablado. No basta con identificarse una sola vez al inicio del video (`info.md:48`).

---

## 2. Guion 00:00–10:00 — Exposición

### Intervención 1 — Benjamín Ibáñez (00:00–02:00) · Punto 1: contexto y cambios

- **00:00–00:15 | Identificación literal:** *«Hola, soy Benjamín Ibáñez, integrante del Grupo 1 de la sección 003D. Abro la exposición de nuestro Examen Transversal sobre el caso Cuidarte+».*
- **00:15–00:50** *«Cuidarte+ es una plataforma web para centros de salud: gestiona pacientes, exámenes médicos y documentos clínicos, con tres roles —administrador, médico y paciente—. Arquitectura: frontend React 19 con Vite y MUI; backend Express 4 con PostgreSQL y JWT; contenedores locales con frontend en el puerto 3333 y backend en el 4444».*
- **00:50–01:30** *«Este examen es una nueva iteración: actualizamos el análisis, ajustamos las pruebas y presentamos evidencias de esta ejecución. Trabajamos sobre la base ERS_B —RF-1.1 a RF-5.1, NFR-SEG-1 a 9, NFR-PERF-1 a 3, NFR-USAB-1 a 4, NFR-DIS-1 a 2, NFR-COMPAT-1 a 2 y RB-1 a 3— y sobre el delta de requerimientos del ERS del examen».*
  - **P-01 resuelto (28-11):** el ERS del examen no tiene códigos nuevos; decirlo con estas palabras: *«El ERS del examen mantiene los mismos códigos RF-1.1 a RF-5.1, NFR-SEG-1 a 9 y RB-1 a 3; el cambio del encargo es narrativo: nuevas funcionalidades, vulnerabilidades corregidas y refuerzo del control de acceso por roles. Por eso no inventamos requisitos nuevos: re-ejecutamos la matriz sobre la misma base y ponemos el énfasis en autorización».* Ver tabla en `../info.md` §7.
- **01:30–02:00** *«El objetivo es demostrar qué cambió, cómo respondimos en el plan y en los casos de prueba, y qué evidencias sustentan nuestra conclusión sobre el estado del software».* → transición: *«Ahora explico esos ajustes».*

### Intervención 2 — Benjamín Ibáñez (02:00–03:30) · Punto 2: ajustes al plan y a los casos de prueba

- **02:00–02:12 | Identificación literal:** *«Soy Benjamín Ibáñez, sección 003D, Grupo 1, y continúo con los ajustes al plan y a los casos de prueba».*
- **02:12–02:50** *«Actualizamos la estrategia, el alcance, los recursos, el cronograma, las herramientas y los criterios de aceptación. La matriz de trazabilidad ERS → requerimiento → caso de prueba → evidencia se amplió con AUT-01 a AUT-16 y SEG-ZAP-01 a 18; la base era de 37 requisitos y 38 filas».*
- **02:50–03:15** *«Mantenemos los ocho casos manuales CP001 a CP008 y añadimos la suite automatizada. Las técnicas siguen siendo partición de equivalencia y valores límite —nombres de 2 a 50 caracteres probamos 1, 2, 50 y 51; email 255 y 256; fecha hoy y mañana; sexo M, F y O; RUT con formato 12.345.678-9—, más tabla de decisión para roles y autorización».*
- **03:15–03:30** *«Si el ERS del examen modifica requisitos, se rehace la matriz y se ajustan los casos; el resto del trabajo queda».* → transición: *«Pasemos a las herramientas que ejecutamos».*

### Intervención 3 — Benjamín Ibáñez (03:30–05:00) · Punto 3: herramientas y justificación

- **03:30–03:42 | Identificación literal:** *«Soy Benjamín Ibáñez, Grupo 1, sección 003D. Explico las herramientas y por qué las elegimos».*
- **03:42–04:05** *«SonarQube 9.9.8 para SAST: analiza el código sin ejecutarlo. La exportación oficial registra 73 incidencias —8 críticas de complejidad cognitiva S3776, 32 mayores, 32 menores y 1 informativa». Justificación: detecta deuda y puntos de riesgo en el código fuente.*
- **04:05–04:30** *«OWASP ZAP 2.17.0 para DAST: ataca la aplicación en ejecución, backend y frontend. Es modo pasivo —spider y reglas pasivas—: 4 alertas WARN nuevas en backend y 7 en frontend, con 0 FAIL. Justificación: revela configuración expuesta, como CORS abierto o cabeceras ausentes, que el SAST no ve».*
- **04:30–04:48** *«pytest con requests contra la API real: 16 pruebas re-ejecutables e idempotentes, en unos 22 segundos. Justificación: regresión rápida y repetible frente a la ejecución manual, que incluye un retardo de 5 segundos en GET /pacientes».*
- **04:48–05:00** *«JMeter 5.6.3 para lo no funcional: tres escenarios de carga, estrés y pico. Justificación: aporta evidencia de rendimiento; no la damos por no aplicada».* → transición: *«Con esto cerramos la parte de contexto, plan y herramientas. Le cedo la palabra a Gerardo Vera, que mostrará resultados y evidencias».*

### Intervención 4 — Gerardo Vera (05:00–06:40) · Punto 4: resultados y evidencias

- **05:00–05:12 | Identificación literal:** *«Hola, soy Gerardo Vera, integrante del Grupo 1 de la sección 003D. Retomo la exposición con los resultados y las evidencias».*
- **05:12–05:40** *«La suite pytest terminó 15 sobre 16 Pass, con 1 Fail (AUT-16), en 22,19 segundos. Los reportes originales son resultados_automatizacion_EFT.xml y pytest_salida_EFT.txt; los dejamos visibles en pantalla».* **Mostrar el XML y la salida, no solo una tabla propia.*
- **05:40–06:05** *«Matiz importante: Pass significa que la prueba se ejecutó y coincidió con el comportamiento esperado, no que el requisito se cumpla. AUT-15 está en verde precisamente porque reproduce una exposición de datos sin token: es una prueba de detección del hallazgo H-08, no una verificación de NFR-SEG-7».*
- **06:05–06:25** *«ZAP dejó reportes html, md y json para backend y frontend, junto con sus salidas de consola. Ningún FAIL no significa sistema seguro: significa que esas reglas pasivas, en ese alcance, no dispararon FAIL-NEW».*
- **06:25–06:40** *«JMeter: 10 usuarios con 0% de error; estrés de 0 a 500 en cinco minutos con 48,97% de error y quiebre alrededor de 150–175 usuarios; pico de 200 en 10 segundos con 18,8% de error (escenarios archivados sobre WordPress local, no Cuidarte+). Veredicto: no certificado por encima de 150 concurrentes».*

### Intervención 5 — Gerardo Vera (06:40–08:20) · Punto 5: incidentes

- **06:40–06:52 | Identificación literal:** *«Soy Gerardo Vera, sección 003D, Grupo 1. Continúo con los incidentes clasificados».*
- **06:52–07:15** *«Funcionales: CP006, la revocación de JWT, falla; es el hallazgo H-02. Dejamos una sola versión de la verdad: lo que está ejecutado se marca ejecutado y lo que queda abierto se marca abierto, sin contradicciones entre informe y slides».*
- **07:15–07:40** *«No funcionales: el retardo de 5 segundos en GET /pacientes, NFR-PERF-1, y el quiebre en torno a 150 usuarios concurrentes. El backend no aguanta la carga pico».* → decir: *«rendimiento del backend bajo estrés»*, no «no aplicada».
- **07:40–08:05** *«Seguridad: H-08, grave —GET /pacientes/buscar/rut/:rut es público y devuelve nombre, RUT y email sin token—; CORS abierto SEG-ZAP-01; ocho incidencias críticas S3776 en SonarQube. Ninguno está cerrado».*
- **08:05–08:20** *«Normativo y legal: esos datos son personales y de salud, amparados por la Ley 19.628; la trazabilidad ERS → RQ → CP → evidencia es la que nos permite demostrar qué verificamos y qué no».*

### Intervención 6 — Gerardo Vera (08:20–10:00) · Punto 6: propuestas y conclusión

- **08:20–08:32 | Identificación literal:** *«Soy Gerardo Vera, Grupo 1, sección 003D, y cierro la exposición con propuestas y conclusión».*
- **08:32–09:10** *«Propuestas: exigir token y rol en /pacientes/buscar/rut/:rut y restringir el payload —H-08—; corregir la revocación del token —H-02—; restringir CORS a un allowlist, añadir CSP, X-Frame-Options, nosniff y desactivar x-powered-by; reducir la complejidad cognitiva de las ocho incidencias S3776; y configurar umbrales reales en el Quality Gate».*
- **09:10–09:40** *«El pipeline debe combinar SAST, DAST y pytest con evidencia trazable. Un Quality Gate verde no basta: el nuestro está en OK con conditions vacío, es decir, sin condiciones configuradas, y convive con H-08 y con ocho críticas».*
- **09:40–10:00** *«Conclusión: el sistema no está listo para liberación por el riesgo de exposición de datos de salud. La cobertura de pruebas es amplia, pero tiene límites: ZAP fue pasivo y el gate no tenía umbrales. Con esto terminamos los diez minutos de exposición; a continuación respondemos, dentro del video, las tres preguntas del docente».*

---

## 3. Guion 10:00–15:00 — Respuestas a las tres preguntas del docente

Reglas comunes: (a) las respuestas van **dentro del mismo video**, después de la exposición (`info.md:50`); (b) quien responde se identifica al empezar; (c) repetir la pregunta en voz alta antes de responder, para que quede grabada; (d) fundamentar en el caso, la decisión técnica y la evidencia (`info.md:52`); (e) si la pregunta cae fuera del tema previsto, responder con la evidencia de respaldo indicada y no improvisar. Cualquiera de los dos debe poder responder cualquiera de las tres (evaluación individual del 32%).

### Pregunta 1 — 10:00–11:40 (hueco ≈ 1:40)

> «¿Cómo comprobaron que Cuidarte+ protege los datos y las fichas clínicas de los pacientes? Presenten una prueba concreta de acceso autorizado y otra de acceso que deba rechazarse. Expliquen qué verificaron en la respuesta de la API y en los datos, y cómo se relaciona con la confidencialidad de la información clínica.»

- **10:00–10:10** Identificación: *«Soy Gerardo Vera, Grupo 1, sección 003D. Respondo la primera pregunta».*
- **10:10–10:20** Repetir la pregunta con las palabras del docente.
- **10:20–11:20** **Responder con evidencia (guion de contenido):**
  - *Acceso autorizado:* login `POST /autenticacion/login` con `admin/admin` → token JWT; con ese token, `GET /pacientes` devuelve 200 y la ficha del paciente con sus datos. Verificar en la respuesta el código 200 y el cuerpo con nombre, RUT y email. Es el flujo cubierto por CP001–CP005 y por las pruebas AUT de la suite (`resultados_automatizacion_EFT.xml`).
  - *Acceso que debe rechazarse:* la misma petición sin token debe devolver **401**; un paciente creando otro paciente debe devolver **403** (RB-1, solo lectura). Verificar el código y que el cuerpo **no** contenga la ficha clínica.
  - *Confidencialidad:* esos datos son personales y de salud (Ley 19.628) y el control de acceso por rol es NFR-SEG-3/RB-1…3. **Matiz obligatorio:** el endpoint `GET /pacientes/buscar/rut/:rut` es público y devuelve nombre, RUT y email sin token — hallazgo **H-08**, detectado por **AUT-15**—. Decirlo en voz alta: verificamos el control en las rutas protegidas, pero ese endpoint queda abierto y por eso no afirmamos confidencialidad total.
- **11:20–11:40** Cierre: *«Esa es nuestra respuesta; pasamos a la segunda».*
- **Nota de evidencia:** `pytest` — `resultados_automatizacion_EFT.xml` y `pytest_salida_EFT.txt` (16 pruebas: 15 Pass + 1 Fail en 22,19 s), con el matiz obligatorio: Pass ≠ cumplimiento y AUT-15 en verde documenta H-08. Capturas CP001–CP008 para el código de respuesta y el cuerpo.

### Pregunta 2 — 11:40–13:20 (hueco ≈ 1:40)

> «¿Qué demuestra realmente la automatización que realizaron? Muestren una prueba o flujo ejecutado y expliquen qué resultado comprueba. Distingan entre reproducir acciones y verificar resultados automáticamente. Si presentan tiempos o pruebas de carga, aclaren qué componente midieron y qué conclusiones permite obtener esa medición.»

- **11:40–11:50** Identificación: *«Soy Gerardo Vera, Grupo 1, sección 003D. Respondo la segunda pregunta».*
- **11:50–12:00** Repetir la pregunta.
- **12:00–13:00** **Responder con evidencia (guion de contenido):**
  - *Flujo ejecutado:* mostrar en pantalla `pytest` + `requests` contra la API real en `localhost:4444`, con `resultados_automatizacion_EFT.xml` y `pytest_salida_EFT.txt`: 16 pruebas, 15 Pass y 1 Fail (AUT-16), 22,19 s. La prueba mostrada comprueba el código de estado y el cuerpo de la respuesta, no solo que la petición se envió.
  - *Reproducir vs. verificar:* reproducir acciones es lanzar llamadas HTTP; verificar es comparar el estado y el cuerpo contra lo esperado con `assert`. Nuestra suite hace lo segundo y es re-ejecutable e idempotente; la ejecución manual tiene un retardo de 5 s en `GET /pacientes`, por lo que repetirla es más lenta. **No decir** que el ahorro de tiempo prueba calidad: solo hace posible repetir regresión tras cada cambio.
  - *Carga:* aclarar qué se midió —los JTL de JMeter están archivados y apuntan a `127.0.0.1:8090`, un WordPress local, **no a Cuidarte+**—. Por tanto esa medición no permite conclusiones sobre el backend de Cuidarte+; el único dato válido es que no certificamos por encima de 150 concurrentes en el escenario histórico. No presentarlo como evidencia del sistema.
- **13:00–13:20** Cierre y transición a la tercera.
- **Nota de evidencia:** `pytest` — `resultados_automatizacion_EFT.xml` y `pytest_salida_EFT.txt`; JMeter JTL archivado (destino `127.0.0.1:8090`). Para el matiz de seguridad: `H-08` (endpoint público con PII, NFR-SEG-7/8 y Ley 19.628), `ZAP` — `zap_backend_baseline_EFT.*` y `zap_frontend_baseline_EFT.*` (4 y 7 WARN-NEW, 0 FAIL-NEW, alcance pasivo del 22-11) — y `SonarQube` — `qualitygate_EFT.json` con `conditions: []` y `Grupo1_SonarQube_issues_EFT.json` (73 incidencias, 8 críticas, escaneo 16-10 archivado). Nunca decir «indetectable»: decir «no detectado por esta herramienta en este alcance».

### Pregunta 3 — 13:20–15:00 (hueco ≈ 1:40)

> «¿Autorizarían hoy el uso de Cuidarte+ con datos reales de pacientes? Fundamenten su decisión con las vulnerabilidades corregidas y los riesgos pendientes. Expliquen las condiciones necesarias para liberar el sistema y propongan un mantenimiento con responsables, frecuencias y evidencias de cumplimiento.»

- **13:20–13:30** Identificación: *«Soy Gerardo Vera, Grupo 1, sección 003D. Respondo la tercera pregunta».*
- **13:30–13:40** Repetir la pregunta.
- **13:40–14:40** **Responder con evidencia (guion de contenido):**
  - *Decisión:* **no autorizar** hoy el uso con datos reales. Vulnerabilidades corregidas: **ninguna de las críticas está cerrada**; H-02 (revocación JWT) sigue fallando en CP006 y H-08 (endpoint público con PII) sigue abierto. SonarQube: 8 incidencias críticas S3776; ZAP: CORS abierto y cabeceras ausentes. Un gate en OK con `conditions: []` no es condición de liberación.
  - *Condiciones para liberar:* exigir token y rol en `/pacientes/buscar/rut/:rut` y restringir el payload (H-08); corregir la revocación (H-02); CORS con allowlist, CSP, X-Frame-Options, nosniff y sin x-powered-by; reducir las 8 S3776; umbrales reales en el Quality Gate; re-ejecutar pytest, ZAP y SAST y cerrar los hallazgos con evidencia.
  - *Mantenimiento con responsables, frecuencias y evidencias:* correctivo (H-08 y H-02, responsable backend, en cuanto se corrija, con CP y pytest en verde); evolutivo (CORS/cabeceras/S3776, responsable backend + frontend, por sprint, con reporte SonarQube/ZAP); preventivo (SAST + DAST + pytest en CI, responsable Quality/seguridad, en cada commit y semanal, con XML/JSON archivados y trazabilidad ERS→RQ→CP→evidencia). Vínculo con Ley 19.628, ISO 27001 y OWASP.
  - *Distinción exigida:* decir literalmente qué está **implementado y verificado**, qué sigue **pendiente** y qué es **propuesta**. Cerrar con: un resultado aprobado o una herramienta sin alertas no demuestra por sí solo que el sistema sea seguro.
- **14:40–15:00** Cierre del video: *«Con esto damos por respondidas las tres preguntas. Gracias».*
- **Nota de evidencia:** `pytest` (`resultados_automatizacion_EFT.xml`), `H-08` y `H-02` del informe, ZAP (`zap_*_baseline_EFT.*`), SonarQube (`qualitygate_EFT.json`, `Grupo1_SonarQube_issues_EFT.json`). Si la pregunta cae en resultados, volver a las evidencias de la intervención 4.

---

## 4. Transiciones y recordatorios de grabación

**Transiciones ya escritas en el guion**
- 02:00: *«Ahora explico esos ajustes»* → identificación de la intervención 2.
- 03:30: *«Pasemos a las herramientas que ejecutamos»* → identificación de la intervención 3.
- 05:00: *«Le cedo la palabra a Gerardo Vera»* → identificación de la intervención 4.
- 06:40 y 08:20: cambios de bloque con identificación.
- 10:00: *«Con esto terminamos los diez minutos… respondemos dentro del video»* → identificación de la respuesta 1.
- 11:20, 13:00, 14:40: cierres cortos que encadenan la pregunta siguiente.

**Recordatorios (leer antes de grabar y revisar al reproducir)**
- **Audio claro:** grabar en sala silenciosa, micrófono a distancia constante, sin música de fondo; escuchar los primeros 30 s y el minuto 10:00 antes de dar por buena la toma.
- **Diapositivas legibles:** letra grande (≥20 pt en tablas), contraste alto, sin párrafos densos; las evidencias (XML de pytest, reportes ZAP, JSON del quality gate) deben poder leerse en pantalla, no solo citarse (`info.md:53`).
- **No leer diapositivas completas:** el guion manda; la slide apoya.
- **Enlace sin permisos:** si el video se entrega por enlace, configurar «cualquier persona con el enlace puede ver» y probarlo en una ventana de incógnito, sin sesión, antes de subir a AVA (`info.md:68`).
- **Tiempo:** exposición hasta 10:00; respuestas hasta 15:00. Cronómetro visible durante el ensayo.
- **Entregables distintos:** entregar informe + presentación + video; la presentación no sustituye al video (`info.md:55`).

---

## 5. Defensa individual — preguntas probables y respuestas cortas

Ponderación 32% individual (`info.md:62-64`). **Ambos integrantes deben saber las doce respuestas.** Objetivo: 30–40 s por respuesta; si no se sabe el dato, decir qué evidencia se consultaría, nunca inventar.

| # | Pregunta probable | Respuesta corta que ambos deben dar |
|---|-------------------|-------------------------------------|
| 1 | ¿Qué herramientas usaron y para qué? | «SAST con SonarQube (73 incidencias, 8 críticas S3776); DAST con OWASP ZAP baseline pasivo en backend y frontend; pytest + requests para 16 pruebas de API; JMeter para carga, estrés y pico. Cada capa cubre lo que las otras no». |
| 2 | ¿Dónde están las evidencias? | «resultados_automatizacion.xml y pytest_salida.txt; zap_*_baseline.html/.md/.json y zap_*_salida.txt; Grupo1_SonarQube_issues.json y Grupo1_SonarQube_qualitygate.json; capturas CP001–CP008; informe JMeter de 3.4.2. Cada una citada con su CP, AUT o SEG-ZAP». |
| 3 | ¿Qué beneficio dio la automatización? | «16 pruebas en 22,19 s (15 Pass y 1 Fail, AUT-16), re-ejecutables e idempotentes, frente a la ejecución manual con retardo de 5 s en GET /pacientes; permite repetir regresión tras cada cambio». |
| 4 | ¿Qué es H-08 y por qué bloquea? | «GET /pacientes/buscar/rut/:rut es público y devuelve nombre, RUT y email sin token; incumple NFR-SEG-7/8 y la Ley 19.628. Lo detectó AUT-15. No está corregido: impediría liberar». |
| 5 | ¿Por qué AUT-15 aparece Pass si es una vulnerabilidad? | «Pass describe la ejecución de la prueba, no el cumplimiento del requisito. AUT-15 está diseñada para reproducir la exposición: confirma que el fallo existe. Es prueba de detección, no de verificación de NFR-SEG-7. No se debe presentar como requisito cumplido». |
| 6 | ¿Por qué un Quality Gate verde no basta? | «El JSON dice status OK pero conditions: [] —no hay umbrales configurados—; además hay 8 incidencias críticas y H-08. El gate solo informa que no falló ninguna condición; no evalúa seguridad ni riesgo». |
| 7 | ¿ZAP no dio FAIL: entonces no hay vulnerabilidades? | «No. Fue baseline pasivo, sin ataques activos ni fuzzing autenticado; hubo 4 WARN-NEW en backend y 7 en frontend. La conclusión correcta es “no detectado por ZAP en este alcance”, nunca “indetectable” ni “sistema seguro”». |
| 8 | ¿La prueba de carga estaba pendiente o no aplicada? | «Ejecutada con JMeter: 10 usuarios 0% error; estrés quiebra ~150–175 con 48,97% error; pico 200/10 s con 18,8%. Conclusión: no certificado por encima de 150 concurrentes». |
| 9 | ¿Qué plan de mantenimiento proponen? | «Correctivo: H-08 y H-02; evolutivo: CORS allowlist, cabeceras de seguridad y reducción de S3776; preventivo: SAST, DAST y pytest en CI con umbrales reales y revisión del gate; todo con trazabilidad al ERS y a la Ley 19.628». |
| 10 | ¿Qué hallazgos siguen abiertos? | «H-08, H-02, las 8 críticas de SonarQube y los hallazgos ZAP de CORS y cabeceras. Ninguno se cerró; el informe lo dice explícitamente». |
| 11 | ¿Cómo se vinculan los controles del pipeline con el cumplimiento? | «SAST revisa el código antes de integrar, DAST verifica la configuración expuesta y pytest comprueba RF y NFR; los tres dejan registro trazable al ERS y a la Ley 19.628. Sin umbrales, el gate no prueba cumplimiento». |
| 12 | ¿Si el ERS del examen cambia requerimientos, qué harían? | «Sustituir la comparación ERS examen vs ERS_B, recalcular cobertura y la matriz ERS→RQ→CP→evidencia, ajustar CP y las diapositivas de contexto y resultados, y re-ejecutar la suite. El resto del trabajo se mantiene». |

**Frase de cierre para cualquier respuesta difícil:** *«La evidencia que respalda esto es [archivo]; en el informe está en la sección correspondiente y en la slide [número]».* Nunca *«lo vemos en la próxima iteración»* para un hallazgo abierto.


---

## 6. Nota de vigencia (actualizada 28-11-2026) — LEER ANTES DE GRABAR

- La corrida vigente de pytest es **15 Pass + 1 Fail en 22,19 s**; el fallo es AUT-16 (espera 401, obtiene 200). No decir «15/15 Pass» sin este matiz.
- ZAP vigente: backend **4 WARN-NEW / 0 FAIL-NEW / 58 PASS**; frontend **7 WARN-NEW / 0 FAIL-NEW / 55 PASS**, pasivo, 22-11-2026. Las cifras 6 y 10 eran del escaneo histórico del 11-11-2026.
- El JTL de JMeter está archivado y apunta a `127.0.0.1:8090` (WordPress local): no demuestra rendimiento de Cuidarte+.
- SonarQube no se pudo re-escanear el 22-11 (credenciales inválidas): los reportes son del 16-10-2026.
- Las tres preguntas ya están publicadas y transcritas en §3 (fuente: `../info.md` §5). **No hay placeholders pendientes.**
- **Plazo: 3 de diciembre de 2026** (corregido por el profesor; `../info.md` decía 4 de diciembre). Entregas habilitadas el 26-11.
- Subir el informe en el espacio «Informe del encargo» y las diapositivas + el video en «Presentación y video». Formato institucional Duoc UC para el informe; cámaras encendidas de todos los integrantes durante toda la exposición; video exportable en archivo pequeño o enlace sin solicitar acceso.
- Rúbricas oficiales vigentes: Encargo 8% y Presentación/defensa 32%, en `../info.md` §3–§4. Énfasis de la defensa individual: trazabilidad con requerimientos (24%), tipos de prueba y su impacto (19%) y herramientas de seguridad (19%).
