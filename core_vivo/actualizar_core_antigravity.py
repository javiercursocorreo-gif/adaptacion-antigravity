#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Actualiza AGENTS.md, GEMINI.md y .agents/skills/ sin tocar tus documentos ni informes."""
import argparse, os, urllib.request

BASE_URL = "https://javiercursocorreo-gif.github.io/adaptacion-antigravity/core_vivo"
THIS_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(THIS_DIR) if os.path.basename(THIS_DIR) in ("04_COMANDOS", "99_AUXILIAR_SISTEMA") else THIS_DIR
AUX_DIR = os.path.join(BASE_DIR, "99_AUXILIAR_SISTEMA")

ARCHIVOS_CORE = [
    "00_FECHA_ULTIMA_ACTUALIZACION.txt",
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
        f.write(remota + "\n")
    print("[LISTO] Core actualizado sin tocar tus datos ni informes.")

if __name__ == "__main__":
    main()
