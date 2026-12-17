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
            "3. Descarga y descomprime: WORKSPACE-ANTIGRAVITY-EMPRESA-2026-12-12.zip.",
            "4. Consulta cuando quieras: 04. ARQUITECTURA_Y_PUENTE_A_KIRO.pdf."
        ]
    )
    doc.save(os.path.join(OUT_DIR, "00. ENLACE_AL_PORTAL_DE_ANTIGRAVITY.pdf"))


def build_01_seguridad():
    doc = NativeDoc("01. SEGURIDAD Y LISTA DE REVISION - ANTIGRAVITY", "01. Lectura Obligatoria Antes de Empezar - v1.7 (Act. 17/12/2026)")
    doc.banner(
        "ORDEN 01 - LECTURA OBLIGATORIA · ACT. 17/12/2026",
        "Seguridad de Documentos y Lista de Revision",
        "Que riesgos existen, que es obligatorio vs. opcional y como anonimizar en 1 clic sin hacerlo a mano."
    )
    doc.section("1. Donde viajan los datos y que cambia segun tu cuenta")
    doc.paragraph(
        "Antigravity no ejecuta la IA dentro de tu portatil: cuando lee un documento, ese fragmento viaja a los servidores de Google. La proteccion depende de la cuenta con la que inicies sesion:"
    )
    doc.box(
        "[!] Cuenta Personal (@gmail.com o suscripcion Google AI particular)",
        [
            "- Riesgo: bajo terminos de consumo, tus consultas y fragmentos leidos pueden usarse para mejorar modelos salvo que apagues la telemetria, y NO tienes contrato empresarial (DPA/RGPD).",
            "- Que hacer: desactiva la telemetria y anonimiza automaticamente los nombres sensibles antes de trabajar."
        ],
        bg="0.99 0.93 0.93", border="0.86 0.15 0.15", title_color="0.55 0.08 0.08"
    )
    doc.box(
        "[OK] Cuenta Google Workspace Corporativa / Google Cloud (GCP)",
        [
            "- Rigen los Google Cloud Terms of Service: tus documentos NO se usan para entrenar modelos y la telemetria viene desactivada por defecto. Puedes trabajar sin anonimizar (salvo restriccion NDA del cliente)."
        ],
        bg="0.91 0.98 0.94", border="0.13 0.77 0.37", title_color="0.02 0.30 0.14"
    )
    doc.section("2. Como anonimizar documentos grandes SIN hacerlo a mano")
    doc.box(
        "Anonimizador automatico local incluido en la carpeta 04_COMANDOS (100% offline)",
        [
            "No tienes que abrir cientos de paginas a mano. En la carpeta 04_COMANDOS tienes un programa que trabaja en tu propio PC sin conectarse a internet:",
            "1. Abre el fichero diccionario_anonimizar.txt (en 04_COMANDOS) y apunta los nombres a ocultar (ej: EmpresaReal=Cliente_A).",
            "2. Pide a Antigravity en el chat: 'Ejecuta el anonimizador local sobre mis fuentes' (o lanza anonimizar_documentos.py desde 04_COMANDOS).",
            "3. Se crearan copias limpias en la subcarpeta 03_ANONIMIZADOS sin tocar nunca tus documentos originales."
        ],
        bg="0.96 0.97 0.99", border="0.22 0.50 0.85"
    )
    doc.section("3. Lista de Revision por Niveles (Que pasa si no cumples un punto?)")
    doc.box(
        "NIVEL 1 - IMPRESCINDIBLE (Riesgo legal / NDA si no se cumple)",
        [
            "[ ] 1. Cuenta y Telemetria: si usas cuenta personal, pincha en la rueda dentada (abajo a la izquierda) -> Settings -> Application -> Telemetry y deja todo asi: (a) desmarca 'Feedback: Enabled'; (b) cambia el desplegable 'Telemetry Level' de 'all' a 'off'; (c) desmarca 'Edit Stats: Enabled' (y deja sin marcar Details, Show Decorations y Show Status Bar, con Input Latency en 0). Reinicia Antigravity.",
            "[ ] 2. GitLab de empresa SI / GitHub publico NO: puedes conectar tu carpeta al GitLab privado de tu empresa sin problema. Lo prohibido es subir documentos de clientes a un GitHub publico."
        ],
        bg="0.99 0.95 0.92", border="0.88 0.45 0.12", title_color="0.55 0.22 0.02"
    )
    doc.box(
        "NIVEL 2 - SOLO SI USAS CUENTA PERSONAL CON DATOS CONFIDENCIALES",
        [
            "[ ] 3. Anonimizacion automatica: si trabajas con @gmail.com y un contrato NDA estricto, pasa antes el anonimizador local de la carpeta 04_COMANDOS. (Si usas cuenta Workspace/GCP o documentos sin NDA, puedes saltarte este paso)."
        ],
        bg="0.99 0.98 0.90", border="0.85 0.65 0.10", title_color="0.45 0.30 0.02"
    )
    doc.box(
        "NIVEL 3 - AUTOMATICO (Ya viene configurado en el Kit, no tienes que hacer nada)",
        [
            "[OK] 4. Bloqueo anti-subidas a Git: aunque conectes la carpeta a GitLab, tus documentos de cliente e informes quedan bloqueados para que nunca se suban por accidente.",
            "[OK] 5. Busqueda en tu propio ordenador: en vez de copiar y pegar un documento entero de 200 paginas en la ventana del chat, Antigravity usa un pequeno programa en tu PC que busca solo los parrafos relevantes (mas rapido y mucha menos exposicion).",
            "[OK] 6. Borradores verificados: todo informe sale primero en la carpeta 03_INFORMES_SALIDA y se comprueba automaticamente que no este vacio ni danado antes de abrirlo.",
            "[OK] 7. Puente a Kiro: la estructura ya es compatible para pasar a Amazon Kiro en 5 minutos cuando llegue la licencia."
        ],
        bg="0.91 0.98 0.94", border="0.13 0.77 0.37", title_color="0.02 0.30 0.14"
    )
    doc.save(os.path.join(OUT_DIR, "01. SEGURIDAD_CONFIDENCIALIDAD_Y_LISTA_REVISION.pdf"))


def build_02_gap():
    doc = NativeDoc("02. PROCEDIMIENTO GAP DETERMINISTA - ANTIGRAVITY", "02. Guia Practica Paso a Paso - v1.4")
    doc.banner(
        "ORDEN 02 - GUIA DE USO DEL KIT",
        "Procedimiento de Gap Funcional Determinista",
        "Como trabajar paso a paso de forma clara y reproducible (sin rutas complicadas)."
    )
    doc.box(
        "Mapa rapido del Kit (Metodologia editable + 5 carpetas limpias)",
        [
            "- 00_METODOLOGIA_GAP.md -> TU DOCUMENTO DE METODOLOGIA (reglas, criterios y columnas). Si quieres cambiar el metodo, pideselo a Antigravity sobre este archivo sin tocar codigo.",
            "- 01_EJEMPLO_REAL_COMPLETO -> Solo una muestra visual de resultados terminados (Excel, PDF y HTML). No es la metodologia.",
            "- 02_FUENTES_DATOS -> Aqui metes TUS documentos (Requisitos del cliente y Analisis vigentes).",
            "- 03_INFORMES_SALIDA -> Aqui salen TUS informes finales (Excel, PDF y prototipos).",
            "- 04_COMANDOS -> Solo los comandos que puedes lanzar tu (anonimizar, actualizar, validar).",
            "- 99_AUXILIAR_SISTEMA -> Motor de scripts comun y ficheros internos (NO hace falta abrirla)."
        ],
        bg="0.91 0.98 0.94", border="0.13 0.77 0.37", title_color="0.02 0.30 0.14"
    )
    doc.box(
        "Por que los documentos originales del ejemplo ADMS no estan dentro del ZIP",
        [
            "Por confidencialidad del piloto privado, en 01_EJEMPLO_REAL_COMPLETO se incluyen solo los resultados finales (Excel, PDF y HTML), pero NO los Word privados originales del cliente. Tus documentos reales iran siempre en la carpeta 02_FUENTES_DATOS."
        ],
        bg="0.99 0.96 0.90", border="0.88 0.55 0.10", title_color="0.45 0.25 0.02"
    )
    doc.section("Los 8 Pasos del Trabajo Diario (tu solo das UNA orden y recoges el resultado)")
    pasos = [
        ("Paso 1. Descomprimir y abrir el Kit",
         "Descarga el Kit ZIP del portal, descomprimelo en tu PC/Mac y abre esa carpeta directamente en Antigravity."),
        ("Paso 2. Revisar tu nivel de Seguridad",
         "Comprueba el Evaluador de Riesgo (Semaforo) en el portal antes de meter documentos reales de clientes."),
        ("Paso 3. Depositar tus documentos",
         "Copia los requisitos del cliente y tus analisis funcionales vigentes dentro de la carpeta 02_FUENTES_DATOS."),
        ("Paso 4. Escribir esta UNICA FRASE en el chat de Antigravity (desencadena todo lo demas)",
         "Copia y pega exactamente esta orden en el chat de Antigravity:\n"
         "\"Analiza los documentos de 02_FUENTES_DATOS siguiendo la metodologia de 00_METODOLOGIA_GAP.md, guarda el Excel final con formulas en 03_INFORMES_SALIDA y verifica que el archivo es valido.\"\n"
         "(Si quieres cambiar cualquier criterio o columna, pide antes: 'Modifica 00_METODOLOGIA_GAP.md para...')"),
        ("Paso 5. [Automatico] Busqueda local y evaluacion GAP con citas literales",
         "No tienes que lanzar ningun comando. Antigravity busca en tu PC los parrafos que responden a cada requisito (sin copiar documentos enteros al chat) y evalua si esta cubierto, parcial o no cubierto citando archivo y seccion exacta."),
        ("Paso 6. [Automatico] Comprobacion de coherencia",
         "Antigravity comprueba automaticamente que no se ha quedado ningun requisito sin revisar y que no hay cifras inventadas."),
        ("Paso 7. [Automatico] Generacion del Excel con formulas reales",
         "Antigravity construye la matriz Excel final con formulas reales (SUM y COUNTIF), siguiendo la estructura definida en 00_METODOLOGIA_GAP.md."),
        ("Paso 8. Verificacion automatica y donde recoger tu resultado",
         "Antigravity verifica automaticamente que el archivo no este vacio ni danado y te avisa cuando termina. Solo tienes que abrir la carpeta 03_INFORMES_SALIDA para recoger tu Excel final.")
    ]
    for t, desc in pasos:
        doc.box(t, [desc])
    doc.section("Que hago manana cuando lleguen nuevos requisitos o un nuevo proyecto?")
    doc.box(
        "Caso A - Mismo proyecto, llega una Vuelta 2 (mas requisitos para anadir)",
        [
            "- NO borres los documentos antiguos. Dile primero a Antigravity: 'Crea la subcarpeta Lote_02 dentro de 02_FUENTES_DATOS y registrala en el proyecto'. Asi Antigravity sabe desde el primer momento que existe ese nuevo lote.",
            "- Copia ahi los nuevos documentos y dile: 'Incorpora Lote_02 y genera una nueva version del Excel (v2) en 03_INFORMES_SALIDA sin sobrescribir el Excel v1 anterior'.",
            "- Nota: este metodo es 100% adaptable; si prefieres otro formato de Excel o de carpetas para tu equipo, lo ajustamos sin problema."
        ],
        bg="0.96 0.97 0.99", border="0.22 0.50 0.85"
    )
    doc.box(
        "Caso B - Proyecto o cliente distinto (para no mezclar nada)",
        [
            "- Dile primero a Antigravity: 'Crea la subcarpeta Proyecto_Cliente_B dentro de 02_FUENTES_DATOS y registrala como nuevo proyecto'. Asi Antigravity tiene conocimiento de que existe un nuevo cliente y no confundira peticiones ni documentos.",
            "- Mete ahi sus requisitos y analisis, y al lanzar el paso 4 indica ese proyecto para que genere su propio Excel independiente en 03_INFORMES_SALIDA."
        ],
        bg="0.91 0.98 0.94", border="0.13 0.77 0.37", title_color="0.02 0.30 0.14"
    )
    doc.save(os.path.join(OUT_DIR, "02. PROCEDIMIENTO_GAP_FUNCIONAL_DETERMINISTA.pdf"))


def build_04_arq():
    doc = NativeDoc("04. ARQUITECTURA Y PUENTE A KIRO - ANTIGRAVITY", "04. Guia de Arquitectura y Migracion - v1.4")
    doc.banner(
        "ORDEN 04 - REFERENCIA Y TRANSICION A KIRO",
        "Gobernanza Corporativa y Puente a Amazon Kiro",
        "Como se organiza el Kit y como migrar en 5 minutos cuando llegue tu licencia de Kiro."
    )
    doc.section("1. Equivalencia directa: Antigravity hoy -> Kiro manana")
    doc.paragraph(
        "Todo lo que hagas con este Kit funciona igual cuando te activen Amazon Kiro:\n"
        "- Las reglas de gobernanza (AGENTS.md) se reutilizan directamente en Kiro.\n"
        "- Las carpetas de fuentes, informes y scripts Python son 100% compatibles sin cambiar una linea."
    )
    doc.section("2. Separacion clara: 04_COMANDOS vs. 99_AUXILIAR_SISTEMA")
    doc.box(
        "Carpeta 04_COMANDOS (lo unico que puedes lanzar tu si lo necesitas)",
        [
            "- anonimizar_documentos.py y diccionario_anonimizar.txt: oculta nombres sensibles en local.",
            "- actualizar_core_antigravity.py (o el acceso directo .bat/.command): actualiza tus reglas sin tocar datos.",
            "- validar_entrega_antigravity.py: comprueba que tus informes finales sean validos.",
            "- desactivar_gobernanza.bat: desactiva temporalmente las reglas en 5 segundos."
        ]
    )
    doc.box(
        "Carpeta 99_AUXILIAR_SISTEMA (motor comun y ficheros internos que NO necesitas abrir)",
        [
            "Guarda el motor de scripts Python comun que Antigravity reutiliza en todos tus analisis GAP (carpeta motor_gap), junto con las plantillas CSV, el indice del proyecto y la configuracion interna."
        ]
    )
    doc.save(os.path.join(OUT_DIR, "04. ARQUITECTURA_Y_PUENTE_A_KIRO.pdf"))


if __name__ == "__main__":
    build_00()
    build_01_seguridad()
    build_02_gap()
    build_04_arq()
