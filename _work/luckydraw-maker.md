---
title: Luckydraw Maker 작업기
date: 2026-06-03
layout: post
series_tag: with LLM
permalink: /blog/luckydraw-maker/
card_title: "Luckydraw Maker"
cover: /assets/ai-covers/luckydraw-maker.png
cover_alt: 이벤트 뽑기의 캐릭터 선택지와 당첨 카드
order: 16
kind: lab
card_year: "2026"
description: 이벤트 카페에서 쓰는 럭키드로우를 웹으로 만들고 URL 하나로 공유하는 도구입니다. 손님은 QR을 찍고 로그인 없이 바로 뽑습니다.
tags: ["with LLM", "프로토타이핑"]
tint: pink
---

> 바이브 코딩 시리즈 7편 중 2편

이벤트 카페에서 쓰는 럭키드로우를 웹으로 만들고 URL 하나로 공유하는 도구입니다. 손님은 QR을 찍고 로그인 없이 바로 뽑습니다. [luckydraw-maker.vercel.app](https://luckydraw-maker.vercel.app)

<div class="shots">
  <img src="/assets/images/luckydraw-maker/play.png" alt="뽑기 대기 화면" style="height:320px;border:2px solid #333;">
  <img src="/assets/images/luckydraw-maker/drawing.png" alt="셔플 애니메이션" style="height:320px;border:2px solid #333;">
  <img src="/assets/images/luckydraw-maker/result.png" alt="당첨 결과" style="height:320px;border:2px solid #333;">
</div>

## 만든 이유

아이돌 이벤트 카페에는 럭키드로우가 자주 있습니다. 상자에 포토카드나 특전을 넣어 두고 손님이 하나씩 뽑는 방식입니다. 운영자는 무엇이 몇 개 남았는지 직접 세어야 합니다.

상자에서는 하나를 꺼내면 그 물건이 상자에서 사라집니다. 코드로 짠 확률은 매번 독립 시행입니다. 확률이 정확해도 앞쪽 손님들이 희귀한 아이템을 먼저 다 가져갈 수 있습니다. 그래서 이 도구에서는 확률이 맞는지와 함께 손님이 결과를 공정하다고 받아들일 수 있는지를 기준으로 삼았습니다.

## 쓰는 방법

운영자는 로그인해서 드로우를 만들고 아이템과 수량, 이미지를 넣은 뒤 URL을 공유합니다. 손님은 `/play/{id}` 링크나 QR로 들어와 가입 없이 뽑습니다. 당첨된 아이템은 남은 수량에서 빠지고, 0개가 되면 후보에서 제외됩니다. 확률은 모두 같은 확률로 뽑는 모드와 수량에 비례하는 모드 중에서 고릅니다.

## 확률 모델을 세 번 바꾼 과정

처음에는 남은 수량에 비례해 뽑았습니다. 이 방식은 뽑을수록 확률이 바뀝니다. 흔한 아이템이 먼저 소진되면 희귀한 아이템의 확률이 올라가서 늦게 온 손님이 유리해집니다.

두 번째로는 원래 수량에 비례하도록 확률을 고정했습니다. 확률은 처음부터 끝까지 같아졌습니다. 하지만 독립 시행이라서 100개 중 희귀 아이템 5개가 앞쪽에 몰려 나오는 경우가 여전히 생깁니다.

세 번째로 부채(debt) 기반 추첨을 만들었습니다. 뽑을 때마다 각 아이템이 지금까지 자기 비율만큼 나왔는지 계산하고, 덜 나온 아이템에 가중치를 줍니다.

> `debt = (지금까지 뽑힌 횟수+1) × 자기 비율 − 실제로 나온 횟수`

부채가 클수록 나올 확률이 높아집니다. 그 결과 각 아이템이 전체 순서 안에서 자기 비율대로 고르게 흩어집니다. 세 모델 중 상자에서 하나씩 꺼내는 방식과 가장 비슷한 모델이었습니다.

## 추첨은 서버에서

결과를 브라우저에서 정하면 개발자 도구를 다룰 줄 아는 사람이 원하는 아이템을 고를 수 있습니다. 굿즈는 금전 가치가 있는 물건이라 조작 의혹이 생길 수 있는 구조는 피해야 했습니다.

그래서 추첨은 모두 서버 API에서 합니다. 수량과 남은 개수는 브라우저로 보내지 않습니다. 수량 차감과 당첨 기록은 데이터베이스 함수 하나에서 함께 처리합니다. IP와 드로우 단위로 1분에 30회까지만 뽑을 수 있게 제한도 걸었습니다.

## 손님에게는 로그인을 받지 않음

참여자 인증을 붙이면 중복 참여를 막을 수 있습니다. 하지만 카페 앞에 줄을 선 손님에게 가입을 요구하면 운영자가 이 도구를 쓰기 어렵습니다.

인증 대신 보여 주는 정보를 줄였습니다. 로그인하지 않은 사람에게는 활성 상태인 드로우만 보이고, 남은 수량 같은 내부 값은 응답에 담지 않습니다. 중복 참여는 현장 운영자가 확인하는 것으로 정했습니다.

## 화면 두 가지

참여자 화면은 네오브루탈리즘 스타일입니다. 두꺼운 검정 테두리와 밀린 솔리드 그림자, 원색을 썼습니다. 뽑기는 이벤트이기 때문에 눈에 잘 띄는 화면이 맞다고 봤습니다.

운영자가 쓰는 생성, 편집, 보관함 화면은 업무 도구 스타일로 따로 만들었습니다. 재고를 세고 이미지를 올리는 화면에서는 장식이 일을 방해합니다. 두 스타일은 `[data-admin]` 컨테이너를 기준으로 나뉘고, 배경 텍스처도 이 안에서는 꺼집니다.

## 옵션은 가장 적게 나간 것부터

나중에 품목 아래에 옵션을 둘 수 있게 했습니다. "포토카드 1종"을 뽑으면 그 안에서 멤버가 정해지는 식입니다.

옵션에는 확률을 쓰지 않았습니다. 고를 수 있는 옵션 중 지금까지 가장 적게 나간 것을 먼저 주고, 횟수가 같을 때만 무작위로 고릅니다. 확률로 정하면 특정 멤버만 계속 나올 수 있기 때문입니다. 품목은 희귀도에 따라, 옵션은 고르게 나가도록 규칙을 나눴습니다.

## LLM과 나눈 일

부채 기반 가중치 수식, RLS 정책과 데이터베이스 함수, 이미지 WebP 자동 압축, 셔플과 컨페티 연출, 마이그레이션 11개는 LLM이 구현했습니다. 확률 모델을 바꿀 때마다 소진 처리, 여러 번 뽑기, 미리보기 표시도 함께 고쳤습니다.

어떤 결과를 공정하다고 볼지는 제가 정했습니다. 세 모델은 모두 수학적으로 맞았습니다. 바뀐 것은 기준이었습니다. 매번 확률이 같은 것과 전체 순서에서 고르게 나오는 것 중 뒤의 것을 골랐습니다. LLM에게 "확률대로 뽑아 줘"라고 요청하면 그대로 만들어 주지만, 희귀 아이템이 앞에 몰리는 문제는 따로 말하지 않으면 다루지 않았습니다.

## 남은 문제

- 클라이언트 쪽 추첨 코드가 파일로 남아 있습니다. 지금은 어디에서도 호출하지 않지만 지워야 합니다.
- 드로우를 수정하면 아이템을 지우고 다시 넣는 구조입니다. 이때 옵션과 당첨 기록이 함께 삭제되어서 이벤트 도중에 수정하면 기록이 사라집니다.
- 중복 참여 방지는 현장 운영에 맡겼습니다. 기기 단위로 제한하는 방법은 아직 검토하지 않았습니다.

---

<details markdown="1">
<summary>기술 상세: 스택, 추첨 알고리즘, 데이터 모델, 디자인 토큰</summary>

## 기술 스택

| 항목 | 선택 | 이유 |
| --- | --- | --- |
| 프레임워크 | Next.js 16 (App Router) + React 19 | 서버 라우트에서 추첨 처리 |
| 언어 | TypeScript | — |
| 스타일 | Tailwind CSS 4 (CSS 변수 테마) | 테마 전환을 변수로 |
| UI | Radix UI (dialog, select, slider, switch, toast) | 헤드리스 구조와 접근성 |
| 모션 | Framer Motion | 셔플, 스프링, 컨페티 |
| DB, 인증, 스토리지 | Supabase (Postgres, OAuth, RLS, Storage) | 단일 백엔드 |
| 이미지 | browser-image-compression | 2MB 초과 시 WebP 압축 후 업로드 |
| 배포 | Vercel | — |

## 추첨 알고리즘

추첨은 `POST /api/draw/[id]/pick` 에서만 일어납니다. UUID 형식 검증, IP와 드로우 단위 레이트 리밋(분당 30회), 드로우와 아이템 조회, 추첨, 차감 순으로 처리합니다. 한 번에 최대 10회까지 뽑을 수 있고, 반복 시 로컬 복사본에 차감을 반영해 같은 요청 안에서도 재고가 겹치지 않습니다.

equal 모드는 남은 수량이 1 이상인 아이템 중에서 균등하게 무작위로 고릅니다.

weighted 모드는 부채 기반으로 고릅니다.

```js
const CONCENTRATION = 2;

const step     = totalQuantity - totalRemaining;      // 지금까지 뽑힌 횟수
const expected = ((step + 1) * quantity) / totalQuantity;  // 기대 누적 등장
const actual   = quantity - remaining;                // 실제 누적 등장
const debt     = expected - actual;                   // 양수일수록 "더 나와야 함"

weight = Math.pow(Math.max(0.001, debt), CONCENTRATION);
```

`CONCENTRATION`이 클수록 분포가 더 균등해집니다. 1은 완만하고 2~3을 권장합니다. 음수 부채는 0 대신 `0.001`로 클램프합니다. 막판에 다른 후보가 모두 소진되어도 뽑힐 수 있게 하기 위해서입니다.

차감은 `decrement_item_quantity` 함수(SECURITY DEFINER)가 처리합니다. 아이템과 옵션의 수량 차감, 당첨 기록 삽입을 한 번에 합니다.

품목에 옵션이 있으면 지급 횟수가 고르게 되도록 고릅니다.

```sql
ORDER BY (o.quantity - o.remaining) ASC, random()
```

## 데이터 모델

| 테이블 | 역할 |
| --- | --- |
| `lucky_draws` | 드로우. `probability_mode`(equal, weighted), `theme`, `is_active` |
| `draw_items` | 품목. `quantity` / `remaining` (옵션이 있으면 합계 캐시) |
| `draw_item_options` | 품목 하위 옵션(n종 랜덤) |
| `draw_results` | 당첨 기록 (옵션 id와 이름 포함) |
| `feedbacks` | 사용자 피드백 |

RLS: 비로그인 사용자는 `is_active = true`인 드로우와 아이템만 조회 가능하고, 수량과 남은 개수는 서버 라우트를 통해서만 읽힙니다. 마이그레이션 11개 중 이 경계는 `20260323_security_hardening.sql`에서 정리했습니다.

## 디자인

참여자 화면은 Neobrutalism 스타일입니다.

```
Primary #eb6b34   Yellow #FFC900   Green #23D18C
Blue    #90B8F8   Purple #C9B1FF   Coral #FF6B6B
```

```css
--shadow-brutal:    4px 4px 0px #1C1C1C;   /* 기본 */
--shadow-brutal-lg: 6px 6px 0px #1C1C1C;   /* 카드 호버 */
--shadow-brutal-sm: 2px 2px 0px #1C1C1C;   /* 인풋, 뱃지 */
```

인풋에 포커스하면 그림자 색이 바뀌고 `-1px, -1px` 이동합니다.
서체는 디스플레이에 Bagel Fat One, 본문에 Chiron GoRound TC, 숫자에 DM Mono를 씁니다.

운영 화면은 `[data-admin]` 컨테이너 안에서 업무 도구 스타일로 덮어씁니다. 스캔라인, 도트, 그레인 텍스처는 `body:has([data-admin])`으로 숨깁니다.

드로우마다 운영자가 `dark-glass`, `retro-pc`, `limited-pairing` 중 테마를 고를 수 있습니다. 참여 화면과 운영 화면에 들어가면 그 테마로 바뀌고, 나오면 원래 테마로 돌아옵니다.

</details>
