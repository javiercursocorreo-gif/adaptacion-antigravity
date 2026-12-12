#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Construye core_vivo/ y 02. WORKSPACE-ANTIGRAVITY-EMPRESA-PLANTILLA.zip"""
import os
import shutil
import zipfile

BASE = os.path.dirname(os.path.abspath(__file__))
CORE = os.path.join(BASE, "core_vivo")
TMP = os.path.join(BASE, ".tmp_zip")
STAGE = os.path.join(BASE, ".tmp_stage_zip")

if os.path.exists(STAGE):
    shutil.rmtree(STAGE)
os.makedirs(STAGE, exist_ok=True)

AGENTS_MD = """# REGLAS DE GOBERNANZA PARA CONSULTORÍA SENIOR (ANTIGRAVITY & GITLAB)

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
"""

SKILLS = {
    "analista-gap": """---
name: analista-gap
description: Analiza requisitos de cliente frente a análisis funcionales vigentes de forma determinista y sin inventar cifras.
---
# Skill: Analista GAP Determinista
1. Nunca evalúes requisitos "a ojo" en el chat: usa scripts Python locales para indexar `.docx` / `.xlsx` en `fuentes_datos/`.
2. Todo veredicto (`CUBIERTO`, `PARCIAL`, `NO CUBIERTO`) debe citar archivo, sección y evidencia literal verificable.
3. Genera la salida consolidada en `informes/` usando fórmulas Excel reales (`SUM`, `COUNTIF`) en lugar de porcentajes escritos a mano.
4. Ejecuta `validar_veredictos_gap.py` antes de emitir el Excel final.
""",
    "gobernanza": """---
name: gobernanza
description: Aplica las reglas de privacidad, Solo Borradores, 4 D y validación de entregables en consultoría.
---
# Skill: Gobernanza Corporativa Antigravity
1. Verifica que `fuentes_datos/` e `informes/` están excluidos en `.gitignore` antes de cualquier `git add` o `git push`.
2. Todo entregable nuevo se guarda primero como borrador en `informes/`.
3. Aplica las 4 D: cero duplicación, cero deriva de alcance, cero relleno, cero datos inventados.
""",
    "verifica": """---
name: verifica
description: Audita afirmaciones factuales, porcentajes, cifras y compatibilidades antes de entregar un informe.
---
# Skill: Verificación Factual
1. Contrasta cada cifra, porcentaje, nombre de requisito o fecha contra los archivos fuente locales en `fuentes_datos/` o JSONs intermedios.
2. Marca explícitamente como `[PENDIENTE DE VERIFICAR]` cualquier dato sin evidencia directa.
""",
    "relevo": """---
name: relevo
description: Condensa una conversación larga en un paquete autónomo de traspaso para abrir un chat limpio sin perder decisiones.
---
# Skill: Relevo de Contexto
1. Resume en un bloque compacto: objetivo actual, archivos modificados, decisiones cerradas, estado de `estado_tareas.json` y siguiente paso exacto.
2. Indica al usuario la frase de arranque para pegar en el nuevo chat limpio.
""",
    "roast-room": """---
name: roast-room
description: Somete una decisión estratégica, técnica o de arquitectura a revisión crítica multi-perfil antes de ejecutarla.
---
# Skill: Roast Room (Revisión Crítica)
1. Evalúa la propuesta desde 3 ángulos: Riesgo de Seguridad/NDA, Viabilidad Técnica/Mantenimiento y Retorno para el Cliente.
2. Emite veredicto claro: APROBAR, AJUSTAR (con condiciones) o DESCARTAR.
""",
}

VERSION_TXT = "v1.0-empresa|2026-12-12|Core Vivo Antigravity Determinista + Seguridad\n"

ACTUALIZADOR_PY = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Actualizador del Core Vivo para Antigravity Empresa (3 Capas: Automática, Chat y Manual).
Actualiza únicamente AGENTS.md, GEMINI.md y .agents/skills/ desde GitHub Pages,
sin tocar jamás fuentes_datos/, informes/ ni plantilla_matriz_gap_funcional.csv.
Uso: python3 actualizar_core_antigravity.py [--forzar]
"""
import argparse
import os
import urllib.request

BASE_URL = "https://javiercursocorreo-gif.github.io/adaptacion-antigravity/core_vivo"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

ARCHIVOS_CORE = [
    "AGENTS.md",
    "GEMINI.md",
    ".agents/skills/gobernanza/SKILL.md",
    ".agents/skills/analista-gap/SKILL.md",
    ".agents/skills/roast-room/SKILL.md",
    ".agents/skills/verifica/SKILL.md",
    ".agents/skills/relevo/SKILL.md",
]


def descargar_texto(url):
    req = urllib.request.Request(url, headers={"Cache-Control": "no-cache"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read().decode("utf-8")


def leer_version_local():
    p = os.path.join(BASE_DIR, "VERSION_CORE_ANTIGRAVITY.txt")
    if not os.path.exists(p):
        return ""
    with open(p, "r", encoding="utf-8") as f:
        return f.read().strip()


def main():
    parser = argparse.ArgumentParser(description="Actualiza el Core Vivo de Antigravity")
    parser.add_argument("--forzar", action="store_true", help="Fuerza la descarga aunque la versión coincida")
    args = parser.parse_args()

    try:
        remota = descargar_texto(f"{BASE_URL}/VERSION_CORE_ANTIGRAVITY.txt").strip()
    except Exception as exc:
        print(f"[AVISO] No se pudo consultar GitHub Pages: {exc}")
        return

    local = leer_version_local()
    if not args.forzar and remota == local:
        print(f"[OK] Tu Core Antigravity ya está en la última versión ({remota.split('|')[0]}).")
        return

    print(f"[ACTUALIZANDO] Nueva versión disponible: {remota}")
    actualizados = 0
    for rel in ARCHIVOS_CORE:
        destino = os.path.join(BASE_DIR, rel)
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        try:
            contenido = descargar_texto(f"{BASE_URL}/{rel}")
            with open(destino, "w", encoding="utf-8") as f:
                f.write(contenido)
            actualizados += 1
            print(f"  + Actualizado: {rel}")
        except Exception as exc:
            print(f"  ! Error descargando {rel}: {exc}")

    with open(os.path.join(BASE_DIR, "VERSION_CORE_ANTIGRAVITY.txt"), "w", encoding="utf-8") as f:
        f.write(remota + "\\n")

    print(f"[LISTO] {actualizados} ficheros del Core actualizados sin tocar tus datos.")


if __name__ == "__main__":
    main()
'''

VALIDADOR_PY = '''#!/usr/bin/env python3
"""Sensor determinista pre-entrega para Antigravity (HTML, JSON, PDF, XLSX > 0 bytes)."""
import json, os, sys

def main():
    rutas = sys.argv[1:]
    if not rutas:
        print("Uso: python3 validar_entrega_antigravity.py <archivo1> ...")
        return
    errores = []
    for r in rutas:
        if not os.path.exists(r) or os.path.getsize(r) == 0:
            errores.append(f"Falta o vacío: {r}")
            continue
        ext = os.path.splitext(r)[1].lower()
        if ext == ".json":
            try:
                json.load(open(r, encoding="utf-8"))
            except Exception as e:
                errores.append(f"JSON inválido {r}: {e}")
        elif ext in (".html", ".htm"):
            t = open(r, encoding="utf-8", errors="replace").read().lower()
            if "<html" not in t or "</html>" not in t:
                errores.append(f"HTML incompleto: {r}")
        elif ext == ".pdf":
            if not open(r, "rb").read(4).startswith(b"%PDF"):
                errores.append(f"PDF inválido: {r}")
    if errores:
        print("❌ ERRORES:", errores)
        sys.exit(1)
    print(f"✅ Validación Antigravity OK ({len(rutas)} archivos).")

if __name__ == "__main__":
    main()
'''

GITIGNORE_SAFE = """# BLINDAJE DE CONFIDENCIALIDAD (NUNCA SUBIR DATOS DE CLIENTE A GIT REMOTO)
fuentes_datos/
informes/
*.docx
*.xlsx
*.pdf
!ejemplo_comparativa_requisitos/RESULTADO_ANTIGRAVITY_GAP_ADMS.xlsx
!ejemplo_comparativa_requisitos/PASO_2_DISENO_FUNCIONAL_Y_TEST_CASES.pdf
.DS_Store
__pycache__/
*.pyc
"""

BAT_ACT = """@echo off
python actualizar_core_antigravity.py
pause
"""

MAC_ACT = """#!/bin/bash
cd "$(dirname "$0")"
python3 actualizar_core_antigravity.py
echo "Pulsa Enter para cerrar..."
read
"""

BAT_DESACT = """@echo off
if exist AGENTS.md ren AGENTS.md AGENTS.md.disabled
if exist GEMINI.md ren GEMINI.md GEMINI.md.disabled
echo Gobernanza Antigravity desactivada temporalmente (Rollback OK).
pause
"""

# 1. Poblar core_vivo/
for root_dir in [CORE, STAGE]:
    with open(os.path.join(root_dir, "AGENTS.md"), "w", encoding="utf-8") as f:
        f.write(AGENTS_MD)
    with open(os.path.join(root_dir, "GEMINI.md"), "w", encoding="utf-8") as f:
        f.write(AGENTS_MD)
    with open(os.path.join(root_dir, "VERSION_CORE_ANTIGRAVITY.txt"), "w", encoding="utf-8") as f:
        f.write(VERSION_TXT)
    with open(os.path.join(root_dir, "actualizar_core_antigravity.py"), "w", encoding="utf-8") as f:
        f.write(ACTUALIZADOR_PY)
    for sk_name, sk_body in SKILLS.items():
        sk_dir = os.path.join(root_dir, ".agents", "skills", sk_name)
        os.makedirs(sk_dir, exist_ok=True)
        with open(os.path.join(sk_dir, "SKILL.md"), "w", encoding="utf-8") as f:
            f.write(sk_body)

# 2. Poblar el resto de STAGE desde .tmp_zip (sin .kiro ni scripts de kiro)
for item in ["ejemplo_comparativa_requisitos", "fuentes_datos", "informes", ".vscode", ".gitlab-ci.yml",
             "INDICE_PROYECTO.yaml", "estado_tareas.json", "plantilla_matriz_gap_funcional.csv"]:
    src = os.path.join(TMP, item)
    dst = os.path.join(STAGE, item)
    if os.path.isdir(src):
        shutil.copytree(src, dst, dirs_exist_ok=True)
    elif os.path.isfile(src):
        shutil.copy2(src, dst)

with open(os.path.join(STAGE, "validar_entrega_antigravity.py"), "w", encoding="utf-8") as f:
    f.write(VALIDADOR_PY)
with open(os.path.join(STAGE, ".gitignore"), "w", encoding="utf-8") as f:
    f.write(GITIGNORE_SAFE)
with open(os.path.join(STAGE, "activar_actualizacion_diaria.bat"), "w", encoding="utf-8") as f:
    f.write(BAT_ACT)
with open(os.path.join(STAGE, "activar_actualizacion_diaria_mac.command"), "w", encoding="utf-8") as f:
    f.write(MAC_ACT)
with open(os.path.join(STAGE, "desactivar_gobernanza.bat"), "w", encoding="utf-8") as f:
    f.write(BAT_DESACT)

# 3. Empaquetar ZIP
zip_path = os.path.join(BASE, "02. WORKSPACE-ANTIGRAVITY-EMPRESA-PLANTILLA.zip")
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for folder, _, files in os.walk(STAGE):
        for fn in files:
            full = os.path.join(folder, fn)
            rel = os.path.relpath(full, STAGE)
            zf.write(full, rel)

print("ZIP OK:", zip_path, os.path.getsize(zip_path), "bytes")
