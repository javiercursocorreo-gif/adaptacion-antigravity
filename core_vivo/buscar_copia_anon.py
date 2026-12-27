#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
buscar_copia_anon.py (100% LOCAL · CERO FUGA DE NOMBRES ORIGINALES)
Busca palabras clave dentro de 00_CAJA_FUERTE_PRIVADA/00_INDICE_LOCAL_SOLO_TUYO.txt
y devuelve ÚNICAMENTE el nombre ciego doc_anon_YYYYMMDD_XXXX.pdf (jamás el nombre real).

Uso:
  python3 buscar_copia_anon.py espalda
  python3 buscar_copia_anon.py medicos analitica
"""
import os
import sys
import unicodedata


def norm(s: str) -> str:
    nfkd = unicodedata.normalize("NFKD", s)
    return "".join(ch for ch in nfkd if not unicodedata.combining(ch)).lower()


def find_workspace_root(start: str) -> str:
    cur = os.path.abspath(start)
    for _ in range(6):
        if os.path.isdir(os.path.join(cur, "00_CAJA_FUERTE_PRIVADA")):
            return cur
        parent = os.path.dirname(cur)
        if parent == cur:
            break
        cur = parent
    return os.path.abspath(os.getcwd())


def main():
    terms = [norm(a.strip()) for a in sys.argv[1:] if a.strip()]
    if not terms:
        print("USO: python3 buscar_copia_anon.py <palabra1> [palabra2 ...]")
        sys.exit(1)

    root = find_workspace_root(os.getcwd())
    if not os.path.isdir(os.path.join(root, "00_CAJA_FUERTE_PRIVADA")):
        root = find_workspace_root(os.path.dirname(os.path.abspath(__file__)))

    vault = os.path.join(root, "00_CAJA_FUERTE_PRIVADA")
    idx_candidates = [
        os.path.join(vault, "00_INDICE_LOCAL_SOLO_TUYO.txt"),
        os.path.join(vault, "INDICE_LOCAL_SOLO_TUYO.txt"),
    ]
    idx_path = next((p for p in idx_candidates if os.path.isfile(p)), "")
    if not idx_path:
        print("SIN_INDICE | No existe 00_INDICE_LOCAL_SOLO_TUYO.txt en 00_CAJA_FUERTE_PRIVADA/.")
        sys.exit(2)

    out_candidates = [
        os.path.join(root, "00_CAJA_FUERTE_PRIVADA_COPIAS_ANONIMIZADAS"),
        os.path.join(root, "01_COPIAS_LIMPIAS"),
    ]
    out_dir = next((d for d in out_candidates if os.path.isdir(d)), out_candidates[0])

    matches = []
    scanned = 0
    with open(idx_path, "r", encoding="utf-8", errors="ignore") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#") or "<-->" not in line:
                continue
            anon_name, orig_rel = [p.strip() for p in line.split("<-->", 1)]
            orig_n = norm(orig_rel)
            if all(t in orig_n for t in terms):
                if anon_name.startswith("(") and "ESCANEADO" in anon_name:
                    scanned += 1
                else:
                    exists = os.path.isfile(os.path.join(out_dir, anon_name))
                    if exists:
                        matches.append(anon_name)

    if matches:
        folder_name = os.path.basename(out_dir)
        for m in matches:
            print(f"OK | {folder_name}/{m}")
        if scanned:
            print(f"AVISO | Coincidencias escaneadas sin texto: {scanned}")
    elif scanned:
        print(f"ESCANEADO_SIN_TEXTO | {scanned} coincidencia(s) sin capa de texto (requieren OCR local).")
    else:
        print("SIN_COINCIDENCIAS | Prueba a anonimizar primero los nuevos PDFs o usa otra palabra clave.")


if __name__ == "__main__":
    main()
