# -*- coding: utf-8 -*-
import io, re, os, collections
SEITEN=['index.html','ueber/index.html','kontakt/index.html','impressum.html','datenschutz.html','barrierefreiheitserklaerung.html','404.html']+[o+'/index.html' for o in ['webdesign','barrierefreiheit','app','ux-ui','hosting','seo','social-media','texte-und-bilder','ki-automatisierung']]
fehler=[]
ids={}
for f in SEITEN:
    s=io.open(f,encoding='utf-8').read()
    # doppelte ids
    gefunden=re.findall(r'\sid="([^"]+)"', s)
    doppelt=[k for k,v in collections.Counter(gefunden).items() if v>1]
    if doppelt: fehler.append('%s: doppelte id %s' % (f, doppelt))
    ids[f]=set(gefunden)
for f in SEITEN:
    s=io.open(f,encoding='utf-8').read()
    basis=os.path.dirname(f)
    for href in re.findall(r'href="([^"]+)"', s):
        if href.startswith(('http','mailto:','tel:')): continue
        pfad,_,anker=href.partition('#')
        if pfad=='':
            ziel=f
        else:
            # Ein fuehrender Schraegstrich meint die Wurzel des Repos,
            # nicht die der Festplatte: 404.html verweist absolut, weil
            # GitHub Pages sie unter jedem fehlenden Pfad ausliefert.
            if pfad.startswith('/'):
                z=os.path.normpath(pfad.lstrip('/')) or '.'
            else:
                z=os.path.normpath(os.path.join(basis,pfad))
            if os.path.isdir(z): z=os.path.join(z,'index.html')
            elif not z.endswith('.html') and not os.path.exists(z): z=z+'/index.html' if os.path.isdir(z) else z
            if not os.path.exists(z):
                fehler.append('%s: Ziel fehlt -> %s' % (f,href)); continue
            ziel=z
        if anker and ziel in ids and anker not in ids[ziel]:
            fehler.append('%s: Sprungmarke fehlt -> %s (in %s)' % (f,href,ziel))
print('\n'.join(fehler) if fehler else 'Alle Verweise und Sprungmarken stimmen.')
print('---')
for f in SEITEN:
    s=io.open(f,encoding='utf-8').read()
    for tag in ('section','div','nav','ul','li','article','p','button','a','h1','h2','h3','main','header','footer','span'):
        auf=len(re.findall(r'<%s[\s>]'%tag,s)); zu=len(re.findall(r'</%s>'%tag,s))
        if auf!=zu: print('%s: <%s> %d auf / %d zu' % (f,tag,auf,zu))
print('Tag-Prüfung fertig.')
