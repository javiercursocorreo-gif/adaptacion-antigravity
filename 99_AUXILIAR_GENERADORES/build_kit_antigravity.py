#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Construye core_vivo/ y 03. WORKSPACE-ANTIGRAVITY-EMPRESA-PLANTILLA.zip con estructura 100% ordenada por carpetas."""
import os
import shutil
import zipfile

BASE = os.path.dirname(os.path.abspath(__file__))
PARENT = os.path.dirname(BASE) if os.path.basename(BASE) == "99_AUXILIAR_GENERADORES" else BASE
CORE = os.path.join(PARENT, "core_vivo")
STAGE = os.path.join(PARENT, ".tmp_stage_zip")
KIRO_ZIP = os.path.join(os.path.dirname(PARENT), "00. ADAPTACION_EMPRESA_KIRO", "02. WORKSPACE-KIRO-GITLAB-PLANTILLA.zip")

if os.path.exists(STAGE):
    shutil.rmtree(STAGE)
os.makedirs(STAGE, exist_ok=True)

TMP_KIRO = os.path.join(PARENT, ".tmp_kiro_extract")
if os.path.exists(TMP_KIRO):
    shutil.rmtree(TMP_KIRO)
with zipfile.ZipFile(KIRO_ZIP, "r") as zf:
    zf.extractall(TMP_KIRO)

LEEME_INICIO = """========================================================================
KIT ANTIGRAVITY EMPRESA - POR DONDE EMPEZAR (ORDEN DE LECTURA)
========================================================================

1. LEE PRIMERO LA SEGURIDAD (en el Portal web):
   Revisa el PDF '01. SEGURIDAD_CONFIDENCIALIDAD_Y_LISTA_REVISION.pdf'
   antes de meter documentos reales de clientes.

2. METE TUS DOCUMENTOS EN:
   - 01_FUENTES_DATOS/01_REQUISITOS_CLIENTE/   (Pliegos o requisitos del cliente)
   - 01_FUENTES_DATOS/02_ANALISIS_PRODUCTO/    (Tus analisis funcionales vigentes)

3. REVISA EL EJEMPLO YA RESUELTO EN:
   - 03_EJEMPLO_REAL_COMPLETO/01_RESULTADOS_FINALES/
     (Ahi tienes el Excel, el PDF funcional y el prototipo HTML ya terminados;
      los scripts internos estan aparte en 99_AUXILIAR_SCRIPTS_EJEMPLO/)

4. AQUI SALDRAN TUS RESULTADOS:
   - 02_INFORMES_SALIDA/

5. NO NECESITAS TOCAR:
   - 99_AUXILIAR_SISTEMA/ (herramientas automaticas que usa Antigravity por debajo)
========================================================================
"""

AGENTS_MD = """# REGLAS DE GOBERNANZA PARA CONSULTORÍA SENIOR (ANTIGRAVITY & GITLAB)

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
"""

SKILLS = {
    "analista-gap": """---
name: analista-gap
description: Analiza requisitos de cliente frente a análisis funcionales vigentes de forma determinista y sin inventar cifras.
---
# Skill: Analista GAP Determinista
1. Lee los documentos desde `01_FUENTES_DATOS/01_REQUISITOS_CLIENTE/` y `01_FUENTES_DATOS/02_ANALISIS_PRODUCTO/` usando scripts Python locales.
2. Toma como referencia los scripts de `03_EJEMPLO_REAL_COMPLETO/99_AUXILIAR_SCRIPTS_EJEMPLO/`.
3. Todo veredicto (`CUBIERTO`, `PARCIAL`, `NO CUBIERTO`) debe citar archivo, sección y evidencia literal verificable.
4. Genera la salida consolidada en `02_INFORMES_SALIDA/` usando fórmulas Excel reales (`SUM`, `COUNTIF`).
5. Valida el JSON de veredictos con `validar_veredictos_gap.py` antes de generar el Excel final.
""",
    "gobernanza": """---
name: gobernanza
description: Aplica las reglas de privacidad, Solo Borradores, 4 D y validación de entregables en consultoría.
---
# Skill: Gobernanza Corporativa Antigravity
1. Verifica que `01_FUENTES_DATOS/` y `02_INFORMES_SALIDA/` están excluidos en `.gitignore` antes de cualquier `git add` o `git push`.
2. Todo entregable nuevo se guarda primero en `02_INFORMES_SALIDA/`.
3. Aplica las 4 D: cero duplicación, cero deriva de alcance, cero relleno, cero datos inventados.
""",
    "verifica": """---
name: verifica
description: Audita afirmaciones factuales, porcentajes, cifras y compatibilidades antes de entregar un informe.
---
# Skill: Verificación Factual
1. Contrasta cada cifra, porcentaje, nombre de requisito o fecha contra los archivos fuente en `01_FUENTES_DATOS/`.
2. Marca explícitamente como `[PENDIENTE DE VERIFICAR]` cualquier dato sin evidencia directa.
""",
    "relevo": """---
name: relevo
description: Condensa una conversación larga en un paquete autónomo de traspaso para abrir un chat limpio sin perder decisiones.
---
# Skill: Relevo de Contexto
1. Resume en un bloque compacto: objetivo actual, archivos modificados, decisiones cerradas y siguiente paso exacto.
""",
    "roast-room": """---
name: roast-room
description: Somete una decisión estratégica, técnica o de arquitectura a revisión crítica multi-perfil antes de ejecutarla.
---
# Skill: Roast Room (Revisión Crítica)
1. Evalúa desde 3 ángulos: Riesgo de Seguridad/NDA, Viabilidad Técnica y Retorno para el Cliente.
2. Emite veredicto: APROBAR, AJUSTAR o DESCARTAR.
""",
}

VERSION_TXT = "v1.2-empresa|2026-12-12|Core Vivo Antigravity + Anonimizador Local + Seguridad Clara\n"

ACTUALIZADOR_PY = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Actualiza AGENTS.md, GEMINI.md y .agents/skills/ sin tocar 01_FUENTES_DATOS/ ni 02_INFORMES_SALIDA/."""
import argparse, os, urllib.request

BASE_URL = "https://javiercursocorreo-gif.github.io/adaptacion-antigravity/core_vivo"
THIS_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(THIS_DIR) if os.path.basename(THIS_DIR) == "99_AUXILIAR_SISTEMA" else THIS_DIR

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

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--forzar", action="store_true")
    args = parser.parse_args()
    ver_file = os.path.join(THIS_DIR, "VERSION_CORE_ANTIGRAVITY.txt")
    local = open(ver_file, encoding="utf-8").read().strip() if os.path.exists(ver_file) else ""
    try:
        remota = descargar_texto(f"{BASE_URL}/VERSION_CORE_ANTIGRAVITY.txt").strip()
    except Exception as exc:
        print(f"[AVISO] No se pudo consultar GitHub Pages: {exc}")
        return
    if not args.forzar and remota == local:
        print(f"[OK] Core Antigravity ya actualizado ({remota.split('|')[0]}).")
        return
    for rel in ARCHIVOS_CORE:
        dest = os.path.join(BASE_DIR, rel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "w", encoding="utf-8") as f:
            f.write(descargar_texto(f"{BASE_URL}/{rel}"))
    with open(ver_file, "w", encoding="utf-8") as f:
        f.write(remota + "\\n")
    print("[LISTO] Core actualizado sin tocar tus datos ni informes.")

if __name__ == "__main__":
    main()
'''

VALIDADOR_PY = '''#!/usr/bin/env python3
"""Sensor determinista pre-entrega para Antigravity (HTML, JSON, PDF, XLSX > 0 bytes)."""
import json, os, sys

def main():
    rutas = sys.argv[1:]
    if not rutas:
        print("Uso: python3 99_AUXILIAR_SISTEMA/validar_entrega_antigravity.py <archivo1> ...")
        return
    errores = []
    for r in rutas:
        if not os.path.exists(r) or os.path.getsize(r) == 0:
            errores.append(f"Falta o vacio: {r}")
            continue
        ext = os.path.splitext(r)[1].lower()
        if ext == ".json":
            try:
                json.load(open(r, encoding="utf-8"))
            except Exception as e:
                errores.append(f"JSON invalido {r}: {e}")
        elif ext in (".html", ".htm"):
            t = open(r, encoding="utf-8", errors="replace").read().lower()
            if "<html" not in t or "</html>" not in t:
                errores.append(f"HTML incompleto: {r}")
        elif ext == ".pdf":
            if not open(r, "rb").read(4).startswith(b"%PDF"):
                errores.append(f"PDF invalido: {r}")
    if errores:
        print("ERRORES:", errores)
        sys.exit(1)
    print(f"OK: Validacion Antigravity superada ({len(rutas)} archivos).")

if __name__ == "__main__":
    main()
'''

GITIGNORE_SAFE = """# BLINDAJE DE CONFIDENCIALIDAD (NUNCA SUBIR DATOS DE CLIENTE A GIT REMOTO)
01_FUENTES_DATOS/
02_INFORMES_SALIDA/
*.docx
*.xlsx
*.pdf
!03_EJEMPLO_REAL_COMPLETO/01_RESULTADOS_FINALES/*.xlsx
!03_EJEMPLO_REAL_COMPLETO/01_RESULTADOS_FINALES/*.pdf
.DS_Store
__pycache__/
*.pyc
"""

if os.path.exists(CORE):
    shutil.rmtree(CORE)
os.makedirs(CORE, exist_ok=True)
for root_dir in [CORE, STAGE]:
    with open(os.path.join(root_dir, "AGENTS.md"), "w", encoding="utf-8") as f:
        f.write(AGENTS_MD)
    with open(os.path.join(root_dir, "GEMINI.md"), "w", encoding="utf-8") as f:
        f.write(AGENTS_MD)
    for sk_name, sk_body in SKILLS.items():
        sk_dir = os.path.join(root_dir, ".agents", "skills", sk_name)
        os.makedirs(sk_dir, exist_ok=True)
        with open(os.path.join(sk_dir, "SKILL.md"), "w", encoding="utf-8") as f:
            f.write(sk_body)

with open(os.path.join(CORE, "VERSION_CORE_ANTIGRAVITY.txt"), "w", encoding="utf-8") as f:
    f.write(VERSION_TXT)
with open(os.path.join(CORE, "actualizar_core_antigravity.py"), "w", encoding="utf-8") as f:
    f.write(ACTUALIZADOR_PY)

with open(os.path.join(STAGE, "00_EMPIEZA_AQUI_LEEME.txt"), "w", encoding="utf-8") as f:
    f.write(LEEME_INICIO)
with open(os.path.join(STAGE, ".gitignore"), "w", encoding="utf-8") as f:
    f.write(GITIGNORE_SAFE)

f1 = os.path.join(STAGE, "01_FUENTES_DATOS", "01_REQUISITOS_CLIENTE")
f2 = os.path.join(STAGE, "01_FUENTES_DATOS", "02_ANALISIS_PRODUCTO")
os.makedirs(f1, exist_ok=True)
os.makedirs(f2, exist_ok=True)
open(os.path.join(f1, "PON_AQUI_REQUISITOS_CLIENTE.txt"), "w", encoding="utf-8").write("Copia aqui los documentos (.docx, .xlsx, .pdf) con los requisitos del cliente.\n")
open(os.path.join(f2, "PON_AQUI_ANALISIS_VIGENTES.txt"), "w", encoding="utf-8").write("Copia aqui los analisis funcionales vigentes de tu producto.\n")

inf = os.path.join(STAGE, "02_INFORMES_SALIDA")
os.makedirs(inf, exist_ok=True)
open(os.path.join(inf, "AQUI_SALEN_LOS_INFORMES.txt"), "w", encoding="utf-8").write("Aqui se guardaran automaticamente tus Excel, PDF y prototipos generados.\n")

ej_res = os.path.join(STAGE, "03_EJEMPLO_REAL_COMPLETO", "01_RESULTADOS_FINALES")
ej_aux = os.path.join(STAGE, "03_EJEMPLO_REAL_COMPLETO", "99_AUXILIAR_SCRIPTS_EJEMPLO")
os.makedirs(ej_res, exist_ok=True)
os.makedirs(ej_aux, exist_ok=True)

ej_src = os.path.join(TMP_KIRO, "ejemplo_comparativa_requisitos")
shutil.copy2(os.path.join(ej_src, "LEEME_EJEMPLO_GAP.txt"), os.path.join(ej_res, "00_LEEME_EJEMPLO_GAP.txt"))
shutil.copy2(os.path.join(ej_src, "RESULTADO_ANTIGRAVITY_GAP_ADMS.xlsx"), os.path.join(ej_res, "PASO_1_RESULTADO_GAP_ADMS.xlsx"))
shutil.copy2(os.path.join(ej_src, "PASO_2_DISENO_FUNCIONAL_Y_TEST_CASES.pdf"), os.path.join(ej_res, "PASO_2_DISENO_FUNCIONAL_Y_TEST_CASES.pdf"))
shutil.copy2(os.path.join(ej_src, "PASO_3_PROTOTIPO_OMS_CALL_CENTER.html"), os.path.join(ej_res, "PASO_3_PROTOTIPO_OMS_CALL_CENTER.html"))

for fn in ["generar_evidencias_adms.py", "validar_veredictos_gap.py", "generar_paso1_excel.py", "generar_paso2_pdf_docx.py", "veredictos_gap.json"]:
    shutil.copy2(os.path.join(ej_src, fn), os.path.join(ej_aux, fn))

aux = os.path.join(STAGE, "99_AUXILIAR_SISTEMA")
os.makedirs(aux, exist_ok=True)
for fn in ["INDICE_PROYECTO.yaml", "estado_tareas.json", "plantilla_matriz_gap_funcional.csv", ".gitlab-ci.yml"]:
    shutil.copy2(os.path.join(TMP_KIRO, fn), os.path.join(aux, fn))
shutil.copytree(os.path.join(TMP_KIRO, ".vscode"), os.path.join(STAGE, ".vscode"), dirs_exist_ok=True)

ANONIMIZADOR_PY = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Anonimizador 100% local (sin salir a internet ni tocar originales).
Lee 01_FUENTES_DATOS/ y genera copias anonimizadas en 01_FUENTES_DATOS/03_ANONIMIZADOS/
usando las sustituciones de 99_AUXILIAR_SISTEMA/diccionario_anonimizar.txt.
Soporta .docx, .txt, .md y .csv.
"""
import os, re, zipfile

THIS_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(THIS_DIR) if os.path.basename(THIS_DIR) == "99_AUXILIAR_SISTEMA" else THIS_DIR
FUENTES = os.path.join(BASE_DIR, "01_FUENTES_DATOS")
DEST = os.path.join(FUENTES, "03_ANONIMIZADOS")
DICT_PATH = os.path.join(THIS_DIR, "diccionario_anonimizar.txt")

def cargar_reglas():
    reglas = []
    if not os.path.exists(DICT_PATH):
        return reglas
    for ln in open(DICT_PATH, encoding="utf-8"):
        ln = ln.strip()
        if not ln or ln.startswith("#") or "=" not in ln:
            continue
        orig, rep = ln.split("=", 1)
        if orig.strip():
            reglas.append((orig.strip(), rep.strip()))
    reglas.sort(key=lambda x: len(x[0]), reverse=True)
    return reglas

def aplicar_reglas(texto, reglas):
    for orig, rep in reglas:
        texto = re.sub(re.escape(orig), rep, texto, flags=re.IGNORECASE)
    return texto

def anonimizar_docx(src, dst, reglas):
    with zipfile.ZipFile(src, "r") as zin, zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename.startswith("word/") and item.filename.endswith(".xml"):
                txt = data.decode("utf-8", errors="replace")
                txt = aplicar_reglas(txt, reglas)
                data = txt.encode("utf-8")
            zout.writestr(item, data)

def main():
    reglas = cargar_reglas()
    if not reglas:
        print("Añade tus sustituciones en 99_AUXILIAR_SISTEMA/diccionario_anonimizar.txt (ej: EmpresaReal=Cliente_A)")
        return
    os.makedirs(DEST, exist_ok=True)
    total = 0
    for sub in ["01_REQUISITOS_CLIENTE", "02_ANALISIS_PRODUCTO"]:
        src_dir = os.path.join(FUENTES, sub)
        if not os.path.exists(src_dir):
            continue
        out_sub = os.path.join(DEST, sub)
        os.makedirs(out_sub, exist_ok=True)
        for fn in os.listdir(src_dir):
            if fn.startswith("PON_AQUI") or fn.startswith("."):
                continue
            src = os.path.join(src_dir, fn)
            dst = os.path.join(out_sub, fn)
            ext = os.path.splitext(fn)[1].lower()
            if ext == ".docx":
                anonimizar_docx(src, dst, reglas)
                total += 1
            elif ext in (".txt", ".md", ".csv"):
                t = open(src, encoding="utf-8", errors="replace").read()
                open(dst, "w", encoding="utf-8").write(aplicar_reglas(t, reglas))
                total += 1
    print(f"OK: {total} documentos anonimizados en local en 01_FUENTES_DATOS/03_ANONIMIZADOS/")

if __name__ == "__main__":
    main()
'''

DICCIONARIO_TXT = """# Escribe una linea por cada palabra/nombre a ocultar antes de usar Antigravity:
# Formato: PalabraReal=EtiquetaSegura
# Ejemplo:
# Iberdrola=Cliente_A
# Juan Perez=Responsable_1
# Contrato-2026-99=Contrato_X
"""

open(os.path.join(aux, "VERSION_CORE_ANTIGRAVITY.txt"), "w", encoding="utf-8").write(VERSION_TXT)
open(os.path.join(aux, "actualizar_core_antigravity.py"), "w", encoding="utf-8").write(ACTUALIZADOR_PY)
open(os.path.join(aux, "validar_entrega_antigravity.py"), "w", encoding="utf-8").write(VALIDADOR_PY)
open(os.path.join(aux, "anonimizar_documentos.py"), "w", encoding="utf-8").write(ANONIMIZADOR_PY)
open(os.path.join(aux, "diccionario_anonimizar.txt"), "w", encoding="utf-8").write(DICCIONARIO_TXT)
open(os.path.join(aux, "activar_actualizacion_diaria.bat"), "w", encoding="utf-8").write("@echo off\npython 99_AUXILIAR_SISTEMA\\actualizar_core_antigravity.py\npause\n")
open(os.path.join(aux, "activar_actualizacion_diaria_mac.command"), "w", encoding="utf-8").write("#!/bin/bash\ncd \"$(dirname \"$0\")/..\"\npython3 99_AUXILIAR_SISTEMA/actualizar_core_antigravity.py\necho \"Pulsa Enter para cerrar...\"\nread\n")
open(os.path.join(aux, "desactivar_gobernanza.bat"), "w", encoding="utf-8").write("@echo off\nif exist AGENTS.md ren AGENTS.md AGENTS.md.disabled\nif exist GEMINI.md ren GEMINI.md GEMINI.md.disabled\necho Gobernanza desactivada.\npause\n")

old_zip = os.path.join(PARENT, "02. WORKSPACE-ANTIGRAVITY-EMPRESA-PLANTILLA.zip")
if os.path.exists(old_zip):
    os.remove(old_zip)

zip_path = os.path.join(PARENT, "03. WORKSPACE-ANTIGRAVITY-EMPRESA-PLANTILLA.zip")
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for folder, _, files in os.walk(STAGE):
        for fn in files:
            full = os.path.join(folder, fn)
            rel = os.path.relpath(full, STAGE)
            zf.write(full, rel)

shutil.rmtree(STAGE)
shutil.rmtree(TMP_KIRO)
print("ZIP ORDENADO OK:", zip_path, os.path.getsize(zip_path), "bytes")
