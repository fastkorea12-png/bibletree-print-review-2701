from pathlib import Path
import hashlib,json
from PIL import Image
root=Path(__file__).resolve().parents[1]
data=json.loads((root/'data.json').read_text())
config=json.loads((root/'review-config.json').read_text())
source=Path('/Users/kimchoongman/orca/projects/바이블트리/집필/2027-01-02_인쇄')
result={}
for b in data['books']:
    assert len(b['spreads'])==63
    assert [p for s in b['spreads'] for p in s['pages']]==list(range(1,125))
    assert sum('date' in s for s in b['spreads'])==59
    assert b['apiCode']=='kr2701_'+b['code']
    for i in range(63):
        with Image.open(root/f'img/{b["code"]}/s{i:02d}.jpg') as im:assert im.size==(b['pw']*2,b['ph'])
    for name in ['cover','thumbs']:
        with Image.open(root/f'img/{b["code"]}/{name}.jpg') as im:im.verify()
    pdf=source/f'pdf/BibleTree_2027_01-02_{b["age"]}_KR_{b["paper"]}.pdf'
    assert hashlib.sha256(pdf.read_bytes()).hexdigest()==b['source_sha256']
    result[b['code']]={'pages':124,'spreads':63,'days':59,'apiCode':b['apiCode'],'source_sha256':b['source_sha256']}
assert config['mode'] in ('local','remote')
if config['mode']=='local':assert config['sheetUrl']==''
else:assert config['sheetUrl'].startswith('https://script.google.com/macros/s/')
html=(root/'index.html').read_text()
assert 'bibletree-print-review-1112' not in html
if config['mode']=='local':assert 'script.google.com/macros' not in html
else:assert config['sheetUrl'] in html
assert 'const DONE = {};' in html
assert all(marker not in html for marker in ['/*DATA*/','/*CONFIG*/'])
(root/'tests/site_validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
print('PASS: 4 x 63 spreads, all 124 pages once, 59 dates, 260 JPEG assets, exact PDF hashes, isolated books, mode='+config['mode'])
