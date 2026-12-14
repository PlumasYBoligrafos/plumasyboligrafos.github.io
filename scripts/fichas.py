"""Genera p/<id>.html: una ficha por producto con su foto como vista previa
(WhatsApp, Facebook) que redirige a la página del producto en el catálogo."""
import json, os, html, glob
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
base = 'https://plumasyboligrafos.github.io'
if os.path.exists(os.path.join(R, 'CNAME')):
    base = 'https://' + open(os.path.join(R, 'CNAME')).read().strip()
P = json.load(open(os.path.join(R, 'data/productos.json'), encoding='utf-8'))['productos']
out = os.path.join(R, 'p'); os.makedirs(out, exist_ok=True)
keep = set()
for p in P:
    pid = p['id']; keep.add(f'{pid}.html')
    name = p['name'] if p.get('brand') in (None, '', 'Escritorio', 'Ejecutivo') else f"{p['brand']} {p['name']}"
    price = 'Precio a consultar' if p.get('price') is None else f"${p['price']:,.2f}"
    img = (p.get('photos') or ['logo.png'])[0].lstrip('/')
    e = lambda s: html.escape(str(s), quote=True)
    doc = f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<title>{e(name)} · Plumas y Bolígrafos</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta property="og:type" content="product">
<meta property="og:title" content="{e(name)} · {e(price)}">
<meta property="og:description" content="{e((p.get('desc') or 'Plumas y Bolígrafos, Mall del Sol, Guayaquil')[:180])}">
<meta property="og:image" content="{base}/{e(img)}">
<meta property="og:url" content="{base}/p/{pid}.html">
<meta http-equiv="refresh" content="0; url=../#producto-{pid}">
<link rel="canonical" href="{base}/#producto-{pid}">
</head><body><a href="../#producto-{pid}"><img src="../{e(img)}" alt="{e(name)}" width="300"><br>{e(name)}</a></body></html>
'''
    path = os.path.join(out, f'{pid}.html')
    if not os.path.exists(path) or open(path, encoding='utf-8').read() != doc:
        open(path, 'w', encoding='utf-8').write(doc)
for f in glob.glob(os.path.join(out, '*.html')):
    if os.path.basename(f) not in keep: os.remove(f)
print(len(keep), 'fichas')
