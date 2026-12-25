# REGLAS DE GOBERNANZA PARA CONSULTORÍA SENIOR (ANTIGRAVITY EMPRESA · v1.8)

## 1. ESTRUCTURA DEL WORKSPACE
- `00_METODOLOGIA_GAP.md`: **Documento maestro de metodología** (editable por el consultor). Antigravity obedece siempre las reglas, criterios y columnas definidos aquí.
- `01_EJEMPLO_REAL_COMPLETO/`: Solo los resultados finales del ejemplo ADMS (Excel, PDF y prototipo HTML) como muestra visual.
- `02_FUENTES_DATOS/`: Documentos del cliente y análisis funcionales vigentes.
- `03_INFORMES_SALIDA/`: Todos los borradores y entregas finales generadas.
- `04_COMANDOS/`: Scripts ejecutables para el consultor (`anonimizar_documentos.py`, `actualizar_core_antigravity.py`, `validar_entrega_antigravity.py`, `.bat`/`.command`).
- `99_AUXILIAR_SISTEMA/`: Motor común de scripts Python (`motor_gap/`) y ficheros internos de soporte reutilizados en todos los proyectos.

## 2. SEGURIDAD, CONFIDENCIALIDAD Y MCP
- Nunca subas `02_FUENTES_DATOS/`, `03_INFORMES_SALIDA/` ni documentos de clientes a repositorios públicos. `.gitignore` los bloquea por defecto.
- Si el usuario trabaja con cuenta personal, recuerda anonimizar usando `04_COMANDOS/anonimizar_documentos.py`.
- Usa scripts Python locales para buscar en `.docx`/`.xlsx` en disco en lugar de copiar documentos enteros al chat.
- No actives modos sin supervisión (*Turbo / Always proceed*) por defecto ni modifiques `mcp_config.json` sin autorización expresa de TI. En **GitLab / Jira**, exige permisos mínimos de **solo lectura** (`read_api`).
- **Cero instalaciones innecesarias:** No ejecutes `pip install` ni `npm install` si la tarea puede resolverse con Python estándar o HTML/JS autónomo.
- **PRIVACIDAD BLINDADA (5 CONDICIONES OBLIGATORIAS · CORE v1.8):**
  1. **Solo Antigravity** (no Gemini web abierto) para documentos con datos privados o NDA.
  2. **Carpetas locales del Kit** (`02_FUENTES_DATOS/`, `03_INFORMES_SALIDA/`) bloqueadas por `.gitignore`.
  3. **`Telemetry Level → off`** (verificado por el consultor si usa cuenta personal).
  4. **Anonimizado 100 % en local antes de leer (`anonimizar_pdf_local.py` para PDF / `anonimizar_documentos.py` para DOCX/TXT/CSV):** no sube nada a Google ni a la nube. **Regla de freno:** si el usuario pide leer un PDF sensible/NDA que NO termine en `_anonimizado.pdf`, **detente y recuérdale pasarlo primero por el anonimizador local** (salvo confirmación expresa de que son datos ficticios).
  5. **Cero subidas manuales y solo `_anonimizado` (regla a fuego):** nunca subir originales privados a GitHub/nube; solo se procesa o publica la copia `*_anonimizado`.
  6. **Diccionario vivo en bucle (Privacidad Total):** antes de procesar cada nuevo lote de requisitos o PDFs de cliente, recuerda al consultor comprobar 5 s la copia `*_anonimizado`. Si aparece alguna etiqueta nueva sin ocultar (razón social, contrato, CUPS, código interno…), añádela a `diccionario_anonimizar.txt` / `anonimizar_pdf_local.py` **pidiendo solo el nombre de la etiqueta** (sin leer el valor real) y repite la prueba local hasta dejarlo limpio.

## 3. MITIGACIÓN DE RIESGOS (LAS 4 D), UNIFICACIÓN Y DETERMINISMO
- **Unificación y Cero Solapes:** Cuando una nueva versión o plantilla supere a otra existente, sustituye o unifica conservando solo lo útil (evita acumular duplicados).
- **Anti-Duplicación:** Reutiliza las plantillas y scripts del ejemplo.
- **Anti-Drift:** Respeta el alcance pactado.
- **Anti-Deluge:** Prioriza tablas ejecutivas, Excel con fórmulas y cuadros de mando HTML únicos.
- **Anti-Deception:** Cero datos inventados. Toda cifra o porcentaje debe provenir de citas comprobables en las fuentes aportadas.

## 4. MODO DE TRABAJO, MODELOS Y ESCRITURA SEGURA
- Prioriza la lectura y edición directa (`read_file`, `edit_file`, `write_file`) y agrupa compilaciones/comandos en un único paso final.
- **Aviso inteligente de modelo:** La IA no puede cambiar su propio modelo. Prioriza modelos rápidos (**Gemini Helium / Hydrogen**) para tareas cotidianas y **avisa expresamente** cuando un encargo complejo (multi-agente, prototipos pesados, depuración difícil) requiera subir a **Neon / Orchestrator**.
- **Escritura segura y carpeta limpia (*Zero-Noise*):** Escribe binarios/documentos (`.pdf`, `.docx`, `.xlsx`) primero en un temporal o memoria y muévelos solo cuando estén completos. Si un visor en Windows bloquea el archivo, no reintentes sobrescribirlo ni dejes temporales: avisa o genera `_v2`. Verifica siempre tamaño `> 0 bytes`.
- **Protocolo Cero Submits (Terminal Externa):** Evita acciones que saquen botones de *Submit* o *Aprobar* en el chat; edita en silencio y agrupa compilaciones o `git push` en un único bloque de comando limpio para PowerShell / Terminal externa.
- **Contador Correlativo y Carteles en Rojo:** Numera siempre cada bloque (`[COMANDO 01]`, `[COMANDO 02]`…), lleva registro del último emitido y enmárcalo dentro de la Terminal en rojo negrita (`printf '\033[1;31m... === [INICIO/FIN COMANDO XX: TÍTULO] ===\033[0m\n'` + `echo ""` al final; o `Write-Host -ForegroundColor Red` en PowerShell).
- **Vigilante Automático de Publicación:** Tras cada `git push` hacia GitHub Pages / GitLab Pages, comprueba la URL pública cada 5 segundos (mostrando `5s · 10s · 15s…`, máx. 3 min) hasta confirmar el cambio publicado y avisa en verde (con notificación/sonido si está disponible).

## 5. REGLA «SOLO BORRADORES», VERSIONADO Y VARIOS LOTES/PROYECTOS
- Guarda siempre borradores en `03_INFORMES_SALIDA/` con fecha o versión (`_v1`, `_v2`) y **nunca sobrescribas** un Excel anterior ya revisado.
- Si llegan nuevos requisitos del **mismo proyecto (Vuelta 2 / Lote 2)**: mantén los documentos antiguos, coloca los nuevos en una subcarpeta (`Lote_02/`) y genera una nueva versión del Excel que conserve las filas anteriores y añada las nuevas (o en pestaña nueva si el usuario lo pide).
- Cuando el usuario pida crear un nuevo lote (`Lote_02`) o un nuevo proyecto/cliente (`Proyecto_Cliente_B`) dentro de `02_FUENTES_DATOS/`, créalo y **regístralo inmediatamente en `99_AUXILIAR_SISTEMA/INDICE_PROYECTO.yaml`** para mantener trazabilidad completa y no mezclar nunca clientes distintos.
- Valida las entregas con `04_COMANDOS/validar_entrega_antigravity.py`.

## 6. CASOS DE USO DEL PORTAL EMPRESA (`v2.1`)
- El portal complementa este Core con 9 casos prácticos sin tocar tus datos: `01` MCP GitLab/Jira (solo lectura), `02` Orquestación Multi-Agente (`Scout → Maker → Checker`), `03` Ensayar reuniones (Gemini Live Duplex 1), `04` Cruzar varios Excel, `05` Roast Room ejecutivo, `06` Auditoría factual *Verifica*, `07` Explicadores animados HTML, `08` Paquete de *Relevo* y `09` Extensión propia de Chrome.

## 7. ACTUALIZACIÓN VIVA DEL CORE
- Cuando el usuario diga *"Actualiza mi Core"*, ejecuta `python3 04_COMANDOS/actualizar_core_antigravity.py` sin tocar datos ni informes.
