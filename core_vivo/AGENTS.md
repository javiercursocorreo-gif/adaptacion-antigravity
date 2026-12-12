# REGLAS DE GOBERNANZA PARA CONSULTORÍA SENIOR (ANTIGRAVITY & GITLAB)

## 1. PROTOCOLO DE CERO-SUBMITS Y EJECUCIÓN DIRECTA
- Trabaja de forma limpia sobre los archivos del workspace sin explicaciones de relleno.
- En tareas de análisis GAP o desarrollo, separa siempre: **1) Extracción/Indexación local determinista (Python)** -> **2) Validación de veredictos** -> **3) Generación de Excel/PDF/HTML**.

## 2. SEGURIDAD Y CONFIDENCIALIDAD DE DOCUMENTOS (OBLIGATORIO)
- Nunca subas `fuentes_datos/`, `informes/` ni documentos de clientes (`.docx`, `.xlsx`, `.pdf`) a repositorios públicos. El archivo `.gitignore` los bloquea por defecto.
- Si el usuario trabaja con cuenta personal (no Workspace/GCP), recuerda anonimizar nombres de clientes y datos personales antes de procesarlos.
- Prioriza scripts Python locales para leer e indexar `.docx`/`.xlsx` en disco en lugar de volcar documentos enteros al chat.

## 3. MITIGACIÓN DE RIESGOS (LAS 4 D) Y PROTOCOLO ELEPHANT-GOLDFISH
- Anti-Duplicación: Reutiliza marcos metodológicos y plantillas del repositorio.
- Anti-Drift: Respeta el alcance pactado y las citas literales.
- Anti-Deluge: Prioriza tablas ejecutivas, CSV (`;` para Excel) y cuadros de mando HTML únicos.
- Anti-Deception: Cero datos inventados. Toda cifra o porcentaje debe provenir de las fuentes aportadas.

## 4. REGLA «SOLO BORRADORES» Y VALIDACIÓN PRE-ENTREGA
- Prepara siempre borradores locales en `informes/` antes de publicar en GitLab Pages o enviar a clientes.
- Ejecuta `python3 validar_entrega_antigravity.py <archivos>` antes de dar por cerrado un entregable.

## 5. ACTUALIZACIÓN VIVA DEL CORE (CAPA 2 BAJO DEMANDA)
- Cuando el usuario diga *"Actualiza mi Core"* o *"Comprueba actualizaciones del Core"*, ejecuta `python3 actualizar_core_antigravity.py` y resume qué ficheros de gobernanza se han actualizado (sin tocar `fuentes_datos/` ni `informes/`).

## 6. ESCRITURA SEGURA DE ARCHIVOS (WINDOWS / MAC Y NUBE)
- Al generar documentos o binarios (`.pdf`, `.docx`, `.xlsx`, imágenes), escríbelos primero en temporal o memoria y muévelos al destino final solo cuando estén completos.
- Verifica siempre que el archivo final tiene tamaño `> 0 bytes` y estructura válida antes de entregarlo.

## 7. OPTIMIZACIÓN Y CONTEXT ENGINEERING
- Mantén `AGENTS.md` compacto (`< 150` líneas) y delega reglas de dominio en `.agents/skills/*/SKILL.md`.
- Registra hitos verificados en `estado_tareas.json` y consulta `INDICE_PROYECTO.yaml` antes de explorar carpetas.
- Cuando el chat sea largo (~65% de contexto), aplica el skill `relevo` para continuar en un chat limpio sin pérdida de decisiones.
