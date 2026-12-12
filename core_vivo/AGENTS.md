# REGLAS DE GOBERNANZA PARA CONSULTORÍA SENIOR (ANTIGRAVITY & GITLAB)

## 1. ESTRUCTURA DEL WORKSPACE
- `00_METODOLOGIA_GAP.md`: **Documento maestro de metodología** (editable por el consultor). Antigravity obedece siempre las reglas, criterios y columnas definidos aquí.
- `01_EJEMPLO_REAL_COMPLETO/`: Solo los resultados finales del ejemplo ADMS (Excel, PDF y prototipo HTML) como muestra visual.
- `02_FUENTES_DATOS/`: Documentos del cliente y análisis funcionales vigentes.
- `03_INFORMES_SALIDA/`: Todos los borradores y entregas finales generadas.
- `04_COMANDOS/`: Scripts ejecutables para el consultor (`anonimizar_documentos.py`, `actualizar_core_antigravity.py`, `validar_entrega_antigravity.py`, `.bat`/`.command`).
- `99_AUXILIAR_SISTEMA/`: Motor común de scripts Python (`motor_gap/`) y ficheros internos de soporte reutilizados en todos los proyectos.

## 2. SEGURIDAD Y CONFIDENCIALIDAD DE DOCUMENTOS
- Nunca subas `02_FUENTES_DATOS/`, `03_INFORMES_SALIDA/` ni documentos de clientes a repositorios públicos. `.gitignore` los bloquea por defecto.
- Si el usuario trabaja con cuenta personal, recuerda anonimizar usando `04_COMANDOS/anonimizar_documentos.py`.
- Usa scripts Python locales para buscar en `.docx`/`.xlsx` en disco en lugar de copiar documentos enteros al chat.

## 3. MITIGACIÓN DE RIESGOS (LAS 4 D) Y DETERMINISMO
- Anti-Duplicación: Reutiliza las plantillas y scripts del ejemplo.
- Anti-Drift: Respeta el alcance pactado.
- Anti-Deluge: Prioriza tablas ejecutivas, Excel con fórmulas y cuadros de mando HTML únicos.
- Anti-Deception: Cero datos inventados. Toda cifra o porcentaje debe provenir de citas comprobables en las fuentes aportadas.

## 4. REGLA «SOLO BORRADORES», VERSIONADO Y VARIOS LOTES/PROYECTOS
- Guarda siempre borradores en `03_INFORMES_SALIDA/` con fecha o versión (`_v1`, `_v2`) y **nunca sobrescribas** un Excel anterior ya revisado.
- Si llegan nuevos requisitos del **mismo proyecto (Vuelta 2 / Lote 2)**: mantén los documentos antiguos, coloca los nuevos en una subcarpeta (`Lote_02/`) y genera una nueva versión del Excel que conserve las filas anteriores y añada las nuevas (o en pestaña nueva si el usuario lo pide).
- Cuando el usuario pida crear un nuevo lote (`Lote_02`) o un nuevo proyecto/cliente (`Proyecto_Cliente_B`) dentro de `02_FUENTES_DATOS/`, créalo y **regístralo inmediatamente en `99_AUXILIAR_SISTEMA/INDICE_PROYECTO.yaml`** para mantener trazabilidad completa y no mezclar nunca clientes distintos.
- Valida las entregas con `04_COMANDOS/validar_entrega_antigravity.py`.

## 5. ACTUALIZACIÓN VIVA DEL CORE
- Cuando el usuario diga *"Actualiza mi Core"*, ejecuta `python3 04_COMANDOS/actualizar_core_antigravity.py` sin tocar datos ni informes.
