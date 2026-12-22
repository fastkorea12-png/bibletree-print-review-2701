#!/bin/sh
# 검수 웹을 Cloudflare Pages(bibletree-review-2701)에 배포한다.
# 페이지가 실제로 읽는 index.html과 img/만 임시 폴더에 모아 올린다.
set -eu
PROJECT=bibletree-review-2701
ROOT=$(cd "$(dirname "$0")/.." && pwd)
STAGE=$(mktemp -d)
trap 'rm -rf "$STAGE"' EXIT
mkdir "$STAGE/site"
cp "$ROOT/index.html" "$STAGE/site/"
(cd "$ROOT" && find img -type f -name '*.jpg' | tar cf - -T -) | tar xf - -C "$STAGE/site"
printf '/*\n  X-Robots-Tag: noindex\n' > "$STAGE/site/_headers"
printf '<!doctype html><html lang="ko"><meta charset="utf-8"><meta name="robots" content="noindex"><title>없는 주소</title><p>없는 주소입니다. <a href="/">검수 페이지로 가기</a></p></html>\n' > "$STAGE/site/404.html"
grep -q '<meta name="robots" content="noindex">' "$STAGE/site/index.html"
N=$(find "$STAGE/site/img" -type f | wc -l | tr -d ' ')
[ "$N" = 260 ] || { echo "그림이 260개가 아닙니다: $N"; exit 1; }
cd "$STAGE"
if [ "${DRY_RUN:-}" = 1 ]; then find site -type f | grep -v '/img/'; echo "img $N"; exit 0; fi
npx -y wrangler@4 pages deploy site --project-name "$PROJECT" --branch main
