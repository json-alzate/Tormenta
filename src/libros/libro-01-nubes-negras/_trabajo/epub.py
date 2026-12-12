#!/usr/bin/env python3
# Compila el libro 1 en EPUB 3 (con toc.ncx para lectores viejos), sin pandoc: solo la
# biblioteca estándar. Misma prosa que compilar.sh: sin front-matter ni bitácoras.
# Uso: python3 _trabajo/epub.py  → escribe _trabajo/libro-1-nubes-negras.epub
import datetime
import glob
import html
import os
import re
import uuid
import zipfile

LIBRO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SALIDA = os.path.join(LIBRO, "_trabajo", "libro-1-nubes-negras.epub")
TITULO = "Nubes negras"
SUBTITULO = "Tormenta · Libro 1"

# Partes: (número, título, primer capítulo). Sale de partes/0N-*.md.
PARTES = [
    ("I", "Los que aconsejan", 0),
    ("II", "El estruendo", 10),
    ("III", "El vacío", 19),
    ("IV", "Las coronas", 28),
]


def prosa(ruta):
    """El mismo recorte que compilar.sh: fuera el front-matter y desde <!-- BIT en adelante."""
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
            if "<!-- BIT" in l:
                break
            lineas.append(l)
    return "\n".join(lineas).strip()


def en_linea(t):
    t = html.escape(t, quote=False)
    return re.sub(r"\*([^*\n]+)\*", r"<em>\1</em>", t)


def a_xhtml(texto):
    """Markdown mínimo del manuscrito: #, ---, > y *cursiva*. Las líneas sueltas dentro de
    un párrafo son listas o versos: se respetan con <br/>."""
    titulo, partes, primero = None, [], True
    for bloque in re.split(r"\n\s*\n", texto):
        lineas = [l for l in bloque.split("\n") if l.strip()]
        if not lineas:
            continue
        if len(lineas) == 1 and lineas[0].startswith("# "):
            titulo = lineas[0][2:].strip()
            partes.append(f'<h1 class="cap">{en_linea(titulo)}</h1>')
            continue
        if len(lineas) == 1 and lineas[0].strip() == "---":
            partes.append('<p class="escena">*</p>')
            primero = True
            continue
        if all(l.startswith(">") for l in lineas):
            versos = "<br/>".join(en_linea(l.lstrip(">").strip()) for l in lineas)
            partes.append(f"<blockquote><p>{versos}</p></blockquote>")
            continue
        cuerpo = "<br/>".join(en_linea(l.strip()) for l in lineas)
        if titulo and len(partes) == 1 and re.fullmatch(r"\*[^*]+\*", bloque.strip()):
            partes.append(f'<p class="cuando">{cuerpo}</p>')
            continue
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
h1.cap { font-size: 1.3em; letter-spacing: 0.15em; text-align: center; margin: 3em 0 0.5em; }
p { margin: 0; text-indent: 1.5em; text-align: justify; }
p.primero, p.cuando, p.escena, blockquote p { text-indent: 0; }
p.cuando { text-align: center; margin-bottom: 2em; }
p.escena { text-align: center; margin: 1em 0; }
blockquote { margin: 1em 2em; }
nav ol { list-style: none; }
.portada, .parte { text-align: center; margin-top: 30%; }
.portada h1 { font-size: 2em; letter-spacing: 0.1em; }
.parte h1 { font-size: 1.5em; }
.parte p, .portada p { text-indent: 0; text-align: center; }
"""


def main():
    caps = sorted(glob.glob(os.path.join(LIBRO, "capitulos", "[0-9][0-9]-*.md")))
    items = []  # (id, archivo, título para el índice, xhtml, es_parte)
    items.append(("portada", "portada.xhtml", TITULO, pagina(TITULO,
        f'<div class="portada"><h1>{TITULO.upper()}</h1><p>{SUBTITULO}</p></div>'), False))
    inicio_parte = {p[2]: p for p in PARTES}
    total = 0
    for ruta in caps:
        n = int(os.path.basename(ruta)[:2])
        if n in inicio_parte:
            num, nombre, _ = inicio_parte[n]
            t = f"Parte {num}. {nombre}"
            items.append((f"parte{num}", f"parte-{num}.xhtml", t, pagina(t,
                f'<div class="parte"><h1>Parte {num}</h1><p>{nombre}</p></div>'), True))
        texto = prosa(ruta)
        total += len(texto.split())
        nombre, cuerpo = a_xhtml(texto)
        etiqueta = nombre.capitalize() if nombre else os.path.basename(ruta)
        etiqueta = f"Prólogo. {etiqueta}" if n == 0 else f"{n}. {etiqueta}"
        items.append((f"c{n:02d}", f"cap-{n:02d}.xhtml", etiqueta, pagina(etiqueta, cuerpo), False))

    ident = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, "tormenta/libro-1/nubes-negras"))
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
<meta property="belongs-to-collection" id="saga">Tormenta</meta>
<meta refines="#saga" property="group-position">1</meta>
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
    # Índice anidado: partes con sus capítulos dentro.
    nav, abierta = [], False
    for i, a, t, _, es_parte in items[1:]:
        if es_parte:
            if abierta:
                nav.append("</ol></li>")
            nav.append(f'<li><a href="{a}">{html.escape(t)}</a><ol>')
            abierta = True
        else:
            nav.append(f'<li><a href="{a}">{html.escape(t)}</a></li>')
    if abierta:
        nav.append("</ol></li>")
    nav_x = pagina("Índice", '<nav epub:type="toc" id="toc"><h1>Índice</h1><ol>\n'
                   + "\n".join(nav) + "\n</ol></nav>")
    puntos = "\n".join(
        f'<navPoint id="n{k}" playOrder="{k}"><navLabel><text>{html.escape(t)}</text></navLabel>'
        f'<content src="{a}"/></navPoint>' for k, (i, a, t, *_) in enumerate(items, 1))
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
        for i, a, t, x, _ in items:
            z.writestr("OEBPS/" + a, x, zipfile.ZIP_DEFLATED)
    print(f"{SALIDA}\n{len(caps)} capítulos, {total} palabras de prosa")


if __name__ == "__main__":
    main()
