# 바이블트리 2027년 1–2월 인쇄 검수 웹

11–12월 검수 웹의 화면과 동작을 복사했습니다. 12/22 사용자 승인으로 새 GitHub 공개 저장소·Pages와 새 기록 시트·전용 탭·시트에 묶인 별도 Apps Script 프로젝트를 만들었습니다. 사용자가 Google 권한 승인을 직접 완료했으며 새 기록 서버를 연결했습니다. 공개 페이지에서 테스트 의견 저장·새로고침 조회·삭제 왕복을 확인했고 테스트 기록은 모두 삭제했습니다.

- 공개 주소: https://bibletree-review-2701.pages.dev/ (Cloudflare Pages, 프로젝트 `bibletree-review-2701`)
- 이전 주소: https://fastkorea12-png.github.io/bibletree-print-review-2701/ (사용자 확인 뒤 종료 예정, 아직 열려 있음)
- 저장소: https://github.com/fastkorea12-png/bibletree-print-review-2701
- 새 기록 시트: https://docs.google.com/spreadsheets/d/1d3HA86QcbwsnnnKQ2nvkwTEo1Q7S_ydoyL-AX8NrtgA/edit
- 새 Apps Script 프로젝트: https://script.google.com/home/projects/13l5CZg1kBO2sgdDvmTB4RFjqE5mp4CBQZtN2j5ovrAS0ncvxUuNIWj7j/edit
- Apps Script 웹 앱 주소: https://script.google.com/macros/s/AKfycbwpepueY_g4Yd2qHixsk-mgkxv48DWVDWgE8RZF3QzxtDRb5tNR4r1sNVXL6Dm5TGRgZg/exec
- 저장·조회·삭제 왕복: **통과**. 공개 UI 저장 → 새로고침 조회 → 본인 삭제, 익명 GET 최종 notes=[] 확인(테스트 기록 0건).
- 로컬 주소: http://127.0.0.1:8271/
- 원본 조판 폴더: `/Users/kimchoongman/orca/projects/바이블트리/집필/2027-01-02_인쇄`
- 현재 기록 모드: **remote**. 이름·확인·의견은 새 1–2월 전용 시트에 공유 저장됩니다.
- 4권 모두 124면, 하루 2면. **각 63펼침**입니다. `1 / 2–3 / … / 122–123 / 124`는 단면 2개 + 61쌍이므로 62가 아닌 63입니다. 4권 전체 252개 펼침 그림에 모든 면을 한 번씩 담았습니다.
- 표지는 12/23 승인된 A안 눈 속에 뿌리내린 나무·골로새서 2:7을 `pdf/표지/`에서 읽습니다. 제목 없음은 기존 승인을 유지하며 책등 6.17mm·그림 해상도는 검수용입니다. 승인된 여는 글(4권 3쪽)과 청소년·청년 말씀 지도(122쪽)를 12/22 저녁에 반영했습니다.

## 다시 만드는 법

Python 3, Pillow, Poppler(`pdftoppm`), Typst 및 본문 조판 의존성이 필요합니다.

1. 원고·도착한 삽화를 반영해 본문 PDF를 만듭니다. 승인 표지를 바꿀 때만 같은 명령 뒤에 `표지`를 붙여 별도 빌드합니다.

```sh
python3 '/Users/kimchoongman/orca/projects/바이블트리/집필/2027-01-02_인쇄/build_2027.py'
```

2. 이 저장소에서 펼침 JPEG·썸네일·현재 표지 그림을 만들고 HTML을 갱신합니다.

```sh
cd /Users/kimchoongman/orca/projects/bibletree-print-review-2701
python3 tools/make_site.py . _tmp/pages
python3 tools/build_index.py
node tests/apps_script_test.cjs
python3 -m http.server 8271 --bind 127.0.0.1
```

`make_site.py`는 PDF SHA-256이 바뀌면 해당 책의 임시 면 PNG를 다시 만듭니다. 기존 임시 이미지가 남아 있어도 새 PDF를 놓치지 않습니다. `data.json`에 원본 PDF 해시와 API 책 코드를 저장합니다. `_tmp/`는 공개하지 않습니다.

Orca의 `BibleTree 2701 review` 터미널에서 로컬 서버를 유지합니다. 종료하려면 해당 터미널에서 Ctrl+C를 누릅니다.

## Cloudflare에 다시 배포하는 법

`build_index.py`까지 끝낸 뒤 실행합니다. `index.html`과 `img/`(260개)만 임시 폴더에 모아 올리므로 문서·도구·테스트·Apps Script는 공개되지 않습니다. 검색 제외(noindex)도 함께 적용됩니다.

```sh
cd /Users/kimchoongman/orca/projects/bibletree-print-review-2701
DRY_RUN=1 tools/deploy_pages.sh   # 올릴 파일만 확인
tools/deploy_pages.sh             # 배포
python3 tests/verify_public.py hash        # 로컬과 파일이 같은지
python3 tests/verify_public.py view        # 390·1280 폭 4권 전체 펼침
python3 tests/verify_public.py roundtrip   # 의견 저장·조회·삭제(자기 기록만)
```

- wrangler는 npx로만 쓰고 전역 설치하지 않습니다. 로그인 확인은 `npx -y wrangler@4 whoami`.
- GitHub에 push해도 Cloudflare에는 자동 배포되지 않습니다. 이전 주소가 살아 있는 동안에는 push와 배포를 둘 다 해야 내용이 같습니다.

## 맞춤 주소를 붙일 때 (아직 신청하지 않음)

후보 `review.bibletree.healthyeduministry.com`. 순서를 지켜야 합니다. Cloudflare 등록 전에 CNAME부터 넣으면 522 오류가 납니다.

1. Cloudflare 대시보드 → Workers & Pages → bibletree-review-2701 → Custom domains → Set up a custom domain → 주소 입력 → Continue.
2. 도메인 관리자가 AWS Route53의 `healthyeduministry.com` 영역에 추가: 유형 `CNAME`, 이름 `review.bibletree`, 값 `bibletree-review-2701.pages.dev`.
3. 연결 확인 뒤 `review-config.json`의 `publicUrl`을 바꾸고 다시 빌드·배포.

하위 주소라 네임서버는 옮기지 않아도 됩니다. 2026-12-22 조회에서 이 도메인에 CAA 레코드와 같은 이름의 기존 레코드는 없었습니다. 공식 문서: https://developers.cloudflare.com/pages/configuration/custom-domains/

## 이름·확인·의견 기능

이름 입력, 연령 선택, 펼침 선택·이전/다음, 펼침별 확인, Enter로 확인하고 다음, 4권 같이 보기와 4권 확인, 수정 의견·메모, 본인 기록 삭제를 기존 화면 그대로 제공합니다. 로컬 기록의 저장 키는 `bt2701-*`로 분리해 11–12월 이름·기록·확인 상태와 충돌하지 않습니다.

## 의견 기록 분리

기준 `apps-script/Code_1112_reference.txt`는 첫 시트를 고정 사용하고 `low/high/teen/young` 등만 허용합니다. 그대로 연결하면 새 호에 대한 명확한 구분이 없으므로 이 웹은 기존 배포 URL을 사용하지 않습니다.

준비한 `apps-script/Code.gs`는 다음 세 겹으로 분리합니다.

| 화면 연령 코드 | 서버 책 코드 | 전용 탭 |
|---|---|---|
| low | kr2701_low | 검수_2027_01-02_KR |
| high | kr2701_high | 검수_2027_01-02_KR |
| teen | kr2701_teen | 검수_2027_01-02_KR |
| young | kr2701_young | 검수_2027_01-02_KR |

- 새 호 전용 스프레드시트와 새 바운드 Apps Script 프로젝트를 사용합니다. 기존 11–12월 시트·프로젝트·배포는 변경하지 않았습니다.
- 전용 탭이 없으면 오류로 멈춥니다. 첫 시트로 대체하거나 자동 생성하지 않습니다.
- 조회·삭제도 새 책 코드만 대상으로 하고, 펼침 인덱스는 0–62만 허용합니다. 이름·의견의 수식 해석 방지와 본인 토큰 삭제 제한은 기존 방식입니다.
- `setupIssueSheetAfterApproval()`은 **승인 후 수동 실행할 준비 코드**입니다. 아직 실행하지 않았습니다. 8열 헤더를 가진 전용 탭을 생성합니다.
- `node tests/apps_script_test.cjs`는 메모리 시트 대역만 사용하며 외부 API에 접근하지 않습니다. 기존 코드 거부, 별도 탭, 0–62 범위, 기존 호 필터, 본인 삭제, 수식 문자 처리를 검사합니다.

## 승인된 게시 범위와 절차

다음 외부 변경은 12/22 사용자가 승인했습니다. GitHub 생성·push·Pages, 새 시트·프로젝트와 웹 앱 배포를 완료했습니다.

1. GitHub의 새 `bibletree-print-review-2701` 저장소 생성 및 공개 범위 결정.
2. 로컬 파일 git commit·push 및 GitHub Pages 게시 설정.
3. 검수 기록용 새 스프레드시트/전용 탭 생성(또는 기존 스프레드시트에 전용 새 탭 생성).
4. 별도 Apps Script 프로젝트 준비·코드 업로드·웹 앱 배포와 실행 계정/접근 권한 결정.

승인 후 시트에 바인딩된 별도 프로젝트에서 `apps-script/Code.gs`를 적용하고 전용 탭을 준비합니다. 웹 앱을 실행 계정 본인·승인된 공개 접근 범위로 배포해 **새 배포 URL**을 받습니다. 11–12월 프로젝트·배포는 덮어쓰지 않습니다.

`review-config.json`의 `mode`를 `remote`, `sheetUrl`을 새 Apps Script 주소, `publicUrl`을 승인된 Pages 주소로 바꾸고 `python3 tools/build_index.py`를 실행합니다. 로컬에서 새 호 테스트 기록의 저장·조회·삭제와 기존 호 기록 불포함을 확인한 뒤 push·Pages를 게시합니다. 로컬 테스트 기록은 서버로 자동 전송되지 않습니다.

이미지는 GitHub Pages 게시에 필요한 웹용 JPEG이며 인쇄 원본 PNG/PDF는 이 저장소에 복사하지 않습니다. 게시 전 `git status`, 이미지 로드, 이름 입력, Enter 이동, 4권 비교, 실제 새 시트 왕복 저장을 확인합니다.

## 검증 기록

재조판 수치·브라우저 검사·화면 PNG 경로는 `검증결과.md`에 기록합니다. 현재 상태와 다음 작업은 `진행상황.md`를 읽습니다.

59장 삽화를 반영한 최신 본문/웹 그림 게시를 완료했습니다. 4권 각 124면·63펼침, 넘침·빈 면·본문 불일치·겹침·여백 침범 0이며 미반영 날짜 삽화는 없습니다. 사용자 생성 예비 배포(제목 없음, 버전 2, 식별 힌트 AKfycbzeE7…sA/exec)는 변경하지 않았고 deployment.json에만 기록했습니다.
