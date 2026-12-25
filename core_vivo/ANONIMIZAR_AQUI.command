#!/bin/bash
# ANONIMIZAR_AQUI.command — Doble clic en Mac (100% local, fuera del chat de IA)
DIR="$(cd "$(dirname "$0")" && pwd)"
BOVEDA="$HOME/BOVEDA_PRIVADA"
SALIDA="$DIR/../ENTRADA_ANONIMIZADA"
mkdir -p "$BOVEDA" "$SALIDA"
echo "====================================================="
echo "  ANONIMIZADOR LOCAL DE PDFs (Core v1.9 · Offline)"
echo "====================================================="
echo "Arrastra tu PDF aquí y pulsa Enter (o deja vacío para procesar todos los de ~/BOVEDA_PRIVADA/):"
read -r PDF_IN
PDF_IN="${PDF_IN%\"}"; PDF_IN="${PDF_IN#\"}"; PDF_IN="${PDF_IN%\'}"; PDF_IN="${PDF_IN#\'}"
if [ -n "$PDF_IN" ]; then
  python3 "$DIR/anonimizar_pdf_local.py" "$PDF_IN" --salida "$SALIDA"
else
  FOUND=0
  for f in "$BOVEDA"/*.pdf; do
    [ -e "$f" ] || continue
    FOUND=1
    python3 "$DIR/anonimizar_pdf_local.py" "$f" --salida "$SALIDA"
  done
  [ "$FOUND" -eq 0 ] && echo "No hay PDFs en $BOVEDA. Copia uno allí o arrástralo al abrir."
fi
open "$SALIDA"
echo ""
read -n 1 -s -r -p "Pulsa cualquier tecla para cerrar..."
