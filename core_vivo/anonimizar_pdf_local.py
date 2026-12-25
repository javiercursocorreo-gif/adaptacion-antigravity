#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
anonimizar_pdf_local.py
Anonimizador de PDF 100% LOCAL (sin internet, sin IA, sin pip install).

Cómo extrae texto de un PDF real sin instalar nada:
  1) En macOS: usa PDFKit nativo de Apple (vía osascript -l JavaScript).
  2) Si existe 'pdftotext' (Mac/Linux/Windows): lo usa como alternativa.
  3) Fallback puro Python (zlib) para PDFs simples sin fuentes complejas.

Luego oculta DNI/NIE, IBAN, tarjetas, teléfonos, correos y cualquier palabra
de un diccionario local (diccionario_anonimizar.txt o --palabras), y genera
un NUEVO archivo '<nombre>_anonimizado.pdf' sin modificar el original.
"""

import os
import re
import sys
import zlib
import shutil
import textwrap
import subprocess
import argparse
import unicodedata


def extract_with_macos_pdfkit(pdf_path: str) -> str:
    if sys.platform != "darwin" or not shutil.which("osascript"):
        return ""
    jxa = (
        'ObjC.import("PDFKit");'
        'function run(argv) {'
        '  var url = $.NSURL.fileURLWithPath(argv[0]);'
        '  var doc = $.PDFDocument.alloc.initWithURL(url);'
        '  if (!doc || doc.isNil()) return "";'
        '  var s = doc.string;'
        '  return s && !s.isNil() ? ObjC.unwrap(s) : "";'
        '}'
    )
    try:
        res = subprocess.run(
            ["osascript", "-l", "JavaScript", "-e", jxa, os.path.abspath(pdf_path)],
            capture_output=True, text=True, timeout=30
        )
        if res.returncode == 0 and res.stdout.strip():
            return res.stdout
    except Exception:
        pass
    return ""


def extract_with_pdftotext(pdf_path: str) -> str:
    exe = shutil.which("pdftotext")
    if not exe:
        return ""
    try:
        res = subprocess.run(
            [exe, "-layout", pdf_path, "-"],
            capture_output=True, text=True, timeout=30
        )
        if res.returncode == 0 and res.stdout.strip():
            return res.stdout
    except Exception:
        pass
    return ""


def extract_with_pure_python(pdf_path: str) -> str:
    try:
        with open(pdf_path, "rb") as f:
            data = f.read()
    except Exception:
        return ""
    chunks = []
    for m in re.finditer(rb"stream\r?\n(.*?)\r?\nendstream", data, re.S):
        raw = m.group(1)
        try:
            dec = zlib.decompress(raw)
        except Exception:
            dec = raw
        if b"BT" not in dec:
            continue
        for tm in re.finditer(rb"\(([^()\\]*(?:\\.[^()\\]*)*)\)\s*Tj", dec):
            s = tm.group(1).replace(rb"\(", b"(").replace(rb"\)", b")").replace(rb"\\", b"\\")
            chunks.append(s.decode("latin-1", errors="ignore"))
        for am in re.finditer(rb"\[(.*?)\]\s*TJ", dec, re.S):
            parts = []
            for pm in re.finditer(rb"\(([^()\\]*(?:\\.[^()\\]*)*)\)", am.group(1)):
                s = pm.group(1).replace(rb"\(", b"(").replace(rb"\)", b")").replace(rb"\\", b"\\")
                parts.append(s.decode("latin-1", errors="ignore"))
            if parts:
                chunks.append("".join(parts))
    return "\n".join(chunks)


def extract_pdf_text(pdf_path: str):
    txt = extract_with_macos_pdfkit(pdf_path)
    if len(txt.strip()) >= 30:
        return unicodedata.normalize("NFC", txt), "macOS PDFKit (nativo)"
    txt = extract_with_pdftotext(pdf_path)
    if len(txt.strip()) >= 30:
        return unicodedata.normalize("NFC", txt), "pdftotext"
    txt = extract_with_pure_python(pdf_path)
    if len(txt.strip()) >= 30:
        return unicodedata.normalize("NFC", txt), "Python zlib (básico)"
    return "", "ninguno"


def anonymize_text(text: str, custom_words: list):
    counts = {}

    def apply(label, pattern, replacement, flags=0):
        nonlocal text
        text, n = re.subn(pattern, replacement, text, flags=flags)
        if n:
            counts[label] = counts.get(label, 0) + n

    apply("IBAN", r"\b[A-Z]{2}\d{2}[\s-]?(?:\d{4}[\s-]?){4,6}\d{0,4}\b", "[IBAN OCULTO]")
    apply("Tarjeta", r"\b(?:\d{4}[\s-]){3}\d{4}\b", "[TARJETA OCULTA]")
    apply("NIE", r"\b[XYZxyz]\d{7}[A-Za-z]\b", "[NIE OCULTO]")
    apply("DNI", r"\b\d{8}[-\s]?[A-Za-z]\b", "[DNI OCULTO]")
    apply("Correo", r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", "[CORREO OCULTO]")
    apply("Teléfono", r"(?:\+34[\s-]?)?\b[6789]\d{2}[\s.-]?\d{3}[\s.-]?\d{3}\b", "[TELÉFONO OCULTO]")
    apply("Teléfono", r"(?:\+34[\s-]?)?\b[6789]\d{2}[\s.-]?\d{2}[\s.-]?\d{2}[\s.-]?\d{2}\b", "[TELÉFONO OCULTO]")

    # Etiquetas habituales en informes médicos españoles (Sanitas, hospitales, seguros)
    # Ocultan automáticamente el valor que va después de la etiqueta hasta fin de línea o separador
    label_rules = [
        ("Nombre/Paciente",
         r"(?im)((?:paciente|nombre\s+y\s+apellidos|apellidos\s+y\s+nombre|nombre|apellidos|titular|asegurad[oa]|solicitante)\s*[:.]\s*)([^\n;|]+)"),
        ("Fecha nacimiento",
         r"(?im)((?:fecha\s+de\s+nacimiento|f\.?\s*nac\.?|f\.?\s*nacimiento|nacim\.?|nacimiento|f\.?n\.?)\s*[:.]\s*)(\d{1,2}[/\-.]\d{1,2}[/\-.]\d{2,4}|\d{1,2}\s+de\s+[a-záéíóú]+\s+de\s+\d{4})"),
        ("Domicilio/Dirección",
         r"(?im)((?:domicilio|direcci[oó]n|residencia|calle|c\.?p\.?|c[oó]digo\s+postal)\s*[:.]\s*)([^\n;|]+)"),
        ("Dirección postal",
         r"(?im)\b((?:C/|CL\.?|CALLE|AV\.?|AVDA\.?|AVENIDA|PZA\.?|PLAZA|Pº|PASEO)\s+[A-ZÁÉÍÓÚÑ][^,\n]{2,55})"),
        ("Póliza/Historia",
         r"(?im)((?:n[º°o\.]*\s*p[oó]liza|p[oó]liza|n\.?\s*h\.?\s*c\.?|nhc|n[º°o\.]*\s*historia(?:\s+cl[ií]nica)?|historia\s+cl[ií]nica|n[º°o\.]*\s*tarjeta|sip|cip|nass|n[º°o\.]*\s*ss|seguridad\s+social)\s*[:.]\s*)([A-Za-z0-9\-/ ]{3,35})"),
        ("Edad/Sexo etiqueta",
         r"(?im)((?:edad)\s*[:.]\s*)(\d{1,3}\s*a[nñ]os?|\d{1,3})"),
    ]
    captured_names = set()
    for label, pat in label_rules:
        if label == "Dirección postal":
            apply(label, pat, "[DOMICILIO OCULTO]")
        else:
            def _sub(m, lbl=label):
                val = m.group(2).strip()
                if lbl == "Nombre/Paciente" and len(val) >= 3:
                    captured_names.add(val)
                counts[lbl] = counts.get(lbl, 0) + 1
                return f"{m.group(1)}[{lbl.upper()} OCULTO]"
            text = re.sub(pat, _sub, text)

    # Segunda pasada automática: ocultar el nombre/apellidos aprendidos de la portada
    # en TODAS las cabeceras, pies y repeticiones sin etiqueta del resto de páginas.
    stop_tokens = {
        "del", "los", "las", "san", "sta", "don", "dña", "dna", "dra", "sra",
        "por", "con", "sin", "para", "como", "desde", "hasta", "fecha", "edad",
        "sexo", "varon", "varón", "mujer", "hombre", "paciente", "nombre", "apellidos",
        "riesgo", "debe", "deben", "medico", "médico", "medica", "médica", "centro",
        "clinica", "clínica", "hospital", "laboratorio", "analisis", "análisis",
        "muestra", "entidad", "procedencia", "bajo", "alto", "elevado", "moderado",
        "normal", "valor", "hallado", "referencia", "total", "control", "lipídico",
        "lipidico", "sangre", "ene", "feb", "mar", "abr", "may", "jun", "jul", "ago",
        "sep", "sept", "oct", "nov", "dic", "enero", "febrero", "marzo", "abril",
        "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre",
    }
    auto_tokens = set()
    for full in captured_names:
        # Si viene como "APELLIDO1 APELLIDO2, NOMBRE" o separado por espacios
        cleaned = re.sub(r"\s{2,}", " ", full).strip(" .,;:")
        if len(cleaned) >= 4:
            auto_tokens.add(cleaned)
        # También cualquier combinación invertida "Nombre Apellido1 Apellido2"
        if "," in cleaned:
            parts = [p.strip() for p in cleaned.split(",", 1)]
            if len(parts) == 2 and parts[0] and parts[1]:
                auto_tokens.add(f"{parts[1]} {parts[0]}")
        # Tokens individuales >= 4 letras (evita meses/siglas de 3 letras como Oct, Ene, CV)
        for tok in re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]{4,}", cleaned):
            if tok.lower() not in stop_tokens:
                auto_tokens.add(tok)

    for tok in sorted(auto_tokens, key=len, reverse=True):
        # Límite de palabra para no destrozar palabras médicas más largas
        pat_tok = r"(?<![A-Za-zÁÉÍÓÚÜÑáéíóúüñ])" + re.escape(tok) + r"(?![A-Za-zÁÉÍÓÚÜÑáéíóúüñ])"
        apply("Nombre repetido (cabecera/pie)", pat_tok, "[NOMBRE OCULTO]", flags=re.I)

    # Fechas de nacimiento tipo "13/Ene/1959" sin etiqueta (solo años anteriores a 2010
    # para no ocultar la fecha reciente de la propia analítica, ej. "5/Oct/2026")
    def _sub_dob(m):
        year = int(m.group(2))
        if year < 2010:
            counts["Fecha nacimiento"] = counts.get("Fecha nacimiento", 0) + 1
            return "[FECHA NACIMIENTO OCULTA]"
        return m.group(0)

    text = re.sub(
        r"\b(\d{1,2}[/\-.](?:Ene|Feb|Mar|Abr|May|Jun|Jul|Ago|Sep|Sept|Oct|Nov|Dic)[/\-.](19\d{2}|200\d))\b",
        _sub_dob, text, flags=re.I
    )

    # Fechas con etiqueta sin dos puntos (ej. "Fecha nacimiento 12/03/1958")
    apply("Fecha nacimiento",
          r"(?i)(fecha\s+(?:de\s+)?nacimiento\s+)(\d{1,2}[/\-.]\d{1,2}[/\-.]\d{2,4})",
          r"\1[FECHA NACIMIENTO OCULTA]")

    words = sorted({w.strip() for w in custom_words if w.strip()}, key=len, reverse=True)
    for w in words:
        apply("Personalizado", re.escape(w), "[DATO OCULTO]", flags=re.I)

    return text, counts


def pdf_escape(text: str) -> str:
    replacements = {
        "\u2014": "-", "\u2013": "-", "\u2018": "'", "\u2019": "'",
        "\u201c": '"', "\u201d": '"', "\u00ab": "<<", "\u00bb": ">>",
        "\u2022": "-", "\u2026": "...", "\u2192": "->", "\u20ac": "EUR",
    }
    for k, v in replacements.items():
        text = text.replace(k, v)
    out = unicodedata.normalize("NFC", text).encode("cp1252", errors="replace").decode("latin-1")
    return out.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def write_clean_pdf(out_path: str, title: str, body_text: str):
    W, H = 595.28, 841.89
    M = 40
    size = 9.0
    lead = 12.5
    max_chars = int((W - 2 * M) / (size * 0.50))

    lines = []
    for raw_line in body_text.splitlines():
        raw_line = raw_line.strip()
        if not raw_line:
            lines.append("")
        else:
            lines.extend(textwrap.wrap(raw_line, width=max_chars, break_long_words=True, break_on_hyphens=False))

    lines_per_page = int((H - 100) / lead)
    pages_lines = [lines[i:i + lines_per_page] for i in range(0, max(1, len(lines)), lines_per_page)]

    page_streams = []
    for idx, plines in enumerate(pages_lines, start=1):
        buf = []
        buf.append("0.06 0.09 0.16 rg 0 %.2f %.2f 44 re f\n" % (H - 44, W))
        buf.append("1 1 1 rg BT /F2 11 Tf %.2f %.2f Td (%s) Tj ET\n" % (
            M, H - 27, pdf_escape(f"DOCUMENTO ANONIMIZADO EN LOCAL - {title} (Pag. {idx}/{len(pages_lines)})")
        ))
        buf.append("0.12 0.16 0.23 rg\n")
        y = H - 64
        for ln in plines:
            if ln:
                buf.append("BT /F1 %.2f Tf %.2f %.2f Td (%s) Tj ET\n" % (size, M, y, pdf_escape(ln)))
            y -= lead
        buf.append("0.45 0.50 0.58 rg BT /F1 7.2 Tf %.2f 20 Td (%s) Tj ET\n" % (
            M, pdf_escape("Procesado 100% en local sin enviar datos a internet. Revisa visualmente antes de compartir.")
        ))
        page_streams.append("".join(buf))

    objs = [b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n"]
    n = len(page_streams)
    kids = " ".join(f"{5 + 2 * i} 0 R" for i in range(n))
    objs.append(f"2 0 obj\n<< /Type /Pages /Kids [{kids}] /Count {n} >>\nendobj\n".encode("latin-1"))
    objs.append(b"3 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>\nendobj\n")
    objs.append(b"4 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>\nendobj\n")
    for i, s in enumerate(page_streams):
        pid, cid = 5 + 2 * i, 6 + 2 * i
        d = s.encode("latin-1")
        objs.append(
            f"{pid} 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {W:.2f} {H:.2f}] "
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
    with open(out_path, "wb") as f:
        f.write(out)
    return len(page_streams)


def main():
    ap = argparse.ArgumentParser(description="Anonimizador local de PDF (100% offline)")
    ap.add_argument("pdf", help="Ruta al archivo PDF original")
    ap.add_argument("--palabras", default="", help="Palabras extra a ocultar separadas por comas")
    ap.add_argument("--salida", default="", help="Carpeta de salida (por defecto ANONIMIZADOS/ junto al PDF)")
    args = ap.parse_args()

    src = os.path.abspath(args.pdf)
    if not os.path.isfile(src):
        print(f"ERROR: No existe el archivo: {src}")
        sys.exit(1)

    text, method = extract_pdf_text(src)
    if not text:
        print("AVISO: Este PDF no tiene texto extraíble (probablemente es una foto escaneada).")
        print("Plan B: si es papel, tapa la cabecera con un papelito antes de hacer la foto.")
        sys.exit(2)

    custom = [w for w in args.palabras.split(",") if w.strip()]
    dict_file = os.path.join(os.path.dirname(src), "diccionario_anonimizar.txt")
    if os.path.isfile(dict_file):
        with open(dict_file, "r", encoding="utf-8", errors="ignore") as f:
            for ln in f:
                ln = ln.strip()
                if ln and not ln.startswith("#"):
                    custom.append(ln.split("=")[0].strip())

    clean, counts = anonymize_text(text, custom)

    out_dir = os.path.abspath(args.salida) if args.salida else os.path.join(os.path.dirname(src), "ANONIMIZADOS")
    os.makedirs(out_dir, exist_ok=True)
    stem = os.path.splitext(os.path.basename(src))[0]
    out_pdf = os.path.join(out_dir, f"{stem}_anonimizado.pdf")

    pages = write_clean_pdf(out_pdf, stem, clean)
    total_hidden = sum(counts.values())

    print(f"OK | Motor usado: {method}")
    print(f"OK | Caracteres extraidos: {len(text)}")
    print(f"OK | Datos ocultados: {total_hidden} -> {counts if counts else 'ninguno automatico detectado'}")
    print(f"OK | PDF limpio creado ({pages} pag.): {out_pdf}")
    print("AVISO: Cada laboratorio tiene un formato distinto. Abre el PDF 5 segundos para")
    print("       comprobar que no queda ningún dato personal; si quedara alguno, repite")
    print('       añadiendo --palabras "Apellido1,Apellido2" o úsalos en diccionario_anonimizar.txt.')


if __name__ == "__main__":
    main()
