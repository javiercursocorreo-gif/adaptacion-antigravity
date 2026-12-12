#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador editorial nativo en Python puro para 00. ADAPTACION_EMPRESA_ANTIGRAVITY/:
Orden por prioridad de lectura:
- 00. ENLACE_AL_PORTAL_DE_ANTIGRAVITY.pdf
- 01. SEGURIDAD_CONFIDENCIALIDAD_Y_LISTA_REVISION.pdf
- 02. PROCEDIMIENTO_GAP_FUNCIONAL_DETERMINISTA.pdf (con rutas exactas de cada paso)
- 04. ARQUITECTURA_Y_PUENTE_A_KIRO.pdf
"""
import os
import textwrap

BASE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.dirname(BASE) if os.path.basename(BASE) == "99_AUXILIAR_GENERADORES" else BASE

PAGE_W = 595.28
PAGE_H = 841.89
MARGIN_L = 44
MARGIN_R = 44
CONTENT_W = PAGE_W - MARGIN_L - MARGIN_R

CHAR_MAP = {
    "á": "\\341", "é": "\\351", "í": "\\355", "ó": "\\363", "ú": "\\372",
    "Á": "\\301", "É": "\\311", "Í": "\\315", "Ó": "\\323", "Ú": "\\332",
    "ñ": "\\361", "Ñ": "\\321", "ü": "\\374", "Ü": "\\334",
    "¿": "\\277", "¡": "\\241", "º": "\\272", "ª": "\\252",
    "€": "\\200", "«": "\\253", "»": "\\273", "·": "\\267",
    "–": "-", "—": "-", "’": "'", "‘": "'", "“": '"', "”": '"',
    "➔": "->", "→": "->", "✅": "[OK]", "❌": "[NO]", "⚠️": "[!]",
    "☐": "[ ]",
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
        self.links = []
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
        max_chars = int((CONTENT_W - 24) / (9.3 * 0.50))
        for item in lines_list:
            wrapped.extend(textwrap.wrap(item, width=max_chars))
        h = 26 + len(wrapped) * 12.8 + 8
        self.check_space(h + 8)
        y_bot = self.y - h
        self.cur.append(f"{bg} rg")
        self.cur.append(f"{MARGIN_L} {y_bot:.2f} {CONTENT_W:.2f} {h:.2f} re f")
        self.cur.append(f"{border} rg")
        self.cur.append(f"{MARGIN_L} {y_bot:.2f} 4 {h:.2f} re f")
        self.cur.append(f"{title_color} rg")
        self.cur.append(f"BT /F2 10 Tf {MARGIN_L + 12} {self.y - 16:.2f} Td ({pdf_esc(title)}) Tj ET")
        cy = self.y - 31
        self.cur.append("0.15 0.18 0.24 rg")
        for ln in wrapped:
            self.cur.append(f"BT /F1 9.3 Tf {MARGIN_L + 12} {cy:.2f} Td ({pdf_esc(ln)}) Tj ET")
            cy -= 12.8
        self.y = y_bot - 9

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

        objs = ["", ""]
        def add_obj(body):
            objs.append(body)
            return len(objs)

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


def build_00():
    doc = NativeDoc("ENTORNO CORPORATIVO - ANTIGRAVITY & GITLAB", "00. Enlace al Portal Antigravity - v1.1")
    doc.banner(
        "ORDEN 00 - ACCESO PERMANENTE",
        "Portal Oficial Antigravity para Empresa",
        "Guarda este PDF para acceder siempre a la ultima version de los documentos y del Kit."
    )
    doc.section("URL Oficial del Portal")
    doc.link_button(
        "ABRIR PORTAL: https://javiercursocorreo-gif.github.io/adaptacion-antigravity/",
        "https://javiercursocorreo-gif.github.io/adaptacion-antigravity/"
    )
    doc.section("Orden Recomendado de Lectura")
    doc.box(
        "Sigue esta secuencia exacta (de arriba a abajo)",
        [
            "1. Lee primero: 01. SEGURIDAD_CONFIDENCIALIDAD_Y_LISTA_REVISION.pdf (antes de abrir datos de clientes).",
            "2. Lee segundo: 02. PROCEDIMIENTO_GAP_FUNCIONAL_DETERMINISTA.pdf (como usar cada carpeta y script).",
            "3. Descarga y descomprime: 03. WORKSPACE-ANTIGRAVITY-EMPRESA-PLANTILLA.zip.",
            "4. Consulta cuando quieras: 04. ARQUITECTURA_Y_PUENTE_A_KIRO.pdf."
        ]
    )
    doc.save(os.path.join(OUT_DIR, "00. ENLACE_AL_PORTAL_DE_ANTIGRAVITY.pdf"))


def build_01_seguridad():
    doc = NativeDoc("01. SEGURIDAD Y LISTA DE REVISION - ANTIGRAVITY", "01. Lectura Obligatoria Antes de Empezar - v1.1")
    doc.banner(
        "ORDEN 01 - LECTURA OBLIGATORIA",
        "Seguridad de Documentos y Lista de Revision",
        "Que riesgos existen segun el tipo de cuenta en Antigravity y checklist previo de 8 puntos."
    )
    doc.section("1. Donde viajan los datos y que cambia segun tu cuenta")
    doc.paragraph(
        "Antigravity no ejecuta el modelo de IA en local en tu portatil: cuando el agente lee un requisito, un fragmento de codigo o un Excel, ese contenido se envia a los servidores de Google para ser procesado."
    )
    doc.box(
        "[!] RIESGO ALTO - Cuenta Personal (@gmail.com o suscripcion Google AI particular)",
        [
            "- Bajo terminos de consumo, tus interacciones, prompts y fragmentos leidos pueden registrarse y usarse para mejorar productos/modelos salvo que desactives la telemetria.",
            "- NO cuenta con contrato empresarial (DPA / RGPD corporativo).",
            "- Regla practica: si usas cuenta personal, NO metas documentos con nombres reales de clientes ni datos personales (PII). Anonimiza antes."
        ],
        bg="0.99 0.93 0.93", border="0.86 0.15 0.15", title_color="0.55 0.08 0.08"
    )
    doc.box(
        "[OK] PROTECCION EMPRESARIAL - Google Workspace Corporativo / Google Cloud (GCP)",
        [
            "- Rigen los Google Cloud Terms of Service: tus prompts, codigo y documentos NO se usan para entrenar modelos de Google.",
            "- La telemetria de mejora viene desactivada por defecto bajo contrato empresarial."
        ],
        bg="0.91 0.98 0.94", border="0.13 0.77 0.37", title_color="0.02 0.30 0.14"
    )
    doc.section("2. Riesgos adicionales en Consultoria (NDA y Git)")
    doc.paragraph(
        "1) Perimetro de TI: si el contrato del cliente prohibe sacar documentacion fuera de entornos aprobados (Copilot o Kiro corporativo), usar Antigravity con cuenta personal puede incumplir el NDA.\n"
        "2) Repositorios remotos: nunca subas 01_FUENTES_DATOS/ ni 02_INFORMES_SALIDA/ a GitHub. El Kit lleva un .gitignore que los bloquea por defecto."
    )
    doc.section("3. Lista de Revision Previa (Marcar antes de trabajar)")
    checklist = [
        "[ ] 1. Cuenta verificada: sesion con Google Workspace/GCP corporativo (preferido) o cuenta personal con anonimizacion.",
        "[ ] 2. Telemetria desactivada: en Antigravity -> Settings -> Account / Telemetry desactivado el envio de logs.",
        "[ ] 3. Documentos anonimizados (si cuenta personal): sustituidos nombres reales, personas e importes por Cliente_A / Proyecto_X.",
        "[ ] 4. .gitignore activo: comprobado que 01_FUENTES_DATOS/ y 02_INFORMES_SALIDA/ estan excluidos de Git remoto.",
        "[ ] 5. Trabajo en local o GitLab privado: la carpeta NO esta conectada a ningun GitHub publico.",
        "[ ] 6. Proceso en Python local: los pliegos se indexan en disco con scripts Python sin pegarlos enteros al chat.",
        "[ ] 7. Regla Solo Borradores: toda salida nueva se guarda en 02_INFORMES_SALIDA/ antes de enviarla.",
        "[ ] 8. Puente a Kiro listo: estructura intacta para migrar a Amazon Kiro en 5 minutos cuando llegue la licencia."
    ]
    doc.box("Checklist Pre-Arranque del Consultor (8 Puntos)", checklist, bg="0.96 0.97 0.99", border="0.22 0.50 0.85")
    doc.save(os.path.join(OUT_DIR, "01. SEGURIDAD_CONFIDENCIALIDAD_Y_LISTA_REVISION.pdf"))


def build_02_gap():
    doc = NativeDoc("02. PROCEDIMIENTO GAP DETERMINISTA - ANTIGRAVITY", "02. Guia Practica Paso a Paso con Rutas Exactas - v1.1")
    doc.banner(
        "ORDEN 02 - GUIA DE USO DEL KIT",
        "Procedimiento de Gap Funcional Determinista",
        "Cada paso asociado exactamente a su carpeta y fichero dentro del Kit ZIP."
    )
    doc.box(
        "Mapa rapido del Kit (que hay en cada carpeta al descomprimir el ZIP)",
        [
            "- 00_EMPIEZA_AQUI_LEEME.txt -> Resumen rapido de 10 lineas.",
            "- 01_FUENTES_DATOS/ -> Aqui metes TUS documentos (01_REQUISITOS_CLIENTE/ y 02_ANALISIS_PRODUCTO/).",
            "- 02_INFORMES_SALIDA/ -> Aqui se guardan TUS informes finales (Excel, PDF, HTML).",
            "- 03_EJEMPLO_REAL_COMPLETO/ -> Ejemplo ADMS separado en 01_RESULTADOS_FINALES/ (para mirar) y 99_AUXILIAR_SCRIPTS_EJEMPLO/ (scripts).",
            "- 99_AUXILIAR_SISTEMA/ -> Herramientas internas automaticas (NO hace falta que las abras ni las leas)."
        ],
        bg="0.91 0.98 0.94", border="0.13 0.77 0.37", title_color="0.02 0.30 0.14"
    )
    doc.box(
        "Por que los documentos originales del ejemplo ADMS no estan dentro del ZIP",
        [
            "Por confidencialidad del piloto privado, en 03_EJEMPLO_REAL_COMPLETO/ se entregan los resultados finales (Excel, PDF y HTML) y los scripts Python que los generan, pero NO los .docx privados originales del cliente. Para tus proyectos nuevos, tus documentos reales van siempre en 01_FUENTES_DATOS/."
        ],
        bg="0.99 0.96 0.90", border="0.88 0.55 0.10", title_color="0.45 0.25 0.02"
    )
    doc.section("Los 8 Pasos con la Ruta Exacta de Cada Fichero")
    pasos = [
        ("Paso 1. Descomprimir y abrir la carpeta en Antigravity",
         "Descarga 03. WORKSPACE-ANTIGRAVITY-EMPRESA-PLANTILLA.zip, descomprimelo en tu PC/Mac y abre esa carpeta desde Antigravity. Lee 00_EMPIEZA_AQUI_LEEME.txt."),
        ("Paso 2. Pasar la Lista de Seguridad",
         "Antes de cargar ficheros reales, verifica los 8 puntos de 01. SEGURIDAD_CONFIDENCIALIDAD_Y_LISTA_REVISION.pdf."),
        ("Paso 3. Colocar tus fuentes reales",
         "Copia los requisitos del cliente en 01_FUENTES_DATOS/01_REQUISITOS_CLIENTE/ y tus analisis vigentes en 01_FUENTES_DATOS/02_ANALISIS_PRODUCTO/."),
        ("Paso 4. Indexacion local en disco (sin volcar todo al chat)",
         "Pide a Antigravity que adapte el script de ejemplo 03_EJEMPLO_REAL_COMPLETO/99_AUXILIAR_SCRIPTS_EJEMPLO/generar_evidencias_adms.py a tus documentos de 01_FUENTES_DATOS/. Ese script extrae evidencias en local sin enviar los .docx enteros al chat."),
        ("Paso 5. Evaluacion GAP con evidencia literal",
         "Antigravity aplica el skill .agents/skills/analista-gap/SKILL.md y genera el JSON de veredictos citando archivo y seccion exacta (modelo: 03_EJEMPLO_REAL_COMPLETO/99_AUXILIAR_SCRIPTS_EJEMPLO/veredictos_gap.json)."),
        ("Paso 6. Validacion automatica de coherencia",
         "Se ejecuta el validador 03_EJEMPLO_REAL_COMPLETO/99_AUXILIAR_SCRIPTS_EJEMPLO/validar_veredictos_gap.py (adaptado a tu JSON) para comprobar que no faltan requisitos ni hay cifras inventadas."),
        ("Paso 7. Generacion del Excel con formulas reales",
         "Usando como plantilla 03_EJEMPLO_REAL_COMPLETO/99_AUXILIAR_SCRIPTS_EJEMPLO/generar_paso1_excel.py, Antigravity genera tu Excel final en 02_INFORMES_SALIDA/ con formulas SUM y COUNTIF (como PASO_1_RESULTADO_GAP_ADMS.xlsx)."),
        ("Paso 8. Validacion pre-entrega y borrador final",
         "Antes de enviar nada al cliente, Antigravity ejecuta python3 99_AUXILIAR_SISTEMA/validar_entrega_antigravity.py sobre los ficheros de 02_INFORMES_SALIDA/ para garantizar que no estan vacios ni corruptos.")
    ]
    for t, desc in pasos:
        doc.box(t, [desc])
    doc.save(os.path.join(OUT_DIR, "02. PROCEDIMIENTO_GAP_FUNCIONAL_DETERMINISTA.pdf"))


def build_04_arq():
    doc = NativeDoc("04. ARQUITECTURA Y PUENTE A KIRO - ANTIGRAVITY", "04. Guia de Arquitectura y Migracion - v1.1")
    doc.banner(
        "ORDEN 04 - REFERENCIA Y TRANSICION A KIRO",
        "Gobernanza Corporativa y Puente a Amazon Kiro",
        "Como se organiza el sistema por dentro y como migrar en 5 minutos cuando llegue Kiro."
    )
    doc.section("1. Equivalencia directa: Antigravity hoy -> Kiro manana")
    doc.paragraph(
        "Todo lo que hagas con este Kit funciona igual cuando te activen Amazon Kiro:\n"
        "- AGENTS.md y GEMINI.md: mismo archivo de reglas en raiz.\n"
        "- .agents/skills/*/SKILL.md: equivalente directo de .kiro/steering/*.md.\n"
        "- 01_FUENTES_DATOS/, 02_INFORMES_SALIDA/ y scripts Python: 100% reutilizables sin cambiar una linea."
    )
    doc.section("2. Las 4 D y utilidades en 99_AUXILIAR_SISTEMA/")
    doc.box(
        "Que hace cada fichero tecnico en 99_AUXILIAR_SISTEMA/ (no necesitas tocarlos)",
        [
            "- actualizar_core_antigravity.py: actualiza reglas y skills desde GitHub Pages cuando dices 'Actualiza mi Core'.",
            "- validar_entrega_antigravity.py: comprueba que PDF, HTML, JSON y Excel generados sean validos.",
            "- plantilla_matriz_gap_funcional.csv / estado_tareas.json / INDICE_PROYECTO.yaml: control interno del agente.",
            "- desactivar_gobernanza.bat: desactiva temporalmente las reglas en 5 segundos (Rollback)."
        ]
    )
    doc.save(os.path.join(OUT_DIR, "04. ARQUITECTURA_Y_PUENTE_A_KIRO.pdf"))


if __name__ == "__main__":
    build_00()
    build_01_seguridad()
    build_02_gap()
    build_04_arq()
