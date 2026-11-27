# copia as fontes (licença OFL, pacotes @fontsource) para fonts/ e gera fonts.css
import os, glob, re, shutil
fams = {'pacifico':'Pacifico','lobster':'Lobster','playfair-display':'Playfair Display','montserrat':'Montserrat','bebas-neue':'Bebas Neue','dancing-script':'Dancing Script','fredoka':'Fredoka','abril-fatface':'Abril Fatface','righteous':'Righteous','quicksand':'Quicksand','caveat':'Caveat','oswald':'Oswald','josefin-sans':'Josefin Sans','cinzel':'Cinzel','comfortaa':'Comfortaa','amatic-sc':'Amatic SC','archivo-black':'Archivo Black','great-vibes':'Great Vibes','dm-serif-display':'DM Serif Display','space-grotesk':'Space Grotesk','baloo-2':'Baloo 2','sacramento':'Sacramento','poppins':'Poppins'}
out = []; os.makedirs('fonts', exist_ok=True)
for pk, fam in fams.items():
    ws = {}
    for f in glob.glob(f'node_modules/@fontsource/{pk}/files/{pk}-latin-*-normal.woff2'):
        m = re.search(r'-latin-(\d+)-normal', f)
        if m: ws[int(m.group(1))] = f
    for w in sorted(ws):
        if w not in (400, 500, 600, 700) and len(ws) > 1: continue
        dst = 'fonts/' + os.path.basename(ws[w]); shutil.copy(ws[w], dst)
        out.append(f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(/{dst}) format('woff2');}}")
open('fonts.css', 'w').write('\n'.join(out)); print(len(out), 'fontes')
