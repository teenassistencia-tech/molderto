# URLs estáticas por modelo/estrutura em en/es (mesma regra no build_pages, build_i18n e site.js: campos sen/ses no catalogo.json)
import json, os, re, unicodedata
TOOLS = os.path.dirname(os.path.abspath(__file__))
N = json.load(open(os.path.join(TOOLS, 'i18n_nomes.json'), encoding='utf-8'))
def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')[:70].strip('-')
def nome_es(x):
    k = x.get('id') or x.get('c')
    return (N['modelos'] if 'id' in x else N['estruturas']).get(k) or x['en']
PREF = {('en', 'm'): '/en/dieline/', ('es', 'm'): '/es/troquel/', ('en', 'e'): '/en/structure/', ('es', 'e'): '/es/estructura/'}
def url(lang, x):
    k = x.get('id') or x.get('c'); t = 'm' if 'id' in x else 'e'
    return PREF[(lang, t)] + k.lower() + '-' + slug(x['en'] if lang == 'en' else nome_es(x))
