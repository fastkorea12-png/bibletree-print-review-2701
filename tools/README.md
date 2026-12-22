# 생성 도구

- `make_site.py . _tmp/pages`: 4권 본문 PDF → 면 캐시 PNG → 63펼침 JPEG/책, 썸네일 스프라이트, 기존 펼침 표지 JPEG, `data.json`.
- `build_index.py`: `data.json`, `review-config.json`, `template.html` → `index.html`.
- 현재는 승인된 새 Apps Script를 사용하는 remote 모드입니다. 개발용 local 모드에서는 Apps Script 요청을 보내지 않습니다. 갱신 절차는 루트 README를 따릅니다.

템플릿 수정 뒤에는 HTML만 다시 만들면 됩니다. PDF가 바뀌면 반드시 그림부터 다시 만드세요.
