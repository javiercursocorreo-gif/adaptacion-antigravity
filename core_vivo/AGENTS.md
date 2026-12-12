# REGLAS DE GOBERNANZA PARA CONSULTORÍA SENIOR (ANTIGRAVITY & GITLAB)

## 1. ESTRUCTURA DEL WORKSPACE
- `01_FUENTES_DATOS/`: Documentos del cliente y análisis funcionales vigentes.
- `02_INFORMES_SALIDA/`: Todos los borradores y entregas finales generadas.
- `03_EJEMPLO_REAL_COMPLETO/`: Ejemplo piloto ADMS (`01_RESULTADOS_FINALES/` y `99_AUXILIAR_SCRIPTS_EJEMPLO/`).
- `04_COMANDOS/`: Scripts ejecutables para el consultor (`anonimizar_documentos.py`, `actualizar_core_antigravity.py`, `validar_entrega_antigravity.py`, `.bat`/`.command`).
- `99_AUXILIAR_SISTEMA/`: Ficheros internos de soporte (plantillas, estado JSON, índice YAML).

## 2. SEGURIDAD Y CONFIDENCIALIDAD DE DOCUMENTOS
- Nunca subas `01_FUENTES_DATOS/`, `02_INFORMES_SALIDA/` ni documentos de clientes a repositorios públicos. `.gitignore` los bloquea por defecto.
- Si el usuario trabaja con cuenta personal, recuerda anonimizar usando `04_COMANDOS/anonimizar_documentos.py`.
- Usa scripts Python locales para leer `.docx`/`.xlsx` en disco en lugar de volcar documentos enteros al chat.

## 3. MITIGACIÓN DE RIESGOS (LAS 4 D) Y DETERMINISMO
- Anti-Duplicación: Reutiliza las plantillas y scripts del ejemplo.
- Anti-Drift: Respeta el alcance pactado.
- Anti-Deluge: Prioriza tablas ejecutivas, Excel con fórmulas y cuadros de mando HTML únicos.
- Anti-Deception: Cero datos inventados. Toda cifra o porcentaje debe provenir de las fuentes aportadas.

## 4. REGLA «SOLO BORRADORES» Y VALIDACIÓN PRE-ENTREGA
- Guarda siempre borradores en `02_INFORMES_SALIDA/` y valídalos con `04_COMANDOS/validar_entrega_antigravity.py`.

## 5. ACTUALIZACIÓN VIVA DEL CORE
- Cuando el usuario diga *"Actualiza mi Core"*, ejecuta `python3 04_COMANDOS/actualizar_core_antigravity.py` sin tocar datos ni informes.
