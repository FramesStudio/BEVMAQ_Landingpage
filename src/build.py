import base64,sys
M='/mnt/project-files/landingpage-verkaufen/media/'
def u(f,t): return 'data:%s;base64,'%t+base64.b64encode(open(M+f,'rb').read()).decode()
local='local' in sys.argv
s=open('template.html').read()
s=s.replace('{{HALL}}',u('hall.webp','image/webp'))
s=s.replace('{{THREE}}','<script src="%s"></script>'%('../vendor/package/build/three.min.js' if local else 'https://cdn.jsdelivr.net/npm/three@0.158.0/build/three.min.js'))
s=s.replace('{{A3D}}',open('ablauf3d.js').read()).replace('{{FILM}}',open('anlage3d.js').read())
if local:
    F='../vendor/fonts/'
    ff=''
    for fam,dirn,ws in [('Barlow','fontsource-barlow-5.3.0/package/files/barlow-latin-%s-normal.woff2',[400,500,600,700]),('Barlow Condensed','fontsource-barlow-condensed-5.3.0/package/files/barlow-condensed-latin-%s-normal.woff2',[500,600,700]),('Bebas Neue','fontsource-bebas-neue-5.3.0/package/files/bebas-neue-latin-%s-normal.woff2',[400])]:
        for w in ws: ff+="@font-face{font-family:'%s';font-weight:%d;src:url(%s%s) format('woff2')}"%(fam,w,F,dirn%w)
    s=s.replace('<style>','<style>'+ff,1)
# Eigenständige Datei (GitHub Pages, lokal): Doctype, Zeichensatz und Viewport ergänzen.
# Fürs Artifact ohne Kopf, den setzt die Plattform selbst.
HEAD='<!doctype html>\n<html lang="de">\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
if local:
    open('local.html','w').write(HEAD+s)
else:
    open('index.html','w').write(HEAD+s); open('artifact.html','w').write(s)
print(len(s))
