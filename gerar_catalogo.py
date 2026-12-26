"""Gera catalog.json a partir dos pacotes .kapp publicados em apps/."""
from pathlib import Path
import json, re
ROOT = Path(__file__).resolve().parent
items = []
ids = set()
for p in sorted((ROOT / 'apps').rglob('*.kapp')):
    a = json.loads(p.read_text(encoding='utf-8'))
    assert p.stat().st_size <= 2 * 1024 * 1024, f'Pacote grande demais: {p}'
    assert a.get('format') == 'kairo-app/1' and re.fullmatch(r'[a-z0-9][a-z0-9.-]{2,63}', a['id']), f'Pacote inválido: {p}'
    assert re.fullmatch(r'\d+\.\d+\.\d+', a['version']) and a['name'].strip() and a['html'].strip(), f'Dados inválidos: {p}'
    assert a['id'] not in ids, f'ID duplicado: {a["id"]}'
    ids.add(a['id'])
    icon = next((p.parent / n for n in ('icon.png','icon.webp','icon.jpg','icon.jpeg','icon.gif') if (p.parent / n).is_file()), None)
    url = icon.relative_to(ROOT).as_posix() if icon else a.get('icon', '') if a.get('icon','').startswith('https://') else ''
    items.append(dict(id=a['id'],name=a['name'],version=a['version'],description=a.get('description',''),icon=url,package=p.relative_to(ROOT).as_posix()))
(ROOT / 'catalog.json').write_text(json.dumps({'format':'kairo-catalog/1','apps':items},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(f'{len(items)} aplicativo(s) no catálogo.')
