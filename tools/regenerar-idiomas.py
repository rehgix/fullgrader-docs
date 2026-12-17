#!/usr/bin/env python3
"""Genera las portadas por idioma (/ca/, /gl/, /eu/, /en/, /de/, /fr/, /it/, /pt/)
a partir de index.html. Cada una lleva su imagen para compartir (share-hd-XX.jpg)
y fija el idioma al abrirse. Ejecutar desde la raíz del repositorio:
    python3 tools/regenerar-idiomas.py
"""
import json, re, subprocess, os

LOCALES = {'ca': 'ca_ES', 'gl': 'gl_ES', 'eu': 'eu_ES', 'en': 'en_GB',
           'de': 'de_DE', 'fr': 'fr_FR', 'it': 'it_IT', 'pt': 'pt_PT'}
ALT = {'ca': 'FullGrader: corregeix exàmens tipus test amb la càmera del mòbil',
       'gl': 'FullGrader: corrixe exames tipo test coa cámara do móbil',
       'eu': 'FullGrader: zuzendu test motako azterketak telefonoaren kamerarekin',
       'en': 'FullGrader: grade multiple-choice tests with your phone camera',
       'de': 'FullGrader: Multiple-Choice-Prüfungen mit der Handykamera korrigieren',
       'fr': 'FullGrader : corrigez vos QCM avec l’appareil photo de votre téléphone',
       'it': 'FullGrader: correggi i test a risposta multipla con la fotocamera del telefono',
       'pt': 'FullGrader: corrija testes de escolha múltipla com a câmara do telemóvel'}

src = open('index.html', encoding='utf8').read()
i = src.index('  var T = {'); j = src.index("  var KEY = 'fullgrader-home-lang';")
open('/tmp/_t.js', 'w').write(src[i:j] + "\nconsole.log(JSON.stringify(T))")
T = json.loads(subprocess.check_output(['node', '/tmp/_t.js']).decode())

def esc(s): return s.replace('&', '&amp;').replace('"', '&quot;')

for lang, loc in LOCALES.items():
    t = T[lang]
    h = src
    h = h.replace('<html lang="es"', '<html lang="%s"' % lang, 1)
    h = re.sub(r'<title>.*?</title>', '<title>%s</title>' % esc(t['title']), h, 1)
    h = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + esc(t['tagline']) + m.group(2), h, 1)
    h = re.sub(r'(<meta property="og:locale" content=")[^"]*(")', r'\g<1>%s\2' % loc, h, 1)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + esc(t['title']) + m.group(2), h, 1)
    h = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + esc(t['tagline']) + m.group(2), h, 1)
    h = h.replace('<meta property="og:url" content="https://fullgrader.app/">', '<meta property="og:url" content="https://fullgrader.app/%s/">' % lang, 1)
    h = h.replace('https://fullgrader.app/share-hd.jpg', 'https://fullgrader.app/share-hd-%s.jpg' % lang, 1)
    h = re.sub(r'(<meta property="og:image:alt" content=")[^"]*(")', lambda m: m.group(1) + esc(ALT[lang]) + m.group(2), h, 1)
    # Quitar la canonical original y añadir las líneas de copia (igual que ig/, x/ y play/)
    h = h.replace('<link rel="canonical" href="https://fullgrader.app/">\n', '', 1)
    extra = ('<!-- Copia de la portada en %s para compartir con su imagen. Se regenera con tools/regenerar-idiomas.py. -->\n'
             '<base href="/">\n<link rel="canonical" href="https://fullgrader.app/">\n'
             '<meta name="robots" content="noindex, follow">\n'
             "<script>try{localStorage.setItem('fullgrader-home-lang','%s')}catch(e){}</script>\n") % (lang, lang)
    h = h.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n' + extra, 1)
    os.makedirs(lang, exist_ok=True)
    open(os.path.join(lang, 'index.html'), 'w', encoding='utf8').write(h)
    print('OK', lang)
