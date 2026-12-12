# REGLAS DE GOBERNANZA PARA CONSULTORÍA SENIOR (ANTIGRAVITY & GITLAB)

## 1. ESTRUCTURA DEL WORKSPACE (OBLIGATORIA)
- `01_FUENTES_DATOS/`: Documentos originales del cliente (`01_REQUISITOS_CLIENTE/`) y análisis funcionales vigentes (`02_ANALISIS_PRODUCTO/`).
- `02_INFORMES_SALIDA/`: Todos los borradores y entregas finales generadas.
- `03_EJEMPLO_REAL_COMPLETO/`: Ejemplo piloto ADMS (`01_RESULTADOS_FINALES/` y `99_AUXILIAR_SCRIPTS_EJEMPLO/`).
- `99_AUXILIAR_SISTEMA/`: Utilidades de sistema (`actualizar_core_antigravity.py`, `validar_entrega_antigravity.py`, `plantilla_matriz_gap_funcional.csv`, `estado_tareas.json`, `INDICE_PROYECTO.yaml`).

## 2. SEGURIDAD Y CONFIDENCIALIDAD DE DOCUMENTOS
- Nunca subas `01_FUENTES_DATOS/`, `02_INFORMES_SALIDA/` ni documentos de clientes (`.docx`, `.xlsx`, `.pdf`) a repositorios públicos. `.gitignore` los bloquea por defecto.
- Si el usuario trabaja con cuenta personal (no Workspace/GCP), recuerda anonimizar nombres de clientes y datos personales antes de procesarlos.
- Usa scripts Python locales para indexar `.docx`/`.xlsx` en disco en lugar de volcar documentos enteros al chat.

## 3. MITIGACIÓN DE RIESGOS (LAS 4 D) Y DETERMINISMO
- Anti-Duplicación: Reutiliza las plantillas en `99_AUXILIAR_SISTEMA/plantilla_matriz_gap_funcional.csv` y scripts del ejemplo.
- Anti-Drift: Respeta el alcance pactado en `99_AUXILIAR_SISTEMA/estado_tareas.json`.
- Anti-Deluge: Prioriza tablas ejecutivas, CSV (`;` para Excel) y cuadros de mando HTML únicos.
- Anti-Deception: Cero datos inventados. Toda cifra o porcentaje debe provenir de las fuentes en `01_FUENTES_DATOS/` y pasar `validar_veredictos_gap.py`.

## 4. REGLA «SOLO BORRADORES» Y VALIDACIÓN PRE-ENTREGA
- Prepara siempre borradores locales en `02_INFORMES_SALIDA/` antes de enviar a clientes.
- Ejecuta `python3 99_AUXILIAR_SISTEMA/validar_entrega_antigravity.py <archivos>` antes de dar por cerrado un entregable.

## 5. ACTUALIZACIÓN VIVA DEL CORE
- Cuando el usuario diga *"Actualiza mi Core"*, ejecuta `python3 99_AUXILIAR_SISTEMA/actualizar_core_antigravity.py` (sin tocar `01_FUENTES_DATOS/` ni `02_INFORMES_SALIDA/`).
