![BabelChat](https://github.com/Yumash/BabelChat/raw/main/assets/icon.png)

# BabelChat

**Rompe la barrera del idioma en World of Warcraft**  
Traducción de chat en tiempo real — app acompañante + addon de WoW

[English version](https://github.com/Yumash/BabelChat/blob/v3.5.0-alpha.6/README.md) | [Русская версия](https://github.com/Yumash/BabelChat/blob/v3.5.0-alpha.6/README_ru.md)

[![License](https://img.shields.io/badge/License-MIT-blue.svg)](https://github.com/Yumash/BabelChat/blob/main/LICENSE) [![Python](https://img.shields.io/badge/Python-3.12+-yellow.svg)](https://python.org) [![Release](https://img.shields.io/github/v/release/Yumash/BabelChat?include_prereleases)](https://github.com/Yumash/BabelChat/releases) [![CurseForge](https://img.shields.io/curseforge/dt/1491616?logo=curseforge&logoColor=white&label=CurseForge&color=F16436)](https://www.curseforge.com/wow/addons/babelchat) [![Wago](https://img.shields.io/badge/Wago-Addons-C1272D?logo=wago&logoColor=white)](https://addons.wago.io/addons/96d2BEGO)

---

![BabelChat Demo](https://github.com/Yumash/BabelChat/raw/main/assets/demo.webp)

*El overlay se abre, se pliega, se arrastra, el inglés se vuelve ruso — y abajo el addon glosa la misma línea en el chat. [Calidad original](https://github.com/Yumash/BabelChat/raw/main/assets/demo.mp4).*

## Inicio rápido · 3.5.0-alpha.6

> **Versión experimental sin probar en el juego.** La aplicación lee la zona de chat mediante OCR. El addon opcional ofrece un glosario dentro de WoW.

1. Descarga [la versión alfa](https://github.com/Yumash/BabelChat/releases/tag/v3.5.0-alpha.6). Windows ofrece `BabelChat-Setup.exe` y `BabelChat.zip`. Linux ofrece AppImage, DEB y RPM.
2. Abre WoW en una ventana y crea una pestaña de chat sin información privada. Evita avisos y otras ventanas en la zona elegida.
3. Elige el idioma de la interfaz, marca el área de chat, selecciona el alfabeto y comprueba las líneas reconocidas.
4. El modo local traduce frases conocidas. Para frases completas activa la traducción en línea y escoge MyMemory sin cuenta, GigaChat, DeepL o Microsoft. Los servicios alternativos requieren permiso.
5. Elige el idioma que entiendes, el destino y el idioma de respuesta. Vuelve a WoW y espera un mensaje nuevo. Prueba `kick next` o `don't pull`.

## Historial y privacidad

En **Ajustes → Historial** puedes consultar estadísticas de cinco minutos, buscar entre los últimos 100 mensajes, traducir de nuevo con otro servicio, copiar respuestas y editar un glosario JSON. Las respuestas rápidas están disponibles en español, ruso e inglés. El jugador envía el texto.

La traducción en línea viene desactivada, incluso tras actualizar. Envía texto a terceros y puede guardarlo en caché durante siete días. Los susurros reconocidos requieren permiso aparte. OCR puede cometer errores y descartar continuaciones sin cabecera. Windows comprueba el foco y nueve puntos de la zona. Linux no comprueba el foco. Oculta toda información sensible. Borrar el historial no borra la caché ni el panel.

### Desde el código fuente (Windows)

```bash
git clone --branch v3.5.0-alpha.6 https://github.com/Yumash/BabelChat.git
cd BabelChat
pip install -r requirements.txt
python -m app.main
```

### Desde el código fuente (Linux)

Instala GTK 4, PyGObject, Cairo y gtk4-layer-shell con su typelib de GObject. En Wayland también necesitas PipeWire, un portal para compartir pantalla y GStreamer con pipewiresrc. Al ejecutar desde el código fuente, pueden descargarse modelos de OCR aunque la traducción en línea esté desactivada.

```bash
git clone --branch v3.5.0-alpha.6 https://github.com/Yumash/BabelChat.git
cd BabelChat
python3 -m venv --system-site-packages .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m app.main_gtk
```

La app lee la zona de chat seleccionada en sus ajustes. En `/babel config`
puedes activar el glosario o copiar el enlace de descarga de la app.

### Addon WoW (manual)

Copia `addon/BabelChat/` a `World of Warcraft/_retail_/Interface/AddOns/BabelChat/`

## Glosario WoW

BabelChat incluye un diccionario de **438 términos gaming** en **14 idiomas**:

| Categoría        | Ejemplos                             | Cantidad |
| ---------------- | ------------------------------------ | -------- |
| Social           | ty, thx, np, gj, lol, gg, brb, omw   | 83       |
| Banda y mazmorra | trash, wipe, nerf, ninja, boe, cd    | 63       |
| Clases y specs   | warrior, dk, ret, bm, disc, resto    | 59       |
| Jerga            | glhf, copium, pug, brez, kite, diff  | 51       |
| Combate          | aggro, aoe, cc, dps, heal, tank, dot | 39       |
| Grupos           | lfm, lf1m, lf2m, premade             | 36       |
| Contenido final  | delve, keystone, affix, warband, ksm | 26       |
| Estadísticas     | hp, mana, crit, haste, mastery       | 25       |
| Profesiones      | jc, bs, enchant, herb, alch, tailor  | 17       |
| Estado           | afk, oom, brb, omw                   | 14       |
| Roles            | tank, healer, dps                    | 11       |
| Comercio         | wtb, wts, wtt, cod, mats, bis        | 9        |
| Hermandad        | gm, officer, recruit, gbank          | 5        |

Otras dos categorías no tienen archivo de datos propio: los nombres de zonas y
los de conjuntos de objetos vienen de LibBabble, y cada una tiene su casilla en
las opciones del addon.

Los términos que el diccionario conoce se resaltan en la línea del chat — tres
como máximo por línea, los tres primeros del mensaje. La línea conserva sus
palabras: el significado aparece en la sugerencia al pasar el cursor sobre un
término (o al hacer clic), así que no se añade nada después de lo escrito y
copiar el chat da exactamente eso. Usa `/babel off` para apagar el glosario del
juego mientras utilizas el overlay.

### Contribuir términos

Edita el archivo `addon/BabelChat/Data/*.lua` correspondiente:

```lua
["newterm"] = {
    enUS = "English translation",
    esES = "Traducción española",
    ruRU = "Русский перевод",
    deDE = "Deutsche Übersetzung",
    frFR = "Traduction française",
    -- ... (14 idiomas)
},
```

## Tecnologías

| Componente          | Tecnología                                                              |
| ------------------- | ----------------------------------------------------------------------- |
| App                 | Python 3.12, PyQt6 (Windows) / GTK4 + layer-shell (Linux)               |
| OCR                | RapidOCR y captura de pantalla en Windows y Linux |
| Detección de idioma | lingua-py (offline)                                                     |
| Traducción          | GigaChat, MyMemory, DeepL, Microsoft — en ese orden                     |
| Caché               | SQLite + LRU                                                            |
| Compilación         | PyInstaller → .exe (Windows) / AppImage, .deb, .rpm (Linux)             |
| Addon               | Lua 5.1, WoW API                                                        |
| Tests               | 1146 tests (pytest)                                                      |

## Desarrollo

```bash
python -m app.main        # Ejecutar (Windows)
python -m app.main_gtk    # Ejecutar (Linux)
pytest                    # Tests
ruff check .              # Linter

# Compilar binarios
pyinstaller build.spec          # Windows .exe
pyinstaller build-linux.spec    # Linux binario
```

## Apoyar el proyecto

Proyecto creado por tres autores:

| Componente                                                                     | Autor               | Apoyar                                                  |
| ------------------------------------------------------------------------------ | ------------------- | ------------------------------------------------------- |
| **Origen del glosario** — 314 de los 438 términos y la idea de glosar el chat  | **Pirson**          | [Buy Me a Coffee](https://buymeacoffee.com/franciscorb) |
| **App acompañante** — overlay, proveedores de traducción, OCR, streaming | **Andrey Yumashev** | [Donate](https://yumatech.ru/donate/)          |

## Documentación

- **[Guía de usuario](https://github.com/Yumash/BabelChat/blob/v3.5.0-alpha.6/docs/user/README.md)** — inicio rápido, configuración, FAQ
- **[Documentación técnica](https://github.com/Yumash/BabelChat/blob/v3.5.0-alpha.6/docs/tech/README.md)** — arquitectura, OCR, pipeline, interioridades del addon

## Apoyar el desarrollo

BabelChat es gratis y seguirá siéndolo. Si te ha salvado un pug, aquí es donde
va el apoyo: cubre las cuotas de traducción que los planes gratuitos no llegan a
cubrir, y el tiempo de desarrollo.

[**Apoyar con tarjeta — SBP, Visa, Mastercard**](https://pay.cloudtips.ru/p/ea5537e6)

| | |
| --- | --- |
| USDT TRC20 | `TGaUz963ZaCoHrfoDDgy1sCvSrK1wsZvcx` |
| BTC | `1BkYvFT8iBVG3GfTqkR2aBkABNkTrhYuja` |
| TON | `UQDFaHBN1pcQZ7_9-w1E_hS_JNfGf3d0flS_467w7LOQ7xbK` |

## Reconocimientos

- **[WoW Translator](https://www.curseforge.com/wow/addons/wow-translator)** de **Pirson** (licencia MIT) — glosario de términos WoW en 14 idiomas. El diccionario de BabelChat está basado en los datos de este addon.

## Autores

- **Andrey Yumashev** — [@Yumash](https://github.com/Yumash) — app acompañante, overlay, OCR
- **Pirson** — [CurseForge](https://www.curseforge.com/wow/addons/wow-translator) — diccionario WoW y motor de traducción
- **AhegaoZKun** — [@AhegaoZKun](https://github.com/AhegaoZKun) — soporte Linux/Wayland, escáneres de memoria en Rust, backend de Microsoft Translator
- **Claude** (Anthropic) — Co-autor IA

## Licencia

[MIT License](https://github.com/Yumash/BabelChat/blob/main/LICENSE)
