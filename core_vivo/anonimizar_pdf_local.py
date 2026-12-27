#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
anonimizar_pdf_local.py (Core v1.9 · 25/12/2026)
Anonimizador de PDF 100% LOCAL (sin internet, sin IA, sin pip install).

Novedades v1.9 (tras auditoría Red Team Gemini Neon):
  - Salida ciega obligatoria: doc_anon_YYYYMMDD_XXXX.pdf (sin stem original ni en nombre ni en cabecera).
  - Extracción en cascada: macOS PDFKit -> Windows PowerShell/Word COM -> pdftotext -> Python zlib.
  - Normalización NFC + 2ª pasada insensible a tildes (caza apellidos/nombres de >=3 letras).
  - Etiquetas multilínea (ej. Paciente:\nAPELLIDOS, NOMBRE).
  - Nuevos patrones ES: DNI/NIE con puntos/guiones, CIF, CUPS, NAF/SS, CCC, tarjeta 16 dígitos,
    IBAN case-insensitive, fechas numéricas <2010 sin etiqueta, médicos/colegiados, C.P.+ciudad.
  - Self-Check posterior con semáforo ([VERDE]/[ÁMBAR]/[ROJO]) SIN volcar datos reales en stdout.
"""

import os
import re
import sys
import zlib
import secrets
import shutil
import textwrap
import datetime
import subprocess
import argparse
import unicodedata


def strip_accents(s: str) -> str:
    nfkd = unicodedata.normalize("NFKD", s)
    return "".join(ch for ch in nfkd if not unicodedata.combining(ch))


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


def extract_with_windows_word_com(pdf_path: str) -> str:
    if sys.platform != "win32" or not shutil.which("powershell"):
        return ""
    ps = (
        "$p = $args[0];"
        "$w = $null; $d = $null;"
        "try {"
        "  $w = New-Object -ComObject Word.Application;"
        "  $w.Visible = $false; $w.DisplayAlerts = 0;"
        "  $d = $w.Documents.Open($p, $false, $true, $false);"
        "  $t = $d.Content.Text;"
        "  [Console]::OutputEncoding = [System.Text.Encoding]::UTF8;"
        "  Write-Output $t;"
        "} catch {} finally {"
        "  if ($d) { $d.Close($false) };"
        "  if ($w) { $w.Quit() };"
        "}"
    )
    try:
        res = subprocess.run(
            ["powershell", "-NoProfile", "-Command", ps, os.path.abspath(pdf_path)],
            capture_output=True, text=True, timeout=45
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


def extract_with_macos_vision_ocr(pdf_path: str) -> str:
    """OCR 100% local en macOS usando PDFKit + Apple Vision (sin internet ni instalaciones)."""
    if sys.platform != "darwin" or not shutil.which("osascript"):
        return ""
    jxa = (
        'ObjC.import("PDFKit");'
        'ObjC.import("AppKit");'
        'ObjC.import("Vision");'
        'function run(argv) {'
        '  var url = $.NSURL.fileURLWithPath(argv[0]);'
        '  var doc = $.PDFDocument.alloc.initWithURL(url);'
        '  if (!doc || doc.isNil()) return "";'
        '  var out = [];'
        '  var maxPages = Math.min(doc.pageCount, 30);'
        '  for (var i = 0; i < maxPages; i++) {'
        '    var page = doc.pageAtIndex(i);'
        '    if (!page || page.isNil()) continue;'
        '    var img = page.thumbnailOfSizeForBox($.NSMakeSize(1600, 2200), $.kPDFDisplayBoxMediaBox);'
        '    if (!img || img.isNil()) continue;'
        '    var tiff = img.TIFFRepresentation;'
        '    if (!tiff || tiff.isNil()) continue;'
        '    var req = $.VNRecognizeTextRequest.alloc.init;'
        '    req.recognitionLevel = $.VNRequestTextRecognitionLevelAccurate;'
        '    req.usesLanguageCorrection = true;'
        '    var handler = $.VNImageRequestHandler.alloc.initWithDataOptions(tiff, $({}));'
        '    var ok = handler.performRequestsError($([req]), null);'
        '    if (!ok) continue;'
        '    var results = req.results;'
        '    if (!results || results.isNil()) continue;'
        '    for (var j = 0; j < results.count; j++) {'
        '      var obs = results.objectAtIndex(j);'
        '      var cands = obs.topCandidates(1);'
        '      if (cands && cands.count > 0) {'
        '        out.push(ObjC.unwrap(cands.objectAtIndex(0).string));'
        '      }'
        '    }'
        '  }'
        '  return out.join("\\n");'
        '}'
    )
    try:
        res = subprocess.run(
            ["osascript", "-l", "JavaScript", "-e", jxa, os.path.abspath(pdf_path)],
            capture_output=True, text=True, timeout=120
        )
        if res.returncode == 0 and res.stdout.strip():
            return res.stdout
    except Exception:
        pass
    return ""


def extract_pdf_text(pdf_path: str):
    for fn, name in [
        (extract_with_macos_pdfkit, "macOS PDFKit (nativo)"),
        (extract_with_windows_word_com, "Windows Word COM (nativo)"),
        (extract_with_pdftotext, "pdftotext"),
        (extract_with_pure_python, "Python zlib (básico)"),
        (extract_with_macos_vision_ocr, "macOS Vision OCR (local)"),
    ]:
        txt = fn(pdf_path)
        if len(txt.strip()) >= 30:
            return unicodedata.normalize("NFC", txt), name
    return "", "ninguno"


def build_accent_insensitive_pattern(token: str) -> str:
    """Construye un patrón regex que coincide con o sin tildes en vocales/ñ."""
    vowel_map = {
        "a": "[aáàäâAÁÀÄÂ]", "e": "[eéèëêEÉÈËÊ]", "i": "[iíìïîIÍÌÏÎ]",
        "o": "[oóòöôOÓÒÖÔ]", "u": "[uúùüûUÚÙÜÛ]", "n": "[nñNÑ]",
    }
    parts = []
    for ch in strip_accents(token).lower():
        if ch in vowel_map:
            parts.append(vowel_map[ch])
        else:
            parts.append(re.escape(ch))
    return "".join(parts)


def anonymize_text(text: str, custom_words: list, common_labels: list = None):
    counts = {}
    common_labels = common_labels or []

    def apply(label, pattern, replacement, flags=0):
        nonlocal text
        text, n = re.subn(pattern, replacement, text, flags=flags)
        if n:
            counts[label] = counts.get(label, 0) + n

    # 1. Identificadores universales y españoles
    apply("IBAN", r"\b[A-Za-z]{2}\d{2}[\s-]?(?:\d{4}[\s-]?){4,6}\d{0,4}\b", "[IBAN OCULTO]", flags=re.I)
    apply("CUPS", r"\bES\d{16}[A-Za-z]{2}(?:\d[A-Za-z])?\b", "[CUPS OCULTO]", flags=re.I)
    apply("RefCatastral", r"\b\d{7}[A-Z]{2}\d{4}[A-Z]\d{4}[A-Z]{2}\b", "[REF. CATASTRAL OCULTA]", flags=re.I)
    apply("CCC", r"\b\d{4}[\s-]\d{4}[\s-]\d{2}[\s-]\d{10}\b", "[CUENTA CCC OCULTA]")
    apply("Tarjeta", r"\b(?:\d{4}[\s-]){3}\d{4}\b", "[TARJETA OCULTA]")
    apply("Tarjeta 16d", r"(?<!\d)\d{16}(?!\d)", "[TARJETA OCULTA]")
    apply("Matrícula", r"\b\d{4}[\s\-]?[BCDFGHJKLMNPRSTVWXYZ]{3}\b", "[MATRÍCULA OCULTA]")
    apply("Bastidor/VIN", r"\b(?=[A-HJ-NPR-Z0-9]*\d)(?=[A-HJ-NPR-Z0-9]*[A-HJ-NPR-Z])[A-HJ-NPR-Z0-9]{17}\b", "[BASTIDOR OCULTO]")
    apply("NAF/SS", r"\b\d{2}[\s/\-]\d{7,8}[\s/\-]\d{2}\b", "[NAF/SS OCULTO]")
    apply("NIE", r"\b[XYZxyz][-\s.]?\d{7}[-\s.]?[A-Za-z]\b", "[NIE OCULTO]")
    apply("DNI", r"\b\d{1,2}[.\s]?\d{3}[.\s]?\d{3}[-\s]?[A-Za-z]\b", "[DNI OCULTO]")
    apply("CIF", r"\b[A-HJNPQRSUVW][.\-\s]?\d{7}[.\-\s]?[0-9A-J]\b", "[CIF OCULTO]")
    apply("Correo", r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", "[CORREO OCULTO]")
    apply("Teléfono", r"(?:\+34[\s.-]?)?\b[6789]\d{2}[\s.-]?\d{3}[\s.-]?\d{3}\b", "[TELÉFONO OCULTO]")
    apply("Teléfono", r"(?:\+34[\s.-]?)?\b[6789]\d{2}[\s.-]?\d{2}[\s.-]?\d{2}[\s.-]?\d{2}\b", "[TELÉFONO OCULTO]")

    # 2. Etiquetas habituales en informes médicos, facturas y contratos (acepta salto de línea tras ':')
    label_rules = [
        ("Nombre/Paciente",
         r"(?im)((?:paciente|nombre\s+y\s+apellidos|apellidos\s+y\s+nombre|nombre|apellidos|titular|asegurad[oa]|solicitante|cliente|raz[oó]n\s+social)\s*[:.]\s*\r?\n?\s*)([^\n;|]{2,80})"),
        ("Médico/Colegiado",
         r"(?im)(\b(?:dr\.|dra\.|doctor(?:a)?|facultativo|firmado\s+por|directora?\s+t[eé]cnica?|colegiad[oa]|n[º°o\.]*\s*col\.?|m[eé]dico\s+responsable)\s*[:.]?\s+|\b(?:dr|dra)\s+)([^\n;|]{2,65})"),
        ("Fecha nacimiento",
         r"(?im)((?:fecha\s+de\s+nacimiento|f\.?\s*nac\.?|f\.?\s*nacimiento|nacim\.?|nacimiento|f\.?n\.?)\s*[:.]\s*\r?\n?\s*)(\d{1,2}[/\-.]\d{1,2}[/\-.]\d{2,4}|\d{1,2}[/\-.](?:ene|feb|mar|abr|may|jun|jul|ago|sep|sept|oct|nov|dic)[/\-.]\d{2,4}|\d{1,2}\s+de\s+[a-záéíóú]+\s+de\s+\d{4})"),
        ("Domicilio/Dirección",
         r"(?im)((?:domicilio|direcci[oó]n|residencia|calle|c\.?p\.?|c[oó]digo\s+postal|suministro|punto\s+de\s+suministro)\s*[:.]\s*\r?\n?\s*)([^\n;|]{2,80})"),
        ("Dirección postal",
         r"(?im)\b((?:C/|CL\.?|CALLE|AV\.?|AVDA\.?|AVENIDA|PZA\.?|PLAZA|Pº|PASEO|TRAV\.?|CTRA\.?)\s+[A-ZÁÉÍÓÚÑ][^,\n]{2,55})"),
        ("CP+Ciudad",
         r"\b(?:0[1-9]|[1-4]\d|5[0-2])\d{3}[ \t]+[A-ZÁÉÍÓÚÑ][A-Za-zÁÉÍÓÚÜÑáéíóúüñ \t\-]{2,26}\b"),
        ("Centro/Clínica",
         r"(?im)\b((?:centro\s+m[eé]dico|cl[ií]nica|hospital\s+(?:universitario\s+)?)[A-ZÁÉÍÓÚÑ][^,\n;|]{2,45})"),
        ("Póliza/Contrato/Historia",
         r"(?im)((?:n[º°o\.]*\s*p[oó]liza|p[oó]liza|n[º°o\.]*\s*contrato|contrato|n[º°o\.]*\s*cliente|n[º°o\.]*\s*factura|n\.?\s*h\.?\s*c\.?|nhc|n[º°o\.]*\s*historia(?:\s+cl[ií]nica)?|historia\s+cl[ií]nica|n[º°o\.]*\s*tarjeta|sip|cip|nass|naf|n[º°o\.]*\s*ss|seguridad\s+social)\s*[:.]\s*\r?\n?\s*)([A-Za-z0-9\-/ ]{3,38})"),
        ("Edad",
         r"(?im)((?:edad)\s*[:.]\s*)(\d{1,3}\s*a[nñ]os?|\d{1,3})"),
    ]
    captured_names = set()
    for label, pat in label_rules:
        if label in ("Dirección postal", "CP+Ciudad", "Centro/Clínica"):
            apply(label, pat, f"[{label.upper()} OCULTO]")
        else:
            def _sub(m, lbl=label):
                val = m.group(2).strip()
                if val.startswith("[") and "OCULT" in val:
                    return m.group(0)
                if lbl == "Nombre/Paciente" and len(val) >= 3:
                    captured_names.add(val)
                counts[lbl] = counts.get(lbl, 0) + 1
                return f"{m.group(1)}[{lbl.upper()} OCULTO]"
            text = re.sub(pat, _sub, text)

    # 2b. Heurística "bloque postal de factura": las 1-2 líneas justo encima de [CP+CIUDAD OCULTO]
    # o la línea justo encima de [DIRECCIÓN POSTAL OCULTO] suelen ser la calle sin prefijo y el nombre/razón social.
    postal_ignore = (
        "factura", "albaran", "albarán", "presupuesto", "documento", "numero", "número",
        "pagina", "página", "fecha", "total", "base", "iva", "i.v.a", "importe",
        "descripcion", "descripción", "articulo", "artículo", "cantidad", "precio",
        "observaciones", "vencimientos", "domiciliacion", "domiciliación", "oficina",
        "www.", "http", "forma de pago", "subtotal", "descuento", "portas", "portes",
        "unidad", "unidades", "eur", "nif", "cif", "dni", "iban", "cuenta",
    )
    lines = text.splitlines()
    for i, ln in enumerate(lines):
        if "[CP+CIUDAD OCULTO]" in ln or "[DIRECCIÓN POSTAL OCULTO]" in ln:
            max_check = 2 if "[CP+CIUDAD OCULTO]" in ln else 1
            checked = 0
            for back in range(1, 5):
                j = i - back
                if j < 0 or checked >= max_check:
                    break
                cand = lines[j].strip()
                if not cand:
                    continue
                if cand.startswith("[") and "OCULT" in cand:
                    continue
                checked += 1
                if len(cand) < 3 or len(cand) > 65:
                    continue
                cand_low = cand.lower()
                if any(k in cand_low for k in postal_ignore):
                    break
                if re.search(r"\d+[.,]\d{2}|€|%", cand):
                    break
                if re.fullmatch(r"[\d\s\-/.]+", cand):
                    continue
                lines[j] = "[NOMBRE/DIRECCIÓN OCULTO]"
                counts["Bloque postal (sin etiqueta)"] = counts.get("Bloque postal (sin etiqueta)", 0) + 1
    text = "\n".join(lines)

    # 3. Segunda pasada automática insensible a tildes (caza cabeceras/pies sin etiqueta, incluso tokens >= 3 letras)
    stop_tokens = {
        "del", "los", "las", "san", "sta", "don", "dna", "dra", "sra", "srs",
        "por", "con", "sin", "para", "como", "desde", "hasta", "fecha", "edad",
        "sexo", "varon", "mujer", "hombre", "paciente", "nombre", "apellidos",
        "riesgo", "debe", "deben", "medico", "medica", "centro", "clinica",
        "hospital", "laboratorio", "analisis", "muestra", "entidad", "procedencia",
        "bajo", "alto", "elevado", "moderado", "normal", "valor", "hallado",
        "referencia", "total", "control", "lipidico", "sangre", "datos", "toma",
        "pag", "espana", "madrid", "calle", "cliente", "titular", "factura",
        "ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "sept",
        "oct", "nov", "dic", "enero", "febrero", "marzo", "abril", "mayo",
        "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre",
        "hdl", "ldl", "got", "gpt", "ggt", "ldh", "vcm", "hcm", "rdw", "vpm", "ast", "alt",
        "tipo", "una", "uno", "dos", "tres", "mas", "que", "esta", "este", "ese", "esa",
        "todo", "todos", "cada", "otro", "otra", "nota", "pago", "banco", "iva", "mes",
        "ano", "dia", "tel", "fax", "num", "ref", "cod", "comercial", "cuenta", "importe",
        "saldo", "orden", "banco", "entidad", "codigo", "numero", "razon", "social",
        "servicio", "contrato", "poliza", "recibo", "detalle", "concepto", "euros", "eur",
        "pagina", "documento", "unidad", "unidades", "precio", "descuento", "base",
    }
    auto_tokens = set()
    for full in captured_names:
        cleaned = re.sub(r"\s{2,}", " ", full).strip(" .,;:")
        if len(cleaned) >= 4:
            auto_tokens.add(cleaned)
        if "," in cleaned:
            parts = [p.strip() for p in cleaned.split(",", 1)]
            if len(parts) == 2 and parts[0] and parts[1]:
                auto_tokens.add(f"{parts[1]} {parts[0]}")
        for tok in re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]{4,}", cleaned):
            if strip_accents(tok).lower() not in stop_tokens:
                auto_tokens.add(tok)

    for tok in sorted(auto_tokens, key=len, reverse=True):
        tok_pat = build_accent_insensitive_pattern(tok)
        pat_tok = r"(?<![A-Za-zÁÉÍÓÚÜÑáéíóúüñ])" + tok_pat + r"(?![A-Za-zÁÉÍÓÚÜÑáéíóúüñ])"
        apply("Nombre repetido (cabecera/pie)", pat_tok, "[NOMBRE OCULTO]", flags=re.I)

    # 4. Ocultar TODAS las fechas (numéricas y de texto, cualquier año)
    apply(
        "Fecha",
        r"\b\d{1,2}[/\-.](?:Ene|Feb|Mar|Abr|May|Jun|Jul|Ago|Sep|Sept|Oct|Nov|Dic)[/\-.]\d{2,4}\b",
        "[FECHA OCULTA]", flags=re.I
    )
    apply(
        "Fecha",
        r"\b\d{1,2}\s+de\s+(?:enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|octubre|noviembre|diciembre)\s+de\s+\d{4}\b",
        "[FECHA OCULTA]", flags=re.I
    )
    apply(
        "Fecha",
        r"\b\d{1,2}[/\-.]\d{1,2}[/\-.](?:19|20)\d{2}\b",
        "[FECHA OCULTA]"
    )

    # 5. Etiquetas comunitarias (etiquetas_anonimizacion.txt) — oculta el valor tras cada etiqueta
    # (con ':' / '.' en la misma línea o salto de línea, o sin ':' cuando la etiqueta va sola en su línea)
    for lbl in sorted({x.strip() for x in common_labels if x.strip()}, key=len, reverse=True):
        lbl_pat = build_accent_insensitive_pattern(lbl).replace(r"\ ", r"\s+")
        pat_lbl = r"(?im)((?<![A-Za-zÁÉÍÓÚÜÑáéíóúüñ])" + lbl_pat + r"(?:\s*[:.]\s*\r?\n?\s*|[ \t]*\r?\n[ \t]*))([^\n;|]{2,80})"
        def _sub_common(m):
            val = m.group(2).strip()
            if val.startswith("[") and "OCULT" in val:
                return m.group(0)
            counts["Etiqueta comunitaria"] = counts.get("Etiqueta comunitaria", 0) + 1
            return f"{m.group(1)}[DATO OCULTO]"
        text = re.sub(pat_lbl, _sub_common, text)

    # 6. Diccionario local personalizado (diccionario_anonimizar.txt, insensible a tildes)
    words = sorted({w.strip() for w in custom_words if w.strip()}, key=len, reverse=True)
    for w in words:
        w_pat = build_accent_insensitive_pattern(w)
        apply("Diccionario local", w_pat, "[DATO OCULTO]", flags=re.I)

    return text, counts


def self_check_residual(clean_text: str):
    """
    Auditor post-limpieza (Self-Check). Devuelve nivel y lista de alertas
    SIN incluir jamás el valor real del posible dato sensible.
    """
    alerts = []
    # Secuencias numéricas largas (posibles pólizas, NHC, NAF, cuentas no estándar)
    long_nums = re.findall(r"(?<!\d)\d{7,}(?!\d)", clean_text)
    if long_nums:
        alerts.append(f"Secuencias numéricas largas (>=7 dígitos): {len(long_nums)}")

    # Etiquetas gatillo que no vayan seguidas de [... OCULT...]
    trig = re.findall(
        r"(?im)\b(?:paciente|titular|nif|cif|dni|nie|cups|poliza|p[oó]liza|calle|domicilio|dr\.|dra\.)\s*[:.]?\s*(?!\[)",
        clean_text
    )
    if trig:
        alerts.append(f"Etiquetas sensibles sin marcador [OCULTO] inmediato: {len(trig)}")

    # Bloques residuales en MAYÚSCULAS de 2-3 palabras (posibles nombres propios / calles)
    upper_names = re.findall(r"\b[A-ZÁÉÍÓÚÑ]{3,}\s+[A-ZÁÉÍÓÚÑ]{3,}(?:\s+[A-ZÁÉÍÓÚÑ]{3,})?\b", clean_text)
    ignore_upper = {"ANALISIS DE SANGRE", "SERIE ROJA", "SERIE BLANCA", "SERIE PLAQUETAR", "INDICES DE ATEROGENICIDAD", "DOCUMENTO ANONIMIZADO"}
    upper_hits = [u for u in upper_names if strip_accents(u).upper() not in ignore_upper and "OCULT" not in u]
    if upper_hits:
        alerts.append(f"Bloques en MAYÚSCULAS a revisar manualmente: {len(upper_hits)}")

    if len(long_nums) >= 2 or len(trig) >= 2:
        level = "ROJO"
    elif alerts:
        level = "ÁMBAR"
    else:
        level = "VERDE"
    return level, alerts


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


def write_clean_pdf(out_path: str, body_text: str):
    """Genera un PDF limpio con cabecera CIEGA (jamás incluye el nombre original del archivo)."""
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
            M, H - 27, pdf_escape(f"DOCUMENTO ANONIMIZADO EN LOCAL (Pag. {idx}/{len(pages_lines)})")
        ))
        buf.append("0.12 0.16 0.23 rg\n")
        y = H - 64
        for ln in plines:
            if ln:
                buf.append("BT /F1 %.2f Tf %.2f %.2f Td (%s) Tj ET\n" % (size, M, y, pdf_escape(ln)))
            y -= lead
        buf.append("0.45 0.50 0.58 rg BT /F1 7.2 Tf %.2f 20 Td (%s) Tj ET\n" % (
            M, pdf_escape("Privacidad Reforzada (Core v1.9) · Procesado 100% en local. Revisa 5 segundos antes de usar con IA.")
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


def file_sha256_short(path: str) -> str:
    import hashlib
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


def load_dictionaries(src_path: str, script_dir: str):
    """Carga etiquetas comunitarias y diccionario personal local sin imprimir datos reales."""
    common_labels = []
    seen_lbl = set()
    for cand in [
        os.path.join(script_dir, "etiquetas_anonimizacion.txt"),
        os.path.join(os.path.dirname(src_path), "etiquetas_anonimizacion.txt"),
    ]:
        if os.path.isfile(cand):
            with open(cand, "r", encoding="utf-8", errors="ignore") as f:
                for ln in f:
                    ln = ln.strip().rstrip(":.")
                    if ln and not ln.startswith("#") and ln.lower() not in seen_lbl:
                        seen_lbl.add(ln.lower())
                        common_labels.append(ln)

    custom = []
    seen_c = set()
    for cand in [
        os.path.join(os.path.dirname(src_path), "diccionario_anonimizar.txt"),
        os.path.join(script_dir, "diccionario_anonimizar.txt"),
        os.path.join(os.path.dirname(script_dir), "04_COMANDOS", "diccionario_anonimizar.txt"),
        os.path.join(os.path.dirname(script_dir), "00_CAJA_FUERTE_PRIVADA", "diccionario_anonimizar.txt"),
    ]:
        if os.path.isfile(cand):
            with open(cand, "r", encoding="utf-8", errors="ignore") as f:
                for ln in f:
                    ln = ln.strip()
                    if ln and not ln.startswith("#"):
                        val = ln.split("=")[0].strip()
                        if val and val.lower() not in seen_c:
                            seen_c.add(val.lower())
                            custom.append(val)
    return common_labels, custom


def main():
    import json
    ap = argparse.ArgumentParser(description="Anonimizador local de PDF v1.9 (100% offline)")
    ap.add_argument("pdf", nargs="?", default="", help="Ruta al archivo PDF original")
    ap.add_argument("--carpeta", default="", help="Modo lote silencioso: procesa PDFs nuevos sin mostrar nombres originales")
    ap.add_argument("--salida", default="", help="Carpeta de salida (por defecto LIMPIOS/ o 01_COPIAS_LIMPIAS/)")
    args = ap.parse_args()

    script_dir = os.path.dirname(os.path.abspath(__file__))

    if args.carpeta:
        folder = os.path.abspath(args.carpeta)
        if not os.path.isdir(folder):
            print("ERROR: No se encuentra la carpeta indicada.")
            sys.exit(1)
        out_dir = os.path.abspath(args.salida) if args.salida else os.path.join(folder, "LIMPIOS")
        os.makedirs(out_dir, exist_ok=True)
        reg_path = os.path.join(out_dir, ".registro_huellas.json")
        reg = {}
        if os.path.isfile(reg_path):
            try:
                with open(reg_path, "r", encoding="utf-8") as f:
                    reg = json.load(f)
            except Exception:
                reg = {}

        common_labels, custom = load_dictionaries(folder, script_dir)
        nuevos = saltados = escaneados = 0
        for entry in sorted(os.listdir(folder)):
            if not entry.lower().endswith(".pdf"):
                continue
            src = os.path.join(folder, entry)
            if not os.path.isfile(src):
                continue
            fp = file_sha256_short(src)
            existing = reg.get(fp)
            if existing and os.path.isfile(os.path.join(out_dir, existing)):
                saltados += 1
                continue
            text, method = extract_pdf_text(src)
            if not text:
                escaneados += 1
                continue
            clean, counts = anonymize_text(text, custom, common_labels)
            level, alerts = self_check_residual(clean)
            stamp = datetime.date.today().strftime("%Y%m%d")
            token = secrets.token_hex(2)
            out_name = f"doc_anon_{stamp}_{token}.pdf"
            out_pdf = os.path.join(out_dir, out_name)
            write_clean_pdf(out_pdf, clean)
            reg[fp] = out_name
            nuevos += 1
            print(f"OK | {out_name} | Ocultados: {sum(counts.values())} | SELF-CHECK [{level}]")

        with open(reg_path, "w", encoding="utf-8") as f:
            json.dump(reg, f, indent=2)
        print(f"RESUMEN | Etiquetas: {len(common_labels)} | Personal: {len(custom)} | Nuevos: {nuevos} | Saltados: {saltados} | Escaneados sin texto: {escaneados}")
        return

    if not args.pdf:
        print("ERROR: Indica un archivo PDF o usa --carpeta <ruta>.")
        sys.exit(1)

    src = os.path.abspath(args.pdf)
    if not os.path.isfile(src):
        print("ERROR: No se encuentra el archivo PDF indicado.")
        sys.exit(1)

    text, method = extract_pdf_text(src)
    if not text:
        print("AVISO: Este PDF no tiene texto extraíble (probablemente es una foto escaneada).")
        print("Plan B: si es papel, tapa la cabecera con un papelito antes de hacer la foto.")
        sys.exit(2)

    common_labels, custom = load_dictionaries(src, script_dir)
    clean, counts = anonymize_text(text, custom, common_labels)
    level, alerts = self_check_residual(clean)

    out_dir = os.path.abspath(args.salida) if args.salida else os.path.join(os.path.dirname(src), "01_COPIAS_LIMPIAS")
    os.makedirs(out_dir, exist_ok=True)
    stamp = datetime.date.today().strftime("%Y%m%d")
    token = secrets.token_hex(2)
    out_pdf = os.path.join(out_dir, f"doc_anon_{stamp}_{token}.pdf")

    pages = write_clean_pdf(out_pdf, clean)
    total_hidden = sum(counts.values())

    print(f"OK | Motor usado: {method}")
    print(f"OK | Etiquetas comunitarias cargadas: {len(common_labels)} | Entradas personales cargadas: {len(custom)}")
    print(f"OK | Datos ocultados: {total_hidden} -> {counts if counts else 'ninguno automático'}")
    print(f"OK | PDF ciego creado ({pages} pag.): {os.path.basename(out_pdf)}")
    print(f"SELF-CHECK [{level}]: " + ("Sin alertas residuales." if not alerts else " | ".join(alerts)))
    print("AVISO: Revisa 5 segundos el PDF antes de usarlo con IA. Si falta un dato,")
    print("       añádelo en diccionario_anonimizar.txt (LOCAL, nunca en el chat de IA).")


if __name__ == "__main__":
    main()
