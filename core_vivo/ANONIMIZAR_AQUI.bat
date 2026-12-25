@echo off
REM ANONIMIZAR_AQUI.bat — Doble clic en Windows (100%% local, fuera del chat de IA)
set "DIR=%~dp0"
set "BOVEDA=%USERPROFILE%\BOVEDA_PRIVADA"
set "SALIDA=%DIR%..\ENTRADA_ANONIMIZADA"
if not exist "%BOVEDA%" mkdir "%BOVEDA%"
if not exist "%SALIDA%" mkdir "%SALIDA%"
echo =====================================================
echo   ANONIMIZADOR LOCAL DE PDFs (Core v1.9 - Offline)
echo =====================================================
set /p "PDF_IN=Arrastra tu PDF aqui y pulsa Enter (vacio = procesar BOVEDA_PRIVADA): "
if not "%PDF_IN%"=="" (
  python "%DIR%anonimizar_pdf_local.py" %PDF_IN% --salida "%SALIDA%"
) else (
  for %%F in ("%BOVEDA%\*.pdf") do python "%DIR%anonimizar_pdf_local.py" "%%F" --salida "%SALIDA%"
)
explorer "%SALIDA%"
pause
