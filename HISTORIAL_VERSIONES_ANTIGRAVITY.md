# HISTORIAL DE VERSIONES — ANTIGRAVITY EMPRESA & GITLAB

## v1.16-empresa (02/01/2027) — Objetividad y rigor + Carbon/Neon + Apps Script privado
- Añadida la sección **9. Objetividad, rigor y ausencia de complacencia** (12 reglas permanentes + criterio rector) en `core_vivo/AGENTS.md` y `GEMINI.md`.
- Actualizada la selección de modelos (`Gemini Helium` por defecto, `Carbon High` para auditorías completas/*Red Team* y `Neon High/xhigh` para depuración difícil multi-archivo).
- Añadida recomendación de abrir **Google Apps Script / Extensiones** en ventana privada de Safari.
- Actualizados `00_FECHA_ULTIMA_ACTUALIZACION.txt`, `ACTUALIZAR_KIT_EMPRESA.html`, `index.html` y regenerado `WORKSPACE-ANTIGRAVITY-EMPRESA-2026-12-26.zip`.

## v1.10-empresa / Portal v2.7 (26/12/2026) — Análisis Funcional + Plan de Pruebas Exhaustivo (Determinista)
- Añadidos `validar_analisis_y_pruebas.py` y `generar_paso2_analisis_y_pruebas.py` en `99_AUXILIAR_SISTEMA/motor_gap/` (puerta determinista de 0 errores + huellas SHA-256).
- Añadidos datasets de ejemplo completos para los 8 requisitos parciales ADMS: `analisis_funcional_nuevos.json` (`AF-001`..`AF-008`) y `plan_pruebas_exhaustivo.json` (32 casos `TC-XXX-YY`, 4 categorías obligatorias: `Positivo`, `Negativo`, `Limite`, `Regresion`).
- Actualizados `00_METODOLOGIA_GAP.md` (Sección 6), `AGENTS.md`, `GEMINI.md` y `.agents/skills/analista-gap/SKILL.md` manteniendo íntegra la Privacidad Reforzada v1.9.
- Generado `WORKSPACE-ANTIGRAVITY-EMPRESA-2026-12-26.zip` y vista previa interactiva `PASO_2_ANALISIS_FUNCIONAL_Y_PRUEBAS.html` enlazada desde `index.html`.

## v1.6-empresa / Portal v2.2 (23/12/2026) — Guía Directa de Actualización + `00_FECHA_ULTIMA_ACTUALIZACION.txt`
- Añadido `00_FECHA_ULTIMA_ACTUALIZACION.txt` al Core de Empresa, al actualizador y al ZIP `WORKSPACE-ANTIGRAVITY-EMPRESA-2026-12-23.zip`.
- Creada la pantalla dedicada `ACTUALIZAR_KIT_EMPRESA.html` (sin botón suelto de script, cuadro verde claro, 3 pasos directos con `Actualiza mi Core` y aviso de estructura de carpetas).
- Simplificada la tarjeta `04.` del portal `index.html` (`v2.2 · 23/12/2026`).

## v1.6-empresa / Portal v2.1 (23/12/2026) — Sincronización Core + Escritura Segura + Privacidad MCP
- Actualizados `core_vivo/AGENTS.md`, `GEMINI.md` y `VERSION_CORE_ANTIGRAVITY.txt` a **`v1.6-empresa`**.
- Incorporadas las reglas de **unificación y cero solapes**, **aviso inteligente de modelo** (`Helium / Hydrogen` vs. `Neon / Orchestrator`), **cero instalaciones innecesarias**, **escritura segura de archivos** (Windows/Mac y nube) y **carpeta limpia (*Zero-Noise*)**.
- Reforzada la sección de seguridad con **no activar *Turbo / Always proceed***, **no modificar `mcp_config.json` sin permiso de TI** y **permisos mínimos de solo lectura (`read_api`)** para MCP GitLab/Jira.
- Sincronizada la referencia a los **9 casos de uso** del portal (`01–09`, incluyendo MCP GitLab/Jira, Multi-Agente y Gemini Live Duplex 1) y regenerado `WORKSPACE-ANTIGRAVITY-EMPRESA-2026-12-23.zip`.

## v1.2 (12/12/2026) — Seguridad por Niveles, Lenguaje Claro y Anonimizador Local
- Reestructurada `01. SEGURIDAD_CONFIDENCIALIDAD_Y_LISTA_REVISION.pdf` y `01. SEGURIDAD_Y_LISTA_REVISION.html` en 3 niveles claros (Imprescindibles, Condicionales y Automáticos), aclarando que **SÍ** se puede conectar al GitLab privado de empresa y traduciendo todos los puntos a lenguaje no técnico.
- Añadido anonimizador automático 100% local (`99_AUXILIAR_SISTEMA/anonimizar_documentos.py` + `diccionario_anonimizar.txt`) para `.docx`, `.txt`, `.md` y `.csv`.

## v1.1 (12/12/2026) — Reorganización por Carpetas y Rutas Exactas
- Ordenación estricta del Portal (`00` a `04`) y del Kit ZIP (`00_EMPIEZA_AQUI_LEEME.txt`, `01_FUENTES_DATOS/`, `02_INFORMES_SALIDA/`, `03_EJEMPLO_REAL_COMPLETO/`, `99_AUXILIAR_SISTEMA/`).
- Añadida fecha de actualización visible en los botones del portal.

## v1.0 (12/12/2026) — Lanzamiento Corporativo Determinista + Seguridad Documental
- Creación de `00. ADAPTACION_EMPRESA_ANTIGRAVITY/` como portal independiente para arrancar con Google Antigravity mientras llega la licencia de Amazon Kiro.
