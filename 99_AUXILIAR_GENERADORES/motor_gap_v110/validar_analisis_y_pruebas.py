#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Validador 100% determinista del ciclo:
  veredictos_gap.json -> analisis_funcional_nuevos.json -> plan_pruebas_exhaustivo.json

Garantías (solo librería estándar de Python, cero instalaciones):
1. Extrae exactamente los requisitos nuevos (status in {"Parcialmente Cubierto", "No Cubierto"}).
2. Verifica cobertura 100% en Analisis Funcional (AF-XXX): sin faltantes ni IDs huérfanos/inventados.
3. Verifica todos los campos obligatorios de cada AF.
4. Verifica cobertura exhaustiva en Plan de Pruebas (TC-XXX-YY):
   - Todo AF y todo Req nuevo tiene casos asociados.
   - Al menos 1 caso por cada categoría obligatoria: Positivo, Negativo, Limite, Regresion.
   - Coherencia cruzada exacta id_af <-> req_id.
5. Calcula huella SHA-256 determinista de las 3 entradas para auditoría reproducible.
"""
import argparse
import hashlib
import json
import os
import re
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_VER = os.path.join(SCRIPT_DIR, "veredictos_gap.json")
DEFAULT_AF = os.path.join(SCRIPT_DIR, "analisis_funcional_nuevos.json")
DEFAULT_TC = os.path.join(SCRIPT_DIR, "plan_pruebas_exhaustivo.json")

NEW_REQ_STATUSES = {"Parcialmente Cubierto", "No Cubierto"}
REQUIRED_TC_CATEGORIES = ("Positivo", "Negativo", "Limite", "Regresion")
VALID_TC_CATEGORIES = set(REQUIRED_TC_CATEGORIES) | {"Integracion"}
VALID_PRIORITIES = {"Alta", "Media", "Baja"}
AF_ID_RE = re.compile(r"^AF-\d{3}$")
TC_ID_RE = re.compile(r"^TC-\d{3}-\d{2}$")

REQUIRED_AF_STR = (
    "id_af", "req_id", "modulo", "tipo_cambio", "actor_rol",
    "precondiciones", "entradas", "salidas", "impacto_datos", "fuente_respaldo",
)
REQUIRED_AF_LIST = ("reglas_negocio", "flujo_principal", "excepciones", "criterios_aceptacion")

REQUIRED_TC_STR = (
    "id_tc", "req_id", "id_af", "categoria", "prioridad",
    "titulo", "precondicion", "datos_entrada", "resultado_esperado",
    "evidencia_requerida", "estado_ejecucion",
)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def load_new_reqs(ver_path):
    raw = load_json(ver_path)
    items = list(raw.values()) if isinstance(raw, dict) else list(raw)
    new_reqs = {}
    for item in items:
        if not isinstance(item, dict) or "id" not in item:
            continue
        status = str(item.get("status", "")).strip()
        if status in NEW_REQ_STATUSES:
            new_reqs[str(item["id"]).strip()] = item
    return new_reqs


def validate(ver_path, af_path, tc_path):
    errors = []
    for p, label in ((ver_path, "veredictos_gap.json"), (af_path, "analisis_funcional_nuevos.json"), (tc_path, "plan_pruebas_exhaustivo.json")):
        if not os.path.exists(p) or os.path.getsize(p) == 0:
            errors.append(f"Falta o está vacío {label}: {p}")
    if errors:
        return False, errors, {}

    new_reqs = load_new_reqs(ver_path)
    af_list = load_json(af_path)
    tc_list = load_json(tc_path)

    if not isinstance(af_list, list):
        errors.append("analisis_funcional_nuevos.json debe ser una lista JSON.")
        return False, errors, {}
    if not isinstance(tc_list, list):
        errors.append("plan_pruebas_exhaustivo.json debe ser una lista JSON.")
        return False, errors, {}

    # 1. Validar Análisis Funcional
    af_by_id = {}
    af_by_req = {}
    for idx, af in enumerate(af_list, 1):
        if not isinstance(af, dict):
            errors.append(f"AF #{idx}: debe ser un objeto JSON.")
            continue
        id_af = str(af.get("id_af", "")).strip()
        req_id = str(af.get("req_id", "")).strip()
        if not AF_ID_RE.match(id_af):
            errors.append(f"AF #{idx}: id_af inválido '{id_af}' (formato obligatorio: AF-XXX).")
        if id_af in af_by_id:
            errors.append(f"[{id_af}] id_af duplicado en analisis_funcional_nuevos.json.")
        af_by_id[id_af] = af
        if req_id not in new_reqs:
            errors.append(f"[{id_af}] req_id '{req_id}' NO es un requisito nuevo (Parcial/No Cubierto) en veredictos_gap.json.")
        if req_id in af_by_req:
            errors.append(f"[{id_af}] req_id '{req_id}' duplicado (ya cubierto por {af_by_req[req_id]}).")
        af_by_req[req_id] = id_af

        for field in REQUIRED_AF_STR:
            val = str(af.get(field, "")).strip()
            if len(val) < 3:
                errors.append(f"[{id_af}] Campo obligatorio vacío o muy corto: '{field}'.")
        for field in REQUIRED_AF_LIST:
            val = af.get(field)
            if not isinstance(val, list) or len(val) == 0 or not all(isinstance(x, str) and x.strip() for x in val):
                errors.append(f"[{id_af}] Lista obligatoria vacía o inválida: '{field}'.")

    for req_id in sorted(new_reqs.keys()):
        if req_id not in af_by_req:
            errors.append(f"[{req_id}] Requisito nuevo SIN análisis funcional en analisis_funcional_nuevos.json.")

    # 2. Validar Plan de Pruebas Exhaustivo
    tc_ids_seen = set()
    cats_by_req = {rid: set() for rid in new_reqs}
    cat_counts = {c: 0 for c in sorted(VALID_TC_CATEGORIES)}
    prio_counts = {p: 0 for p in sorted(VALID_PRIORITIES)}

    for idx, tc in enumerate(tc_list, 1):
        if not isinstance(tc, dict):
            errors.append(f"TC #{idx}: debe ser un objeto JSON.")
            continue
        id_tc = str(tc.get("id_tc", "")).strip()
        req_id = str(tc.get("req_id", "")).strip()
        id_af = str(tc.get("id_af", "")).strip()
        cat = str(tc.get("categoria", "")).strip()
        prio = str(tc.get("prioridad", "")).strip()

        if not TC_ID_RE.match(id_tc):
            errors.append(f"TC #{idx}: id_tc inválido '{id_tc}' (formato obligatorio: TC-XXX-YY).")
        if id_tc in tc_ids_seen:
            errors.append(f"[{id_tc}] id_tc duplicado en plan_pruebas_exhaustivo.json.")
        tc_ids_seen.add(id_tc)

        if req_id not in new_reqs:
            errors.append(f"[{id_tc}] req_id '{req_id}' NO existe entre los requisitos nuevos de veredictos_gap.json.")
        if id_af not in af_by_id:
            errors.append(f"[{id_tc}] id_af '{id_af}' NO existe en analisis_funcional_nuevos.json.")
        elif str(af_by_id[id_af].get("req_id", "")).strip() != req_id:
            errors.append(f"[{id_tc}] Desajuste de trazabilidad: id_af '{id_af}' pertenece a '{af_by_id[id_af].get('req_id')}', no a '{req_id}'.")

        if cat not in VALID_TC_CATEGORIES:
            errors.append(f"[{id_tc}] Categoría inválida '{cat}'. Permitidas: {sorted(VALID_TC_CATEGORIES)}.")
        else:
            cat_counts[cat] += 1
            if req_id in cats_by_req:
                cats_by_req[req_id].add(cat)

        if prio not in VALID_PRIORITIES:
            errors.append(f"[{id_tc}] Prioridad inválida '{prio}'. Permitidas: {sorted(VALID_PRIORITIES)}.")
        else:
            prio_counts[prio] += 1

        for field in REQUIRED_TC_STR:
            val = str(tc.get(field, "")).strip()
            if len(val) < 3:
                errors.append(f"[{id_tc}] Campo obligatorio vacío o muy corto: '{field}'.")
        pasos = tc.get("pasos")
        if not isinstance(pasos, list) or len(pasos) == 0 or not all(isinstance(x, str) and x.strip() for x in pasos):
            errors.append(f"[{id_tc}] Lista obligatoria 'pasos' vacía o inválida.")

    for req_id in sorted(new_reqs.keys()):
        missing_cats = [c for c in REQUIRED_TC_CATEGORIES if c not in cats_by_req[req_id]]
        if missing_cats:
            errors.append(f"[{req_id}] Cobertura de pruebas INCOMPLETA. Faltan categorías obligatorias: {', '.join(missing_cats)}.")

    total_new = len(new_reqs)
    covered_af = sum(1 for r in new_reqs if r in af_by_req)
    exhaustive_reqs = sum(1 for r in new_reqs if all(c in cats_by_req[r] for c in REQUIRED_TC_CATEGORIES))
    summary = {
        "requisitos_nuevos": total_new,
        "analisis_funcional_total": len(af_list),
        "cobertura_af_pct": round((covered_af / total_new * 100.0), 1) if total_new else 0.0,
        "casos_prueba_total": len(tc_list),
        "requisitos_exhaustivos": exhaustive_reqs,
        "cobertura_pruebas_pct": round((exhaustive_reqs / total_new * 100.0), 1) if total_new else 0.0,
        "por_categoria": cat_counts,
        "por_prioridad": prio_counts,
        "sha256_veredictos": sha256_file(ver_path),
        "sha256_analisis": sha256_file(af_path),
        "sha256_pruebas": sha256_file(tc_path),
    }
    return len(errors) == 0, errors, summary


def main():
    parser = argparse.ArgumentParser(description="Validador determinista de Análisis Funcional y Plan de Pruebas Exhaustivo.")
    parser.add_argument("--ver", default=DEFAULT_VER, help="Ruta a veredictos_gap.json.")
    parser.add_argument("--af", default=DEFAULT_AF, help="Ruta a analisis_funcional_nuevos.json.")
    parser.add_argument("--tc", default=DEFAULT_TC, help="Ruta a plan_pruebas_exhaustivo.json.")
    args = parser.parse_args()

    ok, errors, summary = validate(args.ver, args.af, args.tc)
    if summary:
        print("=== RESUMEN DETERMINISTA ===")
        print(f"Requisitos nuevos (Parcial/No Cubierto): {summary['requisitos_nuevos']}")
        print(f"Análisis Funcional (AF): {summary['analisis_funcional_total']} ({summary['cobertura_af_pct']}%)")
        print(f"Casos de Prueba (TC): {summary['casos_prueba_total']} | Exhaustivos: {summary['requisitos_exhaustivos']}/{summary['requisitos_nuevos']} ({summary['cobertura_pruebas_pct']}%)")
        print(f"Por categoría: {summary['por_categoria']}")
        print(f"Por prioridad: {summary['por_prioridad']}")
        print(f"SHA-256 veredictos: {summary['sha256_veredictos'][:16]}...")
        print(f"SHA-256 analisis:   {summary['sha256_analisis'][:16]}...")
        print(f"SHA-256 pruebas:    {summary['sha256_pruebas'][:16]}...")

    if not ok:
        print(f"\nERROR: Se encontraron {len(errors)} errores de validación:")
        for e in errors[:30]:
            print("  *", e)
        sys.exit(1)

    print("\nOK: Validación determinista superada (0 errores, trazabilidad 100%).")
    sys.exit(0)


if __name__ == "__main__":
    main()
