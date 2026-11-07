"""Generate static site directories from this repository's catalog.json.
Usage: python sync-catalog.py /path/to/site /path/to/another-site
Review and commit each checkout normally; this script never pushes.
"""
from pathlib import Path
import json,html,re,sys
source=Path(__file__).with_name('catalog.json')
catalog=json.loads(source.read_text(encoding='utf-8'))
items=''.join('<li><a href="'+html.escape(url,quote=True)+'">'+html.escape(name)+'</a><small>'+html.escape(description)+'</small></li>' for name,url,description in catalog)
for arg in sys.argv[1:]:
 root=Path(arg).resolve()
 for path in root.glob('*.html'):
  text=path.read_text(encoding='utf-8')
  text,count=re.subn(r'(<ul class="network-catalog">)[\s\S]*?(</ul>)',lambda m:m[1]+items+m[2],text)
  if count:path.write_text(text,encoding='utf-8')
 (root/'catalog.json').write_text(source.read_text(encoding='utf-8'),encoding='utf-8')
 print(root)
