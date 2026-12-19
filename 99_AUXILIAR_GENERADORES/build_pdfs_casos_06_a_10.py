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

def build_case(filename, num, title, subtitle, accent, why_title, why_text, steps, prompt_title, prompt_text, tip_text, ref_text):
    out = f"{BASE}/{filename}"
    doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=14*mm, rightMargin=14*mm, topMargin=12*mm, bottomMargin=12*mm)
    sk = ParagraphStyle("K", fontName="Helvetica-Bold", fontSize=8.3, textColor=colors.HexColor("#bae6fd"), leading=10.5)
    sh = ParagraphStyle("H", fontName="Helvetica-Bold", fontSize=15.5, textColor=colors.white, leading=19, spaceAfter=3)
    sp = ParagraphStyle("P", fontName="Helvetica", fontSize=9.0, textColor=colors.HexColor("#e2e8f0"), leading=12.2)
    ssec = ParagraphStyle("S", fontName="Helvetica-Bold", fontSize=10.2, textColor=colors.HexColor("#0f172a"), leading=13)
    sb = ParagraphStyle("B", fontName="Helvetica", fontSize=9.1, textColor=colors.HexColor("#1e293b"), leading=12.8, spaceAfter=3)
    sl = ParagraphStyle("L", fontName="Helvetica", fontSize=8.8, textColor=colors.HexColor("#1e293b"), leading=12.2, spaceAfter=2.5)
    spt = ParagraphStyle("PT", fontName="Helvetica-Bold", fontSize=8.9, textColor=colors.HexColor("#0c4a6e"), leading=11.5, spaceAfter=2)
    spb = ParagraphStyle("PB", fontName="Helvetica", fontSize=8.7, textColor=colors.HexColor("#0f172a"), leading=12.0)
    sf = ParagraphStyle("F", fontName="Helvetica", fontSize=8.0, textColor=colors.HexColor("#64748b"), leading=10.5)

    def sec_bar(txt):
        t = Table([[Paragraph(txt, ssec)]], colWidths=[182*mm])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (-1,-1), colors.HexColor("#e0f2fe")),
            ("LINEBEFORE", (0,0), (0,-1), 4, colors.HexColor(accent)),
            ("TOPPADDING", (0,0), (-1,-1), 5.5),
            ("BOTTOMPADDING", (0,0), (-1,-1), 5.5),
            ("LEFTPADDING", (0,0), (-1,-1), 10),
        ]))
        return t

    def box(paras, bg="#f8fafc", border="#cbd5e1"):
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

    hero = Table([[[
        Paragraph(f"ANTIGRAVITY PARA EMPRESA · CASO DE USO {num} · ACT. 19/12/2026", sk),
        Spacer(1, 2),
        Paragraph(title, sh),
        Paragraph(subtitle, sp),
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
        sec_bar(why_title),
        Spacer(1, 4),
        Paragraph(why_text, sb),
        Spacer(1, 4),
        sec_bar("2. Cómo aplicarlo en tu Kit de Empresa"),
        Spacer(1, 4),
        box([Paragraph(s, sl) for s in steps]),
        Spacer(1, 7),
        sec_bar("3. Prompt listo para copiar y pegar"),
        Spacer(1, 4),
        box([
            Paragraph(prompt_title, spt),
            Paragraph(prompt_text, spb),
        ], bg="#f0f9ff", border="#7dd3fc"),
        Spacer(1, 7),
        box([Paragraph(tip_text, sl)], bg="#fffbeb", border="#fcd34d"),
        Spacer(1, 6),
        Paragraph(f"<i>{ref_text} · Portal Antigravity Empresa v1.7.</i>", sf),
    ]
    doc.build(story)
    print("OK:", out)

if __name__ == "__main__":
    build_case(
        "06. CASO_USO_CONSEJO_CRITICO_ROAST_ROOM.pdf",
        "06",
        "Consejo Crítico Multi-Experto (Roast Room Ejecutivo)",
        "Someta propuestas, precios, arquitecturas o decisiones clave a 5 arquetipos independientes antes del comité",
        "#d97706",
        "1. Para qué sirve en consultoría estratégica",
        "Cuando una sola IA evalúa un borrador propio tiende a ser complaciente. Con la técnica <b>Roast Room</b>, Antigravity adopta 5 puntos de vista independientes (<i>Escéptico, Expansionista, Primeros Principios, Observador y Ejecutor</i>) para destapar riesgos, huecos de precio o objeciones del cliente antes de presentar la oferta.",
        [
            "<b>Paso 1 ·</b> Copia el borrador de la propuesta o decisión en <code>02_FUENTES_DATOS/</code> (anonimizado si procede).",
            "<b>Paso 2 ·</b> Pega el prompt de abajo en el chat de Antigravity.",
            "<b>Paso 3 ·</b> Revisa el veredicto en tabla y guarda las mejoras acordadas en <code>03_INFORMES_SALIDA/</code>.",
        ],
        "PROMPT · DEBATE DE 5 ARQUETIPOS CON % OK Y CONSENSO",
        "«Lee el documento de propuesta que está en 02_FUENTES_DATOS/ y somételo a un Consejo Crítico de 5 arquetipos independientes: 1) El Escéptico (riesgos y fallos ocultos), 2) El Expansionista (oportunidades no cobradas), 3) Primeros Principios (qué simplificar), 4) El Observador (cómo lo verá el cliente), y 5) El Ejecutor (viabilidad real de plazos). Entrega una tabla con Postura, Riesgo principal, Mejora concreta y % OK de cada uno, más un Consenso final de 5 líneas en 03_INFORMES_SALIDA/ROAST_ROOM_PROPUESTA.md.»",
        "<b>💡 Consejo:</b> Para decisiones muy relevantes (tarifas, arquitectura, contratos), pide primero los riesgos sin solución y luego debate cómo mitigar los 3 más graves.",
        "Adaptado de la Skill roast-room de Antigravity"
    )

    build_case(
        "07. CASO_USO_AUDITORIA_FACTUAL_VERIFICA.pdf",
        "07",
        "Auditoría Factual de Informes y Borradores (Verifica)",
        "Contrasta cada cifra, fecha, cláusula o requisito técnico frente a sus documentos fuente antes de enviar",
        "#dc2626",
        "1. Por qué es imprescindible antes de entregar un informe",
        "Un informe impecable en redacción puede contener una fecha antigua, un importe desfasado o una compatibilidad supuesta. Con <b>Verifica</b>, Antigravity cruza tu borrador frase a frase contra los documentos oficiales guardados en <code>02_FUENTES_DATOS/</code> y etiqueta cada dato sin inventar nada.",
        [
            "<b>Paso 1 ·</b> Pon en <code>02_FUENTES_DATOS/</code> tanto tu <b>borrador</b> como los <b>documentos fuente originales</b>.",
            "<b>Paso 2 ·</b> Pega el prompt de auditoría en el chat de Antigravity.",
            "<b>Paso 3 ·</b> Corrige únicamente los puntos marcados como <i>Sin fuente</i> o <i>Contradictorio</i>.",
        ],
        "PROMPT · AUDITORÍA DE AFIRMACIONES CONTRA FUENTES",
        "«Actúa como auditor factual estricto. Extrae todas las afirmaciones verificables (fechas, precios, porcentajes, plazos, versiones, requisitos técnicos y cláusulas) del borrador en 02_FUENTES_DATOS/ y contrástalas exclusivamente contra los documentos fuente de esa misma carpeta. Genera 03_INFORMES_SALIDA/AUDITORIA_VERIFICA.md con una tabla: Afirmación | Archivo fuente y cita | Estado (VERIFICADO / SIN FUENTE / CONTRADICTORIO) | Acción recomendada. No des por cierto ningún dato que no aparezca en las fuentes.»",
        "<b>🔒 Regla de Oro:</b> Si un dato no aparece respaldado en ningún documento fuente, déjalo marcado como <i>«pendiente de confirmar con cliente»</i> en lugar de estimarlo.",
        "Adaptado de la Skill verifica de Antigravity"
    )

    build_case(
        "08. CASO_USO_EXPLICADORES_ANIMADOS_HTML.pdf",
        "08",
        "Explicadores Interactivos HTML para Reuniones de Cliente",
        "Convierte flujos técnicos, aprobaciones o arquitecturas complejas en una presentación animada paso a paso",
        "#0284c7",
        "1. Más claro que 15 diapositivas estáticas de PowerPoint",
        "Cuando explicas un flujo operativo (OMS, aprobaciones, migración de datos o integración entre sistemas), un único archivo <b>HTML autónomo</b> con movimiento suave, flechas de flujo y pasos numerados permite enseñarlo en pantalla compartida en 1 clic, sin licencias ni dependencias externas.",
        [
            "<b>Paso 1 ·</b> Describe en 4–6 líneas el proceso que quieres explicar (o mete el documento en <code>02_FUENTES_DATOS/</code>).",
            "<b>Paso 2 ·</b> Ejecuta el prompt para generar el HTML autónomo en <code>03_INFORMES_SALIDA/</code>.",
            "<b>Paso 3 ·</b> Ábrelo con doble clic en Chrome/Edge y compártelo en la reunión (o súbelo a GitLab Pages).",
        ],
        "PROMPT · CREAR EXPLICADOR INTERACTIVO DE UN PROCESO",
        "«Crea en 03_INFORMES_SALIDA/ un único archivo autónomo EXPLICADOR_PROCESO.html que muestre de forma visual y animada el flujo descrito en [DESCRIBE EL PROCESO O ARCHIVO]. Usa estilo corporativo limpio, movimiento suave con flechas de flujo entre bloques, 4 o 5 pasos numerados con explicación ejecutiva breve, botones grandes de Reproducir / Pausar / Paso Siguiente y diseño adaptable a proyector y portátil. Sin librerías externas obligatorias.»",
        "<b>💡 Consejo:</b> Pide siempre un fondo claro y tipografía grande para que se lea sin esfuerzo en salas de reuniones o pantallas compartidas por Teams/Zoom.",
        "Adaptado de Explicadores Animados (Antigravity #5)"
    )

    build_case(
        "09. CASO_USO_RELEVO_Y_CONTINUIDAD_PROYECTO.pdf",
        "09",
        "Paquete de Relevo y Continuidad entre Sesiones (Relevo)",
        "Condensa un análisis largo en un resumen autónomo para abrir un chat limpio o pasar el trabajo a un compañero",
        "#7c3aed",
        "1. Evita perder decisiones cuando un chat se alarga",
        "En proyectos largos, un hilo de chat muy extenso se vuelve lento o pierde foco. Con <b>Relevo</b>, Antigravity genera un único archivo Markdown autónomo con las decisiones cerradas, los archivos modificados, los pendientes y los riesgos abiertos, listo para empezar un chat limpio (o continuar en otro equipo / Kiro).",
        [
            "<b>Paso 1 ·</b> Al cerrar una jornada o antes de cambiar de tema, pega el prompt de relevo en el chat actual.",
            "<b>Paso 2 ·</b> Antigravity guarda el paquete en <code>03_INFORMES_SALIDA/RELEVO_PROYECTO.md</code>.",
            "<b>Paso 3 ·</b> En el chat nuevo, solo tienes que decir: <i>«Lee 03_INFORMES_SALIDA/RELEVO_PROYECTO.md y continuamos.»</i>",
        ],
        "PROMPT · GENERAR PAQUETE AUTÓNOMO DE TRASPASO",
        "«Condensa todo el trabajo relevante de esta conversación en 03_INFORMES_SALIDA/RELEVO_PROYECTO.md para poder abrir un chat limpio o pasar el relevo a otro consultor sin perder contexto. Incluye exactamente 6 apartados breves: 1) Objetivo actual, 2) Decisiones cerradas (con fecha), 3) Archivos creados o modificados, 4) Datos/restricciones clave, 5) Riesgos o dudas abiertas, y 6) Próximos 3 pasos concretos. Cero relleno y sin incluir datos personales sensibles.»",
        "<b>💡 Consejo:</b> Combinar <i>+ New Chat</i> con un archivo de Relevo mantiene la IA rápida, reduce consumo de cuota y deja trazabilidad auditable del proyecto.",
        "Adaptado de la Skill relevo de Antigravity"
    )

    build_case(
        "10. CASO_USO_EXTENSION_CHROME_PROPIA.pdf",
        "10",
        "Extensión Propia de Chrome para Tareas Repetitivas",
        "Crea pequeñas utilidades de navegador (resaltar datos, copiar plantillas, rellenar notas) sin publicarlas en la tienda",
        "#16a34a",
        "1. Automatización ligera 100 % local en tu navegador",
        "Muchas tareas repetitivas de oficina ocurren en el navegador (copiar el mismo texto estándar, limpiar un formato o extraer enlaces de una tabla). Antigravity puede generarte una <b>extensión privada de Chrome en 1 carpeta local</b> que se carga en modo desarrollador y no sube datos a ningún servidor externo.",
        [
            "<b>Paso 1 ·</b> Pide a Antigravity que cree la extensión dentro de una subcarpeta limpia en <code>03_INFORMES_SALIDA/MI_EXTENSION_CHROME/</code>.",
            "<b>Paso 2 ·</b> Abre Chrome, escribe <code>chrome://extensions</code> y activa <b>Modo de desarrollador</b> (arriba a la derecha).",
            "<b>Paso 3 ·</b> Pulsa <b>Cargar descomprimida</b> y selecciona esa carpeta. Listo: el icono aparece junto a tu barra de direcciones.",
        ],
        "PROMPT · CREAR UNA MINI-EXTENSIÓN UTILITARIA DE CHROME",
        "«Crea en 03_INFORMES_SALIDA/MI_EXTENSION_CHROME/ una extensión mínima de Google Chrome (Manifest V3, sin permisos peligrosos ni envíos externos) que al pulsar su icono muestre una ventanita limpia con: [DESCRIBE TU TAREA: ej. 5 botones para copiar respuestas estándar al portapapeles / extraer todos los enlaces de la pestaña actual a texto / un bloc de notas rápido local]. Incluye un archivo LEEME.txt de 4 líneas con los pasos para cargarla.»",
        "<b>🔒 Seguridad TI:</b> Pide siempre <i>«sin permisos externos ni envío de datos a internet»</i> y comprueba primero con tu departamento de TI si permiten cargar extensiones locales en modo desarrollador.",
        "Referencia de caso de uso: vídeo Salutecnia (JwAKspFuTyg)"
    )
