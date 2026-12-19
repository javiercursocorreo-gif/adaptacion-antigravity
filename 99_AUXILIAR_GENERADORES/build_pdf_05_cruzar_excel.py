#!/usr/bin/env python3
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle

OUT_PDF = (
    "/Users/externo/Library/Mobile Documents/com~apple~CloudDocs/"
    "PERSONAL/CLASES DE TECNOLOGÍA/00. ADAPTACION_EMPRESA_ANTIGRAVITY/"
    "05. CASO_USO_CRUZAR_Y_ANALIZAR_VARIOS_EXCEL.pdf"
)

def sec_bar(title):
    s = ParagraphStyle("Sec", fontName="Helvetica-Bold", fontSize=10.4, textColor=colors.HexColor("#0f172a"), leading=13)
    t = Table([[Paragraph(title, s)]], colWidths=[182*mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), colors.HexColor("#e0f2fe")),
        ("LINEBEFORE", (0,0), (0,-1), 4, colors.HexColor("#0284c7")),
        ("TOPPADDING", (0,0), (-1,-1), 5.5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5.5),
        ("LEFTPADDING", (0,0), (-1,-1), 10),
    ]))
    return t

def card(paras, bg="#f8fafc", border="#cbd5e1"):
    t = Table([[paras]], colWidths=[182*mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), colors.HexColor(bg)),
        ("BOX", (0,0), (-1,-1), 1, colors.HexColor(border)),
        ("TOPPADDING", (0,0), (-1,-1), 7),
        ("BOTTOMPADDING", (0,0), (-1,-1), 7),
        ("LEFTPADDING", (0,0), (-1,-1), 10),
        ("RIGHTPADDING", (0,0), (-1,-1), 10),
    ]))
    return t

def build():
    doc = SimpleDocTemplate(
        OUT_PDF, pagesize=A4,
        leftMargin=14*mm, rightMargin=14*mm, topMargin=12*mm, bottomMargin=12*mm
    )
    sk = ParagraphStyle("K", fontName="Helvetica-Bold", fontSize=8.3, textColor=colors.HexColor("#7dd3fc"), leading=10.5)
    sh = ParagraphStyle("H", fontName="Helvetica-Bold", fontSize=15.5, textColor=colors.white, leading=19, spaceAfter=3)
    sp = ParagraphStyle("P", fontName="Helvetica", fontSize=9.0, textColor=colors.HexColor("#e2e8f0"), leading=12.2)
    sb = ParagraphStyle("B", fontName="Helvetica", fontSize=9.1, textColor=colors.HexColor("#1e293b"), leading=12.8, spaceAfter=4)
    sl = ParagraphStyle("L", fontName="Helvetica", fontSize=8.8, textColor=colors.HexColor("#1e293b"), leading=12.2, spaceAfter=2.5)
    spt = ParagraphStyle("PT", fontName="Helvetica-Bold", fontSize=8.9, textColor=colors.HexColor("#0c4a6e"), leading=11.5, spaceAfter=2)
    spb = ParagraphStyle("PB", fontName="Helvetica", fontSize=8.6, textColor=colors.HexColor("#0f172a"), leading=11.8)
    sf = ParagraphStyle("F", fontName="Helvetica", fontSize=8.0, textColor=colors.HexColor("#64748b"), leading=10.5)

    hero = Table([[[
        Paragraph("ANTIGRAVITY PARA EMPRESA · CASO DE USO 05 · ACT. 19/12/2026", sk),
        Spacer(1, 2),
        Paragraph("Cruzar y Analizar Varios Excel en Local (Sin Errores de Cálculo)", sh),
        Paragraph("Rentabilidad por cliente, detección de descuadres y cuadro de mando ejecutivo usando cálculo determinista en tu ordenador", sp),
    ]]], colWidths=[182*mm])
    hero.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), colors.HexColor("#0f172a")),
        ("TOPPADDING", (0,0), (-1,-1), 12),
        ("BOTTOMPADDING", (0,0), (-1,-1), 12),
        ("LEFTPADDING", (0,0), (-1,-1), 14),
        ("RIGHTPADDING", (0,0), (-1,-1), 14),
    ]))

    story = [
        hero,
        Spacer(1, 7),
        sec_bar("1. Por qué es mucho más fiable en Antigravity que en un chat normal"),
        Spacer(1, 4),
        Paragraph(
            "En un chat web normal, si subes 2 o 3 hojas de Excel con cientos de filas, la IA puede «leer por encima» y cometer errores al sumar o cruzar identificadores. "
            "En <b>Antigravity</b>, el agente escribe y ejecuta un pequeño script <b>en tu propio ordenador</b> que cruza las tablas de forma exacta (determinista), "
            "conservando las fórmulas en el Excel de salida y mostrando trazabilidad de cada fila.",
            sb
        ),
        Spacer(1, 4),
        sec_bar("2. Flujo Paso a Paso en Tu Kit de Empresa (4 Pasos)"),
        Spacer(1, 4),
        card([
            Paragraph("<b>Paso 1 · Revisa seguridad antes de copiar:</b> Comprueba el punto <code>01</code> (telemetría desactivada y, si los datos están bajo NDA, anonimiza antes nombres reales de clientes por <code>CLIENTE_01</code>, <code>CLIENTE_02</code>…).", sl),
            Paragraph("<b>Paso 2 · Mete tus archivos en <code>02_FUENTES_DATOS/</code>:</b> Copia los 2 o 3 libros <code>.xlsx</code> o <code>.csv</code> (por ejemplo: <i>facturacion.xlsx</i>, <i>costes_proyecto.xlsx</i> y <i>horas_equipo.xlsx</i>).", sl),
            Paragraph("<b>Paso 3 · Pega uno de los 3 prompts de abajo en el Chat:</b> Antigravity inspeccionará las columnas, realizará el cruce exacto y verificará que no queden filas huérfanas ni duplicados sin avisar.", sl),
            Paragraph("<b>Paso 4 · Recoge tus entregables en <code>03_INFORMES_SALIDA/</code>:</b> Obtendrás un Excel resumen con pestañas y fórmulas verificables (y, si lo pides, un resumen ejecutivo o dashboard HTML).", sl),
        ]),
        Spacer(1, 7),
        sec_bar("3. Tres Prompts Listos para Copiar en Consultoría"),
        Spacer(1, 4),
        card([
            Paragraph("PROMPT 1 · RENTABILIDAD POR CLIENTE (CRUZAR FACTURACIÓN + COSTES / HORAS)", spt),
            Paragraph(
                "«Lee todos los archivos Excel dentro de 02_FUENTES_DATOS/. Primero muéstrame qué hojas y columnas clave has detectado (ID cliente, importe, coste, fecha) y dime por qué campo conviene cruzarlos. "
                "Después ejecuta un cruce exacto en local y genera en 03_INFORMES_SALIDA/ un archivo RENTABILIDAD_CLIENTES.xlsx con: 1) Pestaña Resumen (fórmulas de suma, margen € y margen %), "
                "2) Pestaña Detalle cruzado, y 3) Pestaña Incidencias (clientes que solo aparecen en un archivo o valores vacíos). No inventes ningún número.»",
                spb
            ),
        ], bg="#f0f9ff", border="#7dd3fc"),
        Spacer(1, 5),
        card([
            Paragraph("PROMPT 2 · AUDITORÍA DE DUPLICADOS Y DESCUADRES ENTRE DOS LISTADOS", spt),
            Paragraph(
                "«Compara los dos archivos Excel de 02_FUENTES_DATOS/ usando el código de pedido/factura como clave. Genera en 03_INFORMES_SALIDA/AUDITORIA_DESCUADRES.xlsx un informe con "
                "cuatro pestañas: Coinciden exactos, Diferencia de importe (con columna Diferencia = A - B), Solo en Archivo A, y Solo en Archivo B. Añade arriba un resumen ejecutivo de 5 líneas.»",
                spb
            ),
        ], bg="#f0f9ff", border="#7dd3fc"),
        Spacer(1, 5),
        card([
            Paragraph("PROMPT 3 · CUADRO DE MANDO EJECUTIVO HTML (PARA REUNIÓN O COMITÉ)", spt),
            Paragraph(
                "«A partir del Excel resumen generado en 03_INFORMES_SALIDA/, crea en la misma carpeta un archivo autónomo DASHBOARD_EJECUTIVO.html con diseño sobrio corporativo, "
                "4 indicadores KPI arriba (Facturación, Coste, Margen %, Incidencias), filtro por cliente/periodo, tabla ordenable y gráfico comparativo limpio. Todo ejecutado sin librerías externas de pago.»",
                spb
            ),
        ], bg="#f0f9ff", border="#7dd3fc"),
        Spacer(1, 7),
        card([
            Paragraph("<b>🔒 Regla de Oro (Confidencialidad y Verificación):</b> Verifica siempre 2 o 3 filas al azar del Excel de salida frente a tus originales antes de enviarlo a un cliente o dirección. Si trabajas con datos reales sensibles, usa cuentas corporativas autorizadas por TI o datos anonimizados.", sl),
        ], bg="#fffbeb", border="#fcd34d"),
        Spacer(1, 6),
        Paragraph("<i>Referencia de caso de uso: «Google Antigravity: 4 casos de uso para tu trabajo» (Salutecnia) — <link href='https://youtu.be/JwAKspFuTyg'><u>https://youtu.be/JwAKspFuTyg</u></link> · Portal Antigravity Empresa v1.6.</i>", sf),
    ]
    doc.build(story)
    print("OK:", OUT_PDF)

if __name__ == "__main__":
    build()
