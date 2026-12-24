#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_pdf_caso_14_ingenieria_inversa_clean_room.py
Genera '14. CASO_USO_INGENIERIA_INVERSA_CLEAN_ROOM.pdf' (1 pág. A4, Python estándar nativo)
para el portal Antigravity Empresa (Bloque 2 · Casos de Uso).
"""

import os
import textwrap

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(SCRIPT_DIR), "14. CASO_USO_INGENIERIA_INVERSA_CLEAN_ROOM.pdf")

BLUE = (0.008, 0.518, 0.780)
BLUE_SOFT = (0.941, 0.976, 1.000)
BLUE_BDR = (0.490, 0.827, 0.988)
GREEN = (0.086, 0.502, 0.239)
GREEN_SOFT = (0.941, 0.992, 0.957)
GREEN_BDR = (0.525, 0.937, 0.675)
AMBER = (0.706, 0.325, 0.035)
AMBER_SOFT = (1.000, 0.984, 0.922)
AMBER_BDR = (0.988, 0.827, 0.302)
RED = (0.725, 0.110, 0.110)
RED_SOFT = (0.996, 0.949, 0.949)
RED_BDR = (0.988, 0.647, 0.647)
DARK = (0.059, 0.090, 0.165)
TEXT = (0.118, 0.161, 0.231)
MUTED = (0.392, 0.455, 0.545)
CARD_BG = (0.973, 0.980, 0.988)
CARD_BDR = (0.886, 0.910, 0.941)
WHITE = (1.0, 1.0, 1.0)


def pdf_escape(text: str) -> str:
    replacements = {
        "\u2014": "-", "\u2013": "-", "\u2018": "'", "\u2019": "'",
        "\u201c": "<<", "\u201d": ">>", "\u00ab": "<<", "\u00bb": ">>",
        "\u2022": "\x95", "\u2026": "...", "\u2192": "->", "\u20ac": "\x80",
        "\u00b0": "\xb0", "\u00ba": "\xba", "\u00aa": "\xaa",
        "\u00bf": "\xbf", "\u00a1": "\xa1",
    }
    for k, v in replacements.items():
        text = text.replace(k, v)
    out = text.encode("cp1252", errors="replace").decode("latin-1")
    return out.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


class NativePDF:
    def __init__(self, w=595.28, h=841.89):
        self.w, self.h, self.pages, self.buf = w, h, [], []

    def new_page(self): self.buf = []
    def end_page(self): self.pages.append("".join(self.buf)); self.buf = []
    def fill_rgb(self, rgb): self.buf.append(f"{rgb[0]:.3f} {rgb[1]:.3f} {rgb[2]:.3f} rg\n")
    def stroke_rgb(self, rgb): self.buf.append(f"{rgb[0]:.3f} {rgb[1]:.3f} {rgb[2]:.3f} RG\n")
    def lw(self, v): self.buf.append(f"{v:.2f} w\n")

    def rect(self, x, y, w, h, fill=True, stroke=True):
        op = "B" if (fill and stroke) else ("f" if fill else "S")
        self.buf.append(f"{x:.2f} {y:.2f} {w:.2f} {h:.2f} re {op}\n")

    def line(self, x1, y1, x2, y2):
        self.buf.append(f"{x1:.2f} {y1:.2f} m {x2:.2f} {y2:.2f} l S\n")

    def text(self, x, y, txt, size=9, font="F1", color=TEXT):
        self.fill_rgb(color)
        self.buf.append(f"BT /{font} {size:.2f} Tf {x:.2f} {y:.2f} Td ({pdf_escape(txt)}) Tj ET\n")

    def wrap_lines(self, txt, max_w, size, is_bold=False):
        factor = 0.54 if is_bold else 0.50
        max_chars = max(18, int(max_w / (size * factor)))
        return textwrap.wrap(txt, width=max_chars, break_long_words=False, break_on_hyphens=False) or [""]

    def header(self, kicker, title, subtitle, accent=BLUE):
        self.fill_rgb(DARK)
        self.rect(0, self.h - 74, self.w, 74, fill=True, stroke=False)
        self.fill_rgb(accent)
        self.rect(0, self.h - 78, self.w, 4, fill=True, stroke=False)
        self.text(34, self.h - 23, kicker, 7.6, "F2", (0.729, 0.902, 0.992))
        self.text(34, self.h - 45, title, 14.2, "F2", WHITE)
        self.text(34, self.h - 61, subtitle, 8.3, "F1", (0.886, 0.910, 0.941))

    def footer(self, note):
        self.stroke_rgb(CARD_BDR)
        self.lw(0.6)
        self.line(34, 30, self.w - 34, 30)
        self.text(34, 19, note, 7.0, "F1", MUTED)

    def draw_card(self, x, y_top, w, title, items, accent=BLUE, bg=CARD_BG, border=CARD_BDR,
                  title_size=9.5, body_size=8.1, lead_h=11.0, pad=8.5, alert_style=False, bullet=True):
        inner_w = w - 2 * pad - 6
        rendered = []
        total_lines = 0
        for lead, body in items:
            full = (f"• {lead}: {body}" if lead else f"• {body}") if bullet else (f"{lead}: {body}" if lead else body)
            lines = self.wrap_lines(full, inner_w, body_size)
            rendered.append((lead, lines))
            total_lines += len(lines)

        box_h = pad + 14 + total_lines * lead_h + max(0, len(items) - 1) * 2.5 + pad - 2
        y_bot = y_top - box_h
        self.fill_rgb(bg)
        self.stroke_rgb(border)
        self.lw(0.95 if alert_style else 0.75)
        self.rect(x, y_bot, w, box_h, fill=True, stroke=True)
        self.fill_rgb(accent)
        self.rect(x, y_bot, 4, box_h, fill=True, stroke=False)
        self.text(x + pad + 4, y_top - pad - 7.5, title, title_size, "F2", accent if alert_style else DARK)
        self.stroke_rgb(border)
        self.lw(0.45)
        self.line(x + pad + 4, y_top - pad - 12, x + w - pad, y_top - pad - 12)
        cy = y_top - pad - 23
        for lead, lines in rendered:
            for i, ln in enumerate(lines):
                target = (f"• {lead}:" if bullet else f"{lead}:") if lead else ""
                if i == 0 and lead and ln.startswith(target):
                    self.text(x + pad + 4, cy, target, body_size, "F2", RED if alert_style else DARK)
                    pw = len(target) * body_size * 0.50
                    self.text(x + pad + 4 + pw + 1.5, cy, ln[len(target):], body_size, "F1", TEXT)
                else:
                    self.text(x + pad + 4, cy, ln, body_size, "F1", TEXT)
                cy -= lead_h
            cy -= 2.5
        return y_bot

    def save(self, path):
        objs = [b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n"]
        n = len(self.pages)
        kids = " ".join(f"{5 + 2 * i} 0 R" for i in range(n))
        objs.append(f"2 0 obj\n<< /Type /Pages /Kids [{kids}] /Count {n} >>\nendobj\n".encode("latin-1"))
        objs.append(b"3 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>\nendobj\n")
        objs.append(b"4 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>\nendobj\n")
        for i, s in enumerate(self.pages):
            pid, cid = 5 + 2 * i, 6 + 2 * i
            d = s.encode("latin-1")
            objs.append(
                f"{pid} 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {self.w:.2f} {self.h:.2f}] "
                f"/Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> /Contents {cid} 0 R >>\nendobj\n".encode("latin-1")
            )
            objs.append(f"{cid} 0 obj\n<< /Length {len(d)} >>\nstream\n".encode("latin-1") + d + b"\nendstream\nendobj\n")
        out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
        offs = [0]
        for o in objs:
            offs.append(len(out))
            out.extend(o)
        xr = len(out)
        out.extend(f"xref\n0 {len(objs) + 1}\n".encode("latin-1"))
        out.extend(b"0000000000 65535 f \n")
        for off in offs[1:]:
            out.extend(f"{off:010d} 00000 n \n".encode("latin-1"))
        out.extend(f"trailer\n<< /Size {len(objs) + 1} /Root 1 0 R >>\nstartxref\n{xr}\n%%EOF\n".encode("latin-1"))
        with open(path, "wb") as f:
            f.write(out)


def build():
    pdf = NativePDF()
    M = 34
    W = pdf.w - 2 * M
    pdf.new_page()
    pdf.header(
        "ANTIGRAVITY PARA EMPRESA  ·  CASO DE USO  ·  ACT. 24/12/2026  (CORE SIN CAMBIOS)",
        "Ingeniería Inversa 'Clean Room' (Reconstruir Apps Propias)",
        "Patrón de Craft Anything (ArtCraft / Claude Code) aplicado en Antigravity para migrar y prototipar sin tocar código legacy",
        accent=BLUE
    )

    y = pdf.h - 90
    y = pdf.draw_card(
        M, y, W,
        "1. Qué es la Ingeniería Inversa 'Clean Room' (Caja Negra)",
        [
            ("Idea central", "Popularizada por la herramienta abierta Craft Anything (equipo ArtCraft, creadores de alternativas abiertas a Adobe/Office, ejecutada sobre Claude Code). No lee ni copia código fuente propietario."),
            ("Los 4 pasos", "1) APUNTAR a una pantalla/URL propia -> 2) ESTUDIAR desde fuera (rutas, colores hex, tipografía, espaciado y flujos en móvil/tablet/PC) -> 3) CONSTRUIR una versión limpia desde cero -> 4) COMPARAR visualmente y repetir hasta lograr fidelidad."),
            ("Equivalencia en Antigravity", "Antigravity replica este mismo ciclo sin instalar apps externas usando inspección visual en Chrome (depuración remota) y nuestro bucle interno Maker -> Checker (captura -> lista de diferencias -> ajuste)."),
        ],
        accent=BLUE, bg=BLUE_SOFT, border=BLUE_BDR
    )

    y -= 11
    y = pdf.draw_card(
        M, y, W,
        "2. Tres casos reales de valor en consultoría y TI",
        [
            ("A) Modernizar apps heredadas (legacy)", "Reconstruir en HTML/JS/React moderno la interfaz de una aplicación interna antigua cuya tecnología o documentación se ha perdido, partiendo de capturas y flujos de uso."),
            ("B) Prototipos rápidos para clientes y QA", "Pasar maquetas, PDFs de diseño o pantallas propias a una demo navegable en minutos para validar requisitos con negocio antes de entrar en desarrollo backend."),
            ("C) Unificar sistemas de diseño", "Extraer de un portal propio el inventario exacto de rutas, paleta de colores (hex), tamaños tipográficos y componentes para generar una guía de estilos reproducible."),
        ],
        accent=GREEN, bg=GREEN_SOFT, border=GREEN_BDR
    )

    y -= 11
    y = pdf.draw_card(
        M, y, W,
        "3. Prompt listo para copiar en Antigravity Empresa",
        [
            ("Uso recomendado", "Deja las capturas (o URL de entorno de pruebas propio) en 02_FUENTES_DATOS/ y pega este encargo:"),
            ("Prompt", "<<Aplica un proceso 'clean room' en 4 fases sobre [URL de entorno propio o capturas en 02_FUENTES_DATOS/]: 1) Inventaría todas las rutas/secciones, paleta de colores hex, tipografías, tamaños y espaciados en un informe corto. 2) Reconstruye la interfaz desde cero en 03_INFORMES_SALIDA/prototipo_limpio/ usando HTML/CSS/JS limpio y responsivo (PC y móvil). 3) Compara tu resultado con las capturas originales y lista cualquier diferencia visual o de flujo. 4) Corrige las diferencias detectadas en una segunda pasada.>>"),
        ],
        accent=AMBER, bg=AMBER_SOFT, border=AMBER_BDR, bullet=False
    )

    y -= 11
    y = pdf.draw_card(
        M, y, W,
        "4. Diferencia práctica: Antigravity vs. Craft Anything",
        [
            ("Craft Anything (app externa)", "Automatiza en 1 clic el bucle de capturas multi-pantalla y muestra un % de similitud visual usando Claude Code (requiere licencia/instalación ajena a Google)."),
            ("Antigravity (tu entorno actual)", "No trae ese marcador automático de 1 clic, pero ofrece el mismo control de iteración dentro de tu workspace con gobernanza, trazabilidad y cero instalaciones nuevas."),
        ],
        accent=DARK, bg=CARD_BG, border=CARD_BDR
    )

    y -= 11
    y = pdf.draw_card(
        M, y, W,
        "5. Semáforo Legal y de Confidencialidad (OBLIGATORIO)",
        [
            ("VERDE (Permitido)", "Aplicaciones internas propias, entornos de pruebas/staging, prototipos de cliente autorizados por contrato y maquetas propias."),
            ("ROJO (Prohibido)", "Clonar marcas, logotipos, código o interfaces protegidas de terceros sin autorización, ni usar capturas con datos reales de clientes/NDA sin anonimizar."),
            ("Regla de oro", "Usa siempre datos ficticios en el prototipo reconstruido y documenta en el informe que la implementación se ha creado desde cero (clean room)."),
        ],
        accent=RED, bg=RED_SOFT, border=RED_BDR, alert_style=True
    )

    pdf.footer("Referencia: Craft Anything (ArtCraft / Claude Code) · Vídeo: https://youtube.com/shorts/KjyulV1ApSg · Antigravity Empresa · 24/12/2026")
    pdf.end_page()
    pdf.save(OUT)
    print(f"OK: {OUT}")


if __name__ == "__main__":
    build()
