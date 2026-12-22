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
OUT = f"{BASE}/11. CASO_USO_MCP_Y_ORQUESTACION_EMPRESA.pdf"


def build():
    doc = SimpleDocTemplate(
        OUT, pagesize=A4,
        leftMargin=14 * mm, rightMargin=14 * mm,
        topMargin=12 * mm, bottomMargin=12 * mm,
        title="Caso de Uso 11 - MCP y Orquestación Multi-Agente en Empresa",
    )
    sk = ParagraphStyle("K", fontName="Helvetica-Bold", fontSize=8.3, textColor=colors.HexColor("#bae6fd"), leading=10.5)
    sh = ParagraphStyle("H", fontName="Helvetica-Bold", fontSize=15.0, textColor=colors.white, leading=18.5, spaceAfter=3)
    sp = ParagraphStyle("P", fontName="Helvetica", fontSize=9.0, textColor=colors.HexColor("#e2e8f0"), leading=12.2)
    ssec = ParagraphStyle("S", fontName="Helvetica-Bold", fontSize=10.2, textColor=colors.HexColor("#0f172a"), leading=13)
    sb = ParagraphStyle("B", fontName="Helvetica", fontSize=9.1, textColor=colors.HexColor("#1e293b"), leading=12.8, spaceAfter=3)
    sl = ParagraphStyle("L", fontName="Helvetica", fontSize=8.8, textColor=colors.HexColor("#1e293b"), leading=12.2, spaceAfter=2.5)
    spt = ParagraphStyle("PT", fontName="Helvetica-Bold", fontSize=8.9, textColor=colors.HexColor("#0c4a6e"), leading=11.5, spaceAfter=2)
    spb = ParagraphStyle("PB", fontName="Helvetica", fontSize=8.7, textColor=colors.HexColor("#0f172a"), leading=12.0)
    sf = ParagraphStyle("F", fontName="Helvetica", fontSize=8.0, textColor=colors.HexColor("#64748b"), leading=10.5)

    def sec_bar(txt, bg="#e0f2fe", accent="#0284c7"):
        t = Table([[Paragraph(txt, ssec)]], colWidths=[182 * mm])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor(bg)),
            ("LINEBEFORE", (0, 0), (0, -1), 4, colors.HexColor(accent)),
            ("TOPPADDING", (0, 0), (-1, -1), 5.5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5.5),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ]))
        return t

    def box(paras, bg="#f8fafc", border="#cbd5e1"):
        t = Table([[paras]], colWidths=[182 * mm])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor(bg)),
            ("BOX", (0, 0), (-1, -1), 1, colors.HexColor(border)),
            ("TOPPADDING", (0, 0), (-1, -1), 7),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
            ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ]))
        return t

    hero = Table([[[
        Paragraph("ANTIGRAVITY PARA EMPRESA · CASO DE USO 11 · ACT. 22/12/2026 (CORE SIN CAMBIOS)", sk),
        Spacer(1, 2),
        Paragraph("MCP y Orquestación Multi-Agente (Bucles y Equipos)", sh),
        Paragraph(
            "Resumen práctico del curso gratuito de Google Cloud Tech (21 vídeos / 2 h 17 min) "
            "aplicado al trabajo real de consultoría, sin tocar tu Kit ZIP ni tus reglas de gobernanza.",
            sp,
        ),
    ]]], colWidths=[182 * mm])
    hero.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#0f172a")),
        ("TOPPADDING", (0, 0), (-1, -1), 12),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
        ("LEFTPADDING", (0, 0), (-1, -1), 14),
        ("RIGHTPADDING", (0, 0), (-1, -1), 14),
    ]))

    story = [
        hero,
        Spacer(1, 7),
        sec_bar("1. Qué aporta de nuevo frente a lo que ya tenemos en el Kit"),
        Spacer(1, 4),
        Paragraph(
            "La mayor parte del curso de Google Cloud Tech (introducción a agentes, prompts y continuidad) ya está "
            "superada en este portal con <b>02. GAP Determinista</b>, <b>06. Roast Room</b>, <b>07. Verifica</b> y "
            "<b>09. Relevo</b>. Sin embargo, sí aporta <b>dos piezas útiles de referencia</b> para entornos corporativos "
            "(y un tercer apoyo rápido en AI Studio):",
            sb,
        ),
        box([
            Paragraph("<b>A) MCP (Model Context Protocol) — Conexión controlada a fuentes reales:</b> Permite conectar Antigravity a herramientas de empresa (GitLab, Jira, Confluence, bases de datos o carpetas aprobadas) mediante un estándar único y con permisos de solo lectura cuando proceda, evitando copiar y pegar ficheros a mano.", sl),
            Paragraph("<b>B) Equipos con bucles y grafos (Patrón Scout -&gt; Maker -&gt; Checker):</b> Formaliza cómo encadenar varios agentes: uno recopila evidencia, otro redacta el entregable y un tercero valida criterios; si falla una comprobación, vuelve atrás en bucle hasta cumplir el estándar o parar tras N intentos.", sl),
            Paragraph("<b>C) AI Studio sin código (3 vídeos) — Maqueta rápida previa:</b> Útil solo para validar un concepto o prototipo visual en 5 minutos antes de construirlo en local dentro de tu Kit de Empresa.", sl),
        ]),
        Spacer(1, 7),
        sec_bar("2. Cuándo usarlo (y cuándo NO hace falta)", bg="#ecfdf5", accent="#059669"),
        Spacer(1, 4),
        box([
            Paragraph("<b>Usar MCP</b> solo cuando el cliente/TI apruebe explícitamente la conexión (revisar antes <i>01. Seguridad y Lista de Revisión NDA</i>) y necesites consultar siempre la misma fuente viva (tickets, docs, repos).", sl),
            Paragraph("<b>Usar equipos / bucles multi-agente</b> en GAPs grandes o entregas críticas (varios documentos o módulos independientes) donde un solo turno pierde detalle.", sl),
            Paragraph("<b>NO hace falta</b> para tareas simples de 1 documento, ni para sustituir tu Core determinista: en esos casos basta un solo chat o una Skill directa.", sl),
        ], bg="#f0fdf4", border="#86efac"),
        Spacer(1, 7),
        sec_bar("3. Prompt listo para diseñar un flujo multi-agente seguro"),
        Spacer(1, 4),
        box([
            Paragraph("Copiar en Antigravity cuando quieras estructurar un encargo complejo:", spt),
            Paragraph(
                "<i>Antes de ejecutar nada, diséñanos un flujo corto de 3 roles para este encargo en "
                "02_FUENTES_DATOS/: 1) Scout (extrae solo hechos verificables con ruta/página), "
                "2) Maker (genera el borrador en 03_INFORMES_SALIDA/) y 3) Checker (comprueba que cada cifra "
                "y requisito tiene fuente; si falta algo, devuelve lista concreta para corregir en 1 sola vuelta). "
                "Indica también si algún servidor MCP aprobado por TI evitaría trabajo manual.</i>",
                spb,
            ),
        ], bg="#f0f9ff", border="#7dd3fc"),
        Spacer(1, 7),
        box([
            Paragraph(
                "<b>Nota de seguridad y continuidad:</b> Este documento es una guía de caso de uso adicional. "
                "<b>No modifica el Kit ZIP (12/12/2026) ni las reglas de gobernanza.</b> Antes de activar cualquier "
                "servidor MCP corporativo, confirmar permisos de solo lectura y políticas NDA con TI.",
                ParagraphStyle("Warn", fontName="Helvetica", fontSize=8.6, textColor=colors.HexColor("#78350f"), leading=12.0),
            ),
        ], bg="#fffbeb", border="#f59e0b"),
        Spacer(1, 6),
        Paragraph(
            "Referencia del curso completo (Google Cloud Tech, 21 vídeos / 2 h 17 min): "
            "https://youtube.com/shorts/50vySx_Suks  |  Equivalencia futura en Amazon Kiro: MCP nativo + .kiro/steering/.",
            sf,
        ),
    ]

    doc.build(story)
    print(f"OK PDF generado: {OUT} ({__import__('os').path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    build()
