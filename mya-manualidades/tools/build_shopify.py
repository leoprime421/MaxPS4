"""Build the Shopify version of the MYA pages.

Run from the mya-manualidades folder:  python3 tools/build_shopify.py

Output (shopify/):
  assets/      files to upload in the theme editor (Edit code -> Assets -> Add a new asset)
  templates/   page.mya-carta.liquid (computer) and page.mya-movil.liquid (phone)
"""
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'shopify')

# local path -> flat Shopify asset name (theme assets cannot live in folders)
ASSETS = {
    'img/mark.png': 'mya-mark.png',
    'img/logo-base.webp': 'mya-logo-base.webp',
    'img/logo-flap.webp': 'mya-logo-flap.webp',
    'img/collar.webp': 'mya-collar.webp',
    'img/modelo-3d.gltf.json': 'mya-modelo-3d.json',
    'provincias.json': 'mya-provincias.json',
    'lib/three.min.js': 'mya-three.min.js',
    'lib/GLTFLoader.js': 'mya-GLTFLoader.js',
    'lib/OrbitControls.js': 'mya-OrbitControls.js',
    'lib/RoomEnvironment.js': 'mya-RoomEnvironment.js',
}
# Fotos subidas a Configuración → Archivos de Shopify (se usan por su enlace del CDN)
FILES = {
    'img/belen.webp': 'https://cdn.shopify.com/s/files/1/0794/8471/5161/files/b53be0ba-0c93-4414-b7af-0251d9799f36.jpg?v=1796074627&width=900',
    'img/juego-flores-celestes.webp': 'https://cdn.shopify.com/s/files/1/0794/8471/5161/files/e17d07db-689c-4daa-bcb3-488a0059666c.jpg?v=1795980893&width=900',
    'img/juego-corazon-dorado.webp': 'https://cdn.shopify.com/s/files/1/0794/8471/5161/files/33701589-4c60-461e-b321-a438172e6125.jpg?v=1795980968&width=900',
    'img/juego-mandala-celeste.webp': 'https://cdn.shopify.com/s/files/1/0794/8471/5161/files/df200d3b-daa0-4df6-ad8f-6627794630a2.jpg?v=1795980968&width=900',
    'img/juego-mandala-cobre.webp': 'https://cdn.shopify.com/s/files/1/0794/8471/5161/files/0ba0ccb8-8387-4c0c-a81d-005aaf7eb744.jpg?v=1795980968&width=900',
    'img/juego-flor-rosada.webp': 'https://cdn.shopify.com/s/files/1/0794/8471/5161/files/43979152-0862-43d2-bd60-7bd3c7b9e8df.jpg?v=1795980967&width=900',
}
SPINS = {}
# Vista 360°: fotos subidas a Archivos de Shopify, en orden de giro
SPIN_URLS = {'img/nacimiento-360/': [
    'https://cdn.shopify.com/s/files/1/0794/8471/5161/files/WhatsApp_Image_2026-12-02_at_1.45.30_PM_1.jpg?v=1796240963&width=900',
    'https://cdn.shopify.com/s/files/1/0794/8471/5161/files/WhatsApp_Image_2026-12-02_at_1.45.30_PM_2.jpg?v=1796240962&width=900',
    'https://cdn.shopify.com/s/files/1/0794/8471/5161/files/WhatsApp_Image_2026-12-02_at_1.45.30_PM_3.jpg?v=1796240962&width=900',
    'https://cdn.shopify.com/s/files/1/0794/8471/5161/files/WhatsApp_Image_2026-12-02_at_1.45.31_PM.jpg?v=1796240962&width=900',
    'https://cdn.shopify.com/s/files/1/0794/8471/5161/files/WhatsApp_Image_2026-12-02_at_1.45.31_PM_1.jpg?v=1796240962&width=900',
    'https://cdn.shopify.com/s/files/1/0794/8471/5161/files/WhatsApp_Image_2026-12-02_at_1.45.31_PM_2.jpg?v=1796240962&width=900',
    'https://cdn.shopify.com/s/files/1/0794/8471/5161/files/WhatsApp_Image_2026-12-02_at_1.45.31_PM_3.jpg?v=1796240962&width=900',
    'https://cdn.shopify.com/s/files/1/0794/8471/5161/files/WhatsApp_Image_2026-12-02_at_1.45.31_PM_4.jpg?v=1796240962&width=900',
    'https://cdn.shopify.com/s/files/1/0794/8471/5161/files/WhatsApp_Image_2026-12-02_at_1.45.31_PM_5.jpg?v=1796240962&width=900',
    'https://cdn.shopify.com/s/files/1/0794/8471/5161/files/WhatsApp_Image_2026-12-02_at_1.45.31_PM_6.jpg?v=1796240962&width=900',
    'https://cdn.shopify.com/s/files/1/0794/8471/5161/files/WhatsApp_Image_2026-12-02_at_1.45.31_PM_7.jpg?v=1796240962&width=900',
    'https://cdn.shopify.com/s/files/1/0794/8471/5161/files/WhatsApp_Image_2026-12-02_at_1.45.31_PM_8.jpg?v=1796240962&width=900',
    'https://cdn.shopify.com/s/files/1/0794/8471/5161/files/WhatsApp_Image_2026-12-02_at_1.45.31_PM_9.jpg?v=1796240962&width=900',
    'https://cdn.shopify.com/s/files/1/0794/8471/5161/files/WhatsApp_Image_2026-12-02_at_1.45.31_PM_10.jpg?v=1796240962&width=900',
    'https://cdn.shopify.com/s/files/1/0794/8471/5161/files/WhatsApp_Image_2026-12-02_at_1.45.31_PM_11.jpg?v=1796240962&width=900',
]}
for base, n in SPINS.items():
    for k in range(n):
        ASSETS[f'{base}{k}.webp'] = 'mya-' + base.replace('img/', '').strip('/') + f'-{k}.webp'


def url(name):
    return '{{ "%s" | asset_url }}' % name


def convert(src, view_switch):
    s = open(os.path.join(ROOT, src), encoding='utf-8').read()
    assert '{{' not in s and '{%' not in s, f'{src} already contains Liquid tags'
    # longest paths first so 'img/jose-360/0.webp' never half-matches
    for local in sorted(ASSETS, key=len, reverse=True):
        s = s.replace(local, url(ASSETS[local]))
    for local, link in FILES.items():
        s = s.replace(local, link)
    frames = ',\n'.join(
        '    "%s": [%s]' % (base, ', '.join('"%s"' % u for u in lst))
        for base, lst in SPIN_URLS.items())
    head = ('<script>\n  window.MYA_SHOPIFY = true;\n'
            '  window.MYA_LOGIN_URL = {{ routes.account_login_url | json }};\n'
            '  window.MYA_LOGOUT_URL = {{ routes.account_logout_url | json }};\n'
            '  window.MYA_ACCOUNT_URL = {{ routes.account_url | json }};\n'
            '  window.MYA_STOREFRONT_LOGIN = {{ routes.storefront_login_url | json }};\n'
            '  window.MYA_CUSTOMER = {% if customer %}{ "id": {{ customer.id | json }}, "name": {{ customer.name | json }}, "email": {{ customer.email | json }} }{% else %}null{% endif %};\n'
            '  window.MYA_FRAMES = {\n__FRAMES__\n  };\n</script>\n').replace('__FRAMES__', frames)
    i = s.index('<title>')
    s = s[:i] + head + s[i:]
    # Formulario de contacto oficial de Shopify (agrega el captcha): la hoja del Libro de Reclamaciones es ese formulario
    i = s.index('<form id="libroForm" novalidate>')
    j = s.index('</form>', i)
    s = s[:i] + "{% form 'contact', id: 'libroForm', novalidate: 'novalidate' %}" + s[i + len('<form id="libroForm" novalidate>'):j] + '{% endform %}' + s[j + len('</form>'):]
    for old, new in view_switch:
        assert old in s, (src, old)
        s = s.replace(old, new)
    # Scripts de Shopify (incluye el captcha de los formularios); obligatorio en plantillas con layout none
    k = s.index('<meta name="viewport"')
    k = s.index('>', k) + 1
    s = s[:k] + '\n{{ content_for_header }}' + s[k:]
    return '{% layout none %}\n' + s


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, 'assets'))
    os.makedirs(os.path.join(OUT, 'templates'))
    for local, name in ASSETS.items():
        shutil.copyfile(os.path.join(ROOT, local), os.path.join(OUT, 'assets', name))
    carta = convert('carta.html', [
        ("location.replace('movil.html'+location.hash)",
         "location.replace(location.pathname+'?view=mya-movil'+location.hash)"),
    ])
    movil = convert('movil.html', [
        ("location.replace('carta.html'+location.hash)",
         "location.replace(location.pathname+location.hash)"),
    ])
    open(os.path.join(OUT, 'templates', 'page.mya-carta.liquid'), 'w', encoding='utf-8').write(carta)
    open(os.path.join(OUT, 'templates', 'page.mya-movil.liquid'), 'w', encoding='utf-8').write(movil)
    left = re.findall(r'["\'`(](?:img|lib)/[^"\'`)]+', carta + movil)
    left = [x for x in left if '-360/' not in x]
    assert not left, f'unconverted paths: {left}'
    print(f'{len(ASSETS)} assets, 2 templates -> {OUT}')


if __name__ == '__main__':
    main()
