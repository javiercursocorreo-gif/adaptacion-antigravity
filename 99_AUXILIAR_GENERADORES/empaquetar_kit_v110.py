#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Empaqueta WORKSPACE-ANTIGRAVITY-EMPRESA-2026-12-26.zip (Core v1.10) LIMPIO Y ANONIMIZADO:
- Parte del ZIP 2026-12-23, pero sanea TODOS los nombres reales (SNEL, TPC, snell, sntc,
  9489-*, Matriz_requisitos_...SNEL, ADMS_調度人員使用手冊-*.docx, ADMS-MAND-DOC-*).
- Superpone core_vivo/ v1.10 (AGENTS.md, GEMINI.md, 00_METODOLOGIA_GAP.md, skills, version y fecha).
- Incorpora motor determinista v1.10 (validar_analisis_y_pruebas.py, generar_paso2_analisis_y_pruebas.py, JSONs).
- Verifica con un escaneo automático que quedan 0 nombres reales en los ficheros de texto del ZIP.
- Regenera PASO_2_ANALISIS_FUNCIONAL_Y_PRUEBAS.{html,md,csv,xlsx} en 01_EJEMPLO_REAL_COMPLETO/
  y copia el HTML al portal.
"""
import os
import re
import shutil
import subprocess
import sys
import zipfile

GEN_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(GEN_DIR)
CORE = os.path.join(ROOT, "core_vivo")
MOTOR_SRC = os.path.join(GEN_DIR, "motor_gap_v110")
OLD_ZIP = os.path.join(ROOT, "WORKSPACE-ANTIGRAVITY-EMPRESA-2026-12-23.zip")
NEW_ZIP = os.path.join(ROOT, "WORKSPACE-ANTIGRAVITY-EMPRESA-2026-12-26.zip")
STAGE = os.path.join(ROOT, ".tmp_stage_v110")

TEXT_EXTS = {".json", ".py", ".md", ".txt", ".html", ".htm", ".csv", ".yaml", ".yml"}

REPLACEMENTS = [
    ("[13.12.2-DMS-01_ENG] ADMS_調度人員使用手冊-01-DMS_ADMS-MAND-DOC-14-000_V4.1.docx", "Manual_DMS_01_Demo.docx"),
    ("[13.12.2-DMS-02_ENG] ADMS_調度人員使用手冊-02-DMS_ADMS-MAND-DOC-14-000_V4.1.docx", "Manual_DMS_02_Demo.docx"),
    ("[13.12.2-OMS_ENG] ADMS_調度人員使用手冊-OMS_ADMS-MAND-DOC-13-000_V5.1.docx", "Manual_OMS_Demo.docx"),
    ("[13.12.2-QGIS_ENG] ADMS_調度人員使用手冊-QGIS_ADMS-MAND-DOC-15-000-V3.docx", "Manual_QGIS_Demo.docx"),
    ("[13.12.2-SCADA_ENG] ADMS_調度人員使用手冊-SCADA_ADMS-MAND-DOC-04-000_V5.docx", "Manual_SCADA_Demo.docx"),
    ("[13.12.3-POWR_ENG] ADMS_現場人員使用手冊-POWR_ADMS-MAND-DOC-06-000-V7.docx", "Manual_Field_Demo.docx"),
    ("Matriz_requisitos_cliente_y_comparativa_SNEL - IA Training.xlsx", "Matriz_requisitos_cliente_demo.xlsx"),
    ("SNEL-TC-", "DEMO-TC-"),
    ("Formato Oficial TPC ADMS", "Formato Demo ADMS"),
    ("Formato TPC ADMS", "Formato Demo ADMS"),
    ("ADMS - SNEL", "ADMS - Cliente_Demo"),
    ("frente a SNEL", "frente a Cliente_Demo"),
    ("snell", "cliente_demo"),
    ("sntc", "proyecto_demo"),
    ("SNEL", "Cliente_Demo"),
    ("snel", "cliente_demo"),
    ("TPC", "Proyecto_Demo"),
]

FORBIDDEN_RE = re.compile(r"SNEL|sntc|snell|ADMS-MAND-DOC|\bTPC\b|9489-\d+", re.IGNORECASE)


def sanitize_text_files(base_dir):
    touched = 0
    for folder, _, files in os.walk(base_dir):
        for fn in files:
            ext = os.path.splitext(fn)[1].lower()
            if ext not in TEXT_EXTS:
                continue
            path = os.path.join(folder, fn)
            try:
                raw = open(path, "r", encoding="utf-8").read()
            except Exception:
                continue
            new = raw
            for old, rep in REPLACEMENTS:
                if old in new:
                    new = new.replace(old, rep)
            new = re.sub(r"\b9489-(\d+)\b", r"REF-TC-\1", new)
            if new != raw:
                open(path, "w", encoding="utf-8").write(new)
                touched += 1
    print(f"OK: {touched} ficheros de texto anonimizados en el staging.")


def audit_no_real_names(base_dir):
    hits = []
    for folder, _, files in os.walk(base_dir):
        for fn in files:
            ext = os.path.splitext(fn)[1].lower()
            if ext not in TEXT_EXTS:
                continue
            path = os.path.join(folder, fn)
            try:
                txt = open(path, "r", encoding="utf-8").read()
            except Exception:
                continue
            m = FORBIDDEN_RE.search(txt)
            if m:
                rel = os.path.relpath(path, base_dir)
                hits.append(f"{rel} -> '{m.group(0)}'")
    if hits:
        print("ERROR: Todavía quedan nombres reales sin anonimizar:")
        for h in hits:
            print("  *", h)
        sys.exit(1)
    print("OK: Auditoría limpia (0 nombres reales encontrados en ficheros de texto del ZIP).")


def main():
    if os.path.exists(STAGE):
        shutil.rmtree(STAGE)
    os.makedirs(STAGE, exist_ok=True)

    # 1. Base desde el ZIP anterior
    if not os.path.exists(OLD_ZIP):
        print(f"ERROR: No se encuentra {OLD_ZIP}")
        sys.exit(1)
    with zipfile.ZipFile(OLD_ZIP, "r") as zf:
        zf.extractall(STAGE)

    # 2. Superponer core_vivo/ v1.10
    for rel in (
        "AGENTS.md",
        "GEMINI.md",
        "00_METODOLOGIA_GAP.md",
        "00_FECHA_ULTIMA_ACTUALIZACION.txt",
        ".agents/skills/analista-gap/SKILL.md",
    ):
        src = os.path.join(CORE, rel)
        dst = os.path.join(STAGE, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)

    aux_ver = os.path.join(STAGE, "99_AUXILIAR_SISTEMA", "VERSION_CORE_ANTIGRAVITY.txt")
    os.makedirs(os.path.dirname(aux_ver), exist_ok=True)
    shutil.copy2(os.path.join(CORE, "VERSION_CORE_ANTIGRAVITY.txt"), aux_ver)

    # 3. Incorporar motor determinista v1.10
    motor_dst = os.path.join(STAGE, "99_AUXILIAR_SISTEMA", "motor_gap")
    os.makedirs(motor_dst, exist_ok=True)
    for fn in (
        "validar_analisis_y_pruebas.py",
        "generar_paso2_analisis_y_pruebas.py",
        "analisis_funcional_nuevos.json",
        "plan_pruebas_exhaustivo.json",
    ):
        shutil.copy2(os.path.join(MOTOR_SRC, fn), os.path.join(motor_dst, fn))

    # 4. Anonimizar TODO el staging antes de validar y generar
    sanitize_text_files(STAGE)

    # 5. Validar y generar entregables deterministas ya anonimizados
    print("=== Ejecutando validación determinista (0 errores requeridos) ===")
    subprocess.run(
        [sys.executable, os.path.join(motor_dst, "validar_analisis_y_pruebas.py")],
        check=True,
    )

    ej_out = os.path.join(STAGE, "01_EJEMPLO_REAL_COMPLETO")
    os.makedirs(ej_out, exist_ok=True)
    # Retirar los binarios antiguos heredados del ejemplo sin anonimizar
    for old_bin in ("PASO_1_RESULTADO_GAP_ADMS.xlsx", "PASO_2_DISENO_FUNCIONAL_Y_TEST_CASES.pdf"):
        p_old = os.path.join(ej_out, old_bin)
        if os.path.exists(p_old):
            os.remove(p_old)

    subprocess.run(
        [
            sys.executable,
            os.path.join(motor_dst, "generar_paso2_analisis_y_pruebas.py"),
            "--out",
            ej_out,
        ],
        check=True,
    )

    # 6. Auditoría final: 0 nombres reales en todo el ZIP de texto
    audit_no_real_names(STAGE)

    # 7. Copiar vista previa HTML limpia al portal
    preview_src = os.path.join(ej_out, "PASO_2_ANALISIS_FUNCIONAL_Y_PRUEBAS.html")
    preview_dst = os.path.join(ROOT, "PASO_2_ANALISIS_FUNCIONAL_Y_PRUEBAS.html")
    shutil.copy2(preview_src, preview_dst)

    # 8. Empaquetar ZIP determinista (ordenado)
    tmp_zip = NEW_ZIP + ".tmp"
    files_to_add = []
    for folder, _, files in os.walk(STAGE):
        for fn in files:
            full = os.path.join(folder, fn)
            rel = os.path.relpath(full, STAGE)
            files_to_add.append((rel, full))
    files_to_add.sort(key=lambda x: x[0])

    with zipfile.ZipFile(tmp_zip, "w", zipfile.ZIP_DEFLATED) as zf:
        for rel, full in files_to_add:
            zf.write(full, rel)

    os.replace(tmp_zip, NEW_ZIP)
    shutil.rmtree(STAGE)
    print(f"OK: {os.path.basename(NEW_ZIP)} generado LIMPIO ({os.path.getsize(NEW_ZIP)} bytes, {len(files_to_add)} archivos).")
    print(f"OK: Vista previa portal actualizada: {os.path.basename(preview_dst)} ({os.path.getsize(preview_dst)} bytes).")


if __name__ == "__main__":
    main()
