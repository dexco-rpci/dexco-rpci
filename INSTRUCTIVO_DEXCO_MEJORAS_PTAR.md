# Instructivo: sitio QR de fichas técnicas + mantenimientos para una planta nueva

Pasos para montar el sitio de fichas técnicas con QR + mantenimientos (Supabase) de una planta. Se escribió montando **FANALCA** (noviembre 2026) y se completó montando **DEXCO Mejoras PTAR** (diciembre 2026). **El próximo sitio parte del código de DEXCO:** empezar por [Próximo sitio: partir de DEXCO](#próximo-sitio-partir-de-dexco).

> **Documento vivo.** Se escribió montando FANALCA (noviembre 2026) y DEXCO (diciembre 2026). Lo marcado **✅ validado** ya se hizo de punta a punta en una de las dos; lo marcado **⏳** todavía no, y mientras tanto se sigue la parte equivalente de [INSTRUCTIVO_NUEVO_PROYECTO.md](INSTRUCTIVO_NUEVO_PROYECTO.md).
>
> **🆕 DEXCO (2026-12-22).** Lo aprendido al montar DEXCO está marcado **🆕 DEXCO** en cada parte y resumido en [Problemas encontrados en DEXCO](#problemas-encontrados-en-dexco). **Para la próxima planta, partir del código de DEXCO (`dexco-rpci/dexco-rpci`), no del de FANALCA:** trae el convertidor para varios Excel, el título de la ficha y la migración de permisos de Supabase que los proyectos nuevos necesitan.

**Cómo usarlo:** abrir Claude Code en la carpeta del proyecto nuevo y escribir:

> Lee INSTRUCTIVO_DEXCO_MEJORAS_PTAR.md y montemos el proyecto <nombre de la planta>.

El archivo conserva el nombre de DEXCO porque fue la última planta montada, pero vale para cualquiera. Donde dice "DEXCO" como ejemplo, se reemplaza por la planta nueva.

**Regla de oro:** un proyecto = un repo de GitHub + un proyecto de Supabase + una cuenta de Gmail. Nada se comparte con otra planta (FANALCA, DEXCO, D'Vida). Los mantenimientos se guardan por TAG en texto: si dos plantas comparten base, un `100-P-01A` de una se mezcla con el de la otra.

**Tiempo en FANALCA:** ~3 h hasta el sitio publicado con logo y colores (sin contar Supabase ni usuarios). **Meta en DEXCO: la mitad**, siguiendo la ruta rápida. **Próximo sitio:** menos todavía, reutilizando las fichas, fotos y rutinas que ya se verificaron en DEXCO.

## Próximo sitio: partir de DEXCO

### Plantas en producción: no se tocan

| Planta | Repo (sitio) | Supabase (ref) | Cuenta `gh` |
|---|---|---|---|
| FANALCA | `fanalca-rpci/fanalca-rpci` | `bcpthbpbyyrlemvbrshp` | `fanalca-rpci` |
| DEXCO Mejoras PTAR | `dexco-rpci/dexco-rpci` | `mrvanelpakjniainxuae` | `dexco-rpci` (`gh auth status` la muestra con su nombre viejo, `dexcor-rpci`) |
| D'Vida | `dvida-rpci/dvida-qr` | `qgxvukllzuaiyhzegaef` | — |

Las tres tienen gente registrando mantenimientos. Antes de **cualquier** comando contra la nube del sitio nuevo:

- `cat supabase/.temp/project-ref` = el ref de la planta nueva, y `supabase projects list` muestra solo ese.
- `gh api user --jq .login` = la cuenta nueva, antes de crear el repo o hacer push.
- `site_config.json` → bloque `supabase` con la URL de la planta nueva (o vacío), nunca el de DEXCO.

### Qué ya trae el código de DEXCO y qué hay que hacer por planta

| Mejora (programada y con tests) | Qué hay que hacer por planta | Parte |
|---|---|---|
| Varios Excel de fichas en una corrida (Equipos + Instrumentos) | Nada | 5.4 |
| Título de la ficha junto al TAG (`<TAG> - <título>`) | Nada | 5.4 |
| Pestañas "📋 Datos del equipo · 🛠 Mantenimientos" | Nada | 6.5 |
| Foto real del fabricante primero; los dibujos del Excel de segundos | Fotos en `"foto"` de `fichas_fabricante.json` | 6.6 |
| Menú lateral con miniatura y tipo de equipo (tooltip con mouse, segunda línea en celular) | Nada: las miniaturas salen solas y `site-sync` ya instala Pillow | 6.7 |
| Botón "📄 Ficha técnica del fabricante ↗" por marca/modelo o por TAG | `fichas_fabricante.json` nuevo + PDF en `docs/assets/fabricante/` | 9.6 |
| Migración de permisos de la Data API | Va en el `db push` | 8.1 |
| Tipos de equipo, rutinas y pares A/B | `supabase/datos/<planta>_rutinas.sql` nuevo, **cargado** (no solo propuesto) | 9.4 |

### Reutilizar lo ya verificado (antes de buscar en la web)

- **Fichas y fotos del fabricante.** Si un MARCA / MODELO de la planta nueva ya está en el `fichas_fabricante.json` de DEXCO, copiar su PDF y su foto desde `docs/assets/fabricante/` del repo de DEXCO: ya se revisaron (modelo impreso, precios, avisos y recorte de la foto).
  - En DEXCO hay: Barnes AE 3 50 y AE 2 30, Tsurumi 50NHC22.2, E+H Promag P 300, Cerabar PMC51B, Micropilot FMR20B, Easytemp TMR31 y Liquiline CM442, Alfa Laval ALDEC 28, Holly HLSS-2000 y Protón PF 200, más la foto limpia de los mezcladores Holly.
  - Confirmar que el modelo es **exactamente** el mismo (fases, voltaje, potencia): "AE 2 30" no es "AE 2 30-1".
- **Tipos de equipo y rutinas:** `supabase/datos/dexco_rutinas.sql` (15 tipos, 50 rutinas) y `fanalca_rutinas.sql` (8 tipos). Reutilizar los tipos que se repitan y armar solo los nuevos.
- **No se reutilizan:** los planos propios de RPCI (tanques) ni los documentos del cliente. Son de cada proyecto.

### Qué hay que borrar o cambiar de DEXCO

Ver la Parte 4. Lo más peligroso: `.mcp.json` y el bloque `supabase` de `site_config.json` traen el ref de DEXCO, y una copia de la carpeta local trae además `supabase/.temp/` vinculada a la base de DEXCO.

---

## Ruta rápida (en orden; el detalle está en cada parte)

| # | Paso | Quién | Parte |
|---|---|---|---|
| 1 | Pedir los datos: Gmail, repo GitHub (público), Supabase (ref, URL, anon key), carpeta de fichas, web del cliente, personas y perfiles | Claude pregunta | 0 |
| 2 | Revisar herramientas y avisar lo que falte (CLI Supabase **completa**, `gh`, sesiones) | Claude | 1 |
| 3 | Clonar el código de **DEXCO** (`dexco-rpci/dexco-rpci`, desde GitHub) sin `.git`, `git init -b master` | Claude | 2 |
| 4 | `gh auth login` y `supabase login` con las cuentas de DEXCO | **Usuario** (abre navegador) | 3 |
| 5 | Quitar datos de la planta anterior: Excel, plantilla, `fichas_fabricante.json`, `docs/assets/{images,thumbs,fabricante,planos}`, logos, `TAG_RESOURCES.xlsx`, **`.mcp.json` y el bloque `supabase` de `site_config.json`**; reemplazar URLs y títulos | Claude | 4 |
| 6 | Buscar el **Excel** de fichas (no los PDF; **puede haber más de uno** 🆕), revisar hojas y **celdas TAG N°**, y convertir | Claude | 5 |
| 7 | Logo y colores desde la web del cliente; logo **a color** para el QR (`LogoQR.png`) | Claude | 6, 9.6 |
| 8 | `site_config.json`, `git remote`, generar, revisar a 360/390 px (🆕 menú con miniatura y tipo de equipo, 6.7) | Claude | 6 |
| 9 | Comprobar el **nombre exacto** de la cuenta (`gh api user --jq .login`) 🆕; crear repo, push, **pausar `site-sync`** 🆕, activar Pages; comprobar Actions | Claude (con confirmación) | 7, 10 |
| 10 | `supabase login` (cuenta de la planta) + `supabase link` (pide contraseña) | **Usuario** | 8.1 |
| 11 | `supabase db push --linked --yes` (todas las migraciones, **incluida la de permisos** 🆕) + **comprobar permisos de `anon`** 🆕 + `functions deploy admin-users --use-api` + sembrar `site_settings` + **reactivar `site-sync`** 🆕 | Claude | 8.1, 9.6 |
| 12 | Cerrar auto-registro; crear usuario oficina **y al menos un técnico** con su perfil | **Usuario** + Claude | 8.2 |
| 13 | **Fichas PDF por TAG y manuales** del fabricante (solo enlaces verificados). 🆕 Ficha del fabricante por marca/modelo o TAG en `fichas_fabricante.json`, revisando modelo, precios y avisos de cada PDF. **Primero se reutilizan las de DEXCO si el modelo coincide; las que falten, Claude las busca en el proyecto y en la web oficial sin que se lo pidan**. 🆕 Con cada ficha, la **foto real del producto** (`"foto"`), que encabeza la galería por delante de los dibujos del Excel | Claude | 9.6, 6.6 ⚠️ |
| 14 | Desde `/admin/`: 📥 Importar rutinas base → 🪄 Auto-asignar → revisar (con el **régimen de los pares A/B**); luego **rutinas incluidas** (`dexco_rutinas_incluidas.sql`) | **Usuario** (celular) o Claude | 9.4, 9.6, 9.7 |
| 14b | **Línea base:** fecha aproximada del último mantenimiento de cada equipo/rutina. Sin esto el plan nunca avisa nada | Usuario da fechas, Claude carga | 11.1 |
| 15 | Prueba en el celular: usuario de prueba, registrar, foto, QR T-Card impresa y escaneada | **Usuario** | 9.6 |
| 16 | Adaptar `CLAUDE.md` a la planta y guardar las cuentas en la memoria de Claude | Claude | 11 |

---

## Para Claude (leer antes de hacer nada)

- `CLAUDE.md` describe el sistema (escrito para D'Vida). Úsalo como documentación técnica, no como datos de la planta.
- 🆕 **Plantas vivas (FANALCA, DEXCO, D'Vida): nunca les toques el Supabase ni el repo.** Comprueba el ref y la cuenta antes de cada comando contra la nube (tabla de [Próximo sitio](#próximo-sitio-partir-de-dexco)).
- **Primero revisa las herramientas (Parte 1) y avisa al usuario de lo que falte** — CLIs, sesiones, MCPs, skills — antes de llegar al paso que lo necesita. Es una preferencia explícita del usuario.
- **Pregunta primero, actúa después.** Pide los datos de la Parte 0 con `AskUserQuestion`. Lo que falte queda pendiente y se sigue con lo que no dependa de eso.
- **Pide confirmación** antes de: crear el repo, el primer `git push`, activar Pages, aplicar migraciones, crear usuarios.
- **Nunca** pongas la `service_role` / `secret` key de Supabase en el repo ni en `site_config.json`. Solo la `anon` key.
- **Nunca** manejes contraseñas del usuario: los pasos que piden la contraseña de la base (`supabase link`) los corre el usuario en su terminal.
- **Antes de cada commit, mira `git status` completo** — no hagas `git add -A` a ciegas. En FANALCA se subieron dos documentos del cliente (`Assets/Mantenimiento/`) sin revisarlos; el usuario decidió dejarlos públicos, pero debió decidirlo antes.
- **Después de cada push**, confirma el Action de Pages con **un solo** comando en segundo plano y reporta una línea (ver Parte 10). No hagas polling ni leas logs salvo que falle.
- Español en todo. Rama `master`.
- **Celular primero, siempre.** Los técnicos registran todo desde el celular. Toda pantalla nueva (sitio, administración, formularios) se diseña para celular y se prueba a 360 y 390 px antes que en escritorio: botones grandes, lo importante arriba, nada cortado, búsqueda por TAG a mano.
- **Borrar con rutas absolutas.** La protección de Claude Code bloquea `rm -rf carpeta/*` después de un `cd`. Usa `rm -rf "/home/<usuario>/<proyecto>/docs/assets/images"` y luego `mkdir -p`.
- 🆕 **Fichas del fabricante: sin que te lo pidan.** Apenas el sitio esté generado, cada equipo o instrumento debe tener su botón de ficha: búscala en el proyecto y en la web y publícala con el procedimiento de la Parte 9.6 ("Fichas que faltan"). El usuario no quiere hacerlo a mano. Pregunta solo por los documentos con aviso de propiedad intelectual y por los planos propios.
- 🆕 **Foto real primero, sin que te lo pidan.** Las imágenes del Excel de fichas suelen ser caricaturas o esquemas. Con cada ficha del fabricante, sácale la foto real del producto y ponla en `"foto"` (Parte 6.6): así la galería abre con el equipo de verdad y el dibujo queda de segundo.
- 🆕 **Tipos de equipo y rutinas: cargarlos, no solo proponerlos.** En DEXCO el sitio quedó publicado con los 37 equipos sin tipo ("no llenaste ni culo") porque la propuesta de rutinas se mostró y no se cargó.

---

## Parte 0 — Datos que hay que pedir

| # | Dato | FANALCA | DEXCO | Sitio nuevo |
|---|------|---------|-------|-------------|
| 1 | Correo Gmail del proyecto | `fanalca.rpci@gmail.com` | `dexco.rpci@gmail.com` | _pedir_ |
| 2 | Cuenta y repo de GitHub (**público**: Pages gratis) | `fanalca-rpci/fanalca-rpci` | `dexco-rpci/dexco-rpci` | _pedir_ |
| 3 | Supabase: project ref, Project URL, **anon key** (JWT `eyJ…`, en Project Settings → API → "Legacy anon key"; la `sb_publishable_…` también existe, pero el código está probado con la anon) | `bcpthbpbyyrlemvbrshp` | `mrvanelpakjniainxuae` | _pedir_ |
| 4 | Ruta de la carpeta de fichas técnicas | `…\NP00043 STARD Fanalca\INGENIERIA\2. Fichas téc` | `…\NP00044 STARnD DEXCO Fase 2\INGENIERIA\2. Fichas téc` (dos `.xlsm`: Equipos e Instrumentos) y `FICHAS TÉC Y CAT` (PDF del fabricante, por fabricante) | _buscar y proponer_ |
| 5 | Títulos: sitio, banner largo, banner corto | `QR PTAR FANALCA` / `Documentación Técnica — PTAR FANALCA` / `PTAR FANALCA` | `QR DEXCO Mejoras PTAR` / `Documentación Técnica — DEXCO Mejoras PTAR` / `DEXCO Mejoras PTAR` | _pedir_ |
| 6 | Página web del cliente (de ahí salen el logo y los colores) | `https://fanalca.com/` | `https://www.dex.co/` | _pedir_ |
| 7 | Personas: nombre, correo, rol (`tecnico` / `oficina`) | 2 oficina | 2 oficina; técnico pendiente | _pedir_ (al menos un técnico) |
| 8 | Documentos de mantenimiento del cliente (plan, manual) | `MP-02 .xls`, `MP-03 .docx` públicos en `Assets/Mantenimiento/` | Fuera de git | _pedir_ |
| 9 | Pares A/B: ¿se **alternan** o uno es **principal** y otro **reserva**? | Quedó sin preguntar: un mes después seguían como `normal` | A principal + B reserva (`group_key` por par) | _pedir_ |
| 10 | Fecha aproximada del **último mantenimiento** de cada equipo (y qué rutinas se hicieron) | No se pidió: al mes, 67 de 67 rutinas en "sin registro" | Equipos nuevos: pendiente la fecha de arranque | _pedir_ |

**Comprobar la anon key** antes de usarla: el payload del JWT (segunda parte, base64) debe decir `"ref":"<project ref>"` y `"role":"anon"`. Si el `ref` no coincide con la URL, el login falla con "Invalid API key".

**🆕 DEXCO — comprobar el nombre real de la cuenta de GitHub** apenas el usuario la cree: `gh api user --jq .login`. En DEXCO se creó `dexcor-rpci` (con "r") cuando el usuario dijo `dexco-rpci`; el nombre va impreso en **todos los QR** (`<cuenta>.github.io/<repo>`). Si hay error, se corrige **antes** de crear el repo: GitHub → Settings → Account → Change username (el token sigue sirviendo; `gh` muestra el nombre viejo hasta `gh auth logout --user <viejo>` + `gh auth login`).

**🆕 DEXCO — buscar los datos antes de preguntar.** La carpeta del proyecto estaba en `D:\Proyectos con Ingenieria SAS\Proyectos - General\` (varias carpetas con el nombre del cliente: elegir la que tenga `INGENIERIA\2. Fichas téc` con `.xlsm`; el `INGENIERIA\NP000xx_Entregables_Ingenieria.md` dice qué es cada archivo y qué está pendiente). Proponer la ruta encontrada en la pregunta en vez de pedirla en blanco.

---

## Parte 1 — Herramientas: qué tiene que haber en el laptop

Claude revisa esto al inicio y avisa lo que falte. En el laptop de FANALCA ya estaba todo lo marcado ✅.

| Herramienta | Para qué | Comprobar | Instalar / configurar |
|---|---|---|---|
| ✅ Python 3.12 + `requirements.txt` + `requirements-dev.txt` | Generar el sitio, GUI, tests | `python3 -c "import nicegui, openpyxl, supabase, PIL, pytest"` | `pip3 install --break-system-packages -r requirements.txt -r requirements-dev.txt` |
| ✅ Node 22 | Tests JS | `node --version` | — |
| ✅ `gh` (GitHub CLI) | Crear repo, push, Pages, Actions | `gh --version` | `sudo apt install gh` |
| ✅ `supabase` CLI **completo** | Aplicar migraciones | `supabase link --help` debe mostrar "Link to a Supabase project" (no basta `--version`) | Ver nota "CLI de Supabase" abajo |
| ✅ `rsync`, `unzip`, `curl` | Copiar código, leer hojas del Excel, bajar el logo | `which rsync unzip curl` | `sudo apt install -y rsync unzip curl` |
| ✅ Chromium headless | Capturas a 390/1280 px para revisar el sitio | `ls ~/.cache/ms-playwright/` | `npx playwright install chromium-headless-shell` |
| ✅ `xlrd` | Leer el programa de mantenimiento del cliente si viene en `.xls` viejo (openpyxl no lo abre) | `python3 -c "import xlrd"` | `pip3 install --break-system-packages xlrd` |
| ☐ Docker | Solo para tests de RLS en local (`supabase start`) | `docker info` | Docker Desktop con WSL integration |
| ☐ **Sesión `gh` con la cuenta de DEXCO** | Push al repo correcto | `gh auth status` | Parte 3.1 (la hace el usuario: abre navegador) |
| ☐ **Sesión `supabase` con la cuenta de DEXCO** | Migraciones | `supabase projects list` muestra el ref de DEXCO | `supabase login` (la hace el usuario) |

**CLI de Supabase (problema real en FANALCA).** La versión 2.109.x instalada como un solo archivo en `~/.local/bin/supabase` es solo un *lanzador*: `projects list` y `--version` funcionan, pero `link` / `db push` fallan con *"for `supabase-go` in: … not found alongside the shim"*. Instalar el paquete completo (lanzador + `supabase-go` juntos) y ponerlo primero en el PATH:

```bash
mkdir -p "$HOME/.local/share/supabase"
curl -sL https://github.com/supabase/cli/releases/download/v2.109.1/supabase_2.109.1_linux_amd64.tar.gz \
  | tar -xzf - -C "$HOME/.local/share/supabase"
echo 'export PATH="$HOME/.local/share/supabase:$PATH"' >> ~/.bashrc     # lo hace el usuario
source ~/.bashrc
supabase link --help | head -3
```

Claude no tiene permiso para editar `~/.bashrc`: esa línea la agrega el usuario.

**🆕 DEXCO — el lanzador suelto sigue ganando en el PATH.** En este laptop hay una copia del lanzador en `~/.local/bin/supabase` (sin `supabase-go` al lado) y `~/.local/bin` va **antes** que `~/.local/share/supabase` en el PATH (`which -a supabase`). `supabase link --help` funciona igual, así que el chequeo de arriba no lo detecta. Correr todo lo de Supabase con el paquete completo adelante:

```bash
export PATH="$HOME/.local/share/supabase:$PATH"        # Claude, en cada comando
PATH="$HOME/.local/share/supabase:$PATH" ./setup_supabase_planta.sh <ref>   # usuario
```

Con eso, en DEXCO el script hizo `link` **y** `db push` completos (las 18 migraciones) a la primera.

**🆕 DEXCO — una sola sesión de Supabase por laptop.** `supabase login` reemplaza la sesión anterior (en DEXCO seguía la de FANALCA). Antes de **cualquier** comando contra la nube: `supabase projects list` debe mostrar **solo** el ref de la planta y `cat supabase/.temp/project-ref` debe ser ese ref. Las otras plantas siguen vivas en producción: un comando con la sesión o el ref equivocado les pega a ellas.

**MCPs (conectores de Claude):**

| MCP | Estado en FANALCA | Qué hacer en DEXCO |
|---|---|---|
| Supabase de claude.ai | Conectado, pero a **otra** cuenta: `get_project` → *"You do not have permission"* | No sirve para DEXCO salvo que se conecte con la cuenta de DEXCO. Usar el CLI. |
| Supabase por proyecto (`.mcp.json`) | ✅ Configurado en FANALCA (2026-11-19) | Claude corre: `claude mcp add --scope project --transport http supabase "https://mcp.supabase.com/mcp?project_ref=<ref>&features=docs%2Caccount%2Cdatabase%2Cdebugging%2Cdevelopment%2Cfunctions%2Cbranching%2Cfeedback%2Cnotebooks"`. **El usuario autentica** en una terminal normal (no en la extensión del IDE): `claude` → `/mcp` → supabase → Authenticate, **con la cuenta de Supabase de la planta**. El `.mcp.json` solo lleva el ref (público): se commitea. |
| Claude in Chrome | Disponible | Opcional, para revisar el sitio publicado. |

**Skills / plugins:** el plugin **superpowers** (brainstorming, planes, TDD) ya está instalado. `CLAUDE.md` menciona una skill `browser-automation` que **no existe** en este laptop: en su lugar se usa Chromium headless directo (Parte 6.4).

---

## Parte 2 — Traer el código ✅ validado

El código base es el de **DEXCO** (trae todo lo de FANALCA más las mejoras de DEXCO). Se clona de GitHub en una carpeta temporal y se copia **sin `.git`**:

```bash
cd ~
git clone https://github.com/dexco-rpci/dexco-rpci.git qr-base-tmp
mkdir -p ~/<Planta>_QR_New
rsync -a --exclude='.git' --exclude='Assets/' --exclude='supabase/.temp/' ~/qr-base-tmp/ ~/<Planta>_QR_New/
cd ~/<Planta>_QR_New && git init -b master
rm -rf ~/qr-base-tmp
```

- **Clonar de GitHub, no copiar la carpeta local `~/DEXCO_QR_New`:** la local tiene `supabase/.temp/` vinculada a la base de DEXCO, los `.xlsm` de fichas y archivos sin subir.
- `--exclude='Assets/'` deja fuera documentos de mantenimiento de la planta anterior, si los hubiera.
- Trabajar siempre en el disco de WSL (`~/…`), **nunca** en `/mnt/c` o `/mnt/d`.

**Comprobar:** `ls` muestra `gui.py`, `excel_migrator.py`, `supabase/`, `sabana_base.xlsx`; `git remote -v` vacío.

**🆕 DEXCO:**
- Los `INSTRUCTIVO_*.md` también vienen en el repo: si ya están en la carpeta nueva, compararlos (`cmp`) antes del `rsync` para no pisar una versión más nueva.
- El clon trae **`.mcp.json` con el ref de Supabase de la planta anterior**: borrarlo de inmediato (se rehace en la Parte 8 con el ref nuevo) para que ninguna herramienta toque la base de la otra planta.

---

## Parte 3 — Cuentas ✅ validado

### 3.1 GitHub con una segunda cuenta (la hace el usuario)

```bash
gh auth login --hostname github.com --git-protocol https --web   # entrar con la cuenta de DEXCO
gh auth setup-git
```

Luego Claude, dentro del repo:

```bash
git config user.name  "DEXCO RPCI"
git config user.email "<gmail de DEXCO>"
```

- **HTTPS, no SSH:** la cuenta personal (`jagilren`) usa SSH con su llave; si DEXCO también usara SSH, git subiría con la llave equivocada.
- **Comprobar:** `gh auth status` → DEXCO con `Active account: true`; `git config user.email` → Gmail de DEXCO (sin esto, git firma con el correo global personal).
- Cambiar entre cuentas: `gh auth switch -u <cuenta>`. La activa es la que usa `git push` en **todos** los repos HTTPS.
- **Repo privado de otra cuenta** (p. ej. `<planta>-respaldos` cuando la activa es la personal): `gh` responde *404 Not Found* aunque el repo exista. Sin cambiar la cuenta activa: `GH_TOKEN=$(gh auth token --user <cuenta>) gh run list -R <cuenta>/<planta>-respaldos`.

### 3.2 Supabase (la hace el usuario)

```bash
supabase login
supabase projects list      # debe aparecer el ref de DEXCO, ACTIVE_HEALTHY
```

---

## Parte 4 — Quitar todo lo de la planta anterior ✅ validado (FANALCA → DEXCO)

Partiendo de DEXCO, con `P=/home/<usuario>/<Planta>_QR_New`:

```bash
rm -f "$P/plantilla_sitio.xlsx" "$P/TAG_RESOURCES.xlsx" "$P"/fichas_source.* "$P"/*.xlsm "$P/.mcp.json" \
      "$P"/docs/assets/logos/LogoCliente*.png "$P/docs/assets/logos/LogoQR.png" "$P/docs/CNAME" \
      "$P/docs/urls.txt" "$P/docs/migration_metadata.json" "$P/docs/README.md" "$P/docs/publish_status.json" \
      "$P/docs/index.html" "$P/docs/mantenimientos.html" "$P"/docs/search-index.*
rm -rf "$P/docs/equipos" "$P/docs/instrumentos" "$P/docs/tanques" "$P/docs/admin" \
       "$P/docs/assets/images" "$P/docs/assets/thumbs" "$P/docs/assets/fabricante" \
       "$P/docs/assets/planos" "$P/docs/assets/fichas" "$P/supabase/.temp"
mkdir -p "$P/docs/assets/images"
find "$P" -name "*:Zone.Identifier" -not -path "$P/.git/*" -delete
printf '{\n  "_nota": "Botón Ficha Técnica y foto real por MARCA / MODELO o por TAG exacto. Ver Partes 6.6 y 9.6 del instructivo."\n}\n' > "$P/fichas_fabricante.json"
```

- **No borrar:** `sabana_base.xlsx`, `docs/assets/logos/LogoRPCI.png`, `docs/assets/icons/`, `supabase/datos/*.sql` (son ejemplos; no se aplican solos) ni los `INSTRUCTIVO_*.md`.
- Las fichas y fotos de DEXCO que sirvan se copian después, una por una, desde el repo de DEXCO (ver [Reutilizar](#reutilizar-lo-ya-verificado-antes-de-buscar-en-la-web)). No se conserva la carpeta entera.
- **Vaciar ya el bloque `supabase` de `site_config.json`** (`"url": ""`, `"anon_key": ""`) hasta tener el de la planta nueva: si se genera el sitio con el bloque viejo, el sitio nuevo lee y escribe en la base de DEXCO. Cambiar también los títulos, `site_url` y `logos.right_href` (Parte 6.3).
- En `.gitignore`, cambiar la línea `NP00044*.xlsm` por el código del proyecto nuevo.

Reemplazar la URL y los nombres (cambiar `<cuenta>/<repo>`, `<Planta>` y el nombre corto):

```bash
sed -i 's#https://dexco-rpci.github.io/dexco-rpci/#https://<cuenta>.github.io/<repo>/#g' \
  update_site_from_excel.sh comandos.txt gui.py excel_migrator.py
sed -i 's#dexco-rpci/dexco-rpci.git#<cuenta>/<repo>.git#g; s#cd dexco-rpci#cd <repo>#g; s#DEXCO_QR_New#<Planta>_QR_New#g' \
  New_Laptop.txt comandos.txt windows_launchers/*.bat windows_launchers/README.txt
sed -i 's#DEXCO Mejoras PTAR#<nombre corto>#g; s#Ej. https://www.dex.co#Ej. https://<web del cliente>#' \
  gui.py excel_migrator.py
```

Revisar `WSL_USER` en `windows_launchers/Lanzar_QR_App_WSL.bat` (`whoami`).

**Comprobar:**

```bash
grep -rniIl "dexco\|mrvanelpakjniainxuae\|dex\.co\|NP00044\|fanalca\|bcpthbpbyyrlemvbrshp\|dvida\|qgxvukllzuaiyhzegaef\|groupe_seb" . \
  --exclude-dir=.git --exclude-dir=superpowers --exclude-dir=plans --exclude-dir=specs \
  --exclude=CLAUDE.md --exclude="INSTRUCTIVO_*.md"
```

Quedan como inofensivos (comentarios y datos de ejemplo): `convert_fichas_to_template.py`, `excel_migrator.py` (comentario de `FICHAS_PATTERNS`), `maintenance.css` y su copia en `docs/`, `tests/test_convert_fichas.py`, `tests/test_generator_servicio.py`, `tests/test_maintenance_plan_lib.py`, `tests/supabase/test_maintenance_plan.py`, la migración `20261222120000_permisos_data_api.sql`, `supabase/datos/dexco_rutinas.sql` y `fanalca_*`, y un comentario en `setup_supabase_planta.sh`. `site_config.json` y `.gitignore` también salen en la lista hasta cambiarlos a mano (arriba). Cualquier otro archivo hay que cambiarlo.

**Validado (2026-12-23)** sobre un clon nuevo de DEXCO desde GitHub: tras estos comandos, `docs/` queda en ~350 KB (solo `icons/`, `images/` vacía y `logos/`), y el `grep` muestra solo los archivos de arriba.

**Tests en la copia limpia: 8 fallan a propósito** hasta avanzar. Los 6 de `test_generator_feed.py` piden `plantilla_sitio.xlsx` (sale en la Parte 5). Los 2 `test_mapa_real_…` de `test_generator_fabricante.py` revisan el `fichas_fabricante.json` real, vacío hasta mapear las fichas y al menos una foto (Partes 9.6 y 6.6). Después de eso: todo verde.

---

## Parte 5 — Fichas técnicas ✅ validado

### 5.1 Buscar el Excel, no los PDF

En FANALCA las fichas llegaron como **PDF**, pero en la misma carpeta estaba el Excel del que salen (`.xlsm`) y la macro `SHEET2PDF.bas`. **El sistema lee el Excel.** Buscar primero un `.xlsm`/`.xlsx` en la carpeta de fichas. Si solo hay PDF, parar y avisar: hay que pedir el Excel (no existe lector de PDF).

### 5.2 Revisar las hojas

```bash
unzip -p "<fichas>.xlsm" xl/workbook.xml | grep -oP '<sheet [^>]*name="\K[^"]+'
```

- Solo se procesan hojas `^\d{3}-[A-Z]+-`.
- **Pares A/B** → dos TAGs si la hoja termina en `A_B`, `A/B` o `A-B`. `XXX-01_02_03` → 3 TAGs.
- **Categoría:** `TK|R|F|SD` → TANQUES, `P|MX|M|C|PS` → EQUIPOS, `AIT|FIT|SV|LT` → INSTRUMENTOS. Tipo fuera de la lista → preguntar y agregarlo en `convert_fichas_to_template.py`.

### 5.3 Convertir

```bash
cp "/mnt/d/…/<fichas>.xlsm" ~/DEXCO_QR_New/
python3 convert_fichas_to_template.py "<fichas>.xlsm"
python3 generate_tag_resources_template.py
```

Si se reconvierte después de cambiar cómo se separan los TAGs, borrar las carpetas viejas que queden en `docs/assets/images/`.

**Comprobar:** TAGs por categoría y "N TAGs con imágenes". FANALCA: 13 hojas → 15 TAGs (9 equipos, 6 tanques).

### 5.4 🆕 DEXCO — lo que cambió (ya está en el código de DEXCO)

- **Varios Excel:** DEXCO entrega uno de **Equipos** y otro de **Instrumentos**. Se convierten juntos: `python3 convert_fichas_to_template.py "<equipos>.xlsm" "<instrumentos>.xlsm"`. Un TAG repetido entre archivos queda con la primera ficha y avisa ⚠️. (Pendiente: la subida desde el celular en 🌐 Sitio todavía acepta un solo Excel.)
- **Los TAGs salen de la celda "TAG N°"** de cada ficha, no del nombre de la hoja (el nombre solo se usa si no hay celda). En DEXCO el nombre de la hoja mentía: `100-P-04-05-06` eran **6** bombas (04/05/06 A y B), `100-PI` eran **8** manómetros, `100-LT-010 a 013` eran 4. Reglas: salto de línea, `·` y ` / ` separan TAGs; `A/B` pegado es un par; un TAG de **otro tipo** en la misma celda es alias del mismo aparato y se descarta (`100-FIT-03 / 100-FQI-03` → `100-FIT-03`).
- **Leer los avisos ⚠️ del convertidor:** avisa si la celda no corresponde al nombre de la hoja. En DEXCO la hoja `100-XV-01` decía `100-SV-001` en la celda. Primero se publicó como `100-XV-01`. El 2026-12-23 el usuario decidió **`100-SV-01`** y se renombró en todo: Excel, sitio y Supabase (Parte 6.9). Si el usuario cambia de opinión después de publicar, aplicar esa misma lista.
- **Tipos nuevos:** `SD` = decantador centrífugo → **EQUIPOS** (en FANALCA iba a TANQUES), `TW` torre de enfriamiento → EQUIPOS, `XV`, `TT`, `PI`, `HS` → INSTRUMENTOS. Tipo nuevo fuera de la lista: preguntar qué equipo es (la fila del título de la ficha lo dice) y agregarlo.
- **Título de la ficha** (el texto de la fila de la revisión: "TAMIZ ESTÁTICO TIPO J", "BOMBA DE AGUA"…) va a la columna Título y ya no aparece como propiedad suelta. El sitio, el admin y las **T-Card** lo usan como "servicio" cuando existe: en DEXCO el SERVICIO era igual en las 37 fichas ("Pretratamiento de agua residual no doméstica").
- **Pares A/B en las fichas:** buscar "funcionamiento y Standby" en *Nº DE UNIDADES*: dice el régimen (en DEXCO: titular A + reserva B en los cuatro pares). Así no hay que preguntarlo a ciegas (dato 9).
- Resultado DEXCO: 18 hojas en 2 Excel → **37 TAGs** (15 equipos, 19 instrumentos, 3 tanques), todos con imagen.

---

## Parte 6 — Apariencia y generar el sitio ✅ validado

### 6.1 Logo desde la web del cliente

```bash
curl -sL -A "Mozilla/5.0" https://<sitio-cliente>/ -o /tmp/<scratch>/index.html
grep -oiE '<img[^>]*logo[^>]*>' /tmp/<scratch>/index.html     # buscar class="custom-logo" y variantes
```

Las webs WordPress suelen tener versiones blanco / blanco-azul / color. **Para el banner (fondo oscuro) usar la versión con texto blanco.** Guardar como `docs/assets/logos/LogoCliente.png` (y las otras como `LogoCliente_<variante>.png`). Poner `logos.right_href` = web del cliente.

**🆕 DEXCO — web que bloquea a `curl` (Akamai: 403 "Access Denied").** La página sale con encabezados de navegador; los archivos sueltos (logo, CSS) además necesitan `Referer` y `Sec-Fetch-*`:

```bash
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
curl -sL --compressed -A "$UA" -H "Accept: text/html" -H "Accept-Language: es-CO,es;q=0.9" https://<web>/ -o index.html
curl -s --compressed -A "$UA" -H "Accept: image/svg+xml,image/*,*/*;q=0.8" -H "Referer: https://<web>/" \
     -H "Sec-Fetch-Dest: image" -H "Sec-Fetch-Mode: no-cors" -H "Sec-Fetch-Site: same-origin" <url-del-logo> -o logo.svg
```

**Logo en SVG de un solo color** (Dexco: `#282828`): no hay `rsvg-convert` ni `cairosvg`; se pasa a PNG con el Chromium headless. Cambiar el `fill` (blanco para el banner, oscuro para `LogoQR.png`), agrandar `width/height` ×5, `--default-background-color=00000000 --screenshot`, y recortar con PIL al `getbbox()` del canal alfa + margen. Los colores del tema salen del CSS de la web (`grep -oiE '#[0-9a-f]{6}'` y contar), no del logo, cuando el logo es monocromo.

### 6.2 Colores desde el logo

Sacar los colores dominantes del logo en versión color:

```bash
python3 -P -c "from PIL import Image;from collections import Counter;import sys
im=Image.open(sys.argv[1]).convert('RGBA')
print(Counter('#%02x%02x%02x'%p[:3] for p in im.getdata() if p[3]>250).most_common(6))" <logo-color>.png
```

**No usar `derive_palette` de la GUI con un color oscuro**: el fondo sale azul medio e ilegible. Armar el `theme` a mano. Plantilla usada en FANALCA (azul oscuro `#081c49` + azul `#009edd`):

```json
"theme": {
  "accent": "<oscuro>", "accent_hover": "<oscuro un poco más claro>",
  "banner_gradient": "linear-gradient(135deg, <oscuro> 0%, <intermedio> 55%, <más claro> 100%)",
  "banner_text": "#ffffff", "banner_shadow": "0 4px 14px rgba(<oscuro en rgb>,0.30)",
  "content_bg": "<tinte muy claro del color de marca>", "card_bg": "#ffffff",
  "text": "#1f2328", "text_muted": "#57606a", "border": "<tinte claro>"
}
```

### 6.3 `site_config.json` y generar

Títulos, `site_url`, `logos`, `supabase` (url + anon key) — ver el esquema en `CLAUDE.md`. **Conectar el remote antes de generar** (los QR salen de él):

```bash
git remote add origin https://github.com/<cuenta>/<repo>.git
python3 excel_migrator.py plantilla_sitio.xlsx docs/
head -3 docs/urls.txt
python3 -m pytest -q tests/ --ignore=tests/supabase && node --test tests/js/*.test.js
```

### 6.4 Revisar en celular y escritorio (sin servidor)

```bash
B=$(find ~/.cache/ms-playwright -name chrome-headless-shell -type f | head -1)
$B --no-sandbox --hide-scrollbars --window-size=390,800  --screenshot=/tmp/<scratch>/home_390.png  file://$PWD/docs/index.html
$B --no-sandbox --hide-scrollbars --window-size=1280,800 --screenshot=/tmp/<scratch>/home_1280.png file://$PWD/docs/index.html
```

Los emojis salen como cuadros vacíos en el headless (no tiene la fuente); en celulares reales se ven.

### 6.5 🆕 DEXCO — Pestañas de la ficha, no botones (ya está en el código de DEXCO)

En DEXCO el usuario tocó "Ver ficha técnica" esperando abrir el PDF y "no llevaba a ningún lado". Era la pestaña activa, pero con fondo oscuro parecía un botón que abre otro enlace, y además había un botón "Ficha Técnica ↗" igual de oscuro al final.

- Las dos vistas de cada ficha son **pestañas** en una sola fila: **"📋 Datos del equipo · 🛠 Mantenimientos"**, con línea inferior y la activa subrayada con el color del tema (`.view-toggle` en `maintenance.css`; los ids `btn-ver-ficha` / `btn-ver-historial` no cambian porque `maintenance.js` los usa).
- Todo lo que abre un documento lleva **📄 y ↗**: "📄 Ficha técnica del fabricante ↗", "📄 Ficha técnica (PDF) ↗", "📄 Manual ↗", "📄 Mantenimiento ↗". Ningún nombre de pestaña repite el de un botón de documento.
- Revisado a 320, 360, 390 y 1280 px. Si se parte del código de FANALCA, copiar este cambio.

### 6.6 🆕 DEXCO — Foto real del equipo primero, dibujos del Excel de segundos (ya está en el código de DEXCO)

El usuario: *"las imágenes que son caricaturizadas deben quedar de segundas y reemplazadas por una imagen real de la ficha técnica"*. Las imágenes del Excel de fichas suelen ser esquemas o caricaturas hechos para la ficha: en DEXCO, 30 de las 37. La galería tiene que abrir con una foto real del producto.

- **Orden de la galería** (la primera imagen es la miniatura del botón "Ver N imágenes"):
  1. Fotos del celular (`web-*`): son el equipo instalado.
  2. **Foto del fabricante.**
  3. Imágenes del Excel.
  4. `extra-*` (planos).
- **Dónde vive:** clave `"foto"` en la entrada del modelo (o del TAG) en `fichas_fabricante.json`, por ejemplo `{"archivo": "assets/fabricante/eh-promag-p300.pdf", "foto": "assets/fabricante/fotos/eh-promag-p300.jpg"}`. Una foto por modelo sirve para todos sus TAGs, sin copiarla por carpeta. Sobrevive a `convert_fichas` y a `site-sync` porque no está en `manifest.json`. El generador avisa si falta el archivo, y `test_mapa_real_fotos_existen_y_son_livianas` exige que exista y pese menos de 300 KB.
- **Cómo sacarla.** Claude lo hace en el mismo paso de las fichas (Parte 9.6):
  1. Extraer las imágenes de la página 1 de cada PDF publicado (`pymupdf`: `page.get_images(full=True)` + `pymupdf.Pixmap(doc, xref)`, descartando las menores de 150 px) y armar una hoja de contacto para mirarlas todas.
  2. Usar solo una foto o un render del producto. Un plano, un esquema o un dibujo acotado no cuenta: la ficha de la Barnes AE 2 30 solo trae el dibujo acotado de la serie.
  3. **Recortar al modelo exacto y leer el modelo impreso en la foto.** Las TI de E+H muestran varios equipos juntos:
     - La del TMR31 traía al lado un TMR35, que se borró. Como su brida tiene brillos casi blancos, el relleno por color no la separa; hay que borrar por zona.
     - La del FMR20B traía cuatro variantes. Se dejó la de cable y rosca de 1-1/2", que es la especificada.
  4. Recortar los márgenes blancos, máximo 1000 px, JPEG calidad 85, en `docs/assets/fabricante/fotos/`. En DEXCO cada una pesó entre 9 y 74 KB.
  5. **Si la ficha no trae foto**, buscarla en el sitio oficial del fabricante, nunca en el de un distribuidor ni la de otro modelo. Si el fabricante usa una sola foto para toda la serie (Barnes en barnes.com.co, página "Eléctricas (AE)"), se usa esa y se dice que es de la serie.
  6. Anotar en la clave `_nota_fotos` de dónde salió cada foto y qué se recortó.
- **Foto real pero fea** (equipo tirado en el piso del taller, fondo sucio). En DEXCO, la de los mezcladores Holly: *"Intenta mejorar la imagen de los 100-MX, está muy fea"*.
  1. Buscar antes una imagen mejor en el proyecto: carpeta del fabricante, proformas (solo para sacar imágenes, porque traen precios) y planos. **Comprobar que corresponda a lo comprado:** en DEXCO había un plano propio de agitador (NP00044-04M, NORD 3 HP, hélice de 800 mm) que era un diseño anterior y no coincidía con lo comprado a Holly (5 HP, 62 rpm, hélice de 1000 mm). No se usó.
  2. Si no hay otra, mejorar la que hay. **Quitar el fondo** con `rembg` en un venv de la carpeta temporal (`python3 -m venv …; pip install "rembg[cpu]" pillow`; descarga un modelo de unos 170 MB a `U2NET_HOME`). Probar `u2net` e `isnet-general-use`: en DEXCO, `isnet` conservó la hélice delgada que `u2net` se comía.
  3. **Limpiar** sobre un fondo de color, para que se vean los restos:
     - endurecer el borde (alfa 90→0, 230→255);
     - borrar por zona las sombras y líneas del piso que quedaron pegadas;
     - dejar solo la pieza conectada al objeto con `ImageDraw.floodfill` desde un punto del objeto.
  4. **Enderezar** midiendo la inclinación del eje (centro de los píxeles opacos fila por fila, `np.polyfit`) y girar con `rotate(-ángulo)`. Comprobar que la pendiente baja: en el primer intento giró al revés.
  5. **Componer:** fondo blanco, margen del 6 %, `autocontrast(cutoff=1)` y `UnsharpMask` suave, máximo 1000 px, JPEG 86. Mostrarle al usuario el antes y el después.
  6. Va en `"foto"`. Una entrada puede traer **solo foto, sin `archivo`**, cuando no hay ficha publicable: `"Wuxi Holly / Motorreductor + eje y hélices": {"foto": "…/holly-mezclador-eje-helices.jpg"}`. La foto original sigue de segunda en la galería.
- **No se toca:**
  - Lo que ya trae una foto real presentable en el Excel. En DEXCO: Tsurumi 100-P-02B y Alfa Laval 100-SD-01.
  - Lo que solo tiene planos: tamiz Holly, torre Protón y tanques.
  - Lo que no tiene modelo: manómetros, paro de emergencia y electroválvula.

  Todos esos siguen con su imagen del Excel.
- **Revisar:** una hoja de contacto con la primera imagen de cada TAG, y la ficha a 320 y 360 px. Las URLs de todas las galerías tienen que responder 200 con `python3 -m http.server`.

Resultado en DEXCO (2026-12-22): 20 TAGs abren con la foto real (las 8 Barnes, 100-AIT-03, 100-FIT-03, 100-LT-010 a 014, 100-TT-07/08 y los 3 mezcladores con la foto limpia).

### 6.7 🆕 DEXCO — Menú lateral con miniatura y tipo de equipo (ya está en el código de DEXCO)

Pedido del usuario: una miniatura pequeña a la izquierda de cada TAG del panel izquierdo y, al pasar el mouse, el tipo de elemento. Preguntó también *"¿el hover sirve para móvil?"*. **No sirve: en el celular no hay hover.** Por eso hay dos comportamientos:

| Dispositivo | Qué se ve |
|---|---|
| Escritorio con mouse (`(hover: hover) and (pointer: fine)`) | Miniatura + TAG. Al pasar el mouse (o con Tab) aparece un tooltip oscuro con el tipo, a la derecha del TAG, o debajo si no cabe |
| Celular, tablet o puntero táctil (`(hover: none), (pointer: coarse), (pointer: none)`) | Miniatura + TAG y, **siempre visible**, el tipo en una segunda línea gris (máx. 2 líneas), como una lista de contactos |

Las dos condiciones son complementarias **a propósito**. Si no lo fueran, un equipo con hover pero puntero táctil (un Android con mouse) no vería el tipo de ninguna forma. Un test lo exige.

- **Miniatura:** la primera imagen de la galería, que con la Parte 6.6 es la foto real cuando la hay. El generador (`make_nav_thumbs`) la reduce a un JPEG cuadrado de 96 px con fondo blanco en `docs/assets/thumbs/<TAG>-<hash>.jpg`, de unos 2 KB. Así el menú, que sale en todas las páginas con los 37 TAGs, no descarga las imágenes completas. El hash es del archivo de origen: solo se reescribe cuando la imagen cambia (no ensucia git) y el navegador no muestra una miniatura vieja. Las que ya no corresponden a ningún TAG se borran. Si no hay imagen, va el icono genérico.
- **Tipo:** el mismo texto que acompaña al TAG en la ficha (`Item.servicio`: el título de la ficha o, si no hay, SERVICIO). Va en `<span class="nav-type">`. En escritorio queda oculto a la vista pero lo leen los lectores de pantalla; el tooltip (`.nav-tip`, creado por `script.js` y colgado de `body` para que el `overflow` del sidebar no lo corte) lo copia de ahí.
- **Pillow en la Action:** `site-sync.yml` instala `openpyxl Pillow`. Sin Pillow el menú usa las imágenes completas: funciona, pero pesa. Si se parte de FANALCA, agregar Pillow a esa línea.
- **Celular:** filas de 56 px de alto (miniatura de 40 px), cómodas para el dedo.
- **Verificado en DEXCO** con `playwright-core` (instalado en la carpeta temporal, usando el Chromium de `~/.cache/ms-playwright`). En escritorio a 1280 px, el tooltip aparece al pasar el mouse, queda dentro de la pantalla y se va al salir. En celular táctil a 320, 360 y 390 px: 37/37 tipos visibles, 37/37 miniaturas cargadas y sin desborde. El `--screenshot` de Chromium solo no sirve para esto, porque no puede simular el mouse.

### 6.8 🆕 DEXCO — Cambiar las caricaturas del Excel fuente por fotos o planos

Pedido del usuario: *"cambiar la imagen caricaturizada que hay en los archivos fuentes de Excel del proyecto por fotos del equipo real o en su defecto planos, y guardar el Excel"*. Se hace después de la Parte 6.6, porque usa las mismas fotos.

- **Qué va en cada hoja:**
  - **Con modelo:** la foto de `"foto"` (Parte 6.6).
  - **Sin foto:** una vista del plano, como el isométrico del plano propio del tanque o las vistas del plano del fabricante.
  - **Leyenda:** cada imagen lleva una gris abajo, por ejemplo "Barnes AE 3 50 · foto del fabricante", "Barnes serie AE · foto de la serie" o "Plano NP00044-01M · isométrico".
  - **Sin modelo definido** ("ASCO, Bürkert o equivalente", "Ashcroft o equivalente"): se deja la caricatura. No se pone la foto de un modelo que nadie compró.
  - **Foto real que ya trae el Excel:** no se toca.
- **Dónde:** en el original de `D:` (la versión más nueva) y en la copia de WSL. Antes de escribir:
  - comprobar con `sha1sum` que el original no cambió desde que se leyó;
  - comprobar que no hay un `~$…` en la carpeta (eso indica que está abierto en Excel);
  - respaldar en `Versiones Anteriores/<nombre> (antes fotos AAAAMMDD).xlsm`, que es la costumbre de la carpeta.

  Las copias viejas de WSL van a `respaldos_fichas/`, que queda ignorada por `NP00044*.xlsm` en `.gitignore`.
- **No abrir y guardar con openpyxl.** Recodifica imágenes y descarta lo que no entiende. Se trabaja a nivel ZIP: se cambian solo `xl/media/…`, el `drawingN.xml` de la hoja y sus `.rels`, y el resto se copia byte a byte, con la misma compresión por entrada.
- **Trampa: el SVG.** Las caricaturas son SVG con un PNG de respaldo: dentro del `<a:blip>` hay un `<a:ext uri="{96DAC541-…}"><asvg:svgBlip r:embed="rId4"/></a:ext>`. Excel muestra el SVG, así que cambiar solo el PNG no se nota en Excel (aunque `convert_fichas` sí extrae el PNG nuevo). Hay que quitar ese `a:ext` (y el `a:extLst` si queda vacío), la relación `rId4` y el `.svg`.
- **Proporción:** componer cada imagen con la proporción exacta del recuadro (`a:xfrm/a:ext`, `cx/cy`), sobre fondo blanco y con 900 px de ancho. Así no se deforma ni se mueve nada en la hoja, y no hay que tocar las anclas.
- **Formato:**
  - **Fotos en JPEG.** Cambiar en la relación `imageN.png` por `imageN.jpeg`. Agregar `<Default Extension="jpeg" ContentType="image/jpeg"/>` a `[Content_Types].xml` si no está; el Excel de Instrumentos no lo tenía.
  - **Planos en PNG de 256 colores** (`quantize(256, MEDIANCUT, sin dither)`). Se ven igual y pesan un tercio.
- **Verificar** antes de dar por terminado:
  - `testzip`, y que todos los XML parsean;
  - que toda relación apunta a algo que existe y no queda media huérfana;
  - que `vbaProject.bin` quedó igual;
  - que openpyxl (`keep_vba=True`) abre el libro y todas las celdas son idénticas;
  - una hoja de contacto con lo que saca `convert_fichas_to_template.extract_images` de cada hoja.

  No hay LibreOffice en el WSL para ver la hoja renderizada: lo último lo revisa el usuario en Excel.
- **Ojo con el sitio:** si después se corre `convert_fichas` con estos Excel, la foto del fabricante sale dos veces en la galería: una como `"foto"` y otra como imagen del Excel. Mientras el sitio no se regenere desde las fichas, no pasa nada.

Resultado en DEXCO (2026-12-23), 11 imágenes:

| Excel | Fotos del fabricante | Planos |
|---|---|---|
| Equipos | 100-P-01A/B, 100-P-04/05/06 | 100-TK-01 y 100-TK-04/05 (isométricos propios), 100-PS-01 (Holly), 100-TW-01 (Protón) |
| Instrumentos | 100-FIT-03, 100-LT-010 a 013, 100-LT-014, 100-AIT-03, 100-TT-07/08 | — |

Siguen igual: los mezcladores, 100-P-02B y 100-SD-01, que ya traían foto real, y 100-SV-01 (antes 100-XV-01), 100-HS-01 y 100-PI, que no tienen modelo. Equipos pasó de 1,09 a 1,17 MB e Instrumentos de 1,55 a 0,78 MB.

### 6.9 🆕 DEXCO — Renombrar un TAG ya publicado

En DEXCO la electroválvula pasó de `100-XV-01` a `100-SV-01` (pedido del usuario el 2026-12-23, ya publicada y con su fila en Supabase). El TAG es la clave en todas partes y se compara por texto exacto, así que hay que cambiarlo en cada lugar:

1. **Revisar en Supabase qué cuelga del TAG.** Hay que contar filas en todas las tablas con `tag_id`:
   - `maintenance_records`, `maintenance_manual_schedule`, `maintenance_skips`;
   - `tag_photos`, `tag_resources`;
   - `equipment_tags`.

   En DEXCO solo estaba `equipment_tags`. Si hay registros, también se cambian (ver "Histórico de mantenimientos" en `CLAUDE.md`), con respaldo previo.
2. **Excel de fichas, en `D:` y en la copia de WSL**, a nivel ZIP como en la Parte 6.8, con respaldo en `Versiones Anteriores/… (antes TAG <nuevo> AAAAMMDD).xlsm`. Cambiar:
   - `xl/workbook.xml`: el nombre de la hoja y el área de impresión `'<hoja>'!$A$1:…`;
   - `docProps/app.xml`: el nombre en `TitlesOfParts`, dos veces;
   - `xl/sharedStrings.xml`: la celda "TAG N°";
   - el dibujo, si trae el código escrito. En DEXCO el círculo decía "XV": se cambió el texto en el SVG y, en el PNG de respaldo, se borró esa zona y se escribió con `arialbd.ttf` de `/mnt/c/Windows/Fonts`. **No re-renderizar el SVG con Chromium:** en el WSL no hay Arial y cambia la letra de todo el dibujo.

   Comprobar con `read_workbook` que sale el TAG nuevo sin avisos, y con openpyxl que solo cambió esa celda.
3. **Repo:**
   - `plantilla_sitio.xlsx` y `TAG_RESOURCES.xlsx`: columna A, con openpyxl, comparando contra `git show HEAD:…`;
   - `git mv docs/assets/images/<viejo> docs/assets/images/<nuevo>` y la clave en `manifest.json`;
   - `supabase/datos/<planta>_rutinas.sql`.

   No volver a correr `convert_fichas`: re-extraería las imágenes, y la foto del fabricante saldría repetida (Parte 6.8).
4. **Supabase:** `update public.equipment_tags set tag_id = '<nuevo>' where tag_id = '<viejo>' returning *;` con `supabase db query --linked`, después de comprobar el ref. Confirmar por REST que `maintenance_schedule` ya trae el TAG nuevo.
5. **Sitio:** regenerar con el `SITE_SOURCE_VERSION` aplicado (Parte 10) y luego:
   - `grep -rl <viejo> docs` tiene que quedar vacío;
   - con `http.server`, la ficha nueva tiene que dar 200 y la vieja 404;
   - correr los tests, y después commit y push.
6. **QR:** la URL cambia (`instrumentos/<nuevo>.html`). Un sticker impreso con la URL vieja queda roto: hay que reimprimirlo desde `urls.txt` o el admin.

---

## Parte 7 — Publicar ✅ validado

1. `gh auth status` → DEXCO activa; `git config user.email` → Gmail de DEXCO.
2. `gh repo create <cuenta>/<repo> --public --description "QR fichas técnicas y mantenimientos — <planta>"`.
3. `docs/superpowers/` ya viene en `.gitignore` (no se publica).
4. **`git status` completo** — revisar que no entre nada inesperado (documentos del cliente, `.env`, `.env.test`, claves).
5. Commit + (con confirmación) `git push -u origin master`.
6. Pages: `gh api -X POST repos/<cuenta>/<repo>/pages -f "source[branch]=master" -f "source[path]=/docs"`.
7. Comprobar con la Parte 10.

**🆕 DEXCO:**
- Antes del push: `[ "$(gh api user --jq .login)" = "<cuenta>" ]` (el token activo, no la etiqueta de `gh auth status`) y `git config user.email` = Gmail de la planta.
- **Pausar `site-sync` apenas termine el primer push:** corre cada 15 min y falla mientras no existan la tabla `site_settings` y sus permisos (Parte 8), con un correo de error por corrida. `gh workflow disable site-sync.yml -R <cuenta>/<repo>`: justo después del push responde 404 porque GitHub tarda unos segundos en registrar los workflows; reintentar cada 5 s. Se reactiva en la Parte 8 (`gh workflow enable`).
- El Excel fuente de las fichas (`.xlsm`) y los documentos de mantenimiento quedaron **fuera de git** por decisión del usuario (`.gitignore`): el sitio no los necesita, ya sube `plantilla_sitio.xlsx` y las fotos.

---

## Parte 8 — Supabase ⏳ en curso en FANALCA

### 8.1 Migraciones (las corre el usuario: piden la contraseña de la base)

```bash
chmod +x setup_supabase_planta.sh
./setup_supabase_planta.sh <ref>
```

Pide, en orden: el ref otra vez (confirmación), la **contraseña de la base** (`supabase link`) y `Y` para las 12 migraciones (`db push`).

**En FANALCA el `link` funcionó pero el `db push` no aplicó nada.** Una vez linkeado, Claude puede terminarlo **sin contraseña** (la CLI usa un rol de login temporal):

```bash
supabase migration list --linked          # columna "remote" vacía = no se aplicó
supabase db push --linked --dry-run       # muestra las 12
supabase db push --linked --yes
```

El aviso final *"failed to cache migrations catalog … pgdelta-target-ca.crt"* es de una caché local: **no afecta**. Verificar siempre con la consulta.

**Comprobar** (Claude):

```bash
supabase db query --linked "select
  (select count(*) from information_schema.tables where table_schema='public' and table_type='BASE TABLE' and table_name in ('profiles','maintenance_records','maintenance_attachments','maintenance_comments','maintenance_audit_log','equipment_classes','maintenance_activities','equipment_tags','maintenance_record_activities','maintenance_manual_schedule')) as tablas,
  (select count(*) from information_schema.views where table_schema='public' and table_name in ('author_names','maintenance_schedule','maintenance_agenda')) as vistas,
  (select count(*) from storage.buckets where id='maintenance-attachments') as bucket,
  (select count(*) from auth.users) as usuarios,
  (select count(*) from public.profiles) as perfiles"
```

Esperado: `tablas 10`, `vistas 3`, `bucket 1`. ✅ Validado en FANALCA (2026-11-17).

**🆕 DEXCO — ⚠️ permisos: los proyectos nuevos de Supabase ya no exponen las tablas.** Con todo lo de arriba en verde, el sitio igual fallaba: `curl …/rest/v1/site_settings` con la anon key → `42501 permission denied for table site_settings`. Causa: los proyectos nuevos (DEXCO, creado 2026-12-22) ya no dan permisos por defecto a `anon` / `authenticated` / `service_role` sobre las tablas de `public` (FANALCA sí los tiene). Las migraciones se escribieron con el modelo anterior (todo concedido y RLS como barrera, con `revoke` puntuales), así que quedaron **16 tablas sin SELECT, ni siquiera para `service_role`**: fallaban el sitio, el admin, `site-sync`, la Edge Function `admin-users` y los respaldos.

Arreglo (ya está en el código de DEXCO): migración `20261222120000_permisos_data_api.sql`, que deja los permisos de FANALCA y re-aplica los `revoke`. Es idempotente: en un proyecto viejo no cambia nada. Sale sola con el `db push`. **Comprobar siempre después del push:**

```bash
supabase db query --linked "select
  (select count(*) from pg_class c join pg_namespace n on n.oid=c.relnamespace where n.nspname='public' and c.relkind='r' and not has_table_privilege('anon', c.oid, 'SELECT')) sin_select_anon,
  (select count(*) from pg_class c join pg_namespace n on n.oid=c.relnamespace where n.nspname='public' and c.relkind='r' and not has_table_privilege('service_role', c.oid, 'SELECT')) sin_select_service_role,
  has_table_privilege('anon','public.site_settings','INSERT') anon_inserta_site_settings,
  has_function_privilege('anon','public.create_maintenance_record(jsonb, uuid[])','EXECUTE') anon_ejecuta_create_record"
curl -s "https://<ref>.supabase.co/rest/v1/site_settings?select=id" -H "apikey: <anon>" -H "Authorization: Bearer <anon>"
```

Esperado: `0`, `0`, `false`, `false`, y el `curl` devuelve `[]` o `[{"id":1}]`, no `42501`. Se validó en DEXCO primero dentro de `begin … rollback` (el método de 9.7 paso 3) y luego con `db push`.

**🆕 DEXCO — auto-registro abierto por defecto.** `curl …/auth/v1/settings -H "apikey: <anon>"` → `"disable_signup": false`. Lo cierra el usuario en el panel (Authentication → Sign In / Providers → desactivar *Allow new users to sign up*) **antes** de crear usuarios.

**🆕 DEXCO — `.mcp.json`** con el ref nuevo: `{"mcpServers":{"supabase":{"type":"http","url":"https://mcp.supabase.com/mcp?project_ref=<ref>&features=docs%2Caccount%2Cdatabase%2Cdebugging%2Cdevelopment%2Cfunctions%2Cbranching%2Cfeedback%2Cnotebooks"}}}`. Se commitea (el ref es público).

### 8.2 Resto ⏳

Cerrar auto-registro, crear usuarios + `profiles`, backups: Parte 3.3–3.5 de [INSTRUCTIVO_NUEVO_PROYECTO.md](INSTRUCTIVO_NUEVO_PROYECTO.md). Se documentará aquí cuando se haga en FANALCA.

---

## Parte 9 — Rutinas y módulo administrativo web ⏳ en diseño (FANALCA)

### 9.1 Documentos de mantenimiento del cliente

Pedirlos junto con las fichas. En FANALCA (carpeta del proyecto `INGENIERIA\5. M mant`, copiados a `Assets/Mantenimiento/`):

| Documento | Qué trae | Cómo leerlo |
|---|---|---|
| `…-MP-02-….xls` — Programa de mantenimiento preventivo | Por **tipo de equipo** (bombas sumergibles, sopladores, bombas neumáticas, difusores, tanques, filtro prensa, tablero, tubería…): lista de operaciones con frecuencia `D/S/Q/M/BM/TM/SM/A` (diario … anual; `NA` = por horas según fabricante) | `xlrd` (es `.xls` viejo) |
| `…-MP-03-….docx` — Listado de repuestos | Por tipo de equipo: TAGs, marca/modelo, función y repuestos críticos/importantes/opcionales con cantidades | `unzip -p <docx> word/document.xml` y quitar etiquetas |

El MP-02 trae **más de 4 operaciones por tipo de equipo** (bombas sumergibles: 9; sopladores: 15). Ver 9.3 sobre cómo se agrupan.

### 9.2 Qué hacía la GUI de escritorio (para no perder nada al pasarla a la web)

No hay `.exe`: `windows_launchers/*.bat` arrancan `gui.py` en WSL y abren `localhost:8080` (con acceso directo en el escritorio).

- **Principal:** carpeta destino, logo + enlace, título, color, subir Excel de fichas y `TAG_RESOURCES.xlsx`, "Forzar regeneración", **Generar sitio**, **Ver sitio** (publicar era `git push` aparte).
- **🧰 Mantenimientos** (login): historial por TAG, registrar (horas HMI, actividades, fotos, audio), comentarios; oficina edita/borra.
- **📋 Plan de mantenimiento** (login, oficina): sábana (clases y actividades), equipos (clase + régimen A/B, auto-asignar), agenda (vencidos, programar, reprogramar con motivo, programar en lote).
- **No tenía** gestión de usuarios (se creaban a mano en Supabase).

### 9.3 Decidido en FANALCA (2026-11-17)

- **Roles:** `tecnico` registra eventos de mantenimiento; `oficina` hace lo administrativo y las utilidades futuras. Personas de la planta y de RPCI entran con **usuarios distintos** de cualquiera de los dos roles (no hay un rol aparte para RPCI).
- **Administración online:** lo de `gui.py` pasa al sitio web con login de Supabase, **incluida la gestión completa de usuarios** (crear con el rol elegido, etc.). GitHub Pages no ejecuta Python, así que se reescribe como páginas del sitio que hablan con Supabase; crear usuarios va por una Edge Function (la `service_role` nunca llega al navegador).
- **Rutinas por tipo de equipo:** para cada **tipo de equipo** (bomba sumergible, soplador, bomba neumática, filtro prensa, tanque…) se eligen las **4 o 5 rutinas más importantes** del programa del cliente (MP-02), preferiblemente de **frecuencia mensual o mayor** (M, BM, TM, SM, A o por horas). Lo diario y semanal queda fuera del sistema. Máximo 5 por tipo.
- **Registro siempre desde el celular**, y los registros deben ser **fáciles de encontrar por TAG**.
- **TAGs que comparten ficha (pares A/B) son equipos distintos para mantenimiento:** cada uno tiene sus propios registros y, más adelante, su propio calendario (la titular y la de respaldo no se mantienen igual). La ficha puede ser la misma; el historial no.
- Tipos de equipo **sin rutinas en el MP-02** (en FANALCA: compresor de pistón `100-C-01` y mezclador axial `400-MX-01`): pedirlas al cliente o tomarlas del manual del fabricante; no inventarlas.
- **Calendario/programación:** fuera por ahora; se propondrá después.

### 9.4 Cargar las rutinas ✅ validado en FANALCA

Las rutinas viven en un SQL por planta: [supabase/datos/fanalca_rutinas.sql](supabase/datos/fanalca_rutinas.sql) (8 tipos de equipo, 38 rutinas, 15 TAGs). Para DEXCO:

1. Copiar a `supabase/datos/dexco_rutinas.sql`.
2. Reutilizar los tipos que se repitan (bombas sumergibles, sopladores, neumáticas, tanques… ya tienen sus 5 rutinas) y armar los nuevos desde el programa preventivo de DEXCO (máx. 5, mensual o mayor).
3. Cambiar la lista TAG → tipo al final del archivo (pares A/B con el mismo `group_key`).
4. Aplicar y verificar:

```bash
supabase db query --linked -f supabase/datos/dexco_rutinas.sql
supabase db query --linked "select c.name, count(a.*) rutinas from public.equipment_classes c left join public.maintenance_activities a on a.class_id=c.id group by c.name"
```

`supabase db query -f` **sí** aplicó este archivo completo (varias sentencias dentro de `begin … commit`) con la CLI 2.109.1.

**Equipos sin rutinas en el programa del cliente: no dejarlos vacíos.** Armarlas con práctica estándar del fabricante y decírselo al usuario. En FANALCA: compresor de pistón (filtro de aspiración, correas, aceite, válvula de seguridad + presostato, válvulas del cabezal) y difusor ciclónico chino (burbujeo, presión/caudal, fugas de aire, **sacar la parrilla y limpiarla**, anclajes y estado de difusores). Para difusores ciclónicos no hay manuales públicos útiles: la limpieza de la parrilla y la revisión de incrustaciones son la clave.

Cuando el módulo exista, vendrá en el código clonado y aquí se documentará cómo activarlo para DEXCO.

### 9.6 Administración web — qué hay en producción ✅ (FANALCA, 2026-11-18)

URL `…/admin/`. Lo que reemplaza del escritorio:

| Escritorio (`gui.py`) | Web (`/admin/`) |
|---|---|
| 🧰 Mantenimientos: ver, editar (fecha, tipo, descripción, repuestos, horas, rutinas), borrar | 📋 Registros (filtro por TAG, por mes, cursor) |
| 📋 Plan → Sábana: tipos, rutinas, semanas/horas, horas/día, activar | 🔧 Rutinas (tope 5 activas en pantalla; en la base, fase 2) |
| 📋 Plan → Equipos: tipo y régimen del par A/B | ⚙️ Equipos |
| Exportar sábana | ☰ Más → Descargar (rutinas, equipos, registros 12 meses) en CSV para Excel |
| — (se hacía en el panel de Supabase) | 👥 Usuarios + 🔑 Mi cuenta |

**🌐 Sitio desde el celular** (☰ Más → Sitio): títulos, color, enlace y archivo del logo, Excel de fichas; y en ⚙️ Equipos, los enlaces de Especificaciones / Manual / Mantenimiento por TAG. Se guarda en Supabase (`site_settings`, `tag_resources`, bucket público `site-sources`) y el Action **`site-sync.yml`** (cada 15 min) regenera `docs/` con `site_sync.py` y hace push. La pantalla muestra "⏳ En cola" o "✅ Publicado" comparando `site_settings.version` con `docs/migration_metadata.json`.

Para DEXCO, después de `supabase db push`, **sembrar la fila** (si no, la pantalla dice "Falta la configuración inicial"), con `accent` vacío para no pisar el tema armado a mano:

```sql
insert into public.site_settings (id, site_title, banner_title_full, banner_title_short, logo_href)
values (1, '<site_title>', '<banner_title_full>', '<banner_title_short>', '<web del cliente>')
on conflict (id) do nothing;
```

y generar el sitio una vez con `SITE_SOURCE_VERSION=<version de esa fila en formato REST>` para que el Action no regenere de entrada (ver cómo en la sesión de FANALCA: `curl …/rest/v1/site_settings?select=version`). Verificar con `gh workflow run site-sync.yml` → "Sin cambios".

**🆕 DEXCO — validado así (2026-12-22):** `insert … returning version` → `curl …/rest/v1/site_settings?select=version` (formato REST: `2026-12-22T20:56:49.17816+00:00`, distinto del que muestra `db query`) → `SITE_SOURCE_VERSION="<eso>" python3 excel_migrator.py plantilla_sitio.xlsx docs/` → commit + push → `gh workflow enable site-sync.yml` → `gh workflow run site-sync.yml` → "✅ Sin cambios desde la administración web". El `curl` solo funciona después de la migración de permisos (Parte 8.1).

**🆕 DEXCO — PDF de las fichas más viejos que el Excel.** Antes de copiarlos a `docs/assets/fichas/`, comparar fechas (PDF del 14–16 nov contra Excel del 22–25 nov en DEXCO) y leer el `Entregables_Ingenieria.md` del proyecto, que lista los "re-exportar pendiente". El TAG impreso se lee con `pypdf`, pero que coincida no garantiza que el contenido esté al día: en DEXCO el PDF de 100-MX-01 decía 4 kW / 5.4 HP y el Excel ya decía 5 HP. Se publican solo después de que el usuario re-exporte desde el Excel. Los nombres de los PDF (`NP000xx Ficha Tecnica <hoja>.pdf`) coinciden con el nombre de la hoja: se reparten por TAG con el `sheet_tags` que devuelve `read_workbook()`.

**Fuera a propósito:** la agenda completa (calendario). La programación sí existe desde la ficha (📅 Programar visita, 9.7). `gui.py` queda solo como respaldo.

**Acceso (requisito del usuario):** el sitio público de las fichas lleva un **ícono ⚙️ en el banner** (a la derecha de la 🔍) que abre `/admin/`, además del ítem "⚙️ Administración" en el menú ☰. Verificado sin desborde a 360 px.

**Lo que la web hace y la GUI no hacía (validado en FANALCA 2026-11-18):**

| Función | Dónde |
|---|---|
| Resultado de cada publicación: ✅ / ⏳ / ❌ con TAG publicados, avisos (hojas ignoradas, logos descartados) y el registro completo | 🌐 Sitio, arriba (`docs/publish_status.json`, lo escribe `site_sync.py`) |
| **Vista previa del Excel** antes de subirlo: TAG nuevos, los que quedan sin ficha (avisa si tienen registros), sin categoría, hojas ignoradas | 🌐 Sitio → Excel de fichas |
| **Códigos QR** a tamaño real con línea de corte, en los formatos físicos de RPCI: **T-Card** 9,1 × 6,0 cm (para colgar; antes 8,6 × 5,5, el usuario pidió +0,5 cm por lado con todo escalado parejo para no deformar el QR), **Mega T-Card** 18,2 × 12 cm (el doble) (adhesivo para tanques y equipos grandes) y **Key-holder Tag** 5 × 3 cm (instrumentos pequeños). QR con corrección alta (H) y **logo del cliente al centro**; en T-Card y Mega, **logo de RPCI a la derecha del QR**, TAG y servicio. Mismo diseño que `~/createQRSuperRectangles` (TCard 5,5 × 8,6 cm). **Orificio para amarra plástica** arriba en todos los formatos (círculo + cruz de centro), mismo tamaño físico: 4,5 mm en T-Card y Mega, 3,5 mm en Key-holder; **centrado arriba** para que la tarjeta cuelgue derecha (pedido del usuario); el QR arranca debajo de una franja libre (QR de 5,1 cm en la T-Card). **Selección:** casilla por etiqueta y casilla general (marca/desmarca todo lo del filtro, queda a medias si hay mezcla); solo se imprimen las marcadas — p. ej. reimprimir un único TAG de EQUIPOS | ☰ Más → 📱 Códigos QR |
| **🪄 Auto-asignar** el tipo de equipo a los TAG sin tipo (letra del TAG + palabras clave de `sabana_base.xlsx`) | ⚙️ Equipos |
| **📷 Fotos del equipo** desde la cámara del celular (se comprimen a 1600 px; salen primero en la ficha) | ⚙️ Equipos → tocar el TAG |
| Enlaces de documentos **en bloque** (subir `TAG_RESOURCES.xlsx`; los editados uno a uno ganan) | 🌐 Sitio |
| **📥 Importar rutinas base** de la biblioteca (no pisa lo existente, respeta el tope de 5) | 🔧 Rutinas |

**⚠️ Documentos de cada ficha (se escapó en FANALCA, no repetir).** Cada ficha debe tener sus botones "Ficha técnica (PDF)", "Manual" y "Mantenimiento". **No salen solos**: hay que cargar los enlaces. Pasos en DEXCO, apenas se genere el sitio:

1. **Ficha técnica (PDF):** los PDF que vienen junto al Excel (en FANALCA `FANPH2-…-PD-03xx.pdf`). Leer el TAG de cada PDF (`pypdf`, primera página), copiarlos a `docs/assets/fichas/<TAG>.pdf` (los pares A/B comparten PDF) y cargar `tag_resources.specifications` con la URL pública.
2. **Manual del fabricante:** buscar el oficial por marca y modelo (columna MARCA / MODELO de la ficha). **Solo enlaces verificados** (`curl` → `200 application/pdf`) y de la versión correcta (material, serie). En FANALCA solo se encontraron los de Wilden P1 y P.025 plásticas (Axflow); el resto lo sube el usuario desde ⚙️ Equipos → **📎 Subir PDF**.
3. Al cargar enlaces en la base, el Action `site-sync` regenera solo. Después: `git pull` antes de generar en local, porque el bot sube `TAG_RESOURCES.xlsx` y `docs/`.

Validado de punta a punta en FANALCA (2026-11-18): cambio en la base → Action → push del bot → Pages → botones en la ficha publicada.

**🆕 DEXCO — Ficha técnica del fabricante por marca / modelo (ya está en el código de DEXCO).** El usuario pidió el botón con el PDF del fabricante, buscado en la carpeta `FICHAS TÉC Y CAT` del proyecto (organizada por fabricante, no por TAG) y emparejado por **marca y modelo**.

- **Dónde vive:** `fichas_fabricante.json` en la raíz: clave = texto exacto de la columna `MARCA / MODELO` de la ficha (no distingue mayúsculas ni espacios), valor = ruta del PDF en `docs/assets/fabricante/`, o `{archivo, etiqueta, foto}` (la foto real del producto encabeza la galería, Parte 6.6). Las claves que empiezan con `_` son notas. Un modelo cubre todos sus TAGs (pares A/B incluidos).
- **Botón:** "📄 Ficha técnica del fabricante ↗". Si la plantilla trae su propio enlace en la columna "Ficha Técnica", ese gana. El generador avisa si falta un PDF o si un modelo ya no aparece en ninguna ficha (la ficha cambió de texto). El test `test_mapa_real_…` comprueba el mapa contra la plantilla.
- **Por qué no la columna de la plantilla ni Supabase:** la columna se vacía cada vez que se convierte un Excel nuevo (también cuando lo hace `site-sync`). Los PDF se sirven desde Pages, no desde Storage, así no gastan los límites del plan gratuito de Supabase (1 GB de archivos y su tráfico).
- **Imágenes extra:** los archivos `extra-*` de `docs/assets/images/<TAG>/` (p. ej. el plano del fabricante en PNG) se agregan al final de la galería en cada generación (orden completo: celular → foto del fabricante → Excel → `extra-*`, Parte 6.6). `convert_fichas` no los borra ni los lista en `manifest.json`. Un PDF de plano se pasa a PNG con `pymupdf` (≈2000 px) y se recortan los márgenes blancos.
- **Antes de publicar cada PDF (no saltarse ninguno):**
  1. Abrirlo y confirmar que el **modelo impreso** es el de la ficha, con fases, voltaje y potencia. El nombre del archivo miente: en DEXCO "Barnes AE 2 30 (Trifasica).pdf" era la versión monofásica AE 2 30-1. El "Micropilot FMR20" era el modelo viejo de 26 GHz, no el FMR20B.
  2. Buscar precios (`precio`, `US$`, `USD`, `€`, `$` seguido de número). Las impresiones de la página de E+H traen precio; no se publican.
  3. Buscar avisos de propiedad intelectual ("may not be copied", "third party", "confidential"). Alfa Laval los trae en todo. Se publicó en DEXCO solo porque el usuario lo decidió expresamente. Decirle al usuario antes, no decidir solo.
  4. Si hay dos versiones (planos o especificaciones), cruzarlas con la **proforma o cotización final** en `COMPRAS/` (solo leerla, tiene precios) y con la ficha. Si no coinciden, preguntar. En DEXCO el plano Holly del 13-nov coincidía con la ficha y la proforma del 24-nov, y el de la OC-03843 no.
  5. No publicar nada que no sea del equipo: en la carpeta había un comprobante de pago, listas de precios, licencias, ISO, `.dwg`/`.stp` y una subcarpeta "Borrar".
  6. Las fotos de la carpeta `FOTOS/` del proyecto suelen ser de la planta **existente** (equipos viejos), no del equipo nuevo. Las fotos reales se toman con el celular desde el admin cuando llega el equipo.
- **Sin marca/modelo o "o equivalente"** (manómetros, paro de emergencia, electroválvula): sin botón hasta que se defina el equipo comprado.

**🆕 DEXCO — Fichas que faltan: búscalas y publícalas (Claude, sin que lo pidan).** En DEXCO el usuario tuvo que pedirlo; desde la próxima planta es parte del montaje.

1. **Listar los TAGs sin ficha** después de generar:
   ```bash
   python3 -c "import json; m=json.load(open('docs/migration_metadata.json')); print([t['tag'] for t in m['tags'] if not t['ficha_tecnica_url']])"
   ```
   Para cada uno, leer todas sus propiedades (no solo MARCA / MODELO): en DEXCO el analizador de pH no tenía marca/modelo, pero su ficha decía "TRANSMISOR: Endress+Hauser Liquiline CM442".
2. **Buscar en este orden:**
   - La carpeta de fichas y catálogos del proyecto.
   - El resto del proyecto: `INGENIERIA/1. Dibujo/Planos`, `DOC COMPLEMENTARIOS` y `COMPRAS`. Lo de COMPRAS solo se lee, porque trae precios. Ahí estaban el plano de conjunto de la torre Protón y los planos de los tanques.
   - La web, **solo en el sitio oficial del fabricante**: nada de distribuidores, Scribd ni manualslib si existe el oficial.
     - Endress+Hauser publica su "Información técnica" (TI) en `bdih-download.endress.com`. Buscar por código de documento ("TI01796FES"…) y preferir la versión en español (`…ES_…`) y la edición más reciente.
     - Códigos usados en DEXCO: FMR20B = TI01796F, TMR31 = TI00123R, CM442 = TI00444C, Promag P 300 y Cerabar PMC51B también tienen TI.
3. **Descargar** con `curl -sSL` a una carpeta temporal nueva. Exigir `200 application/pdf` y que el archivo empiece con `%PDF`. Después revisarlo como en los pasos de arriba: modelo impreso, precios y avisos.
4. **Publicarlo copiado en `docs/assets/fabricante/`, no enlazado al sitio del fabricante.** Los enlaces externos cambian y se rompen, y el QR tiene que funcionar años. Anotar en una clave `_nota_web` de `fichas_fabricante.json` de dónde salió cada PDF, con código y edición.
5. **Clave en `fichas_fabricante.json`:**
   - por MARCA / MODELO, si la ficha la trae;
   - por **TAG exacto** (`"100-AIT-03": …`), si la ficha no trae marca/modelo o el documento es propio de ese equipo. Por TAG gana sobre por modelo.
   - Si el documento no es una ficha técnica, se le pone etiqueta: `{"archivo": "assets/planos/….pdf", "etiqueta": "Plano del tanque"}`.
   - Si el PDF trae una foto real del producto, se agrega `"foto"` en la misma entrada (Parte 6.6).
6. **Equipos a medida** (tanques PRFV, cajas, estructuras): no tienen ficha en la web. Usar los **planos propios aprobados para construcción**, en la última versión. Nunca uno que diga "PRELIMINAR" ni uno "para cotización". Van en `docs/assets/planos/` con etiqueta "Plano del tanque". Preguntar antes de publicarlos, porque son propiedad de RPCI. En DEXCO el usuario dijo que sí.
7. **Avisos de propiedad intelectual** (Alfa Laval, Protón): preguntar con `AskUserQuestion` y dejar la decisión en una clave `_nota_…`. En DEXCO el usuario publicó los dos.
8. **Quedan sin botón**, y se dice en el informe final con el motivo:
   - Los "o equivalente": hasta que la ficha diga el modelo comprado.
   - Los equipos sin ningún documento publicable: en DEXCO, los mezcladores Holly, de los que solo existe la proforma con precios.
9. **Informe final:** tabla TAG → documento → foto → fuente, más la lista de los que quedaron sin botón y por qué.

Resultado en DEXCO (2026-12-22): 24 de 37 TAGs con documento. El sitio sirve unos 30 MB de PDF desde Pages y nada desde Supabase.

**Logo para QR:** el del banner suele ser blanco y no se ve sobre el QR. Va aparte, a color sobre fondo blanco, en `docs/assets/logos/LogoQR.png` (🌐 Sitio → "Logo para los QR"; migración `20261118160000_qr_logo.sql`). En FANALCA es `LogoCliente_azul.png`. Si falta, usa `LogoCliente.png`.

**`sabana_base.xlsx` ahora trae los 8 tipos de equipo de FANALCA** (bombas sumergibles, neumáticas, sopladores, compresor, filtro prensa, reactor MBBR, tanques, difusor ciclónico) con sus 38 rutinas, letras de TAG y palabras clave, más la centrífuga horizontal de ejemplo. **En DEXCO:** después de subir el Excel de fichas, 🔧 Rutinas → 📥 Importar rutinas base y ⚙️ Equipos → 🪄 Auto-asignar; revisar lo que no coincida. Migraciones de esta parte: `20261118140000_site_settings.sql`, `20261118150000_site_photos_resources.sql`.

**Para DEXCO:** todo viene en el código. Pasos: `supabase db push --linked` + `supabase functions deploy admin-users --project-ref <ref> --use-api` + regenerar el sitio + push. Prueba desde el celular: entrar como oficina, crear un técnico, entrar con él (ve solo Resumen, Mis registros, Mi cuenta), desactivarlo.

### 9.7 Registro inteligente: urgencia, rutinas incluidas, visitas y "no se pudo" ✅ (FANALCA, 2026-11-19)

Pedido del usuario después de revisar cómo se registra. Migración `20261119120000_visitas_incluidas_no_realizadas.sql` (aditiva) + datos `supabase/datos/fanalca_rutinas_incluidas.sql`. **En DEXCO viene en el código:** solo hace falta el `db push` y armar las inclusiones de sus rutinas (paso 4).

| Mejora | Qué ve el usuario (celular) | Cómo funciona |
|---|---|---|
| **1. Rutinas por urgencia al registrar** | En el formulario: arriba "Para hacer ahora · aprovechá la visita" (🔴 vencidas y 🟠 las que vencen en ≤14 días) con botón "✔ Marcar estas N"; luego "Nunca registradas"; "Al día" plegado. **No se marcan solas**: el técnico confirma lo que hizo | `MaintAgenda.groupActivities` / `urgencyText` en `maintenance_agenda.js` (lee `maintenance_agenda`; si hay manual, manda la manual) |
| **2. Programar visita** (oficina) | Ficha → Programados → "📅 Programar visita (varias rutinas)": fecha + casillas (vencidas/próximas premarcadas) + nota, **obligatoria si hay vencidas** | `rpc('schedule_visit', {p_tag, p_activity_ids, p_date, p_note})`: llama `schedule_manual(…, p_replace = true)` por rutina, todo o nada |
| **3. Rutinas que incluyen otras** | Al marcar la mayor, las incluidas se marcan solas con "✓ Incluida en «…»". En el admin, 🔧 Rutinas → tocar la rutina → "Al hacerla también quedan hechas"; la lista muestra "· incluye N" | Tabla `maintenance_activity_includes` (mismo tipo de equipo, lo valida un trigger). `create_maintenance_record` **expande en el servidor** (transitivo, solo activas): aunque otro cliente mande solo la mayor, las menores quedan registradas y su reloj se reinicia |
| **4. "🚫 No se pudo"** (técnico u oficina) | En cada fila de Programados: motivos rápidos (sin repuesto, equipo en operación, sin acceso, sin personal) o texto libre. La fila muestra "🚫 No se pudo el dd/mm: motivo". El admin → Resumen lista las de los últimos 30 días | Tabla `maintenance_skips` (lectura pública, alta de miembros activos con `created_by = auth.uid()`, borra oficina). **No reinicia el reloj**: la rutina sigue vencida |

**Inclusiones cargadas en FANALCA (criterio: solo si hacer la mayor obliga a hacer la menor):**
- Difusor: anclajes/estado (anual) ⊃ sacar y lavar parrilla (semestral) ⊃ burbujeo (mensual) + fugas (trimestral).
- Bomba centrífuga sumergible: cambio de rodamientos ⊃ sello mecánico ⊃ limpieza general.
- Bomba neumática: diafragmas y O-ring ⊃ cheques.
- Reactor MBBR: lavado general ⊃ inspección estructural + limpieza del compartimiento S-L.
- Compresor: revisión de válvulas y culata (anual) ⊃ limpieza del filtro de aspiración.
- Sopladores, filtro prensa y tanques: ninguna.

**Pasos en DEXCO:**
1. `supabase db push --linked --dry-run` → debe listar solo lo nuevo → `supabase db push --linked --yes`.
2. Copiar `fanalca_rutinas_incluidas.sql` a `dexco_rutinas_incluidas.sql`. Los nombres de tipo y rutina deben coincidir con los de DEXCO (usa `like`). Aplicar con `supabase db query --linked -f …` y listar las parejas para revisarlas con el usuario.
3. Probar en la nube **sin dejar rastro**: un solo archivo SQL con `begin;`, `set_config('request.jwt.claims', …sub de un oficina…)`, `set local role authenticated;`, las llamadas guardadas en `temp table`, **un único `select` final** que junte todo (`db query` solo muestra el último resultado) y `rollback;`. Después confirmar con un conteo que no quedó nada. Así se validó en FANALCA: 3 rutinas hechas al registrar la parrilla, una visita de 2 rutinas y un "no se pudo".
4. **Revisar cómo se ve en celular ANTES de publicar** (el usuario lo exige: "todo lindo en móvil"). Las pantallas con sesión no salen en una captura normal. Se arma una copia de `docs/` en el scratchpad con un `mock.js` cargado justo después de `supabase.js`, que envuelve `createClient`: `auth.getSession` devuelve una sesión falsa y `from('profiles')` devuelve el rol pedido por `?role=` (con `maybeSingle` → objeto). Todo lo demás lee la base real (es pública), y las escrituras las rechaza RLS. `?demo=form|visit|skip` hace los clics. Capturas con Chromium headless a 360 y 390 px (`--window-size=360,1500 --virtual-time-budget=20000 --screenshot`). Lo que se corrigió así en FANALCA: botones de cada rutina en filas parejas (≥44 px), sin borde doble en el fieldset, aviso "Incluida en" con el nombre corto, incluidas en verde y no grises (no usar `disabled`: se bloquean con `preventDefault`), motivo rápido resaltado y el campo "Cada cuántas semanas" del admin que aparecía aunque estuviera `hidden` (`.adm-field[hidden]{display:none}`).
5. En el celular: registrar en un equipo con una rutina mayor y ver que las incluidas salgan marcadas; programar una visita desde la ficha (oficina); marcar "🚫 No se pudo" y verlo en Resumen.

### 9.5 Administración web por perfiles — plan (FANALCA, 2026-11-18)

- **El usuario administra solo desde el celular.** Nada administrativo puede depender de `gui.py`; la GUI de escritorio queda solo para generar el sitio desde el Excel.
- **URL dedicada:** `https://<cuenta>.github.io/<repo>/admin/` (ítem "⚙️ Administración" al final del menú ☰). Login con usuario y contraseña de Supabase.
- **Pantallas según perfil** (barra inferior, máx. 5):
  - `oficina`: 🏠 Resumen · 📋 Registros · 🔧 Rutinas · ⚙️ Equipos · ☰ Más (👥 Usuarios, 🔑 Mi cuenta).
  - `tecnico`: 🏠 Resumen · 📋 Mis registros · 🔑 Mi cuenta.
- **Pensado para 1 millón de registros:** "última vez" por TAG × rutina en tabla (`maintenance_last_done`), índices por TAG + fecha, paginación por cursor, búsqueda con filtros (TAG, rutina, fechas, texto, autor, con fotos) en vista emergente con chips.
- **Próximo mantenimiento por rutina** en la ficha (una línea + vista emergente), franja de vencidos en el inicio y punto de color por TAG.
- Diseño: [specs/2026-11-17-administracion-web-design.md](specs/2026-11-17-administracion-web-design.md). Planes: [plans/2026-11-18-administracion-web.md](plans/2026-11-18-administracion-web.md) (maestro), [plans/2026-11-17-fase1-usuarios.md](plans/2026-11-17-fase1-usuarios.md), [plans/2026-11-18-proximos-y-busqueda.md](plans/2026-11-18-proximos-y-busqueda.md).
- **Para DEXCO, cuando esté terminado:** `supabase db push --linked` (migraciones nuevas) + `supabase functions deploy admin-users --project-ref <ref> --use-api` + regenerar el sitio. La prueba de aceptación se hace **desde el celular** (Task A8 del plan maestro). Esta sección se completa con lo aprendido al terminar FANALCA.

---

## Parte 10 — Cada vez que se actualiza el sitio

Pages publica solo con cada push (Action **"pages build and deployment"**, ~30 s). No activar `.github/workflows/main.yml.disabled` (resto incompleto de D'Vida). Después del push, **un** comando en segundo plano:

```bash
gh run watch -R <cuenta>/<repo> $(gh run list -R <cuenta>/<repo> -L1 --json databaseId -q '.[0].databaseId') --exit-status >/dev/null 2>&1 \
  && echo "✅ Pages publicado" || echo "❌ Pages falló"
```

Reportar solo esa línea. Si falla: `gh run view <id> --log-failed`.

### 🆕 DEXCO — Regenerar en local sin pisar a `site-sync`

`site-sync` (cada 15 min) compara `site_settings.version` de Supabase con `source_version` de `docs/migration_metadata.json` y regenera si cambió (fotos o enlaces subidos desde el celular). Al generar en local:

1. `git fetch` y comprobar que el remoto no tiene commits nuevos: `git rev-list --count master..origin/master` debe dar 0. Si no, `git pull --rebase` primero.
2. Leer la versión de Supabase con la anon key, en el mismo formato que usa la Action:
   ```bash
   python3 - <<'EOF'
   import json, urllib.request
   c = json.load(open("site_config.json"))["supabase"]
   r = urllib.request.Request(f'{c["url"]}/rest/v1/site_settings?id=eq.1&select=version',
                              headers={"apikey": c["anon_key"], "Authorization": "Bearer " + c["anon_key"]})
   print("remoto:", json.load(urllib.request.urlopen(r, timeout=20))[0]["version"])
   print("local: ", json.load(open("docs/migration_metadata.json"))["source_version"])
   EOF
   ```
3. Si coinciden: `SITE_SOURCE_VERSION='<esa versión>' python3 excel_migrator.py plantilla_sitio.xlsx docs`. Si no coinciden, hay un cambio sin aplicar: dejar que la Action lo aplique (o correr `site-sync` a mano con `gh workflow run site-sync.yml`) y hacer `git pull` antes.
4. **Nunca** poner una versión más nueva que la aplicada: la Action creería que ya está aplicada y se saltaría el cambio. En `psql`, `version::text` sale en otro formato (`2026-12-22 21:34:10.452505+00`); usar `to_json(version)#>>'{}'` o la consulta REST de arriba.

### Supabase despierto (Action `supabase-keepalive.yml`) ✅ validado en FANALCA

El plan gratis de Supabase **pausa el proyecto tras 7 días sin actividad**. `.github/workflows/supabase-keepalive.yml` (viene en el código clonado) hace una consulta real a la base **cada 2 días** leyendo URL y anon key de `site_config.json`: en DEXCO no hay que configurar nada, solo que `site_config.json` tenga el Supabase de DEXCO. Verificar después del primer push:

```bash
gh workflow run supabase-keepalive.yml -R <cuenta>/<repo>
gh run watch -R <cuenta>/<repo> $(gh run list -R <cuenta>/<repo> -w supabase-keepalive.yml -L1 --json databaseId -q '.[0].databaseId') --exit-status
```

GitHub **desactiva los Actions programados si el repo pasa 60 días sin commits**. Lo cubre `.github/workflows/repo-keepalive.yml` (también viene en el código): el día 1 de cada mes, si el último commit tiene 30 días o más, hace un commit mínimo en `.github/keepalive.txt`; si hubo cambios, no hace nada. Requiere que la cuenta de `gh` tenga el scope `workflow` (la de FANALCA lo tenía) para poder subir los `.yml`. Si aun así Supabase se pausó: panel de Supabase → *Restore project*.

---

## Parte 10b — Respaldo semanal de Supabase ✅ validado en FANALCA (2026-11-19, JSON + volcado PostgreSQL)

El plan gratis de Supabase **no tiene respaldos restaurables**. La plantilla está en [`respaldos/`](respaldos/): workflow `respaldo.yml`, scripts `respaldar_tablas.py` (todas las tablas en JSON + usuarios, solo con la service_role) y `respaldar_archivos.py` y [`RESTAURAR.md`](respaldos/RESTAURAR.md).

- Va en un **repo privado aparte** (`<cuenta>/<planta>-respaldos`), nunca en el repo del sitio (es público).
- Cada domingo: base comprimida (`public` + usuarios de `auth` + metadatos de storage) como **Release** `base-AAAA-MM-DD`; se guardan las **últimas 12** y las viejas se borran (libera espacio de verdad). Archivos (fotos, audios, PDF): solo los **nuevos** en un `.zip` por semana (`archivos-AAAA-MM-DD`), cada uno una sola vez; el historial de git solo guarda `manifiesto.json`. **No colma el espacio de GitHub.**
- Si falla, GitHub manda correo al dueño del repo.

Montaje (Claude crea el repo, sube los archivos y la variable `SUPABASE_URL`; **los dos secretos los pone el usuario**, Claude no maneja claves):

```bash
gh repo create <cuenta>/<planta>-respaldos --private
# copiar respaldos/respaldo.yml → .github/workflows/, respaldar_archivos.py, RESTAURAR.md, manifiesto.json = {}
gh variable set SUPABASE_URL -R <cuenta>/<planta>-respaldos --body "https://<ref>.supabase.co"
# USUARIO:
gh secret set SUPABASE_SERVICE_ROLE_KEY -R <cuenta>/<planta>-respaldos   # pegar la service_role (Project Settings → API)
gh secret set SUPABASE_DB_URL -R <cuenta>/<planta>-respaldos             # OPCIONAL: cadena "Session pooler" con contraseña → suma volcado pg_dump
gh workflow run respaldo.yml -R <cuenta>/<planta>-respaldos               # primera corrida
```

**`SUPABASE_DB_URL` — errores reales en FANALCA (tomó 6 intentos):**

| Síntoma en el log | Causa | Arreglo |
|---|---|---|
| El secreto aparece en el repo del **sitio** | `gh secret set` sin `-R` o con el repo equivocado | Siempre `-R <cuenta>/<planta>-respaldos`; borrar el del sitio (`gh secret delete … -R <cuenta>/<repo-sitio>`, lo hace el usuario) |
| `password authentication failed for user "postgres"` | Contraseña vieja/mal copiada (Supabase muestra "postgres" aunque el usuario sea `postgres.<ref>`) | Panel → Project Settings → Database → **Reset database password**, solo letras y números; esperar 2–3 min |
| `connection … on socket "/var/run/postgresql/…"` / aviso "no empieza con postgresql://" | Se pegó solo la contraseña o la URL `https://…` | Pegar la cadena **completa en una línea**: `postgresql://postgres.<ref>:<contraseña>@aws-1-<región>.pooler.supabase.com:5432/postgres`, **sin corchetes ni comillas** |

Para no pasar por esto: armar la cadena en una nota, revisarla contra el formato de arriba y recién ahí `gh secret set`. El workflow limpia espacios/comillas y, si el volcado falla, igual publica el JSON y termina en rojo (correo).

## Parte 11 — QR y cierre

### 11.1 Arranque de uso (lección de FANALCA, revisado 2026-12-22)

Un mes después de publicado, FANALCA tenía todo funcionando pero **sin uso**: 2 usuarios (ambos oficina, ningún técnico), 1 solo registro, y las 67 rutinas en "sin registro". Con todo en "sin registro" el plan no calcula vencimientos: nunca sale nada en rojo ni "Para hacer ahora". Antes de dar el proyecto por entregado:

1. **Técnicos creados** (al menos uno) y con el sitio probado en **su** celular.
2. **Línea base cargada:** por cada equipo, un registro `preventivo` con la fecha aproximada del último mantenimiento (dato 10), descripción "Línea base (fecha aproximada)" y las rutinas que se hicieron en esa ocasión. Desde el celular es un registro por equipo; si el usuario pasa una tabla `TAG | rutina | fecha`, Claude la carga de una vez con `rpc create_maintenance_record` como un usuario oficina (`set_config('request.jwt.claims', …)` + `set local role authenticated`), primero dentro de `begin … rollback` para comprobar, luego con `commit`.
3. **Régimen de los pares A/B** revisado (dato 9).
4. **Ortografía de las fichas revisada** antes de imprimir QR: en FANALCA se colaron "NTP" (era NPT), "ENTRDA", "camara" y un SERVICIO equivocado ("FILTRO PRENSA · HARO" en una bomba dosificadora). Claude lista las palabras raras de `plantilla_sitio.xlsx` y el usuario decide; la corrección se hace en el `.xlsm`/`.xlsx` a nivel de zip (`xl/sharedStrings.xml`) para no perder imágenes ni macros.
5. **Enlaces de documentos:** en FANALCA, 15/15 especificaciones pero solo 2/15 manuales y 0/15 documentos de mantenimiento. Pedir los manuales al cliente desde el principio.

### 11.2 Cierre

- Generar los QR desde `docs/urls.txt` **solo con el sitio completo** (Supabase y usuarios funcionando).
- Adaptar `CLAUDE.md` a DEXCO (remote, URL, Supabase ref, Excel de origen, estado de archivos).
- Guardar en la memoria de Claude las cuentas de DEXCO.

---

## Seguridad

- En FANALCA la contraseña de Supabase estaba en `QR/Datos.txt` dentro de la carpeta compartida. **No repetirlo:** gestor de contraseñas.
- La `anon` key sí es pública (va en el sitio); la protege RLS.

## Problemas encontrados en FANALCA

| Síntoma | Causa | Solución |
|---|---|---|
| Un par A/B sale como un solo TAG | Hoja con `A-B` (guion) | Ya soportado |
| "Forzar regeneración" toma la sábana como fichas | Detección solo `*.xlsx`, sin excluir `sabana_base.xlsx` | Arreglado (`list_fichas_candidates`) |
| `pytest` no existe | Falta `requirements-dev.txt` | Parte 1 |
| `test_feed_page_embeds_tag_index`: `15 == 42` | Número fijo de D'Vida | Arreglado (lee `migration_metadata.json`) |
| Supabase MCP: "You do not have permission" | Conector en otra cuenta | CLI, o `.mcp.json` del proyecto (Parte 1) |
| `rm` bloqueado: "Dangerous rm operation" | Glob relativo después de `cd` | Rutas absolutas |
| `python3 -I` no encuentra `PIL` | `-I` ignora `~/.local` | Usar `python3 -P` (y correr fuera de carpetas con archivos descargados) |
| Fondo del sitio ilegible con color oscuro | `derive_palette` aclara +0.45 desde un color muy oscuro | Tema a mano (Parte 6.2) |
| Commits firmados con el correo personal | `user.email` global | `git config user.email` local (Parte 3.1) |
| Documentos del cliente subidos sin querer | `git add -A` sin revisar | Mirar `git status` completo antes de cada commit |
| Las fichas pierden los botones de documentos tras regenerar en local | El Action no guardaba `TAG_RESOURCES.xlsx` (un `git add` con varios archivos fallaba si faltaba uno) | Arreglado en `site-sync.yml` (agrega archivo por archivo). Antes de regenerar en local: `git pull`; si falta `TAG_RESOURCES.xlsx`, rearmarlo desde la base con `site_sync.write_resources_xlsx(site_sync.merge_resources({}, filas_de_tag_resources), …)` |

## Problemas encontrados en DEXCO

Montaje del 2026-12-22. El detalle está en cada parte, marcado 🆕 DEXCO.

| Síntoma | Causa | Solución |
|---|---|---|
| `permission denied for table site_settings` (42501) con la anon key; el sitio, el admin, `site-sync`, `admin-users` y los respaldos fallan | Los proyectos nuevos de Supabase no dan permisos por defecto en `public`; las migraciones los daban por sentados | Migración `20261222120000_permisos_data_api.sql` (en el código de DEXCO) + consulta de comprobación (Parte 8.1) |
| Una hoja da 1 TAG y eran 6 (`100-P-04-05-06`), 8 (`100-PI`) o 4 (`100-LT-010 a 013`) | El convertidor leía solo el nombre de la hoja | Los TAGs salen de la celda "TAG N°" (Parte 5.4) |
| La hoja dice `100-XV-01` y la celda `100-SV-001` | Error en la ficha (el respaldo `…_20261125_antes_retag.xlsm` decía `100-XV-01` en las dos) | Aviso ⚠️ del convertidor. El usuario decidió primero `100-XV-01` y, el 2026-12-23, **`100-SV-01`**: se renombró en todo (Parte 6.9) |
| El Excel de `D:` cambió solo minutos después de guardarlo (`[trash]/000N.dat`, `customXml` con otra `contentTypeVersion`, hora redondeada a segundos) | "Proyectos - General" es una biblioteca de SharePoint sincronizada: al subir el archivo le reescribe los metadatos | Es normal: celdas, hojas, imágenes y macros no cambian. Comparar por contenido (celdas e imágenes), no por `sha1` |
| Sobrescribí en `D:` un guardado de Excel hecho 30 s antes (alguien renombró la hoja mientras yo trabajaba) | La comprobación "sin cambios" iba en una cadena `cmp … && echo`: con `set -e`, un fallo dentro de `&&` no corta el script | Comprobar con `cmp … \|\| exit 1`, y justo antes de escribir. Los archivos en la nube no dejan `~$…`: mirar también `tasklist.exe /FI "IMAGENAME eq EXCEL.EXE"`. Se salvó porque el respaldo se hace antes de escribir |
| Cambié la imagen PNG dentro del Excel y Excel sigue mostrando la caricatura | La caricatura es SVG con un PNG de respaldo (`<asvg:svgBlip>`); Excel muestra el SVG | Quitar el svgBlip, su relación y el `.svg` (Parte 6.8) |
| Las fichas vienen en dos Excel (Equipos e Instrumentos) | El sistema asumía uno | `convert_fichas_to_template.py A.xlsm B.xlsm`. Pendiente: la subida desde el celular |
| Las T-Card y el admin muestran el mismo texto en todos los equipos | SERVICIO igual en todas las fichas | El título de la ficha se usa como "servicio" (`Item.servicio`) |
| Columnas sueltas "TAMIZ ESTÁTICO TIPO J: -" en las fichas del sitio | El título de la ficha se tomaba como propiedad | Título = texto de la fila de la revisión (Parte 5.4) |
| Decantador centrífugo en TANQUES | `SD` mapeado a TANQUES (venía de D'Vida) | `SD` → EQUIPOS; también `TW`, `XV`, `TT`, `PI`, `HS` |
| Fotos que no se extraen en un Excel guardado por otra herramienta | Rutas absolutas (`/xl/...`) en las relaciones del zip | `_resolve_target` las resuelve desde la raíz (con test) |
| Cuenta de GitHub creada con otro nombre (`dexcor-rpci`) | Error al crearla | `gh api user --jq .login` antes del repo; renombrar en GitHub (Parte 0) |
| `supabase projects list` muestra la otra planta | Una sola sesión del CLI por laptop | `supabase login` con la cuenta de la planta; comprobar el ref antes de cada comando (Parte 1) |
| `link` / `db push` con el lanzador suelto | `~/.local/bin/supabase` va antes en el PATH | `PATH="$HOME/.local/share/supabase:$PATH"` (Parte 1) |
| `site-sync` falla cada 15 min después del primer push | No existen `site_settings` ni sus permisos todavía | Pausar el workflow tras el push y reactivarlo en la Parte 8 (Parte 7) |
| `gh workflow disable` → 404 justo después del push | GitHub tarda en registrar los workflows | Reintentar cada 5 s |
| `curl` → 403 en la web del cliente | Akamai bloquea clientes que no parecen navegador | Encabezados de navegador + `Referer` (Parte 6.1) |
| Logo solo en SVG y sin conversores | No hay `rsvg-convert` ni `cairosvg` | Chromium headless con fondo transparente (Parte 6.1) |
| PDF de las fichas desactualizados | Se editó el Excel y no se re-exportaron los PDF | Comparar fechas y entregables; publicar solo tras re-exportar (Parte 9.6) |
| "Ver ficha técnica no lleva a ningún lado" | Era la pestaña activa con aspecto de botón oscuro, igual al botón del PDF | Pestañas "📋 Datos del equipo · 🛠 Mantenimientos" con línea inferior; documentos con 📄 y ↗ (Parte 6.5) |
| Equipos sin tipo ni rutinas aunque el sitio ya estaba publicado | Se mostró la propuesta de rutinas y no se cargó | Cargar `supabase/datos/<planta>_rutinas.sql` apenas se apliquen las migraciones (Parte 9.4) |
| PDF del fabricante con nombre engañoso ("Trifasica" que era monofásica; FMR20 viejo por FMR20B) | El nombre del archivo no garantiza el modelo | Leer el modelo, las fases y la potencia dentro del PDF contra la ficha (Parte 9.6) |
| Catálogos con precio o con aviso de propiedad intelectual en la carpeta del proyecto | Impresiones web de E+H con precio; Alfa Laval prohíbe copiar | Buscar precios y avisos antes de publicar; lo protegido, solo si el usuario lo decide (Parte 9.6) |
| Dos planos del mismo equipo que no coinciden (Holly 13-nov y OC-03843) | Revisiones distintas del fabricante | Cruzar con la proforma final y la ficha; preguntar al usuario (Parte 9.6) |
| El usuario tuvo que pedir que se buscaran las fichas que faltaban | No era un paso del montaje | Paso "Fichas que faltan" en la Parte 9.6: Claude las busca en el proyecto y en la web oficial del fabricante, sin que lo pidan |
| Instrumento sin MARCA / MODELO pero con el modelo en otra fila ("TRANSMISOR: … CM442") | La ficha lo pone en otra propiedad | Clave por TAG exacto en `fichas_fabricante.json` |
| "¿El hover sirve para móvil?" (tooltip del menú) | En el celular no hay hover | El tipo se ve siempre como segunda línea en pantallas táctiles; tooltip solo con mouse, con condiciones CSS/JS complementarias (Parte 6.7) |
| Foto real del mezclador "muy fea" (en el piso del taller) | Holly solo mandó esa foto, sin motorreductor | Quitar el fondo con `rembg` (`isnet-general-use`), limpiar, enderezar y poner en `"foto"`; la original queda de segunda (Parte 6.6) |
| `ImageDraw.floodfill` no hace nada y no da error | En Pillow 12 una imagen de `Image.fromarray` es de solo lectura para el relleno | Usar `Image.fromarray(...).copy()` antes de rellenar. Por esto el TMR31 no se separó a la primera |
| El `CLAUDE.md` clonado mandaba a seguir `INSTRUCTIVO_NUEVO_PROYECTO.md` (versión vieja, de D'Vida) | Nadie lo actualizó al montar FANALCA ni DEXCO | `CLAUDE.md` y `INSTRUCTIVO_NUEVO_PROYECTO.md` apuntan ahora a este instructivo |
| La galería abría con una caricatura del equipo | Las imágenes del Excel son esquemas hechos para la ficha | Foto real del fabricante en `"foto"` de `fichas_fabricante.json`; va antes de las del Excel (Parte 6.6) |
| Foto del fabricante con otro modelo al lado (TMR31 junto a un TMR35) | Las TI de E+H muestran la familia completa | Recortar al modelo exacto y leer el modelo impreso en la foto (Parte 6.6) |
| Imagen agregada a mano que desaparece al regenerar | `convert_fichas` reescribe `manifest.json` | Nombrarla `extra-*` en `docs/assets/images/<TAG>/` (Parte 9.6) |
| `git push` rechazado al publicar | `site-sync` publicó a la vez una foto subida desde el celular | `git fetch` + `rebase`; si chocan archivos generados, regenerar con la versión que dejó la Action. Nunca generar en local con un `SITE_SOURCE_VERSION` más nuevo que lo aplicado, porque la Action se salta ese cambio |
