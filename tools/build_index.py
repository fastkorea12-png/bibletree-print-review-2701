"""HTML을 생성한다. 승인된 새 기록 서버가 준비되기 전에는 로컬 저장 모드만 사용."""
from pathlib import Path
import json,sys
root=Path(__file__).resolve().parents[1]
config=json.loads((root/'review-config.json').read_text())
assert config['mode'] in ('local','remote')
if config['mode']=='remote':
    assert config['sheetUrl'].startswith('https://script.google.com/macros/s/'), '승인된 새 배포 주소 필요'
data=json.loads((root/'data.json').read_text())
assert len(data['books'])==4 and all(len(b['spreads'])==63 for b in data['books'])
for book in data['books']:
    assert [p for s in book['spreads'] for p in s['pages']]==list(range(1,125))
    assert book['apiCode']==config['bookCodes'][book['code']]
template=(root/'tools/template.html').read_text()
template=template.replace('/*DATA*/',json.dumps(data,ensure_ascii=False),1).replace('/*CONFIG*/',json.dumps(config,ensure_ascii=False),1)
template=template.replace('</style>\n\n','</style>\n<style>body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>\n</head>\n<body>\n',1)
head='<!doctype html>\n<html lang="ko">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n<meta name="robots" content="noindex">\n'
html=head+template+'\n</body>\n</html>\n'
(root/'index.html').write_text(html)
print('wrote index.html',len(html),'mode',config['mode'])
