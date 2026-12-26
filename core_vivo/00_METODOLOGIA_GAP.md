# 00. METODOLOGÍA DE ANÁLISIS GAP, ANÁLISIS FUNCIONAL Y PRUEBAS EXHAUSTIVAS (EDITABLE)

> **Cómo cambiar esta metodología:** No necesitas tocar ningún código Python.
> Si quieres cambiar cualquier regla, columna del Excel o criterio, pídeselo en lenguaje normal a Antigravity en el chat (por ejemplo: *"Modifica 00_METODOLOGIA_GAP.md para añadir una columna de Esfuerzo en horas"*). Antigravity actualizará este fichero y todos los análisis futuros seguirán tu nueva metodología.

## 1. Entradas y Salidas
- **Entrada:** Documentos de requisitos del cliente y análisis vigentes en `02_FUENTES_DATOS/` (o `01_COPIAS_LIMPIAS/` anonimizadas).
- **Salidas deterministas en `03_INFORMES_SALIDA/`:**
  1. **Paso 1 — Matriz GAP:** Excel con fórmulas reales (`SUM`, `COUNTIF`).
  2. **Paso 2 — Análisis Funcional de Requisitos Nuevos (`AF-XXX`):** Especificación funcional trazable para el 100 % de los requisitos `Parcialmente Cubierto` o `No Cubierto`.
  3. **Paso 3 — Plan de Pruebas Funcionales Exhaustivo (`TC-XXX-YY`):** Batería de pruebas con las 4 categorías obligatorias por cada requisito nuevo (`Positivo`, `Negativo`, `Limite`, `Regresion`) en HTML interactivo, Markdown, CSV y Excel con fórmulas.

## 2. Criterios de Evaluación GAP (Editables)
- **CUBIERTO:** El análisis vigente responde al 100 % al requisito con cita literal comprobable.
- **PARCIAL:** Cubre una parte del requisito y requiere adaptación o configuración adicional.
- **NO CUBIERTO:** No existe soporte en el producto actual; requiere desarrollo nuevo.
- **Regla de rigor:** Prohibido inventar cifras o porcentajes. Cada fila debe citar archivo, sección y fragmento literal del documento.

## 3. Estructura del Excel de Salida GAP (Editable)
- Hoja de Resumen Ejecutivo con totales calculados por fórmulas reales (`SUM`, `COUNTIF`).
- Hoja de Detalle con columnas: `ID Requisito`, `Descripción`, `Estado (CUBIERTO/PARCIAL/NO CUBIERTO)`, `Documento y Sección de Respaldo`, `Cita del Texto`, `Observaciones / Gap`.

## 4. Proceso Automático que Ejecuta Antigravity
1. Busca en local en tu ordenador los párrafos relevantes de `02_FUENTES_DATOS/` (sin copiar documentos enteros al chat).
2. Evalúa cada requisito aplicando los criterios del apartado 2.
3. Valida `veredictos_gap.json` con `validar_veredictos_gap.py` (0 errores).
4. Genera el Excel final con fórmulas en `03_INFORMES_SALIDA/` usando el motor común de `99_AUXILIAR_SISTEMA/motor_gap/`.
5. Para los requisitos nuevos (`Parcialmente Cubierto` y `No Cubierto`), genera `analisis_funcional_nuevos.json` y `plan_pruebas_exhaustivo.json`.
6. Ejecuta el validador determinista `validar_analisis_y_pruebas.py` y el generador `generar_paso2_analisis_y_pruebas.py` para producir `PASO_2_ANALISIS_FUNCIONAL_Y_PRUEBAS` (`.html`, `.md`, `.csv` y `.xlsx`).
7. Verifica que ningún archivo generado esté vacío ni dañado.

## 5. Segundas Vueltas y Nuevos Proyectos (Editable)
- **Mismo proyecto (Vuelta 2 / Lote nuevo):** Pide primero a Antigravity que cree la subcarpeta (`Lote_02/`) dentro de `02_FUENTES_DATOS/` y la registre en `99_AUXILIAR_SISTEMA/INDICE_PROYECTO.yaml`. Después deposita los nuevos documentos y pide generar la nueva versión fechada (`v2`) en `03_INFORMES_SALIDA/` sin sobrescribir `v1`.
- **Nuevo proyecto / cliente distinto:** Pide primero a Antigravity que cree la subcarpeta (`Proyecto_Cliente_B/`) dentro de `02_FUENTES_DATOS/` y la registre como nuevo proyecto en `INDICE_PROYECTO.yaml` para no mezclar nunca fuentes ni peticiones de clientes distintos.

## 6. Análisis Funcional y Plan de Pruebas Exhaustivo (Determinista)
- **Alcance automático:** Solo los requisitos marcados como `Parcialmente Cubierto` o `No Cubierto` en `veredictos_gap.json`. Prohibido omitir alguno o añadir IDs inventados.
- **Análisis Funcional (`analisis_funcional_nuevos.json` — ID `AF-XXX`):** Campos obligatorios: `id_af`, `req_id`, `modulo`, `tipo_cambio`, `actor_rol`, `precondiciones`, `reglas_negocio`, `entradas`, `salidas`, `flujo_principal`, `excepciones`, `impacto_datos`, `criterios_aceptacion`, `fuente_respaldo`.
- **Plan de Pruebas Exhaustivo (`plan_pruebas_exhaustivo.json` — ID `TC-XXX-YY`):** Cada requisito nuevo debe cubrir obligatoriamente **las 4 categorías mínimas**:
  - `Positivo` (flujo principal / *happy path*)
  - `Negativo` (errores, campos obligatorios, duplicados, permisos)
  - `Limite` (fronteras, rangos, vacíos, concurrencia, medianoche)
  - `Regresion` (garantía de que lo existente sigue funcionando)
  - *(Opcional adicional: `Integracion` cuando intervienen varios módulos o sistemas externos.)*
- **Puerta determinista obligatoria:** `generar_paso2_analisis_y_pruebas.py` ejecuta antes `validar_analisis_y_pruebas.py`. Si falta 1 requisito, 1 campo o 1 categoría de prueba, el proceso **se detiene** sin generar un informe incompleto. Incluye huellas **SHA-256** de los 3 JSONs de entrada para auditoría reproducible.
