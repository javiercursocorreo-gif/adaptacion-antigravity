---
name: analista-gap
description: Analiza requisitos de cliente frente a análisis funcionales vigentes y genera de forma determinista el Análisis Funcional de requisitos nuevos y el Plan de Pruebas Exhaustivo.
---
# Skill: Analista GAP Determinista (Ciclo Completo v1.10)
1. Lee y obedece siempre `00_METODOLOGIA_GAP.md` como documento maestro de metodología (criterios, columnas, análisis funcional, pruebas y segundas vueltas).
2. Lee los documentos de `02_FUENTES_DATOS/` (o `01_COPIAS_LIMPIAS/`) usando scripts Python locales y adapta el motor común de `99_AUXILIAR_SISTEMA/motor_gap/`.
3. Todo veredicto GAP debe citar archivo, sección y fragmento literal comprobable y validarse con `validar_veredictos_gap.py`.
4. Genera la salida consolidada GAP en `03_INFORMES_SALIDA/` usando fórmulas Excel reales (`SUM`, `COUNTIF`).
5. **Análisis Funcional y Plan de Pruebas Exhaustivo (Determinista):** A partir de los requisitos `Parcialmente Cubierto` y `No Cubierto` de `veredictos_gap.json`, genera `analisis_funcional_nuevos.json` (`AF-XXX`) y `plan_pruebas_exhaustivo.json` (`TC-XXX-YY`) cubriendo las **4 categorías obligatorias** (`Positivo`, `Negativo`, `Limite`, `Regresion`) por cada requisito nuevo.
6. Ejecuta obligatoriamente `validar_analisis_y_pruebas.py` y `generar_paso2_analisis_y_pruebas.py` (0 errores, trazabilidad 100%, huellas SHA-256) antes de entregar en `03_INFORMES_SALIDA/`.
