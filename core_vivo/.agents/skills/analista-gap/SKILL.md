---
name: analista-gap
description: Analiza requisitos de cliente frente a análisis funcionales vigentes de forma determinista y sin inventar cifras.
---
# Skill: Analista GAP Determinista
1. Nunca evalúes requisitos "a ojo" en el chat: usa scripts Python locales para indexar `.docx` / `.xlsx` en `fuentes_datos/`.
2. Todo veredicto (`CUBIERTO`, `PARCIAL`, `NO CUBIERTO`) debe citar archivo, sección y evidencia literal verificable.
3. Genera la salida consolidada en `informes/` usando fórmulas Excel reales (`SUM`, `COUNTIF`) en lugar de porcentajes escritos a mano.
4. Ejecuta `validar_veredictos_gap.py` antes de emitir el Excel final.
