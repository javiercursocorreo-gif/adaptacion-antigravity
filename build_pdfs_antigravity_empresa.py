#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador editorial nativo en Python puro (sin dependencias externas) para
00. ADAPTACION_EMPRESA_ANTIGRAVITY/:
- 00. ENLACE_AL_PORTAL_DE_ANTIGRAVITY.pdf
- 01. PROCEDIMIENTO_GAP_FUNCIONAL_DETERMINISTA_ANTIGRAVITY.pdf
- 03. SEGURIDAD_CONFIDENCIALIDAD_Y_LISTA_REVISION_ANTIGRAVITY.pdf
- 04. ARQUITECTURA_Y_SOLUCIONES_ANTIGRAVITY_EMPRESA.pdf
"""
import os
import textwrap

BASE = os.path.dirname(os.path.abspath(__file__))

# A4: 595.28 x 841.89 pt
PAGE_W = 595.28
PAGE_H = 841.89
MARGIN_L = 44
MARGIN_R = 44
CONTENT_W = PAGE_W - MARGIN_L - MARGIN_R

# Mapa WinAnsi básico para tildes/eñes/símbolos en Type1 Helvetica
CHAR_MAP = {
    "á": "\\341", "é": "\\351", "í": "\\355", "ó": "\\363", "ú": "\\372",
    "Á": "\\301", "É": "\\311", "Í": "\\315", "Ó": "\\323", "Ú": "\\332",
    "ñ": "\\361", "Ñ": "\\321", "ü": "\\374", "Ü": "\\334",
    "¿": "\\277", "¡": "\\241", "º": "\\272", "ª": "\\252",
    "€": "\\200", "«": "\\253", "»": "\\273", "·": "\\267",
    "–": "-", "—": "-", "’": "'", "‘": "'", "“": '"', "”": '"',
    "➔": "->", "→": "->", "✅": "[OK]", "❌": "[NO]", "⚠️": "[!]",
    "☐": "[ ]", "🔐": "", "📄": "", "📦": "", "🛡️": "",
}


def pdf_esc(text):
    out = []
    for ch in text:
        if ch in CHAR_MAP:
            out.append(CHAR_MAP[ch])
        elif ch == "\\":
            out.append("\\\\")
        elif ch == "(":
            out.append("\\(")
        elif ch == ")":
            out.append("\\)")
        elif 32 <= ord(ch) <= 126:
            out.append(ch)
        else:
            out.append("?")
    return "".join(out)


class NativeDoc:
    def __init__(self, header_title, footer_left):
        self.header_title = header_title
        self.footer_left = footer_left
        self.pages = []
        self.links = []  # list of lists of (x1, y1, x2, y2, url) per page
        self.cur = []
        self.cur_links = []
        self.y = PAGE_H - 52
        self._new_page(first=True)

    def _new_page(self, first=False):
        if not first:
            self.pages.append("\n".join(self.cur))
            self.links.append(self.cur_links)
        self.cur = []
        self.cur_links = []
        self.y = PAGE_H - 46
        # Barra superior discreta en págs > 1
        if not first:
            self.cur.append("0.06 0.09 0.16 rg")
            self.cur.append(f"0 {PAGE_H - 28:.2f} {PAGE_W:.2f} 28 re f")
            self.cur.append("0.70 0.85 0.98 rg")
            self.cur.append(f"BT /F2 8.5 Tf {MARGIN_L} {PAGE_H - 18:.2f} Td ({pdf_esc(self.header_title)}) Tj ET")
            self.y = PAGE_H - 52

    def check_space(self, needed):
        if self.y - needed < 52:
            self._new_page(first=False)

    def banner(self, badge, title, subtitle):
        h = 74
        self.check_space(h + 10)
        y_bot = self.y - h
        self.cur.append("0.06 0.09 0.16 rg")
        self.cur.append(f"{MARGIN_L} {y_bot:.2f} {CONTENT_W:.2f} {h:.2f} re f")
        # Acento cian arriba
        self.cur.append("0.22 0.74 0.97 rg")
        self.cur.append(f"{MARGIN_L} {self.y - 4:.2f} {CONTENT_W:.2f} 4 re f")
        self.cur.append(f"BT /F2 8.5 Tf {MARGIN_L + 14} {self.y - 20:.2f} Td ({pdf_esc(badge)}) Tj ET")
        self.cur.append("1 1 1 rg")
        self.cur.append(f"BT /F2 15 Tf {MARGIN_L + 14} {self.y - 40:.2f} Td ({pdf_esc(title)}) Tj ET")
        self.cur.append("0.78 0.84 0.92 rg")
        self.cur.append(f"BT /F1 9.5 Tf {MARGIN_L + 14} {self.y - 58:.2f} Td ({pdf_esc(subtitle)}) Tj ET")
        self.y = y_bot - 14

    def section(self, title):
        self.check_space(34)
        self.y -= 4
        self.cur.append("0.92 0.96 0.99 rg")
        self.cur.append(f"{MARGIN_L} {self.y - 22:.2f} {CONTENT_W:.2f} 22 re f")
        self.cur.append("0.08 0.38 0.68 rg")
        self.cur.append(f"{MARGIN_L} {self.y - 22:.2f} 4 22 re f")
        self.cur.append("0.06 0.14 0.28 rg")
        self.cur.append(f"BT /F2 11 Tf {MARGIN_L + 10} {self.y - 15:.2f} Td ({pdf_esc(title)}) Tj ET")
        self.y -= 30

    def paragraph(self, text, font="/F1", size=9.8, leading=13.5, color="0.12 0.15 0.20", indent=0):
        max_chars = int((CONTENT_W - indent) / (size * 0.50))
        lines = []
        for raw_p in text.split("\n"):
            if not raw_p.strip():
                lines.append("")
            else:
                lines.extend(textwrap.wrap(raw_p, width=max_chars))
        for ln in lines:
            self.check_space(leading + 4)
            if ln:
                self.cur.append(f"{color} rg")
                self.cur.append(f"BT {font} {size} Tf {MARGIN_L + indent} {self.y:.2f} Td ({pdf_esc(ln)}) Tj ET")
            self.y -= leading
        self.y -= 3

    def box(self, title, lines_list, bg="0.96 0.97 0.98", border="0.22 0.74 0.97", title_color="0.06 0.14 0.28"):
        wrapped = []
        max_chars = int((CONTENT_W - 24) / (9.4 * 0.50))
        for item in lines_list:
            wrapped.extend(textwrap.wrap(item, width=max_chars))
        h = 26 + len(wrapped) * 13 + 8
        self.check_space(h + 8)
        y_bot = self.y - h
        self.cur.append(f"{bg} rg")
        self.cur.append(f"{MARGIN_L} {y_bot:.2f} {CONTENT_W:.2f} {h:.2f} re f")
        self.cur.append(f"{border} rg")
        self.cur.append(f"{MARGIN_L} {y_bot:.2f} 4 {h:.2f} re f")
        self.cur.append(f"{title_color} rg")
        self.cur.append(f"BT /F2 10 Tf {MARGIN_L + 12} {self.y - 16:.2f} Td ({pdf_esc(title)}) Tj ET")
        cy = self.y - 32
        self.cur.append("0.15 0.18 0.24 rg")
        for ln in wrapped:
            self.cur.append(f"BT /F1 9.4 Tf {MARGIN_L + 12} {cy:.2f} Td ({pdf_esc(ln)}) Tj ET")
            cy -= 13
        self.y = y_bot - 10

    def link_button(self, label, url):
        h = 30
        self.check_space(h + 8)
        y_bot = self.y - h
        self.cur.append("0.08 0.45 0.78 rg")
        self.cur.append(f"{MARGIN_L} {y_bot:.2f} {CONTENT_W:.2f} {h:.2f} re f")
        self.cur.append("1 1 1 rg")
        self.cur.append(f"BT /F2 10.2 Tf {MARGIN_L + 14} {y_bot + 10:.2f} Td ({pdf_esc(label)}) Tj ET")
        self.cur_links.append((MARGIN_L, y_bot, MARGIN_L + CONTENT_W, y_bot + h, url))
        self.y = y_bot - 10

    def save(self, path):
        self.pages.append("\n".join(self.cur))
        self.links.append(self.cur_links)
        total = len(self.pages)

        # Añadir pie de página a cada página
        final_pages = []
        for idx, p_content in enumerate(self.pages, start=1):
            footer = [
                "0.75 0.78 0.82 RG 0.5 w",
                f"{MARGIN_L} 34 m {PAGE_W - MARGIN_R} 34 l S",
                "0.40 0.45 0.52 rg",
                f"BT /F1 8 Tf {MARGIN_L} 22 Td ({pdf_esc(self.footer_left)}) Tj ET",
                f"BT /F1 8 Tf {PAGE_W - MARGIN_R - 58} 22 Td ({pdf_esc(f'Pagina {idx} de {total}')}) Tj ET",
            ]
            final_pages.append(p_content + "\n" + "\n".join(footer))

        objs = []

        def add_obj(body):
            objs.append(body)
            return len(objs)

        # 1: Catalog, 2: Pages, 3: F1 Helvetica, 4: F2 Helvetica-Bold
        add_obj("")  # placeholder 1
        add_obj("")  # placeholder 2
        f1_id = add_obj("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>")
        f2_id = add_obj("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>")

        page_ids = []
        for idx, content in enumerate(final_pages):
            stream_bytes = content.encode("latin-1", errors="replace")
            c_id = add_obj(f"<< /Length {len(stream_bytes)} >>\nstream\n{content}\nendstream")
            annots = []
            for (x1, y1, x2, y2, url) in self.links[idx]:
                a_id = add_obj(
                    f"<< /Type /Annot /Subtype /Link /Rect [{x1:.2f} {y1:.2f} {x2:.2f} {y2:.2f}] "
                    f"/Border [0 0 0] /A << /S /URI /URI ({pdf_esc(url)}) >> >>"
                )
                annots.append(f"{a_id} 0 R")
            ann_str = f"/Annots [{' '.join(annots)}]" if annots else ""
            p_id = add_obj(
                f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {PAGE_W:.2f} {PAGE_H:.2f}] "
                f"/Resources << /Font << /F1 {f1_id} 0 R /F2 {f2_id} 0 R >> >> /Contents {c_id} 0 R {ann_str} >>"
            )
            page_ids.append(p_id)

        objs[0] = "<< /Type /Catalog /Pages 2 0 R >>"
        kids = " ".join(f"{pid} 0 R" for pid in page_ids)
        objs[1] = f"<< /Type /Pages /Kids [{kids}] /Count {len(page_ids)} >>"

        # Serializar PDF
        pdf = ["%PDF-1.4\n"]
        offsets = [0]
        for i, obj in enumerate(objs, start=1):
            offsets.append(sum(len(x.encode("latin-1", errors="replace")) for x in pdf))
            pdf.append(f"{i} 0 obj\n{obj}\nendobj\n")
        xref_pos = sum(len(x.encode("latin-1", errors="replace")) for x in pdf)
        pdf.append(f"xref\n0 {len(objs) + 1}\n0000000000 65535 f \n")
        for off in offsets[1:]:
            pdf.append(f"{off:010d} 00000 n \n")
        pdf.append(f"trailer\n<< /Size {len(objs) + 1} /Root 1 0 R >>\nstartxref\n{xref_pos}\n%%EOF\n")

        with open(path, "wb") as f:
            f.write("".join(pdf).encode("latin-1", errors="replace"))
        print("PDF OK:", path, f"({total} pags, {os.path.getsize(path)} bytes)")


def build_00_portal():
    doc = NativeDoc("ENTORNO CORPORATIVO - ANTIGRAVITY & GITLAB", "Portal Oficial Antigravity Empresa - v1.0")
    doc.banner(
        "ENTORNO CORPORATIVO - ANTIGRAVITY & GITLAB",
        "Acceso Directo al Portal de Entregables",
        "Kit determinista, guia de seguridad de documentos y actualizacion automatica."
    )
    doc.section("1. URL Oficial del Portal (Guardar en Favoritos)")
    doc.paragraph("Haz clic en el boton inferior para abrir el portal corporativo de Antigravity en GitHub Pages:")
    doc.link_button(
        "ABRIR PORTAL OFICIAL ANTIGRAVITY: https://javiercursocorreo-gif.github.io/adaptacion-antigravity/",
        "https://javiercursocorreo-gif.github.io/adaptacion-antigravity/"
    )
    doc.section("2. Que encontraras en el Portal")
    doc.box(
        "Contenido incluido en esta entrega",
        [
            "01. Procedimiento de Gap Funcional Determinista (PDF 2 pags): Flujo en 8 pasos con Python local y Excel.",
            "02. Kit Inicial ZIP (02. WORKSPACE-ANTIGRAVITY-EMPRESA-PLANTILLA.zip): Reglas AGENTS.md, skills en .agents/skills/, .gitignore anti-fugas y ejemplo completo ADMS.",
            "03. Guia de Seguridad, Confidencialidad y Lista de Revision (PDF): Criterios para trabajar sin riesgos NDA.",
            "04. Guia de Arquitectura y Puente a Kiro (PDF/HTML): Como migrar en 5 minutos cuando llegue la licencia de Kiro."
        ]
    )
    doc.save(os.path.join(BASE, "00. ENLACE_AL_PORTAL_DE_ANTIGRAVITY.pdf"))


def build_01_gap():
    doc = NativeDoc("PROCEDIMIENTO GAP FUNCIONAL DETERMINISTA - ANTIGRAVITY", "Metodologia Determinista Antigravity - v1.0")
    doc.banner(
        "TRABAJO DE CAMPO - METODOLOGIA DETERMINISTA",
        "Analisis de Gap Funcional con Antigravity",
        "Evaluacion reproducible de requisitos frente a analisis vigentes (Python local + Excel con formulas)."
    )
    doc.box(
        "Confirmacion importante: El Kit de Antigravity YA incluye el motor determinista completo",
        [
            "Incluye la carpeta ejemplo_comparativa_requisitos/ con los scripts reales en Python, el archivo veredictos_gap.json, el validador automatico validar_veredictos_gap.py y el Excel final RESULTADO_ANTIGRAVITY_GAP_ADMS.xlsx."
        ],
        bg="0.91 0.98 0.94", border="0.13 0.77 0.37", title_color="0.02 0.30 0.14"
    )
    doc.section("Los 8 Pasos del Procedimiento Determinista")
    pasos = [
        ("Paso 1. Descomprimir y abrir el Kit", "Abre en Antigravity la carpeta WORKSPACE-ANTIGRAVITY-EMPRESA-PLANTILLA. Nunca abras carpetas de clientes sin .gitignore activo."),
        ("Paso 2. Verificar Seguridad y Telemetria", "Revisa el PDF 03 (Lista de Revision): confirma cuenta corporativa/Workspace o telemetria desactivada y anonimiza si procede."),
        ("Paso 3. Depositar fuentes en fuentes_datos/", "Coloca los requisitos del cliente en 01_REQUISITOS_CLIENTE/ y los analisis vigentes en 02_ANALISIS_PRODUCTO/."),
        ("Paso 4. Indexacion local determinista (Python)", "Ejecuta el script indexador en local (BM25 / texto) para extraer evidencias de los .docx/.xlsx sin volcar documentos enteros al chat."),
        ("Paso 5. Evaluacion con Skill analista-gap", "Antigravity evalua cada requisito citando archivo, seccion y evidencia literal en veredictos_gap.json (cero datos inventados)."),
        ("Paso 6. Validacion automatica de veredictos", "Ejecuta python3 validar_veredictos_gap.py para comprobar integridad estructural y coherencia antes de construir el Excel."),
        ("Paso 7. Generacion de Excel con formulas reales", "El script genera el informe en informes/ usando formulas nativas SUM y COUNTIF (nunca porcentajes fijos a mano)."),
        ("Paso 8. Sensor pre-entrega y borrador local", "Pasa python3 validar_entrega_antigravity.py sobre los entregables en informes/ antes de enviar al cliente o subir a GitLab privado.")
    ]
    for t, desc in pasos:
        doc.box(t, [desc])
    doc.save(os.path.join(BASE, "01. PROCEDIMIENTO_GAP_FUNCIONAL_DETERMINISTA_ANTIGRAVITY.pdf"))


def build_03_seguridad():
    doc = NativeDoc("SEGURIDAD, CONFIDENCIALIDAD Y LISTA DE REVISION - ANTIGRAVITY", "Protocolo de Seguridad Documental - v1.0")
    doc.banner(
        "CONFIDENCIALIDAD, NDA Y TELEMETRIA",
        "Seguridad de Documentos en Antigravity",
        "Que riesgos existen segun el tipo de cuenta y lista de revision obligatoria antes de empezar."
    )
    doc.section("1. El punto critico: donde viajan los datos y segun que cuenta")
    doc.paragraph(
        "Antigravity no ejecuta el modelo de IA en local en tu portatil: cuando el agente lee un requisito, un fragmento de codigo o un Excel, ese contenido se envia a los servidores de Google para ser procesado. El nivel de proteccion contractual depende de la cuenta utilizada:"
    )
    doc.box(
        "[!] RIESGO ALTO - Cuenta Personal (@gmail.com o suscripcion Google AI particular)",
        [
            "- Bajo terminos de consumo, las interacciones, prompts y fragmentos leidos pueden registrarse y utilizarse para mejorar productos y modelos, salvo que desactives la telemetria.",
            "- NO cuenta con contrato empresarial (DPA / RGPD corporativo).",
            "- Recomendacion: si trabajas con cuenta personal, NO subas documentos con nombres reales de clientes, contratos ni datos personales (PII). Anonimiza antes."
        ],
        bg="0.99 0.93 0.93", border="0.86 0.15 0.15", title_color="0.55 0.08 0.08"
    )
    doc.box(
        "[OK] PROTECCION EMPRESARIAL - Google Workspace Corporativo / Google Cloud (GCP)",
        [
            "- Rigen los Google Cloud Terms of Service: tus prompts, codigo y documentos NO se usan para entrenar modelos de Google.",
            "- La telemetria de mejora viene desactivada por defecto y existe marco contractual empresarial."
        ],
        bg="0.91 0.98 0.94", border="0.13 0.77 0.37", title_color="0.02 0.30 0.14"
    )
    doc.section("2. Riesgos adicionales en Consultoria (NDA y Git)")
    doc.paragraph(
        "1) Perimetro de TI: aunque no entrene modelos, si el contrato del cliente prohibe sacar documentacion fuera de entornos aprobados (Microsoft/Copilot o AWS/Kiro), usar Antigravity con cuenta personal puede incumplir el NDA.\n"
        "2) Repositorios remotos: nunca subas fuentes_datos/ ni informes/ de clientes a GitHub publico. El Kit incluye un .gitignore blindado que bloquea estas carpetas por defecto."
    )
    doc.section("3. Lista de Revision de Seguridad (Marcar antes de trabajar)")
    checklist = [
        "[ ] 1. Tipo de cuenta verificado: he iniciado sesion con cuenta Google Workspace/GCP corporativa (preferido) o, si es personal, tengo autorizacion y aplico anonimizacion.",
        "[ ] 2. Telemetria desactivada: en Antigravity -> Settings -> Account / Telemetry he desactivado el envio de logs e interacciones para mejora de modelos.",
        "[ ] 3. Documentos anonimizados (si cuenta personal): sustituidos nombres de cliente, personas, importes sensibles y PII por etiquetas (Cliente_A, Proyecto_X).",
        "[ ] 4. .gitignore blindado activo: comprobado que fuentes_datos/, informes/, *.docx, *.xlsx y *.pdf estan bloqueados en .gitignore.",
        "[ ] 5. Trabajo 100% en local o GitLab privado: la carpeta de trabajo NO esta vinculada a ningun repositorio GitHub publico.",
        "[ ] 6. Procesamiento pesado en Python local: los pliegos completos se indexan y leen con scripts Python en disco, sin pegar documentos enteros en el chat.",
        "[ ] 7. Regla Solo Borradores: toda salida nueva se genera en informes/ y pasa validar_entrega_antigravity.py antes de enviarse.",
        "[ ] 8. Plan de transicion a Kiro listo: mantengo la estructura de carpetas limpia para migrar a Kiro en 5 minutos cuando llegue la licencia."
    ]
    doc.box("Checklist Pre-Arranque del Consultor (8 Puntos)", checklist, bg="0.96 0.97 0.99", border="0.22 0.50 0.85")
    doc.save(os.path.join(BASE, "03. SEGURIDAD_CONFIDENCIALIDAD_Y_LISTA_REVISION_ANTIGRAVITY.pdf"))


def build_04_arquitectura():
    doc = NativeDoc("ARQUITECTURA Y GOBERNANZA ANTIGRAVITY EMPRESA", "Guia Ejecutiva y Puente a Kiro - v1.0")
    doc.banner(
        "ARQUITECTURA CORPORATIVA - ANTIGRAVITY & GITLAB",
        "Gobernanza Determinista y Puente Directo a Kiro",
        "Como operar hoy con Antigravity y migrar sin friccion cuando llegue la licencia de Kiro."
    )
    doc.section("1. Equivalencia de Estructura: Antigravity hoy -> Kiro manana")
    doc.paragraph(
        "Todo el trabajo que realices ahora con este Kit es 100% reutilizable cuando actives Amazon Kiro:\n"
        "- AGENTS.md y GEMINI.md: mismo archivo de reglas de gobernanza en raiz.\n"
        "- .agents/skills/*/SKILL.md: equivalente directo de .kiro/steering/*.md (analista-gap, gobernanza, verifica, relevo, roast-room).\n"
        "- fuentes_datos/, informes/ y scripts Python deterministas: identicos bit a bit, sin cambiar una sola linea de tu flujo de trabajo."
    )
    doc.section("2. Mitigacion de las 4 D en Antigravity")
    doc.box(
        "Las 4 Salvaguardas Activas en AGENTS.md",
        [
            "1. Anti-Duplicacion: reutiliza plantillas y scripts del workspace.",
            "2. Anti-Drift: respeta el alcance pactado en estado_tareas.json.",
            "3. Anti-Deluge: salidas ejecutivas en Excel con formulas, CSV (;) o cuadro de mando HTML unico.",
            "4. Anti-Deception: cero porcentajes inventados; todo veredicto pasa por validar_veredictos_gap.py."
        ]
    )
    doc.section("3. Actualizacion Viva del Core y Rollback")
    doc.paragraph(
        "- Para actualizar tus reglas y skills sin tocar tus datos: pide a Antigravity 'Actualiza mi Core' o ejecuta python3 actualizar_core_antigravity.py.\n"
        "- Si necesitas volver al modo estandar sin reglas en 5 segundos: ejecuta desactivar_gobernanza.bat."
    )
    doc.save(os.path.join(BASE, "04. ARQUITECTURA_Y_SOLUCIONES_ANTIGRAVITY_EMPRESA.pdf"))


if __name__ == "__main__":
    build_00_portal()
    build_01_gap()
    build_03_seguridad()
    build_04_arquitectura()
