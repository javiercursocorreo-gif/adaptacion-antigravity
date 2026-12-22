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
OUT = f"{BASE}/12. CASO_USO_ENSAYAR_REUNIONES_GEMINI_LIVE_DUPLEX.pdf"


def build():
    doc = SimpleDocTemplate(
        OUT, pagesize=A4,
        leftMargin=14 * mm, rightMargin=14 * mm,
        topMargin=12 * mm, bottomMargin=12 * mm,
        title="Caso de Uso - Ensayar Reuniones y Propuestas con Gemini Live Duplex 1",
    )
    sk = ParagraphStyle("K", fontName="Helvetica-Bold", fontSize=8.3, textColor=colors.HexColor("#bae6fd"), leading=10.5)
    sh = ParagraphStyle("H", fontName="Helvetica-Bold", fontSize=14.8, textColor=colors.white, leading=18.2, spaceAfter=3)
    sp = ParagraphStyle("P", fontName="Helvetica", fontSize=9.0, textColor=colors.HexColor("#e2e8f0"), leading=12.2)
    ssec = ParagraphStyle("S", fontName="Helvetica-Bold", fontSize=10.2, textColor=colors.HexColor("#0f172a"), leading=13)
    sb = ParagraphStyle("B", fontName="Helvetica", fontSize=9.0, textColor=colors.HexColor("#1e293b"), leading=12.5, spaceAfter=3)
    sl = ParagraphStyle("L", fontName="Helvetica", fontSize=8.7, textColor=colors.HexColor("#1e293b"), leading=12.0, spaceAfter=2.2)
    spt = ParagraphStyle("PT", fontName="Helvetica-Bold", fontSize=8.7, textColor=colors.HexColor("#0c4a6e"), leading=11.2, spaceAfter=1.8)
    spb = ParagraphStyle("PB", fontName="Helvetica", fontSize=8.4, textColor=colors.HexColor("#0f172a"), leading=11.5)
    sf = ParagraphStyle("F", fontName="Helvetica", fontSize=8.0, textColor=colors.HexColor("#64748b"), leading=10.5)

    def sec_bar(txt, bg="#e0f2fe", accent="#0284c7"):
        t = Table([[Paragraph(txt, ssec)]], colWidths=[182 * mm])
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

    hero = Table([[[
        Paragraph("ANTIGRAVITY PARA EMPRESA · CASO DE USO · ACT. 22/12/2026 (CORE SIN CAMBIOS)", sk),
        Spacer(1, 2),
        Paragraph("Ensayar Reuniones y Propuestas con Gemini Live Duplex 1", sh),
        Paragraph(
            "Entrena en voz real presentaciones ejecutivas, comités, defensa de presupuestos y objeciones de "
            "clientes usando la IA que te interrumpe cuando das rodeos.",
            sp,
        ),
    ]]], colWidths=[182 * mm])
    hero.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#0f172a")),
        ("TOPPADDING", (0, 0), (-1, -1), 11),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 11),
        ("LEFTPADDING", (0, 0), (-1, -1), 14),
        ("RIGHTPADDING", (0, 0), (-1, -1), 14),
    ]))

    story = [
        hero,
        Spacer(1, 6.5),
        sec_bar("1. Puesta en marcha en 4 pasos (gratis en ordenador)"),
        Spacer(1, 3.5),
        box([
            Paragraph("1) Abre <b>aistudio.google.com/live</b> en el navegador con tu cuenta de Google.", sl),
            Paragraph("2) En el panel derecho (modelo), escribe <b>«duplex»</b> y selecciona <b>Gemini Live Duplex 1</b>.", sl),
            Paragraph("3) Pega uno de los papeles corporativos de abajo en el campo <b>«System instructions»</b>.", sl),
            Paragraph("4) Pulsa <b>«Start talking live»</b>, permite el micrófono y defiende tu propuesta. <b>Cada sesión gratuita dura 2 minutos</b> (ideal para ir directo al grano).", sl),
        ]),
        Spacer(1, 6.5),
        sec_bar("2. Tres papeles corporativos listos para copiar y pegar", bg="#ecfdf5", accent="#059669"),
        Spacer(1, 3.5),
        box([
            Paragraph("A) Directora con prisa y presupuesto ajustado (defender propuesta o inversión):", spt),
            Paragraph(
                "<i>«Eres mi directora. Tienes 2 minutos y poco presupuesto. Voy a pedirte aprobar una iniciativa. "
                "Córtame en cuanto: 1) use jerga técnica sin traducir; 2) tarde más de 20 segundos en ir al grano; "
                "3) no diga qué ahorro o riesgo reduce. Cuando sea claro, hazme la pregunta más difícil de comité. "
                "Habla en español de España, con frases cortas.»</i>",
                spb,
            ),
        ], bg="#f0fdf4", border="#86efac"),
        Spacer(1, 4.5),
        box([
            Paragraph("B) Cliente escéptico ante un retraso o alcance (gestión de conflictos):", spt),
            Paragraph(
                "<i>«Eres un cliente molesto porque una entrega lleva retraso. No aceptes excusas vagas ni culpes a "
                "terceros. Córtame si doy rodeos o prometo fechas sin plan concreto. Cuando te dé una salida realista "
                "con mitigación y fecha, exígeme el siguiente paso exacto. Habla en español de España, tono firme y profesional.»</i>",
                spb,
            ),
        ], bg="#f0f9ff", border="#7dd3fc"),
        Spacer(1, 4.5),
        box([
            Paragraph("C) Comité de Arquitectura / TI (objeciones técnicas y seguridad):", spt),
            Paragraph(
                "<i>«Eres el responsable de Seguridad y Arquitectura. Voy a defender un cambio de solución. "
                "Interrúmpeme para cuestionar costes ocultos, dependencias, plan de vuelta atrás y cumplimiento NDA. "
                "Cierra diciéndome en 2 líneas qué punto flaco debo reforzar antes de la reunión real.»</i>",
                spb,
            ),
        ], bg="#f8fafc", border="#94a3b8"),
        Spacer(1, 6.5),
        box([
            Paragraph(
                "<b>Seguridad NDA obligatoria:</b> Usa siempre <b>nombres, cifras y clientes inventados o anonimizados</b>. "
                "AI Studio Live es una herramienta de entrenamiento verbal en la nube: nunca dictes datos reales bajo "
                "contrato ni información confidencial.",
                ParagraphStyle("Warn", fontName="Helvetica", fontSize=8.5, textColor=colors.HexColor("#78350f"), leading=11.8),
            ),
        ], bg="#fffbeb", border="#f59e0b"),
        Spacer(1, 5.5),
        Paragraph(
            "Acceso directo: https://aistudio.google.com/live  |  No modifica tu Kit ZIP ni tus reglas de gobernanza.  |  "
            "Vídeo de referencia del mecanismo Duplex: https://www.youtube.com/watch?v=MgttjmLCF0c",
            sf,
        ),
    ]

    doc.build(story)
    print(f"OK PDF generado: {OUT} ({__import__('os').path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    build()
