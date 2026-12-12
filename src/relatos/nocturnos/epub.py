#!/usr/bin/env python3
# Compila los relatos nocturnos en un EPUB 3, sin pandoc: solo la biblioteca estándar.
# Orden de lectura pensado para no juntar relatos parecidos (ver README.md de esta carpeta).
# Uso: python3 src/relatos/nocturnos/epub.py  → escribe src/relatos/nocturnos/relatos-nocturnos.epub
import datetime
import glob
import html
import os
import re
import uuid
import zipfile

AQUI = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.join(AQUI, "relatos-nocturnos.epub")
TITULO = "Relatos nocturnos"
SUBTITULO = "Tormenta · Terrahonda"

# Números de los relatos, en el orden en que se leen.
ORDEN = [3, 9, 11, 1, 13, 7, 12, 5, 2, 6, 4, 10, 8]


def prosa(ruta):
    """Fuera el front-matter."""
    lineas, fm = [], False
    with open(ruta, encoding="utf-8") as f:
        for i, l in enumerate(f):
            l = l.rstrip("\n")
            if i == 0 and l == "---":
                fm = True
                continue
            if fm:
                if l == "---":
                    fm = False
                continue
            lineas.append(l)
    return "\n".join(lineas).strip()


def en_linea(t):
    t = html.escape(t, quote=False)
    return re.sub(r"\*([^*\n]+)\*", r"<em>\1</em>", t)


def a_xhtml(texto):
    """Markdown mínimo: #, --- o * * * como corte de escena, > y *cursiva*."""
    titulo, partes, primero = None, [], True
    for bloque in re.split(r"\n\s*\n", texto):
        lineas = [l for l in bloque.split("\n") if l.strip()]
        if not lineas:
            continue
        if len(lineas) == 1 and lineas[0].startswith("# "):
            titulo = lineas[0][2:].strip()
            partes.append(f'<h1 class="cap">{en_linea(titulo)}</h1>')
            continue
        if len(lineas) == 1 and lineas[0].strip() in ("---", "* * *", "***"):
            partes.append('<p class="escena">*</p>')
            primero = True
            continue
        if all(l.startswith(">") for l in lineas):
            versos = "<br/>".join(en_linea(l.lstrip(">").strip()) for l in lineas)
            partes.append(f"<blockquote><p>{versos}</p></blockquote>")
            continue
        cuerpo = "<br/>".join(en_linea(l.strip()) for l in lineas)
        clase = ' class="primero"' if primero else ""
        partes.append(f"<p{clase}>{cuerpo}</p>")
        primero = False
    return titulo, "\n".join(partes)


def pagina(titulo, cuerpo):
    return f"""<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="es" lang="es">
<head><meta charset="utf-8"/><title>{html.escape(titulo)}</title>
<link rel="stylesheet" type="text/css" href="estilo.css"/></head>
<body>
{cuerpo}
</body>
</html>
"""


CSS = """body { font-family: serif; line-height: 1.45; margin: 0 5%; }
h1.cap { font-size: 1.3em; letter-spacing: 0.15em; text-align: center; margin: 3em 0 1.5em; }
p { margin: 0; text-indent: 1.5em; text-align: justify; }
p.primero, p.escena, blockquote p { text-indent: 0; }
p.escena { text-align: center; margin: 1em 0; }
blockquote { margin: 1em 2em; }
nav ol { list-style: none; }
.portada { text-align: center; margin-top: 30%; }
.portada h1 { font-size: 2em; letter-spacing: 0.1em; }
.portada p { text-indent: 0; text-align: center; }
"""


def main():
    por_numero = {int(os.path.basename(r)[:2]): r
                  for r in glob.glob(os.path.join(AQUI, "[0-9][0-9]-*.md"))}
    faltan = [n for n in ORDEN if n not in por_numero]
    sobran = sorted(set(por_numero) - set(ORDEN))
    if faltan or sobran:
        raise SystemExit(f"ORDEN no coincide con los archivos: faltan {faltan}, sin ubicar {sobran}")

    items = [("portada", "portada.xhtml", TITULO, pagina(TITULO,
        f'<div class="portada"><h1>{TITULO.upper()}</h1><p>{SUBTITULO}</p></div>'))]
    total = 0
    for k, n in enumerate(ORDEN, 1):
        texto = prosa(por_numero[n])
        total += len(texto.split())
        nombre, cuerpo = a_xhtml(texto)
        etiqueta = nombre or os.path.basename(por_numero[n])
        items.append((f"r{k:02d}", f"relato-{k:02d}.xhtml", etiqueta, pagina(etiqueta, cuerpo)))

    ident = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, "tormenta/relatos-nocturnos"))
    ahora = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    manifiesto = "\n".join(
        f'<item id="{i}" href="{a}" media-type="application/xhtml+xml"/>' for i, a, *_ in items)
    espina = "\n".join(f'<itemref idref="{i}"/>' for i, *_ in items)
    opf = f"""<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="id" xml:lang="es">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="id">{ident}</dc:identifier>
<dc:title>{TITULO}</dc:title>
<dc:language>es</dc:language>
<meta property="dcterms:modified">{ahora}</meta>
</metadata>
<manifest>
<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>
<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>
<item id="css" href="estilo.css" media-type="text/css"/>
{manifiesto}
</manifest>
<spine toc="ncx">
{espina}
</spine>
</package>
"""
    nav = "\n".join(f'<li><a href="{a}">{html.escape(t)}</a></li>' for i, a, t, _ in items[1:])
    nav_x = pagina("Índice", '<nav epub:type="toc" id="toc"><h1>Índice</h1><ol>\n'
                   + nav + "\n</ol></nav>")
    puntos = "\n".join(
        f'<navPoint id="n{k}" playOrder="{k}"><navLabel><text>{html.escape(t)}</text></navLabel>'
        f'<content src="{a}"/></navPoint>' for k, (i, a, t, _) in enumerate(items, 1))
    ncx = f"""<?xml version="1.0" encoding="utf-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1" xml:lang="es">
<head><meta name="dtb:uid" content="{ident}"/></head>
<docTitle><text>{TITULO}</text></docTitle>
<navMap>
{puntos}
</navMap>
</ncx>
"""
    contenedor = """<?xml version="1.0" encoding="utf-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles>
</container>
"""
    with zipfile.ZipFile(SALIDA, "w") as z:
        z.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip", zipfile.ZIP_STORED)
        z.writestr("META-INF/container.xml", contenedor, zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/content.opf", opf, zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/nav.xhtml", nav_x, zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/toc.ncx", ncx, zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/estilo.css", CSS, zipfile.ZIP_DEFLATED)
        for i, a, t, x in items:
            z.writestr("OEBPS/" + a, x, zipfile.ZIP_DEFLATED)
    print(f"{SALIDA}\n{len(ORDEN)} relatos, {total} palabras de prosa")


if __name__ == "__main__":
    main()
