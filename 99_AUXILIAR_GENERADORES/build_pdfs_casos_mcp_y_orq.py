#!/usr/bin/env python3
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle

BASE = (
    "/Users/externo/Library/Mobile Documents/com~apple~CloudDocs/"
    "PERSONAL/CLASES DE TECNOLOGÍA/00. ADAPTACION_EMPRESA_ANTIGRAVITY"
)

def make_styles():
    return {
        "k": ParagraphStyle("K", fontName="Helvetica-Bold", fontSize=8.3, textColor=colors.HexColor("#bae6fd"), leading=10.5),
        "h": ParagraphStyle("H", fontName="Helvetica-Bold", fontSize=15.0, textColor=colors.white, leading=18.5, spaceAfter=3),
        "p": ParagraphStyle("P", fontName="Helvetica", fontSize=9.0, textColor=colors.HexColor("#e2e8f0"), leading=12.2),
        "sec": ParagraphStyle("S", fontName="Helvetica-Bold", fontSize=10.2, textColor=colors.HexColor("#0f172a"), leading=13),
        "b": ParagraphStyle("B", fontName="Helvetica", fontSize=9.0, textColor=colors.HexColor("#1e293b"), leading=12.5, spaceAfter=3),
        "l": ParagraphStyle("L", fontName="Helvetica", fontSize=8.7, textColor=colors.HexColor("#1e293b"), leading=12.0, spaceAfter=2.2),
        "pt": ParagraphStyle("PT", fontName="Helvetica-Bold", fontSize=8.8, textColor=colors.HexColor("#0c4a6e"), leading=11.3, spaceAfter=1.8),
        "pb": ParagraphStyle("PB", fontName="Helvetica", fontSize=8.6, textColor=colors.HexColor("#0f172a"), leading=11.8),
        "warn": ParagraphStyle("W", fontName="Helvetica", fontSize=8.5, textColor=colors.HexColor("#78350f"), leading=11.8),
        "f": ParagraphStyle("F", fontName="Helvetica", fontSize=8.0, textColor=colors.HexColor("#64748b"), leading=10.5),
    }

def sec_bar(st, txt, bg="#e0f2fe", accent="#0284c7"):
    t = Table([[Paragraph(txt, st["sec"])]], colWidths=[182 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor(bg)),
        ("LINEBEFORE", (0, 0), (0, -1), 4, colors.HexColor(accent)),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
    ]))
    return t

def box(paras, bg="#f8fafc", border="#cbd5e1"):
    t = Table([[paras]], colWidths=[182 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor(bg)),
        ("BOX", (0, 0), (-1, -1), 1, colors.HexColor(border)),
        ("TOPPADDING", (0, 0), (-1, -1), 6.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
    ]))
    return t

def hero(st, kicker, title, subtitle):
    h = Table([[[
        Paragraph(kicker, st["k"]),
        Spacer(1, 2),
        Paragraph(title, st["h"]),
        Paragraph(subtitle, st["p"]),
    ]]], colWidths=[182 * mm])
    h.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#0f172a")),
        ("TOPPADDING", (0, 0), (-1, -1), 11),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 11),
        ("LEFTPADDING", (0, 0), (-1, -1), 14),
        ("RIGHTPADDING", (0, 0), (-1, -1), 14),
    ]))
    return h


def build_mcp():
    out = f"{BASE}/11. CASO_USO_MCP_GITLAB_Y_JIRA.pdf"
    doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=14*mm, rightMargin=14*mm, topMargin=12*mm, bottomMargin=12*mm,
                            title="Caso de Uso 01 - MCP con GitLab y Jira")
    st = make_styles()
    story = [
        hero(st, "ANTIGRAVITY PARA EMPRESA · CASO DE USO 01 · ACT. 22/12/2026 (CORE SIN CAMBIOS)",
             "Integración MCP con GitLab y Jira (NO es automática)",
             "Cómo conectar Antigravity en solo lectura a los repositorios, MRs y tickets corporativos "
             "con permiso de TI y bajo NDA."),
        Spacer(1, 7),
        sec_bar(st, "1. Aclaración clave: ni GitLab ni Jira se conectan solos"),
        Spacer(1, 3.5),
        Paragraph(
            "Por seguridad corporativa, <b>no existe conexión automática</b> con Antigravity (ni con Amazon Kiro). "
            "Se necesita: 1) autorización de TI/Seguridad, 2) un servidor MCP aprobado para cada herramienta y "
            "3) un token personal revocable con <b>permisos mínimos de solo lectura</b>.", st["b"]),
        Spacer(1, 5),
        sec_bar(st, "2. GitLab MCP — Qué aporta y permisos recomendados", bg="#fff7ed", accent="#ea580c"),
        Spacer(1, 3.5),
        box([
            Paragraph("<b>Qué puede consultar (solo lectura):</b> issues, Merge Requests (MR), comentarios de revisión, diffs de código, ramas y estado de pipelines CI/CD del proyecto asignado.", st["l"]),
            Paragraph("<b>Para qué sirve en consultoría:</b> revisar requisitos técnicos vs. código real, resumir MRs grandes y verificar qué cambios impactan en un GAP sin descargar archivos manualmente.", st["l"]),
            Paragraph("<b>Permiso mínimo recomendado:</b> token con alcance <b>read_api</b> (y <b>read_repository</b> si procede). <b>Prohibido</b> habilitar push, merge o cierre automático de issues sin aprobación humana.", st["l"]),
        ], bg="#fff7ed", border="#fdba74"),
        Spacer(1, 6),
        sec_bar(st, "3. Jira MCP — Qué aporta y permisos recomendados", bg="#eef2ff", accent="#4f46e5"),
        Spacer(1, 3.5),
        box([
            Paragraph("<b>Qué puede consultar (solo lectura):</b> épicas, historias de usuario, criterios de aceptación, bugs, sprints y comentarios del proyecto concreto.", st["l"]),
            Paragraph("<b>Para qué sirve en consultoría:</b> cruzar cada historia de Jira contra la especificación funcional o informe GAP, detectar criterios incompletos y preparar listas de preguntas para el cliente.", st["l"]),
            Paragraph("<b>Permiso mínimo recomendado:</b> cuenta o token de <b>solo lectura</b> restringido a un único proyecto de Jira. <b>Prohibido</b> crear, editar, transicionar o cerrar tickets de forma automática.", st["l"]),
        ], bg="#eef2ff", border="#a5b4fc"),
        Spacer(1, 6),
        sec_bar(st, "4. Checklist de 5 puntos para solicitarlo a TI / Seguridad", bg="#ecfdf5", accent="#059669"),
        Spacer(1, 3.5),
        box([
            Paragraph("1) <b>Solo lectura al inicio:</b> empezar únicamente con lectura (read_api / viewer), nunca escritura.", st["l"]),
            Paragraph("2) <b>Alcance mínimo:</b> limitar el token a un único repositorio de GitLab y un único proyecto de Jira.", st["l"]),
            Paragraph("3) <b>Caducidad corta y revocable:</b> token con expiración (ej. 30–90 días) guardado en variables locales/gestor seguro, jamás dentro del código ni en Git.", st["l"]),
            Paragraph("4) <b>Lista blanca de servidores MCP:</b> confirmar con TI qué servidor oficial/corporativo está permitido instalar (GitLab / Atlassian Jira).", st["l"]),
            Paragraph("5) <b>Validación NDA y telemetría:</b> verificar con <i>02. Seguridad y Lista de Revisión NDA</i> que los datos leídos pueden procesarse con la licencia activa.", st["l"]),
        ], bg="#f0fdf4", border="#86efac"),
        Spacer(1, 6),
        box([
            Paragraph("Prompt rápido (cuando TI ya los haya conectado):", st["pt"]),
            Paragraph(
                "<i>«Consulta en solo lectura la épica [ID] en Jira y el MR [ID] en GitLab. Contrasta sus criterios de "
                "aceptación y devuelve una tabla con: Requisito | Estado | Evidencia exacta | Hueco detectado. No "
                "modifiques ningún ticket ni rama.»</i>", st["pb"]),
        ], bg="#f0f9ff", border="#7dd3fc"),
        Spacer(1, 5),
        Paragraph("Referencia: https://youtube.com/shorts/50vySx_Suks  |  En futuro Amazon Kiro: mismo principio con MCP nativo en solo lectura.", st["f"]),
    ]
    doc.build(story)
    print(f"OK PDF: {out}")


def build_orq():
    out = f"{BASE}/13. CASO_USO_ORQUESTACION_MULTIAGENTE.pdf"
    doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=14*mm, rightMargin=14*mm, topMargin=12*mm, bottomMargin=12*mm,
                            title="Caso de Uso 02 - Orquestación Multi-Agente (Bucles y Equipos)")
    st = make_styles()
    story = [
        hero(st, "ANTIGRAVITY PARA EMPRESA · CASO DE USO 02 · ACT. 22/12/2026 (CORE SIN CAMBIOS)",
             "Orquestación Multi-Agente (Bucles y Equipos)",
             "Cómo coordinar varios agentes con el patrón Scout -> Maker -> Checker para entregas "
             "complejas sin perder control ni trazabilidad."),
        Spacer(1, 7),
        sec_bar(st, "1. En qué consiste (resumen práctico del curso de Google Cloud Tech)"),
        Spacer(1, 3.5),
        Paragraph(
            "En encargos grandes (varios documentos o módulos independientes), pedir todo en un solo turno suele "
            "perder detalle. El patrón de <b>equipos con bucles</b> divide el trabajo en 3 papeles claros y solo "
            "repite si falta alguna evidencia:", st["b"]),
        box([
            Paragraph("<b>1) Scout (Recopila evidencia):</b> lee los ficheros de <i>02_FUENTES_DATOS/</i> y devuelve únicamente hechos verificables con ruta, hoja o página exacta. No redacta conclusiones.", st["l"]),
            Paragraph("<b>2) Maker (Genera el borrador):</b> construye la tabla, informe GAP o propuesta en <i>03_INFORMES_SALIDA/</i> usando únicamente lo extraído por el Scout.", st["l"]),
            Paragraph("<b>3) Checker (Audita y cierra el bucle):</b> comprueba cada cifra y requisito contra las fuentes. Si detecta un hueco o cifra sin respaldo, devuelve una lista concreta para corregir en <b>1 sola vuelta</b> (con límite de intentos).", st["l"]),
        ]),
        Spacer(1, 6),
        sec_bar(st, "2. Cuándo usarlo (y cuándo NO hace falta)", bg="#ecfdf5", accent="#059669"),
        Spacer(1, 3.5),
        box([
            Paragraph("<b>Sí conviene usarlo:</b> en GAPs con múltiples documentos, auditorías de rentabilidad cruzando varios Excel o entregables críticos antes de comité.", st["l"]),
            Paragraph("<b>NO hace falta:</b> en tareas simples de 1 solo documento, correos cortos o consultas rápidas; ahí basta un solo chat o una Skill directa.", st["l"]),
            Paragraph("<b>Apoyo opcional (AI Studio sin código):</b> útil únicamente para hacer una maqueta visual rápida en 5 minutos antes de implementarla en local dentro de tu Kit de Empresa.", st["l"]),
        ], bg="#f0fdf4", border="#86efac"),
        Spacer(1, 6),
        sec_bar(st, "3. Prompt listo para lanzar el flujo en tu Kit de Empresa"),
        Spacer(1, 3.5),
        box([
            Paragraph("Copiar en Antigravity cuando quieras estructurar un encargo complejo:", st["pt"]),
            Paragraph(
                "<i>«Antes de ejecutar nada, organízame este encargo sobre 02_FUENTES_DATOS/ en 3 pasos: "
                "1) Scout (extrae solo hechos verificables con ruta y página), 2) Maker (genera el borrador en "
                "03_INFORMES_SALIDA/) y 3) Checker (verifica que cada cifra y requisito tenga fuente; si falta "
                "algo, devuelve una lista concreta para corregirlo en 1 sola vuelta). No inventes ningún dato y "
                "avísame antes de cerrar.»</i>", st["pb"]),
        ], bg="#f0f9ff", border="#7dd3fc"),
        Spacer(1, 6),
        box([
            Paragraph(
                "<b>Nota de gobernanza:</b> Este caso de uso complementa a <i>03. Procedimiento GAP Determinista</i>, "
                "<i>05. Roast Room</i> y <i>06. Verifica</i>. <b>No modifica el Kit ZIP (12/12/2026) ni las reglas base.</b>",
                st["warn"]),
        ], bg="#fffbeb", border="#f59e0b"),
        Spacer(1, 5),
        Paragraph("Referencia: curso gratuito Google Cloud Tech (21 vídeos / 2 h 17 min) — https://youtube.com/shorts/50vySx_Suks", st["f"]),
    ]
    doc.build(story)
    print(f"OK PDF: {out}")


if __name__ == "__main__":
    build_mcp()
    build_orq()
