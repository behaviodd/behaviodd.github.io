# 블로그 작업 인수인계

최종 업데이트: 2026-12-04 (Asia/Seoul)

> **새 컴퓨터에서 시작한다면 저장소 루트의 `CLAUDE.md`를 먼저 읽으세요.**
> 환경 세팅(ruby·bundler·계정), 레이아웃 토큰, 이미지 원칙, 함정이 거기 정리돼 있습니다.

## 현재 상태 (2026-12-04)

| | |
|---|---|
| 공개 사이트 | https://behaviodd.github.io/ |
| 저장소 | `behaviodd/behaviodd.github.io` (개인 계정) |
| 로컬 `main` | `147d595` — **아직 푸시하지 않았습니다** (그리드 가변화 + 이 문서, 2커밋) |
| `origin/main` | `df14da4` — Pages 배포 `built` 확인 |
| `portfolio-update` | `92e79e2` — `main`보다 뒤처진 가지 |
| 작업 트리 | 깨끗함 (미커밋·미추적 없음) |

**내일 먼저 할 일: `git push origin main`.** 푸시하지 않으면 공개 사이트에 그리드 변경이 반영되지 않습니다.

새 컴퓨터에서는 그냥 클론하면 최신 상태입니다.

```bash
git clone https://github.com/behaviodd/behaviodd.github.io.git
```

## 직전 작업 — 목록 카드 그리드 가변화 (`147d595`)

- `.card-grid`의 `minmax` 최대값이 **390px 고정**이라 열 개수만 바뀌고 카드 폭은 안 늘어났습니다. `justify-content: start`까지 겹쳐서 남는 공간이 전부 오른쪽에 몰렸습니다 — 뷰포트 820px에서 772px 컨테이너에 390px 카드 하나, 오른쪽 382px이 비었습니다.
- `repeat(auto-fit, minmax(min(100%, var(--card-min)), 1fr))`으로 바꾸고 `--card-min: 340px` 토큰을 새로 뒀습니다. `--unit`(390px)은 본문 그림·마진노트가 함께 쓰므로 건드리지 않았습니다.
- 하한을 340px로 낮춘 이유는 열이 더 이른 폭에서 늘어나 카드가 과하게 커지지 않게 하려는 것입니다. 큰 화면(1632px)은 전과 같은 4열 390px이고, 820px는 1열 772px → **2열 374px**로 바뀝니다. 가장 큰 카드는 652px(뷰포트 700px).
- **`_includes/article-card.html`의 썸네일 `sizes`가 `390px` 하드코딩이었습니다.** 카드가 커지면 브라우저가 `800w`를 골라 2배 화면에서 흐려지므로 실제 트랙 폭 식으로 교체했습니다. 열 수가 바뀌는 지점은 뷰포트 1480·1116·752px입니다.
- 검증: 뷰포트 320~2560px 전 구간에서 `sizes` 값과 실제 트랙 폭 **오차 0px**, 모든 구간의 2배 요구가 표지 원본 1440px 이내. 브라우저 육안 확인은 아직 못 했습니다.
- **그리드를 다시 건드리면 `sizes`도 같이 고쳐야 합니다.** 양쪽에 그 취지를 주석으로 남겼습니다.

## 그 앞 작업 — 사이트 구조 개편과 다국어 (2026-12-04, 20커밋)

하루에 20커밋(`7381bf0..df14da4`, 173파일 +8501/−603). 글 13편을 손보면서 사이트 구조를 바꿨습니다.

### works / lab 분리

- 상단 메뉴는 **`works` · `lab` · `resume`** 세 개입니다.
- 글은 `_work/` 한 컬렉션에 두고 front matter의 **`kind`** 로 갈립니다. `kind` 없음이면 Case Studies(`/works/`, `order` 1~6, 6편), `kind: lab`이면 AI Lab(`/lab/`, `order` 11~17, 파일 7개 중 6개 공개).
- 목록은 `hidden != true`인 글만 싣습니다. **`_work/photobooth.md`가 `hidden: true`** 로 빠져 있고 주소(`/blog/photobooth/`)는 살아 있습니다. 다시 올리려면 이 줄을 지우세요.
- 홈(`/`)은 파라미터 없이 `article-grid.html`을 불러 Case Studies 6편 전부와 AI Lab 앞 3편 + '실험 N편 더 보기' 칸을 보여 줍니다(2026-12-10 변경). `/works/`·`/lab/`만 쓰는 게 아닙니다.
- Case Studies 앞 2편(order 순, 전체가 7·11편처럼 4로 나눠 3이 남으면 3편)은 대표 카드(`lead`)로 설명 대신 `tldr`을 펼칩니다. 대표 3편은 1480px 이상 3열, 그 아래는 첫 편이 가로형으로 한 줄을 씁니다. 칸이 4개인 목록은 `.card-grid.is-quad`로 2열·4열만 씁니다. 그리드를 바꾸면 `article-card.html`의 `sizes` 세 벌도 같이 고치세요.
- `/works/`·`/lab/`처럼 섹션 제목이 없는 목록에서는 카드 제목이 h2입니다(h1 → h3 건너뜀 방지).
- `/works/`와 `/lab/`은 `{% include article-grid.html only='cases' %}` / `only='lab'`로 같은 목록 틀을 공유합니다. 파라미터를 안 주면 두 그룹이 소제목과 함께 한 페이지에 다 나옵니다.
- 포지셔닝 문구는 `_data/i18n.yml`의 `pitch`(/works/ 머리), `lab_sub`(lab)입니다. 홈 소개는 2026-12-10부터 `_includes/home-intro.html`이 `claims`(주장 두 줄 + 근거 글 slug)·`proof_labels`·`resume_cta`를 읽습니다. 피치를 고칠 때는 `pitch`와 `claims`를 함께 맞추세요.
- 케이스 스터디 6편에 상단 3줄 요약(`tldr` front matter)을 넣고 카드 설명을 성과 중심으로 고쳤습니다.
- 옛 주소는 리다이렉트로 삽니다 — `/ai-projects/` → `/works/`, `/about/`·`/profile/` → `/resume/`.

### AI 번역판 12편 (영어·일본어)

- 컬렉션이 셋입니다. `_work/`(13편, 한국어 원문) · `_work_en/`(12편) · `_work_ja/`(12편). `_config.yml`에 `work_en`·`work_ja`로 등록했습니다.
- **번역이 없는 건 `_work/photobooth.md` 하나**입니다 (13 − 12). 목록에서 `hidden: true`로 빠져 있어서 번역도 안 만들었습니다. 다시 올릴 때 같이 만들면 됩니다.
- 주소는 번역 파일마다 `permalink`을 명시해 원문 주소에 접두어만 붙입니다. 케이스 스터디는 `/en/work/<slug>/`, AI Lab은 원문이 `/blog/<slug>/`라서 `/en/blog/<slug>/`로 갑니다. 컬렉션 기본 permalink에 의존하면 주소가 어긋납니다.
- 번역 파일은 `lang: en`(또는 `ja`)과 원문을 가리키는 `ref: <slug>`를 함께 갖습니다. `lang`이 없으면 레이아웃이 한국어로 렌더됩니다.
- 번역문 본문 상단에 `{% include ai-notice.html %}`로 AI 번역 고지를 띄웁니다. **레이아웃이 아니라 글마다 직접 넣습니다** — 24편 전부에 들어 있으니 새 번역에도 잊지 마세요. 문구는 `_data/i18n.yml`의 `notice`이고, 한국어에는 이 키가 없어서 원문에는 안 붙습니다.
- UI 문자열 전체가 `_data/i18n.yml`의 `ko`/`en`/`ja`에 모여 있습니다. 새 UI 문구는 세 곳에 함께 넣으세요.
- **검색 노출은 한국어만.** `_layouts/default.html`이 `locale != 'ko'`이고 `layout != 'resume'`이면 `noindex`를 박습니다. `hreflang` 4종(ko·en·ja·x-default)도 resume에만 답니다. AI 번역판이 원문과 중복 색인되는 걸 막는 의도입니다.
- 언어 전환 버튼도 resume 페이지에만 남겼습니다. works 목록과 아티클에는 없습니다.

### Digging Club 탐색 중단

Last.fm API가 Pro 구독을 요구하면서(error 33) 장르 태그가 끊겼습니다. K-POP 필터는 동작하는데 추천할 곡이 남지 않아서, 틀린 결과를 보여 주는 대신 멈추기로 했습니다.

- **`digging.html:1048`의 `const MAINTENANCE = true`가 스위치입니다.** 입력창과 Dig 버튼이 비활성화되고 maintenance 안내가 뜹니다. 되살리려면 `false`로.
- K-POP 차단 목록을 Last.fm에서 떼어 `assets/data/kpop-artists.json`(Apple Music K-Pop 차트 기반)으로 옮겼습니다. 필터 상태와 실패 경고를 화면에 표시합니다.
- 작업기 `_work/digging.md`를 장애 회고 중심으로 재작성하고 인터랙티브 2개(점수 재정규화, 실패 비교)를 넣었습니다. 태그는 "사이드 프로젝트".

### 글 작업

새 글 **`_work/robot-jiyoung.md`**('로봇 지영') 1편을 추가하고 12편을 고쳤습니다 — 당첨자 발표, 당첨관리, global-address, 한 문장 칭찬, 슬립큐브, 삼분의일 디자인 시스템, 사내 리뷰 시스템, 삼분의일 온라인 체험관, Emoji Studio. global-address에서 근거 없는 효과 주장을 뺐고, 마지막에 케이스 스터디 전체의 숫자 일관성·결정 범위·반복 문형을 훑었습니다.

## 수정 위치

| 작업 | 파일 |
| --- | --- |
| 메뉴·공통 레이아웃·`noindex`·`hreflang` | `_layouts/default.html` |
| 공통 스타일 (한 파일에 전부) | `assets/css/portfolio.css` |
| UI 문자열·포지셔닝 문구 (ko/en/ja) | `_data/i18n.yml` |
| resume 내용·렌더링 | `_data/resume.yml`, `_layouts/resume.html` |
| 케이스 스터디·AI Lab 원고 | `_work/` (한국어 원문) · `_work_en/` · `_work_ja/` |
| 목록 틀 (works·lab 공용) | `_includes/article-grid.html`, `_includes/article-card.html` |
| works·lab 페이지 | `works/index.html`, `lab/index.html` (+ `en/`, `ja/` 하위 동일 구조) |
| 작업기 작성 규칙 | `docs/POST_FORMAT.md` |
| 서식 기준 글 | `markdown.md` (`/markdown/`, `sitemap: false`) |
| Digging Club 도구 | `digging.html`, `_layouts/digging.html`, `assets/data/kpop-artists.json` |

## 아직 안 끝난 것

- **`_work/photobooth.md`를 목록에 다시 올릴지 결정이 안 됐습니다.** 올린다면 `hidden: true`를 지우고 영어·일본어 번역도 같이 만들어야 합니다 (`lang`·`ref`·`permalink`·`ai-notice` include를 빠뜨리지 마세요).
- **그리드 가변화의 브라우저 확인.** 창 폭을 1440 → 1200 → 820 → 700px으로 줄여 가며 열 수가 3 → 3 → 2 → 1로 바뀌는지, 오른쪽에 빈 공간이 남지 않는지 보세요. 썸네일은 `naturalWidth / 표시폭`이 1 미만인 게 없어야 합니다(820px에서 2열 374px이면 `800w`가 선택돼 비율 2.14).
- **그 밖의 브라우저 육안 확인도 밀려 있습니다.** 메뉴 3종, 홈의 두 그룹 결합 뷰, 번역판 몇 편, Digging Club maintenance 화면을 실제로 열어 확인하면 좋습니다. 로컬 빌드와 `noindex`·AI 고지 렌더링은 생성된 HTML에서 확인했습니다.
- Figma `🔸 Object styles`에 스켈레톤 프리미티브 다섯 종과 스피너 상세가 더 있습니다. `makestar-design-system.md` 3절(반경·그림자·모션·로딩)을 더 키울 여지가 있습니다.
- Digging Club은 멈춰 있습니다. 되살리려면 Last.fm 유료 구독이나 다른 장르 태그 소스가 필요합니다.
- 퇴근 계산기의 국가 감지 API, 폼 상호작용, 날짜 변경 흐름은 여전히 브라우저 검증 미완료입니다. 열린 탭에서 연도가 바뀌면 공휴일 재조회가 필요할 수 있습니다.

## 알아 둘 것

- **원격 `portfolio-update`(`92e79e2`)는 `main`보다 3커밋 뒤처져 있습니다.** 이어서 쓸 게 아니면 지워도 됩니다.
- 원격에 오래된 `claude/*` 브랜치 3개가 그대로 남아 있습니다 — `update-design-system-post-mw1AP`, `update-matome-keyword-xPjdg`, `work-hours-calculator-l1wy9l`.
- **옛 Mac의 로컬 `main`은 2026-08-07에 멈춘 가지**입니다. 그 컴퓨터에서 이어서 한다면 `main`을 체크아웃하지 말고 `git fetch && git reset --hard origin/main`으로 맞추세요. 새로 클론하면 상관없습니다.
- 푸시 권한은 **`behaviodd` 계정**에만 있습니다. 회사 계정(`cibo-ship-it`)으로 푸시하면 403입니다. `gh auth status`로 활성 계정을 먼저 확인하세요.

---

# 이전 세션 기록

아래는 2026-12-03까지의 기록입니다. 현재 상태와 어긋나는 부분이 있으면 위쪽이 우선입니다.

## 2026-12-03 — 디자인 시스템 글 전면 개편

`_work/makestar-design-system.md` (`/work/makestar-design-system/`)

제목을 **"메이커와 LLM이 같이 쓰는 디자인 시스템과 UX 라이팅"**으로 바꾸고 구조를 다시 짰습니다.

- **문제 정의 3개 → 4개.** "화면마다 다른 말로 안내되는 같은 상황"을 독립 문제로 세웠습니다. 다국어가 글에서 가장 긴 절인데 문제 정의에 예고가 없었습니다.
- **솔루션 7단계 → 8단계.** 3절(반경·그림자·모션·로딩)을 신설했습니다. Figma Vol.2의 `🔸 Object styles` 페이지 내용입니다. 도입부에 대응 관계를 밝혔습니다 — 1~5 화면, 6~7 문구, 8 LLM.
- **결과에 매듭 추가.** 네 가지 문제에 각각 어떻게 답했는지 한 문단. 정량 블록은 "만든 것"(규모)과 "달라진 것"(감수 결과)으로 갈랐습니다.
- **표 스크린샷 5장 → 진짜 HTML 표.** 1568px 이미지를 1632px로 늘려 쓰고 있어 흐렸습니다. 이미지 439KB를 마크업 7KB로 대체했습니다.
- **참고 문서 3종을 발췌로 첨부.** `design.md`의 Agent Rules Card, 번역 작업 지침의 필수 절차, UX 라이팅 지침의 에러 메시지 3단 공식. 모두 펼친 상태이고 끝에 생략한 절 이름을 적었습니다.
- 리스트 썸네일을 SVG 9장 순환(색 토큰 → 상태 → 컴포넌트)으로 교체했습니다.
- 코드블록 다크 테마, 본문 링크 청보라(`--link: #5646d6`, 흰 배경 대비 6.48:1).

이때 "본문이 `design.md`에 구현 체크리스트가 있다고 적는데 확인한 파일에는 그 절이 없다"는 미해결 항목이 있었습니다. **현재 원고에는 해당 문구가 없어 정리된 것으로 봅니다.**

### 이 글이 참고한 외부 자료 — **저장소에 없습니다**

내용은 이미 본문에 옮겨져 있어서 글을 읽거나 고치는 데는 필요 없습니다. **더 확장할 때만** 다시 가져오면 됩니다. 아래 로컬 경로는 **현재 PC에 존재하지 않습니다** (2026-12-04 확인).

| 자료 | 쓰인 곳 |
|---|---|
| `~/Desktop/handoff/xx/design-0618.md` | 8절 `design.md` 발췌 |
| `~/Desktop/handoff/메이크스타국문 UXWriting&번역_지침.md` | 6절 에러 메시지 3단 공식 |
| `~/Downloads/1. 표준 용어.csv` · `2. 자주 쓰는 표현법.csv` · `4. Sample.csv` | 7절 용어표·DeepL 대조표 |
| Figma `hJ5ER4R5Au4EWg4MNSUI3I` node `2042-7647` | 3절 반경·그림자·모션·로딩 |
| 번역 작업 지침 프롬프트 | 7절 발췌 (대화로 전달받음) |

## 2026-11-27 — PDF 삭제와 다국어 resume

작성일: 2026-11-27 (Asia/Seoul) · 다음 작업: 2026-11-28

- 사용자의 개인정보 삭제 요청에 따라 공개 Resume PDF와 링크를 제거했다. PDF가 포함된 과거 main 이력도 승인받아 재작성했고, 해당 PDF를 포함한 이전 Actions 배포 실행과 산출물도 삭제했다.
- `.gitignore`에 `assets/documents/*.pdf`를 추가했다. 개인 PDF를 다시 커밋하지 않는다. 원본은 사용자의 Downloads 폴더에만 있다.
- profile 메뉴는 resume로 변경했다. 한국어 `/resume/`, 영어 `/en/resume/`, 일본어 `/ja/resume/`를 제공한다. `/about/`, `/profile/`은 `/resume/`로 이동한다.
- `_data/resume.yml`에 세 언어의 소개·Philosophy·경력·스킬을 보관하고 `_layouts/resume.html`로 렌더링한다. 한국어 Philosophy는 PDF 원문을 그대로 옮겼으며 이메일·전화번호와 외부 포트폴리오 공유 링크는 포함하지 않았다.
- 사이트 제목은 `CHEON JIYOUNG`이다. 카드와 resume에 스크롤 fade-in, 링크와 메뉴에 마이크로 모션을 적용했다. 모션 줄이기 설정을 지원한다.
- 과거 커밋 원본 주소의 GitHub 캐시는 여전히 응답할 수 있다. GitHub Support 삭제 요청이 추가로 필요하다. 저장소 이력 정리는 GitHub 캐시와 타인의 다운로드 사본 삭제를 보장하지 않는다.
- 주 메뉴의 `필로소피`를 소문자 `profile`로 변경했다. (이후 2026-12-04에 `works`·`lab`·`resume` 구조로 다시 바뀌었다.)
- 공통 레이아웃, Digging Club, OAuth callback, 배송지 데모, 퇴근 계산기에 Pretendard 1.3.9 CDN 스타일시트를 적용했다. Inter·Helvetica Neue·JetBrains Mono 우선 지정을 제거했다. 본문, 폼 입력, 코드 영역도 Pretendard를 사용한다. 시스템 폰트는 CDN 로딩 실패 시 대체 폰트다.
- 퇴근 계산기(커밋 `be3aa64`): 핵심 입력을 남은 인정근무시간·출근 시간으로 정리하고 세부 조정을 접힘 영역으로 옮겼다. `FieldLabel.tsx`의 설명 버튼과 입력 도움말을 추가했다. 국가를 IP API → 브라우저 로캘 → KR 순으로 추정하고 국가별 공휴일을 조회한다. 매시간·탭 복귀 시 현재 날짜를 갱신한다. React 소스와 배포본 `work-hours/`를 함께 커밋했다.
- 검증: `npm test --prefix work-hours-calculator` 2개 파일 13개 테스트 통과. `npm run build --prefix work-hours-calculator` 통과. `bundle exec jekyll build` 통과. `git diff --check` 통과.
- 환경 세팅 전의 미커밋 수정 백업은 이 PC의 `/Users/alex/behaviodd-backups/20261127-210406/`에 있다. Git 저장소에는 포함하지 않는다.

---

## 작업 시작·배포 명령

```sh
cd /Users/alex/behaviodd.github.io
git status --short --branch
git pull --ff-only
export PATH="/opt/homebrew/opt/ruby/bin:$PATH"
bundle check
bundle exec jekyll serve --host 127.0.0.1 --port 4000
```

- 미리보기: `http://127.0.0.1:4000/`. 파일 수정 시 자동으로 다시 빌드된다. 이미 4000번 포트가 떠 있으면 그 서버를 쓴다.
- macOS 기본 `/usr/bin/ruby`는 2.6.10이다. 위 PATH 설정을 생략하면 잘못된 Ruby/Bundler가 실행된다. 이 PC의 Homebrew Ruby는 4.0.4, 저장소 `.ruby-version`은 4.0.1, `Gemfile.lock`의 Bundler는 4.0.3이며 의존성은 `vendor/bundle`에 설치돼 있다.
- `bundle check`에서 누락이 나오면 같은 PATH 환경에서 `bundle install`한다.
- `--detach`로 띄우면 자동 재빌드가 꺼진다. 글을 고치며 확인할 때는 포그라운드로 실행한다.

```sh
export PATH="/opt/homebrew/opt/ruby/bin:$PATH"
bundle exec jekyll build
git diff --check
git status --short --branch
# 변경 파일을 확인하고 필요한 파일만 스테이징·커밋한 뒤 푸시한다.
git push origin main
gh api repos/behaviodd/behaviodd.github.io/pages/builds/latest \
  --jq '"\(.status) \(.commit[0:7]) \(.error.message // "")"'   # built 면 성공
```

- `_site/`, `.bundle/`, `vendor/`, `node_modules/`는 커밋하지 않는다.
- 로컬 빌드 성공과 공개 배포 성공은 별개다. 푸시 후 위 `gh api` 또는 저장소 Actions에서 확인한다.
- 이 문서와 `CLAUDE.md`는 저장소에 남기되 Jekyll 사이트에서는 제외하도록 `_config.yml`에 등록돼 있다.
- 배포 여부는 매번 사용자 요청을 따른다.
