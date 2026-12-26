import argparse, json, base64, mimetypes, pathlib
p=argparse.ArgumentParser();p.add_argument('--id',required=True);p.add_argument('--name',required=True);p.add_argument('--version',default='1.0.0');p.add_argument('--description',default='');p.add_argument('--html',required=True);p.add_argument('--icon',required=True);p.add_argument('--out',required=True);a=p.parse_args()
if a.icon.startswith('https://'): icon=a.icon
else:
 f=pathlib.Path(a.icon);mime=mimetypes.guess_type(f.name)[0];assert mime in ('image/png','image/jpeg','image/webp','image/gif') and f.stat().st_size<=524288, 'Ícone inválido';icon='data:'+mime+';base64,'+base64.b64encode(f.read_bytes()).decode()
obj=dict(format='kairo-app/1',id=a.id,name=a.name,version=a.version,description=a.description,icon=icon,html=pathlib.Path(a.html).read_text(encoding='utf-8'));raw=json.dumps(obj,ensure_ascii=False,indent=2);assert len(raw.encode())<=2097152,'Pacote grande demais';pathlib.Path(a.out).write_text(raw,encoding='utf-8')
