"""공개 주소 점검. 사용: python3 tests/verify_public.py hash|view|roundtrip [주소]
hash: index.html과 그림 260개가 로컬과 같은지. view: 390·1280 폭에서 4권 63펼침 전부 로드.
roundtrip: 의견 저장 → 새로고침 조회 → 화면에서 삭제(자기 기록만)."""
import asyncio, concurrent.futures as cf, hashlib, json, sys, time, urllib.request
from pathlib import Path
root = Path(__file__).resolve().parents[1]
conf = json.loads((root / 'review-config.json').read_text())
mode = sys.argv[1]
URL = (sys.argv[2] if len(sys.argv) > 2 else conf['publicUrl']).rstrip('/') + '/'
API = conf['sheetUrl']
SHOTS = Path('/tmp/wr/shots')

def get(u):
    for k in range(3):
        try:
            req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
            return urllib.request.urlopen(req, timeout=30).read()
        except Exception:
            if k == 2: raise
            time.sleep(1)

def notes(): return json.loads(get(API + f'?t={time.time()}'))['notes']

def check_hash():
    files = ['index.html'] + sorted(str(p.relative_to(root)) for p in (root / 'img').rglob('*.jpg'))
    sha = lambda b: hashlib.sha256(b).hexdigest()
    def one(f): return f, sha(get(URL + ('' if f == 'index.html' else f))) == sha((root / f).read_bytes())
    with cf.ThreadPoolExecutor(12) as ex: res = list(ex.map(one, files))
    bad = [f for f, ok in res if not ok]
    print(f'hash: {len(res) - len(bad)}/{len(res)} 일치', bad)
    assert not bad and len(res) == 261

async def open_page(br, width, book='low'):
    ctx = await br.new_context(viewport={'width': width, 'height': 844 if width < 600 else 900})
    await ctx.add_init_script(f"if(!localStorage.getItem('bt2701-name')){{localStorage.setItem('bt2701-name',JSON.stringify('자동점검'));localStorage.setItem('bt2701-book','{book}')}}")
    page = await ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)))
    page.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    await page.goto(URL, wait_until='domcontentloaded')
    return page, errs

async def view(br, width, book):
    page, errs = await open_page(br, width, book)
    r = await page.evaluate("""async () => {
      const im = document.getElementById('v-img'), bad = [], pages = [];
      for (let i = 0; i < 63; i++) { show(i);
        try { await im.decode(); } catch (e) { bad.push(i); }
        if (im.naturalWidth !== book.pw * 2 || !im.getBoundingClientRect().width) bad.push(i);
        pages.push(...book.spreads[i].pages); }
      show(3); await im.decode();
      const cv = document.getElementById('cv-pic'); cv.loading = 'eager'; await cv.decode();
      return {book: book.code, bad, pages: pages.length, overflow: document.documentElement.scrollWidth - innerWidth}; }""")
    await page.locator('#read').scroll_into_view_if_needed()
    await page.screenshot(path=str(SHOTS / f'{book}_{width}.png'))
    print('view', width, r, 'errors', errs, flush=True)
    assert r['book'] == book and not r['bad'] and r['pages'] == 124 and r['overflow'] <= 0 and not errs

async def roundtrip(br, width):
    before = {n['id'] for n in notes()}
    page, errs = await open_page(br, width)
    mark = f'자동 점검 {width}폭 {int(time.time())}'
    try:
        await page.wait_for_function('loaded')
        await page.click('label.st-memo')
        await page.fill('#p-text', mark); await page.click('#p-send')
        note = page.locator('#p-thread .note', has_text=mark)
        await note.wait_for(timeout=25000)
        saved = [n for n in notes() if n.get('text') == mark]; assert len(saved) == 1
        await page.reload(wait_until='domcontentloaded'); await note.wait_for(timeout=25000)
        await note.get_by_role('button', name='지우기').click()
        await note.wait_for(state='detached', timeout=25000)
    finally:
        tok = await page.evaluate('token')
        for n in notes():
            if n.get('text') == mark:
                body = json.dumps({'action': 'delete', 'id': n['id'], 'token': tok}).encode()
                urllib.request.urlopen(urllib.request.Request(API, body, {'Content-Type': 'text/plain'}), timeout=30)
                print('화면 삭제가 안 되어 직접 지움', n['id'])
    left = [n for n in notes() if n.get('text') == mark]
    gone = before - {n['id'] for n in notes()}
    print('roundtrip', width, saved[0]['book'], 'spread', saved[0]['spread'], '저장·새로고침 조회·삭제 통과, 남은 테스트', len(left), '사라진 기존 의견', len(gone), 'errors', errs, flush=True)
    assert not left and not gone and not errs

async def browser():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        br = await p.chromium.launch(headless=True)
        if mode == 'view': await asyncio.gather(*(view(br, w, b) for w in (390, 1280) for b in ('low', 'high', 'teen', 'young')))
        else:
            for w in (390, 1280): await roundtrip(br, w)
        await br.close()

if mode == 'hash': check_hash()
else:
    SHOTS.mkdir(parents=True, exist_ok=True); asyncio.run(browser())
print('PASS', mode, URL)
