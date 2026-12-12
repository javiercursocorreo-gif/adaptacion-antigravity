#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Construye core_vivo/ y WORKSPACE-ANTIGRAVITY-EMPRESA-2026-12-12.zip con 01_EJEMPLO primero y 04_COMANDOS separado."""
import glob
import os
import shutil
import zipfile
from datetime import date

BASE = os.path.dirname(os.path.abspath(__file__))
PARENT = os.path.dirname(BASE) if os.path.basename(BASE) == "99_AUXILIAR_GENERADORES" else BASE
CORE = os.path.join(PARENT, "core_vivo")
STAGE = os.path.join(PARENT, ".tmp_stage_zip")
KIRO_ZIP = os.path.join(os.path.dirname(PARENT), "00. ADAPTACION_EMPRESA_KIRO", "02. WORKSPACE-KIRO-GITLAB-PLANTILLA.zip")

FECHA_TAG = "2026-12-12"

if os.path.exists(STAGE):
    shutil.rmtree(STAGE)
os.makedirs(STAGE, exist_ok=True)

TMP_KIRO = os.path.join(PARENT, ".tmp_kiro_extract")
if os.path.exists(TMP_KIRO):
    shutil.rmtree(TMP_KIRO)
with zipfile.ZipFile(KIRO_ZIP, "r") as zf:
    zf.extractall(TMP_KIRO)

METODOLOGIA_MD = """# 00. METODOLOGÍA DE ANÁLISIS GAP (EDITABLE POR EL CONSULTOR)

> **Cómo cambiar esta metodología:** No necesitas tocar ningún código Python.
> Si quieres cambiar cualquier regla, columna del Excel o criterio, pídeselo en lenguaje normal a Antigravity en el chat (por ejemplo: *"Modifica 00_METODOLOGIA_GAP.md para añadir una columna de Esfuerzo en horas"*). Antigravity actualizará este fichero y todos los análisis futuros seguirán tu nueva metodología.

## 1. Entradas y Salidas
- **Entrada:** Documentos de requisitos del cliente y análisis vigentes en `02_FUENTES_DATOS/`.
- **Salida:** Matriz Excel final con fórmulas reales en `03_INFORMES_SALIDA/`.

## 2. Criterios de Evaluación (Editables)
- **CUBIERTO:** El análisis vigente responde al 100 % al requisito con cita literal comprobable.
- **PARCIAL:** Cubre una parte del requisito y requiere adaptación o configuración adicional.
- **NO CUBIERTO:** No existe soporte en el producto actual; requiere desarrollo nuevo.
- **Regla de rigor:** Prohibido inventar cifras o porcentajes. Cada fila debe citar archivo, sección y fragmento literal del documento.

## 3. Estructura del Excel de Salida (Editable)
- Hoja de Resumen Ejecutivo con totales calculados por fórmulas reales (`SUM`, `COUNTIF`).
- Hoja de Detalle con columnas: `ID Requisito`, `Descripción`, `Estado (CUBIERTO/PARCIAL/NO CUBIERTO)`, `Documento y Sección de Respaldo`, `Cita del Texto`, `Observaciones / Gap`.

## 4. Proceso Automático que Ejecuta Antigravity
1. Busca en local en tu ordenador los párrafos relevantes de `02_FUENTES_DATOS/` (sin copiar documentos enteros al chat).
2. Evalúa cada requisito aplicando los criterios del apartado 2.
3. Comprueba automáticamente que no falta ningún requisito ni hay cifras incoherentes.
4. Genera el Excel final con fórmulas en `03_INFORMES_SALIDA/` usando el motor común de `99_AUXILIAR_SISTEMA/motor_gap/`.
5. Verifica que el archivo generado no está vacío ni dañado.

## 5. Segundas Vueltas y Nuevos Proyectos (Editable)
- **Mismo proyecto (Vuelta 2 / Lote nuevo):** Pide primero a Antigravity que cree la subcarpeta (`Lote_02/`) dentro de `02_FUENTES_DATOS/` y la registre en `99_AUXILIAR_SISTEMA/INDICE_PROYECTO.yaml`. Después deposita los nuevos documentos y pide generar la nueva versión fechada (`v2`) en `03_INFORMES_SALIDA/` sin sobrescribir `v1`.
- **Nuevo proyecto / cliente distinto:** Pide primero a Antigravity que cree la subcarpeta (`Proyecto_Cliente_B/`) dentro de `02_FUENTES_DATOS/` y la registre como nuevo proyecto en `INDICE_PROYECTO.yaml` para no mezclar nunca fuentes ni peticiones de clientes distintos.
"""

AGENTS_MD = """# REGLAS DE GOBERNANZA PARA CONSULTORÍA SENIOR (ANTIGRAVITY & GITLAB)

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
"""

SKILLS = {
    "analista-gap": """---
name: analista-gap
description: Analiza requisitos de cliente frente a análisis funcionales vigentes de forma determinista y sin inventar cifras.
---
# Skill: Analista GAP Determinista
1. Lee y obedece siempre `00_METODOLOGIA_GAP.md` como documento maestro de metodología (criterios, columnas, segundas vueltas).
2. Lee los documentos de `02_FUENTES_DATOS/` usando scripts Python locales y adapta el motor común de `99_AUXILIAR_SISTEMA/motor_gap/`.
3. Todo veredicto debe citar archivo, sección y fragmento literal comprobable.
4. Genera la salida consolidada en `03_INFORMES_SALIDA/` usando fórmulas Excel reales (`SUM`, `COUNTIF`).
""",
    "gobernanza": """---
name: gobernanza
description: Aplica las reglas de privacidad, Solo Borradores, 4 D y validación de entregables en consultoría.
---
# Skill: Gobernanza Corporativa Antigravity
1. Verifica que `02_FUENTES_DATOS/` y `03_INFORMES_SALIDA/` están excluidos en `.gitignore`.
2. Todo entregable nuevo se guarda primero en `03_INFORMES_SALIDA/`.
3. Aplica las 4 D: cero duplicación, cero deriva de alcance, cero relleno, cero datos inventados.
""",
    "verifica": """---
name: verifica
description: Audita afirmaciones factuales, porcentajes, cifras y compatibilidades antes de entregar un informe.
---
# Skill: Verificación Factual
1. Contrasta cada cifra, porcentaje, nombre de requisito o fecha contra las fuentes locales.
2. Marca explícitamente como `[PENDIENTE DE VERIFICAR]` cualquier dato sin respaldo directo en el documento.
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

VERSION_TXT = f"v1.5-empresa|{FECHA_TAG}|Ejemplo Primero + ZIP con Fecha + Lenguaje Claro\n"

ACTUALIZADOR_PY = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Actualiza AGENTS.md, GEMINI.md y .agents/skills/ sin tocar tus documentos ni informes."""
import argparse, os, urllib.request

BASE_URL = "https://javiercursocorreo-gif.github.io/adaptacion-antigravity/core_vivo"
THIS_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(THIS_DIR) if os.path.basename(THIS_DIR) in ("04_COMANDOS", "99_AUXILIAR_SISTEMA") else THIS_DIR
AUX_DIR = os.path.join(BASE_DIR, "99_AUXILIAR_SISTEMA")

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
    os.makedirs(AUX_DIR, exist_ok=True)
    ver_file = os.path.join(AUX_DIR, "VERSION_CORE_ANTIGRAVITY.txt")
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
"""Comprueba que los informes generados (PDF, HTML, JSON, XLSX) no esten vacios ni danados."""
import json, os, sys

def main():
    rutas = sys.argv[1:]
    if not rutas:
        print("Uso: python3 04_COMANDOS/validar_entrega_antigravity.py <archivo1> ...")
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
    print(f"OK: Validacion superada ({len(rutas)} archivos).")

if __name__ == "__main__":
    main()
'''

ANONIMIZADOR_PY = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Anonimizador 100% local (sin internet ni tocar originales).
Lee 02_FUENTES_DATOS/ y genera copias anonimizadas en 02_FUENTES_DATOS/03_ANONIMIZADOS/
usando las sustituciones de 04_COMANDOS/diccionario_anonimizar.txt.
"""
import os, re, zipfile

THIS_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(THIS_DIR) if os.path.basename(THIS_DIR) in ("04_COMANDOS", "99_AUXILIAR_SISTEMA") else THIS_DIR
FUENTES = os.path.join(BASE_DIR, "02_FUENTES_DATOS")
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
        print("Anade tus sustituciones en 04_COMANDOS/diccionario_anonimizar.txt (ej: EmpresaReal=Cliente_A)")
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
    print(f"OK: {total} documentos anonimizados en local en 02_FUENTES_DATOS/03_ANONIMIZADOS/")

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

GITIGNORE_SAFE = """# BLINDAJE DE CONFIDENCIALIDAD (NUNCA SUBIR DATOS DE CLIENTE A GIT REMOTO)
02_FUENTES_DATOS/
03_INFORMES_SALIDA/
*.docx
*.xlsx
*.pdf
!01_EJEMPLO_REAL_COMPLETO/*.xlsx
!01_EJEMPLO_REAL_COMPLETO/*.pdf
.DS_Store
__pycache__/
*.pyc
"""

if os.path.exists(CORE):
    shutil.rmtree(CORE)
os.makedirs(CORE, exist_ok=True)
for root_dir in [CORE, STAGE]:
    open(os.path.join(root_dir, "AGENTS.md"), "w", encoding="utf-8").write(AGENTS_MD)
    open(os.path.join(root_dir, "GEMINI.md"), "w", encoding="utf-8").write(AGENTS_MD)
    for sk_name, sk_body in SKILLS.items():
        sk_dir = os.path.join(root_dir, ".agents", "skills", sk_name)
        os.makedirs(sk_dir, exist_ok=True)
        open(os.path.join(sk_dir, "SKILL.md"), "w", encoding="utf-8").write(sk_body)

open(os.path.join(CORE, "VERSION_CORE_ANTIGRAVITY.txt"), "w", encoding="utf-8").write(VERSION_TXT)
open(os.path.join(CORE, "actualizar_core_antigravity.py"), "w", encoding="utf-8").write(ACTUALIZADOR_PY)
open(os.path.join(STAGE, "00_METODOLOGIA_GAP.md"), "w", encoding="utf-8").write(METODOLOGIA_MD)
open(os.path.join(STAGE, ".gitignore"), "w", encoding="utf-8").write(GITIGNORE_SAFE)

# 01_EJEMPLO_REAL_COMPLETO (SOLO resultados finales, cero scripts tecnicos)
ej_res = os.path.join(STAGE, "01_EJEMPLO_REAL_COMPLETO")
os.makedirs(ej_res, exist_ok=True)
ej_src = os.path.join(TMP_KIRO, "ejemplo_comparativa_requisitos")
shutil.copy2(os.path.join(ej_src, "LEEME_EJEMPLO_GAP.txt"), os.path.join(ej_res, "00_LEEME_EJEMPLO_GAP.txt"))
shutil.copy2(os.path.join(ej_src, "RESULTADO_ANTIGRAVITY_GAP_ADMS.xlsx"), os.path.join(ej_res, "PASO_1_RESULTADO_GAP_ADMS.xlsx"))
shutil.copy2(os.path.join(ej_src, "PASO_2_DISENO_FUNCIONAL_Y_TEST_CASES.pdf"), os.path.join(ej_res, "PASO_2_DISENO_FUNCIONAL_Y_TEST_CASES.pdf"))
shutil.copy2(os.path.join(ej_src, "PASO_3_PROTOTIPO_OMS_CALL_CENTER.html"), os.path.join(ej_res, "PASO_3_PROTOTIPO_OMS_CALL_CENTER.html"))

# 02_FUENTES_DATOS
f1 = os.path.join(STAGE, "02_FUENTES_DATOS", "01_REQUISITOS_CLIENTE")
f2 = os.path.join(STAGE, "02_FUENTES_DATOS", "02_ANALISIS_PRODUCTO")
os.makedirs(f1, exist_ok=True)
os.makedirs(f2, exist_ok=True)
open(os.path.join(f1, "PON_AQUI_REQUISITOS_CLIENTE.txt"), "w", encoding="utf-8").write("Copia aqui los documentos (.docx, .xlsx, .pdf) con los requisitos del cliente.\n")
open(os.path.join(f2, "PON_AQUI_ANALISIS_VIGENTES.txt"), "w", encoding="utf-8").write("Copia aqui los analisis funcionales vigentes de tu producto.\n")

# 03_INFORMES_SALIDA
inf = os.path.join(STAGE, "03_INFORMES_SALIDA")
os.makedirs(inf, exist_ok=True)
open(os.path.join(inf, "AQUI_SALEN_LOS_INFORMES.txt"), "w", encoding="utf-8").write("Aqui se guardaran automaticamente tus Excel, PDF y prototipos generados.\n")

# 04_COMANDOS
cmd_dir = os.path.join(STAGE, "04_COMANDOS")
os.makedirs(cmd_dir, exist_ok=True)
open(os.path.join(cmd_dir, "anonimizar_documentos.py"), "w", encoding="utf-8").write(ANONIMIZADOR_PY)
open(os.path.join(cmd_dir, "diccionario_anonimizar.txt"), "w", encoding="utf-8").write(DICCIONARIO_TXT)
open(os.path.join(cmd_dir, "actualizar_core_antigravity.py"), "w", encoding="utf-8").write(ACTUALIZADOR_PY)
open(os.path.join(cmd_dir, "validar_entrega_antigravity.py"), "w", encoding="utf-8").write(VALIDADOR_PY)
open(os.path.join(cmd_dir, "activar_actualizacion_diaria.bat"), "w", encoding="utf-8").write("@echo off\npython 04_COMANDOS\\actualizar_core_antigravity.py\npause\n")
open(os.path.join(cmd_dir, "activar_actualizacion_diaria_mac.command"), "w", encoding="utf-8").write("#!/bin/bash\ncd \"$(dirname \"$0\")/..\"\npython3 04_COMANDOS/actualizar_core_antigravity.py\necho \"Pulsa Enter para cerrar...\"\nread\n")
open(os.path.join(cmd_dir, "desactivar_gobernanza.bat"), "w", encoding="utf-8").write("@echo off\nif exist AGENTS.md ren AGENTS.md AGENTS.md.disabled\nif exist GEMINI.md ren GEMINI.md GEMINI.md.disabled\necho Gobernanza desactivada.\npause\n")

# 99_AUXILIAR_SISTEMA (motor GAP comun a todos los proyectos + ficheros internos)
aux = os.path.join(STAGE, "99_AUXILIAR_SISTEMA")
motor_gap = os.path.join(aux, "motor_gap")
os.makedirs(motor_gap, exist_ok=True)
for fn in ["generar_evidencias_adms.py", "validar_veredictos_gap.py", "generar_paso1_excel.py", "generar_paso2_pdf_docx.py", "veredictos_gap.json"]:
    shutil.copy2(os.path.join(ej_src, fn), os.path.join(motor_gap, fn))
for fn in ["INDICE_PROYECTO.yaml", "estado_tareas.json", "plantilla_matriz_gap_funcional.csv", ".gitlab-ci.yml"]:
    shutil.copy2(os.path.join(TMP_KIRO, fn), os.path.join(aux, fn))
open(os.path.join(aux, "VERSION_CORE_ANTIGRAVITY.txt"), "w", encoding="utf-8").write(VERSION_TXT)
shutil.copytree(os.path.join(TMP_KIRO, ".vscode"), os.path.join(STAGE, ".vscode"), dirs_exist_ok=True)

# Eliminar ZIPs antiguos
for old in glob.glob(os.path.join(PARENT, "*WORKSPACE-ANTIGRAVITY-EMPRESA*.zip")):
    os.remove(old)

zip_path = os.path.join(PARENT, f"WORKSPACE-ANTIGRAVITY-EMPRESA-{FECHA_TAG}.zip")
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for folder, _, files in os.walk(STAGE):
        for fn in files:
            full = os.path.join(folder, fn)
            rel = os.path.relpath(full, STAGE)
            zf.write(full, rel)

shutil.rmtree(STAGE)
shutil.rmtree(TMP_KIRO)
print("ZIP FECHADO OK:", zip_path, os.path.getsize(zip_path), "bytes")
