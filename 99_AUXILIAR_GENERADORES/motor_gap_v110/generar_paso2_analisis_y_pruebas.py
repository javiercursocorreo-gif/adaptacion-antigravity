#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador determinista del entregable:
  Paso 2/3 — Análisis Funcional de Requisitos Nuevos + Plan de Pruebas Funcionales Exhaustivo

Salida determinista (mismas entradas -> mismo contenido y mismo hash lógico):
  - PASO_2_ANALISIS_FUNCIONAL_Y_PRUEBAS.html (interactivo, autónomo, con filtros y trazabilidad)
  - PASO_2_ANALISIS_FUNCIONAL_Y_PRUEBAS.md   (listo para GitLab / Jira / Wiki)
  - PASO_2_ANALISIS_FUNCIONAL_Y_PRUEBAS.csv  (matriz plana trazable)
  - PASO_2_ANALISIS_FUNCIONAL_Y_PRUEBAS.xlsx (4 pestañas con fórmulas reales si openpyxl está instalado)
"""
import argparse
import csv
import html
import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

import validar_analisis_y_pruebas as val

DEFAULT_VER = os.path.join(SCRIPT_DIR, "veredictos_gap.json")
DEFAULT_AF = os.path.join(SCRIPT_DIR, "analisis_funcional_nuevos.json")
DEFAULT_TC = os.path.join(SCRIPT_DIR, "plan_pruebas_exhaustivo.json")
BASE_NAME = "PASO_2_ANALISIS_FUNCIONAL_Y_PRUEBAS"


def load_sorted(ver_path, af_path, tc_path):
    new_reqs = val.load_new_reqs(ver_path)
    af_list = sorted(val.load_json(af_path), key=lambda x: (x["req_id"], x["id_af"]))
    tc_list = sorted(val.load_json(tc_path), key=lambda x: (x["req_id"], x["id_af"], x["id_tc"]))
    return new_reqs, af_list, tc_list


def write_csv(out_path, new_reqs, af_list, tc_list):
    af_map = {a["id_af"]: a for a in af_list}
    with open(out_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow([
            "Req_ID", "Estado_GAP", "ID_AF", "Modulo", "Tipo_Cambio",
            "ID_TC", "Categoria", "Prioridad", "Titulo_Prueba",
            "Precondicion", "Datos_Entrada", "Pasos", "Resultado_Esperado",
            "Evidencia_Requerida", "Estado_Ejecucion",
        ])
        for tc in tc_list:
            af = af_map[tc["id_af"]]
            req = new_reqs[tc["req_id"]]
            w.writerow([
                tc["req_id"],
                req.get("status", ""),
                tc["id_af"],
                af["modulo"],
                af["tipo_cambio"],
                tc["id_tc"],
                tc["categoria"],
                tc["prioridad"],
                tc["titulo"],
                tc["precondicion"],
                tc["datos_entrada"],
                " | ".join(f"{i+1}. {p}" for i, p in enumerate(tc["pasos"])),
                tc["resultado_esperado"],
                tc["evidencia_requerida"],
                tc["estado_ejecucion"],
            ])


def write_md(out_path, summary, new_reqs, af_list, tc_list):
    lines = [
        "# Análisis Funcional y Plan de Pruebas Funcionales Exhaustivo (Determinista)",
        "",
        "## 1. Resumen y Huellas de Auditoría (SHA-256)",
        f"- **Requisitos nuevos (Parcial / No Cubierto):** {summary['requisitos_nuevos']}",
        f"- **Especificaciones funcionales (AF):** {summary['analisis_funcional_total']} ({summary['cobertura_af_pct']}% cobertura)",
        f"- **Casos de prueba (TC):** {summary['casos_prueba_total']} ({summary['requisitos_exhaustivos']}/{summary['requisitos_nuevos']} requisitos con las 4 categorías obligatorias)",
        f"- **Distribución por categoría:** Positivo={summary['por_categoria'].get('Positivo',0)}, Negativo={summary['por_categoria'].get('Negativo',0)}, Limite={summary['por_categoria'].get('Limite',0)}, Regresion={summary['por_categoria'].get('Regresion',0)}, Integracion={summary['por_categoria'].get('Integracion',0)}",
        f"- **SHA-256 `veredictos_gap.json`:** `{summary['sha256_veredictos']}`",
        f"- **SHA-256 `analisis_funcional_nuevos.json`:** `{summary['sha256_analisis']}`",
        f"- **SHA-256 `plan_pruebas_exhaustivo.json`:** `{summary['sha256_pruebas']}`",
        "",
        "## 2. Análisis Funcional de Requisitos Nuevos",
        "",
    ]
    for af in af_list:
        req = new_reqs[af["req_id"]]
        lines += [
            f"### {af['id_af']} — {af['req_id']} ({af['modulo']})",
            f"- **Estado GAP:** {req.get('status', '')} · **Tipo de cambio:** {af['tipo_cambio']}",
            f"- **Gap origen:** {req.get('gap', '')}",
            f"- **Actor / Rol:** {af['actor_rol']}",
            f"- **Precondiciones:** {af['precondiciones']}",
            f"- **Entradas:** {af['entradas']}",
            f"- **Salidas:** {af['salidas']}",
            f"- **Impacto en datos:** {af['impacto_datos']}",
            f"- **Fuente respaldo:** {af['fuente_respaldo']}",
            "- **Reglas de negocio:**",
        ]
        lines += [f"  - {r}" for r in af["reglas_negocio"]]
        lines.append("- **Flujo principal:**")
        lines += [f"  {i+1}. {p}" for i, p in enumerate(af["flujo_principal"])]
        lines.append("- **Excepciones:**")
        lines += [f"  - {e}" for e in af["excepciones"]]
        lines.append("- **Criterios de aceptación:**")
        lines += [f"  - [ ] {c}" for c in af["criterios_aceptacion"]]
        lines.append("")

    lines += [
        "## 3. Plan de Pruebas Funcionales Exhaustivo",
        "",
        "| ID TC | Req ID | ID AF | Categoría | Prioridad | Título | Resultado Esperado |",
        "|---|---|---|---|---|---|---|",
    ]
    for tc in tc_list:
        lines.append(
            f"| `{tc['id_tc']}` | `{tc['req_id']}` | `{tc['id_af']}` | {tc['categoria']} | {tc['prioridad']} | {tc['titulo']} | {tc['resultado_esperado']} |"
        )
    lines.append("")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def write_html(out_path, summary, new_reqs, af_list, tc_list):
    esc = html.escape
    af_map = {a["id_af"]: a for a in af_list}
    modulos = sorted({a["modulo"] for a in af_list})
    tc_count_by_req = {}
    for tc in tc_list:
        tc_count_by_req[tc["req_id"]] = tc_count_by_req.get(tc["req_id"], 0) + 1

    trace_rows = []
    for af in af_list:
        rid = af["req_id"]
        req = new_reqs[rid]
        cats = sorted({tc["categoria"] for tc in tc_list if tc["req_id"] == rid})
        cat_badges = " ".join(f'<span class="badge cat-{esc(c.lower())}">{esc(c)}</span>' for c in cats)
        trace_rows.append(
            f"<tr><td><b>{esc(rid)}</b></td><td>{esc(req.get('status',''))}</td>"
            f"<td><span class='mono'>{esc(af['id_af'])}</span></td><td>{esc(af['modulo'])}</td>"
            f"<td>{tc_count_by_req.get(rid,0)}</td><td>{cat_badges}</td></tr>"
        )

    af_cards = []
    for af in af_list:
        rid = af["req_id"]
        req = new_reqs[rid]
        rn = "".join(f"<li>{esc(x)}</li>" for x in af["reglas_negocio"])
        fp = "".join(f"<li>{esc(x)}</li>" for x in af["flujo_principal"])
        ex = "".join(f"<li>{esc(x)}</li>" for x in af["excepciones"])
        ca = "".join(f"<li>{esc(x)}</li>" for x in af["criterios_aceptacion"])
        af_cards.append(f"""
        <article class="af-card" data-modulo="{esc(af['modulo'])}">
          <div class="af-head">
            <div><span class="mono pill-af">{esc(af['id_af'])}</span> <strong>{esc(rid)}</strong> · {esc(af['modulo'])}</div>
            <span class="badge">{esc(af['tipo_cambio'])}</span>
          </div>
          <p class="gap-line"><strong>Gap origen ({esc(req.get('status',''))}):</strong> {esc(req.get('gap',''))}</p>
          <div class="af-grid">
            <div><strong>Actor / Rol:</strong> {esc(af['actor_rol'])}</div>
            <div><strong>Precondiciones:</strong> {esc(af['precondiciones'])}</div>
            <div><strong>Entradas:</strong> {esc(af['entradas'])}</div>
            <div><strong>Salidas:</strong> {esc(af['salidas'])}</div>
            <div><strong>Impacto en datos:</strong> {esc(af['impacto_datos'])}</div>
            <div><strong>Fuente respaldo:</strong> {esc(af['fuente_respaldo'])}</div>
          </div>
          <div class="af-lists">
            <div><h4>Reglas de negocio</h4><ul>{rn}</ul></div>
            <div><h4>Flujo principal</h4><ol>{fp}</ol></div>
            <div><h4>Excepciones</h4><ul>{ex}</ul></div>
            <div><h4>Criterios de aceptación</h4><ul>{ca}</ul></div>
          </div>
        </article>""")

    tc_rows = []
    for tc in tc_list:
        af = af_map[tc["id_af"]]
        pasos_html = "<ol class='pasos'>" + "".join(f"<li>{esc(p)}</li>" for p in tc["pasos"]) + "</ol>"
        tc_rows.append(
            f"<tr data-modulo='{esc(af['modulo'])}' data-cat='{esc(tc['categoria'])}' data-prio='{esc(tc['prioridad'])}'>"
            f"<td><span class='mono'>{esc(tc['id_tc'])}</span><br><small>{esc(tc['req_id'])} · {esc(tc['id_af'])}</small></td>"
            f"<td><span class='badge cat-{esc(tc['categoria'].lower())}'>{esc(tc['categoria'])}</span><br>"
            f"<span class='prio prio-{esc(tc['prioridad'].lower())}'>{esc(tc['prioridad'])}</span></td>"
            f"<td><b>{esc(tc['titulo'])}</b><br><small><b>Pre:</b> {esc(tc['precondicion'])}<br><b>Datos:</b> {esc(tc['datos_entrada'])}</small></td>"
            f"<td>{pasos_html}</td>"
            f"<td>{esc(tc['resultado_esperado'])}<br><small><b>Evidencia:</b> {esc(tc['evidencia_requerida'])}</small></td>"
            f"</tr>"
        )

    mod_opts = "".join(f'<option value="{esc(m)}">{esc(m)}</option>' for m in modulos)
    html_doc = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Análisis Funcional y Plan de Pruebas Exhaustivo (Determinista)</title>
  <style>
    :root {{ --bg:#0f172a; --card:#1e293b; --line:rgba(255,255,255,0.12); --text:#f8fafc; --muted:#94a3b8; --accent:#38bdf8; --green:#22c55e; --amber:#f59e0b; --red:#ef4444; --purple:#a78bfa; }}
    * {{ box-sizing:border-box; margin:0; padding:0; }}
    body {{ font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif; background:#0b1120; color:var(--text); padding:24px 18px 48px; line-height:1.45; }}
    .wrap {{ max-width:1280px; margin:0 auto; }}
    header {{ background:linear-gradient(135deg,#1e293b,#0f172a); border:1px solid var(--line); border-radius:16px; padding:22px 24px; margin-bottom:18px; }}
    header h1 {{ font-size:1.55rem; margin-bottom:6px; }}
    header p {{ color:var(--muted); font-size:0.92rem; }}
    .kpis {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(175px,1fr)); gap:12px; margin-bottom:18px; }}
    .kpi {{ background:var(--card); border:1px solid var(--line); border-radius:12px; padding:14px 16px; }}
    .kpi .num {{ font-size:1.55rem; font-weight:800; color:var(--accent); }}
    .kpi .lbl {{ font-size:0.8rem; color:var(--muted); margin-top:2px; }}
    .hashes {{ font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:0.75rem; color:#cbd5e1; background:rgba(15,23,42,0.85); border:1px solid var(--line); border-radius:10px; padding:10px 14px; margin-bottom:18px; display:flex; flex-wrap:wrap; gap:14px; }}
    .tabs {{ display:flex; gap:8px; flex-wrap:wrap; margin-bottom:14px; }}
    .tab {{ background:#1e293b; color:#e2e8f0; border:1px solid var(--line); border-radius:8px; padding:9px 15px; font-weight:700; cursor:pointer; font-size:0.88rem; }}
    .tab.active {{ background:var(--accent); color:#0f172a; border-color:var(--accent); }}
    .panel {{ display:none; }}
    .panel.active {{ display:block; }}
    table {{ width:100%; border-collapse:collapse; background:var(--card); border-radius:12px; overflow:hidden; font-size:0.84rem; }}
    th, td {{ border-bottom:1px solid var(--line); padding:10px 11px; text-align:left; vertical-align:top; }}
    th {{ background:#0f172a; color:#bae6fd; font-size:0.78rem; text-transform:uppercase; letter-spacing:0.03em; }}
    .mono {{ font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-weight:700; color:#7dd3fc; }}
    .badge {{ display:inline-block; padding:2px 8px; border-radius:999px; font-size:0.72rem; font-weight:700; background:rgba(56,189,248,0.18); color:#bae6fd; margin:1px 2px 1px 0; }}
    .cat-positivo {{ background:rgba(34,197,94,0.2); color:#86efac; }}
    .cat-negativo {{ background:rgba(239,68,68,0.2); color:#fca5a5; }}
    .cat-limite {{ background:rgba(245,158,11,0.2); color:#fde68a; }}
    .cat-regresion {{ background:rgba(167,139,250,0.22); color:#ddd6fe; }}
    .cat-integracion {{ background:rgba(56,189,248,0.2); color:#bae6fd; }}
    .prio {{ display:inline-block; font-size:0.7rem; font-weight:700; margin-top:4px; }}
    .prio-alta {{ color:#fca5a5; }} .prio-media {{ color:#fde68a; }} .prio-baja {{ color:#86efac; }}
    .pill-af {{ background:rgba(56,189,248,0.2); padding:2px 8px; border-radius:6px; }}
    .af-card {{ background:var(--card); border:1px solid var(--line); border-radius:12px; padding:16px 18px; margin-bottom:14px; }}
    .af-head {{ display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap; margin-bottom:8px; }}
    .gap-line {{ background:rgba(245,158,11,0.1); border-left:3px solid var(--amber); padding:8px 12px; border-radius:6px; font-size:0.86rem; margin-bottom:12px; color:#fef3c7; }}
    .af-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(260px,1fr)); gap:8px 16px; font-size:0.84rem; margin-bottom:12px; color:#e2e8f0; }}
    .af-lists {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(250px,1fr)); gap:12px; font-size:0.83rem; }}
    .af-lists h4 {{ color:#7dd3fc; font-size:0.82rem; margin-bottom:5px; }}
    .af-lists ul, .af-lists ol {{ padding-left:18px; color:#cbd5e1; }}
    .filters {{ display:flex; gap:10px; flex-wrap:wrap; margin-bottom:12px; }}
    .filters select, .filters input {{ background:#1e293b; color:#f8fafc; border:1px solid var(--line); border-radius:8px; padding:8px 11px; font-size:0.85rem; }}
    .pasos {{ padding-left:17px; font-size:0.81rem; color:#e2e8f0; }}
    small {{ color:var(--muted); }}
    @media print {{ body {{ background:#fff; color:#000; }} .tabs,.filters {{ display:none; }} .panel {{ display:block !important; }} .af-card,table {{ break-inside:avoid; border:1px solid #cbd5e1; }} }}
  </style>
</head>
<body>
<div class="wrap">
  <header>
    <h1>Análisis Funcional y Plan de Pruebas Exhaustivo</h1>
    <p>Entregable determinista generado a partir de los requisitos nuevos (<code>Parcialmente Cubierto</code> / <code>No Cubierto</code>) detectados en <code>veredictos_gap.json</code>.</p>
  </header>

  <section class="kpis">
    <div class="kpi"><div class="num">{summary['requisitos_nuevos']}</div><div class="lbl">Requisitos nuevos detectados</div></div>
    <div class="kpi"><div class="num">{summary['analisis_funcional_total']} ({summary['cobertura_af_pct']}%)</div><div class="lbl">Análisis Funcional (AF)</div></div>
    <div class="kpi"><div class="num">{summary['casos_prueba_total']}</div><div class="lbl">Casos de prueba (TC)</div></div>
    <div class="kpi"><div class="num" style="color:var(--green);">{summary['requisitos_exhaustivos']}/{summary['requisitos_nuevos']}</div><div class="lbl">Reqs. con 4 categorías (100%)</div></div>
  </section>

  <div class="hashes">
    <span><strong>SHA-256 veredictos:</strong> {summary['sha256_veredictos'][:16]}…</span>
    <span><strong>SHA-256 análisis:</strong> {summary['sha256_analisis'][:16]}…</span>
    <span><strong>SHA-256 pruebas:</strong> {summary['sha256_pruebas'][:16]}…</span>
  </div>

  <div class="tabs">
    <button class="tab active" onclick="showTab('tab-traza', this)">1. Matriz de Trazabilidad</button>
    <button class="tab" onclick="showTab('tab-af', this)">2. Análisis Funcional ({len(af_list)})</button>
    <button class="tab" onclick="showTab('tab-tc', this)">3. Plan de Pruebas Exhaustivo ({len(tc_list)})</button>
  </div>

  <section id="tab-traza" class="panel active">
    <table>
      <thead><tr><th>Req ID</th><th>Estado GAP</th><th>ID AF</th><th>Módulo</th><th>Nº TC</th><th>Categorías Cubiertas</th></tr></thead>
      <tbody>{"".join(trace_rows)}</tbody>
    </table>
  </section>

  <section id="tab-af" class="panel">
    {"".join(af_cards)}
  </section>

  <section id="tab-tc" class="panel">
    <div class="filters">
      <select id="f-mod" onchange="filtrar()"><option value="">Todos los módulos</option>{mod_opts}</select>
      <select id="f-cat" onchange="filtrar()"><option value="">Todas las categorías</option><option>Positivo</option><option>Negativo</option><option>Limite</option><option>Regresion</option><option>Integracion</option></select>
      <select id="f-prio" onchange="filtrar()"><option value="">Todas las prioridades</option><option>Alta</option><option>Media</option><option>Baja</option></select>
      <input id="f-txt" type="search" placeholder="Buscar por ID, requisito o texto…" oninput="filtrar()" style="min-width:240px;">
    </div>
    <table id="tc-table">
      <thead><tr><th>ID TC / Req / AF</th><th>Categoría / Prio.</th><th>Título, Precondición y Datos</th><th>Pasos</th><th>Resultado Esperado y Evidencia</th></tr></thead>
      <tbody>{"".join(tc_rows)}</tbody>
    </table>
  </section>
</div>
<script>
function showTab(id, btn) {{
  document.querySelectorAll('.panel').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
  document.getElementById(id).classList.add('active');
  btn.classList.add('active');
}}
function filtrar() {{
  const m = document.getElementById('f-mod').value;
  const c = document.getElementById('f-cat').value;
  const p = document.getElementById('f-prio').value;
  const q = document.getElementById('f-txt').value.toLowerCase();
  document.querySelectorAll('#tc-table tbody tr').forEach(tr => {{
    const ok = (!m || tr.dataset.modulo === m) && (!c || tr.dataset.cat === c) && (!p || tr.dataset.prio === p) && (!q || tr.innerText.toLowerCase().includes(q));
    tr.style.display = ok ? '' : 'none';
  }});
}}
</script>
</body>
</html>"""
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_doc)


def write_xlsx_if_available(out_path, summary, new_reqs, af_list, tc_list):
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Font, PatternFill, Alignment
    except ImportError:
        return False

    wb = Workbook()
    head_fill = PatternFill("solid", fgColor="1E3A8A")
    head_font = Font(bold=True, color="FFFFFF")

    def style_header(ws, ncols):
        for col in range(1, ncols + 1):
            c = ws.cell(row=1, column=col)
            c.fill = head_fill
            c.font = head_font
            c.alignment = Alignment(vertical="center", wrap_text=True)

    # 1. Resumen Ejecutivo con fórmulas reales
    ws1 = wb.active
    ws1.title = "1_Resumen_Ejecutivo"
    ws1.append(["Métrica Determinista", "Valor"])
    style_header(ws1, 2)
    ws1.append(["Requisitos nuevos (Parcial/No Cubierto)", "=COUNTA('2_Matriz_Trazabilidad'!A2:A500)"])
    ws1.append(["Especificaciones Funcionales (AF)", "=COUNTA('3_Analisis_Funcional'!A2:A500)"])
    ws1.append(["Casos de Prueba Totales (TC)", "=COUNTA('4_Plan_Pruebas_Exhaustivo'!A2:A5000)"])
    ws1.append(["TC Categoría Positivo", "=COUNTIF('4_Plan_Pruebas_Exhaustivo'!D2:D5000,\"Positivo\")"])
    ws1.append(["TC Categoría Negativo", "=COUNTIF('4_Plan_Pruebas_Exhaustivo'!D2:D5000,\"Negativo\")"])
    ws1.append(["TC Categoría Limite", "=COUNTIF('4_Plan_Pruebas_Exhaustivo'!D2:D5000,\"Limite\")"])
    ws1.append(["TC Categoría Regresion", "=COUNTIF('4_Plan_Pruebas_Exhaustivo'!D2:D5000,\"Regresion\")"])
    ws1.append(["TC Prioridad Alta", "=COUNTIF('4_Plan_Pruebas_Exhaustivo'!E2:E5000,\"Alta\")"])
    ws1.append(["TC Prioridad Media", "=COUNTIF('4_Plan_Pruebas_Exhaustivo'!E2:E5000,\"Media\")"])
    ws1.append(["TC Prioridad Baja", "=COUNTIF('4_Plan_Pruebas_Exhaustivo'!E2:E5000,\"Baja\")"])
    ws1.append(["SHA-256 veredictos_gap.json", summary["sha256_veredictos"]])
    ws1.append(["SHA-256 analisis_funcional_nuevos.json", summary["sha256_analisis"]])
    ws1.append(["SHA-256 plan_pruebas_exhaustivo.json", summary["sha256_pruebas"]])
    ws1.column_dimensions["A"].width = 42
    ws1.column_dimensions["B"].width = 68

    # 2. Matriz de Trazabilidad
    ws2 = wb.create_sheet("2_Matriz_Trazabilidad")
    ws2.append(["Req ID", "Estado GAP", "ID AF", "Módulo", "Tipo Cambio", "Nº TC (fórmula)", "Positivo", "Negativo", "Limite", "Regresion"])
    style_header(ws2, 10)
    for i, af in enumerate(af_list, start=2):
        rid = af["req_id"]
        ws2.append([
            rid,
            new_reqs[rid].get("status", ""),
            af["id_af"],
            af["modulo"],
            af["tipo_cambio"],
            f"=COUNTIF('4_Plan_Pruebas_Exhaustivo'!$B$2:$B$5000,A{i})",
            f"=COUNTIFS('4_Plan_Pruebas_Exhaustivo'!$B$2:$B$5000,A{i},'4_Plan_Pruebas_Exhaustivo'!$D$2:$D$5000,\"Positivo\")",
            f"=COUNTIFS('4_Plan_Pruebas_Exhaustivo'!$B$2:$B$5000,A{i},'4_Plan_Pruebas_Exhaustivo'!$D$2:$D$5000,\"Negativo\")",
            f"=COUNTIFS('4_Plan_Pruebas_Exhaustivo'!$B$2:$B$5000,A{i},'4_Plan_Pruebas_Exhaustivo'!$D$2:$D$5000,\"Limite\")",
            f"=COUNTIFS('4_Plan_Pruebas_Exhaustivo'!$B$2:$B$5000,A{i},'4_Plan_Pruebas_Exhaustivo'!$D$2:$D$5000,\"Regresion\")",
        ])

    # 3. Análisis Funcional
    ws3 = wb.create_sheet("3_Analisis_Funcional")
    ws3.append(["ID AF", "Req ID", "Módulo", "Tipo Cambio", "Actor / Rol", "Precondiciones", "Reglas de Negocio", "Entradas", "Salidas", "Flujo Principal", "Excepciones", "Impacto en Datos", "Criterios de Aceptación", "Fuente Respaldo"])
    style_header(ws3, 14)
    for af in af_list:
        ws3.append([
            af["id_af"], af["req_id"], af["modulo"], af["tipo_cambio"], af["actor_rol"],
            af["precondiciones"], "\n".join(af["reglas_negocio"]), af["entradas"], af["salidas"],
            "\n".join(f"{i+1}. {p}" for i, p in enumerate(af["flujo_principal"])),
            "\n".join(af["excepciones"]), af["impacto_datos"],
            "\n".join(af["criterios_aceptacion"]), af["fuente_respaldo"],
        ])

    # 4. Plan de Pruebas Exhaustivo
    ws4 = wb.create_sheet("4_Plan_Pruebas_Exhaustivo")
    ws4.append(["ID TC", "Req ID", "ID AF", "Categoría", "Prioridad", "Título", "Precondición", "Datos de Entrada", "Pasos", "Resultado Esperado", "Evidencia Requerida", "Estado Ejecución"])
    style_header(ws4, 12)
    for tc in tc_list:
        ws4.append([
            tc["id_tc"], tc["req_id"], tc["id_af"], tc["categoria"], tc["prioridad"],
            tc["titulo"], tc["precondicion"], tc["datos_entrada"],
            "\n".join(f"{i+1}. {p}" for i, p in enumerate(tc["pasos"])),
            tc["resultado_esperado"], tc["evidencia_requerida"], tc["estado_ejecucion"],
        ])

    wb.save(out_path)
    return True


def main():
    parser = argparse.ArgumentParser(description="Genera entregables deterministas de Análisis Funcional y Plan de Pruebas.")
    parser.add_argument("--ver", default=DEFAULT_VER)
    parser.add_argument("--af", default=DEFAULT_AF)
    parser.add_argument("--tc", default=DEFAULT_TC)
    parser.add_argument("--out", default=SCRIPT_DIR, help="Carpeta de salida (ej. 03_INFORMES_SALIDA).")
    args = parser.parse_args()

    ok, errors, summary = val.validate(args.ver, args.af, args.tc)
    if not ok:
        print(f"ABORTADO: {len(errors)} errores de validación determinista.")
        for e in errors[:20]:
            print("  *", e)
        sys.exit(1)

    os.makedirs(args.out, exist_ok=True)
    new_reqs, af_list, tc_list = load_sorted(args.ver, args.af, args.tc)

    p_html = os.path.join(args.out, f"{BASE_NAME}.html")
    p_md = os.path.join(args.out, f"{BASE_NAME}.md")
    p_csv = os.path.join(args.out, f"{BASE_NAME}.csv")
    p_xlsx = os.path.join(args.out, f"{BASE_NAME}.xlsx")

    write_html(p_html, summary, new_reqs, af_list, tc_list)
    write_md(p_md, summary, new_reqs, af_list, tc_list)
    write_csv(p_csv, new_reqs, af_list, tc_list)
    xlsx_ok = write_xlsx_if_available(p_xlsx, summary, new_reqs, af_list, tc_list)

    print(f"OK: Generados en {args.out}:")
    print(f"  - {os.path.basename(p_html)} ({os.path.getsize(p_html)} bytes)")
    print(f"  - {os.path.basename(p_md)} ({os.path.getsize(p_md)} bytes)")
    print(f"  - {os.path.basename(p_csv)} ({os.path.getsize(p_csv)} bytes)")
    if xlsx_ok:
        print(f"  - {os.path.basename(p_xlsx)} ({os.path.getsize(p_xlsx)} bytes)")
    else:
        print("  - (Omitido .xlsx: openpyxl no instalado; CSV/HTML/MD generados con éxito)")


if __name__ == "__main__":
    main()
