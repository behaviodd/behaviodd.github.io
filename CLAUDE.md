# behaviodd.github.io

천지영의 개인 포트폴리오·블로그. Jekyll로 만들고 GitHub Pages가 `main`에서 직접 빌드합니다.

## 빠른 시작

```bash
# macOS 기본 ruby(2.6)로는 안 됩니다. Jekyll 4.4가 필요합니다.
brew install ruby
export PATH="/opt/homebrew/opt/ruby/bin:$PATH"
gem install bundler && bundle install

bundle exec jekyll serve --port 4000 --host 127.0.0.1   # http://127.0.0.1:4000
```

## 반드시 지킬 것

### GitHub 계정은 `behaviodd`

이 저장소는 **개인 계정** 소유입니다. 회사 계정(`cibo-ship-it`)으로 푸시하면 **403으로 거부**됩니다.

```bash
gh auth status                 # Active account: true 가 behaviodd 인지 먼저 확인
gh auth switch -u behaviodd    # 아니면 전환
```

`~/.gitconfig`가 github.com 자격증명을 `gh auth git-credential`에 맡기는 구성이면 **gh의 활성 계정이 그대로 푸시에 쓰입니다.** 회사 작업과 번갈아 한다면 푸시 전에 매번 확인하세요. 커밋 작성자도 `behaviodd <behaviodd@gmail.com>`입니다.

### Jekyll 플러그인 금지

Pages 레거시 빌드는 화이트리스트 밖의 플러그인을 **조용히 무시**합니다. 로컬에서만 되고 배포하면 깨집니다. 본문 확장은 두 가지만 씁니다.

- kramdown IAL — `{: .narrow}` 처럼 클래스 붙이기
- `_includes/*.html` — `figure.html`, `note.html`, `article-card.html` 등

### 배포 = `main` 푸시

```bash
git push origin main
gh api repos/behaviodd/behaviodd.github.io/pages/builds/latest \
  --jq '"\(.status) \(.commit[0:7]) \(.error.message // "")"'   # built 면 성공, 30초~1분
```

## 레이아웃 규칙

`assets/css/portfolio.css` **한 파일**에 모두 들어 있습니다. Figma 블로그의 그리드를 그대로 따릅니다.

| 토큰 | 값 | 뜻 |
|---|---|---|
| `--shell` | 1632px | 바깥 컨테이너 (`390×4 + 24×3`) |
| `--col` | 804px | 본문 글줄 (2단), 가운데 정렬 |
| `--unit` | 390px | 카드 한 칸 |
| `--gutter` | 24px | 칸 사이 |
| `--wide` | `min(1632px, 100vw - 48px)` | 넓은 그림·표 |
| `--figure-max-w` | `min(1218px, 100vw - 48px)` | **이미지 최대 가로** (3단). 넓은 단에 놓여도 이 폭을 넘지 않음 |
| `--figure-max-h` | `80svh` | **이미지 최대 세로**. 정사각·세로로 긴 그림이 화면을 다 덮지 않게 |

본문(`.prose`)과 표지(`.cover`)는 `--col` 폭으로 **가운데 정렬**입니다. `margin` 단축 속성으로 덮어쓰지 않도록 주의하세요.

## 글 쓰기

- 서식 전체를 보여 주는 기준 글: **`/markdown/`** (`markdown.md`, `sitemap: false`)
- 규약 문서: **`docs/POST_FORMAT.md`**
- 케이스 스터디는 `_work/`, 작업기는 `_posts/`

자주 쓰는 블록:

| 클래스 | 용도 |
|---|---|
| `wide-figure ds-table` | 본문에 넣는 데이터 표 (안쪽을 `.scroll`로 감싸 좁은 화면 대응) |
| `wide-figure ds-demo` | `assets/work/ds/*.html` 를 iframe으로 띄우는 인터랙티브 데모 |
| `wide-figure ds-stats` | 숫자 카드 그리드 |
| `{% include figure.html src=… alt=… caption=… %}` | 일반 그림 (`width`는 `wide`/`text`/`narrow`) |

## 이미지 원칙

- **그림 최대 크기 = 가로 3단(1218px) · 세로 화면 80%.** 표(`ds-table`)·인터랙티브 데모(`ds-demo`)는 `--wide`를 그대로 쓰고, 이미지만 이 상한을 따릅니다. 스크린샷은 1218px의 2배 이상(가로 2436px+)으로 내보내면 레티나에서도 또렷합니다.
- **원본보다 크게 표시하지 않습니다.** 1568px 그림을 1632px로 늘리면 흐려집니다. 2배 화면까지 고려하면 넓은 그림은 3264px가 필요합니다.
- **표를 스크린샷으로 넣지 않습니다.** 진짜 HTML 표가 더 또렷하고, 복사·검색되고, 가볍습니다 (`ds-table`).
- 평면 도형(아이콘·스와치)은 **SVG**로 만듭니다 — `assets/work/ds-thumb/*.svg` 참고.
- 바꾼 뒤에는 브라우저에서 `naturalWidth / 표시폭` 비율을 실제로 재서 1 미만이 없는지 확인하세요.

## 확인 습관

눈으로 보지 말고 DOM 사각형을 재세요. 가운데 정렬·폭·넘침은 전부 측정으로 확인할 수 있습니다.

```js
const shell = document.querySelector('.mast-inner').getBoundingClientRect();
const r = el.getBoundingClientRect();
Math.abs((r.left - shell.left) - (shell.right - r.right)) < 2   // 가운데인가
document.documentElement.scrollWidth > document.documentElement.clientWidth  // 가로 넘침
```

## 함정

- `:only-child`는 **텍스트 노드를 세지 않습니다.** `p > a:only-child`는 "문장 중간에 링크 하나뿐인 문단"에도 걸립니다.
- `include.size`는 Liquid 내장이라 파라미터 이름으로 쓸 수 없습니다 (`figure.html`은 `width`를 씁니다).
- CSS 그리드의 `auto-fill`은 빈 트랙을 만들어 **왼쪽으로 쏠려 보입니다.** 항목 수가 유동적이면 `auto-fit` + `justify-content: center`.
- `work-hours-calculator/`는 React 소스이고, 배포본은 `/work-hours/`에 **빌드해서 커밋**해야 반영됩니다.
- `assets/documents/*.pdf`는 `.gitignore`에 있습니다. 개인 PDF를 다시 커밋하지 마세요.

더 자세한 이력과 현재 진행 상황은 `docs/HANDOFF.md`에 있습니다.
