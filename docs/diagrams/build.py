"""works 글에 들어가는 다이어그램 생성기.

실행: python3 docs/diagrams/build.py
출력: _includes/diagrams/*.svg  (글에서는 {% include diagrams/이름.svg %} 로 삽입)

스타일 규칙
- 흰 배경, 얇은 회색 선, 둥근 모서리(상자 10px, 꺾이는 연결선 반경 12px)
- 포인트 컬러는 채도 높은 주황 한 가지만 사용
- 글꼴은 페이지의 Pretendard를 그대로 상속 (font-family: var(--sans))
"""
from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parents[2] / "_includes" / "diagrams"

INK = "#18181b"
SUB = "#71717a"
LINE = "#a1a1aa"
STROKE = "#e4e4e7"
SOFT = "#fafafa"
ORANGE = "#ff5a00"
ORANGE_SOFT = "#fff1e8"


class Svg:
    def __init__(self, w, h, title, desc, uid):
        self.w, self.h, self.uid = w, h, uid
        self.parts = []
        self.title, self.desc = title, desc

    def add(self, s):
        self.parts.append(s)

    # ── 기본 도형 ─────────────────────────────
    def rect(self, x, y, w, h, fill="#fff", stroke=STROKE, r=10, sw=1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def text(self, x, y, s, size=14, color=INK, weight=500, anchor="middle"):
        self.add(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(s)}</text>')

    def lines(self, x, cy, rows, size=14, color=INK, weight=500, gap=None, anchor="middle"):
        """여러 줄 텍스트를 cy를 중심으로 세로 정렬"""
        gap = gap or size * 1.4
        top = cy - gap * (len(rows) - 1) / 2 + size * 0.36
        for i, s in enumerate(rows):
            self.text(x, top + i * gap, s, size, color, weight, anchor)

    def box(self, x, y, w, h, label, fill="#fff", stroke=STROKE, color=INK, size=14, weight=500, r=10):
        self.rect(x, y, w, h, fill, stroke, r)
        rows = label if isinstance(label, (list, tuple)) else [label]
        self.lines(x + w / 2, y + h / 2, rows, size, color, weight)

    def pill(self, x, y, w, label, fill=ORANGE_SOFT, color=ORANGE, h=28, size=13, stroke="none"):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{fill}" stroke="{stroke}"/>')
        self.text(x + w / 2, y + h / 2 + size * 0.36, label, size, color, 600)

    def dot(self, x, y, r=5, color=ORANGE):
        self.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" stroke="#fff" stroke-width="2"/>')

    # ── 둥근 꺾임 연결선 ──────────────────────
    def path(self, pts, color=LINE, arrow=True, r=12, sw=1.5, dash=None):
        d = f"M{pts[0][0]},{pts[0][1]}"
        for i in range(1, len(pts) - 1):
            (x0, y0), (x1, y1), (x2, y2) = pts[i - 1], pts[i], pts[i + 1]
            l1 = abs(x1 - x0) + abs(y1 - y0)
            l2 = abs(x2 - x1) + abs(y2 - y1)
            rr = min(r, l1 / 2, l2 / 2)
            ux, uy = (x1 - x0) / l1, (y1 - y0) / l1
            vx, vy = (x2 - x1) / l2, (y2 - y1) / l2
            d += f" L{x1 - ux*rr:.1f},{y1 - uy*rr:.1f} Q{x1},{y1} {x1 + vx*rr:.1f},{y1 + vy*rr:.1f}"
        d += f" L{pts[-1][0]},{pts[-1][1]}"
        m = f' marker-end="url(#{self.uid}-{"ao" if color == ORANGE else "a"})"' if arrow else ""
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"{da}{m}/>')

    def render(self):
        u = self.uid
        defs = (
            "<defs>"
            f'<marker id="{u}-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
            f'<path d="M2,1.5 L8,5 L2,8.5" fill="none" stroke="{LINE}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></marker>'
            f'<marker id="{u}-ao" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
            f'<path d="M2,1.5 L8,5 L2,8.5" fill="none" stroke="{ORANGE}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></marker>'
            "</defs>"
        )
        return (
            f'<svg class="diagram" viewBox="0 0 {self.w} {self.h}" role="img" aria-labelledby="{u}-t {u}-d" '
            f'xmlns="http://www.w3.org/2000/svg" style="width:100%;min-width:{min(self.w, 760)}px;height:auto;font-family:var(--sans);background:#fff">'
            f'<title id="{u}-t">{escape(self.title)}</title><desc id="{u}-d">{escape(self.desc)}</desc>'
            + defs
            + f'<rect width="{self.w}" height="{self.h}" fill="#fff"/>'
            + "".join(self.parts)
            + "</svg>\n"
        )


def lane_label(s, x, y, label):
    """레인 왼쪽 위의 작은 라벨"""


    s.text(x, y, label, 12, SUB, 600, "start")

# ─────────────────────────────────────────────
# 1. 사내 리뷰 시스템: 개념 구조도 (보안상 식별자 없음)
# ─────────────────────────────────────────────
def review_structure():
    s = Svg(
        960, 372,
        "사내 리뷰 시스템의 개념 구조",
        "구성원, 조직장, 관리자는 사내 Google 계정으로 로그인합니다. 서버는 신원을 확인하고 역할과 조직 관계로 볼 수 있는 범위를 판정한 뒤, "
        "권한 밖의 답변과 비공개 문항을 제외한 결과만 화면에 보냅니다. 평가 데이터는 데이터베이스에 저장되며 초기에는 스프레드시트를 썼습니다. "
        "관리자의 조직 개편, 평가자 재지정 같은 변경은 모두 감사 기록으로 남습니다. 세부 구조는 보안을 위해 생략했습니다.",
        "rv",
    )
    # 사용자
    s.text(24, 34, "사용자", 12, SUB, 600, "start")
    for i, t in enumerate(["구성원", "조직장", "관리자"]):
        s.box(24, 48 + i * 58, 120, 44, t)
    s.path([(144, 70), (166, 70), (166, 128), (192, 128)])
    s.path([(144, 128), (166, 128)], arrow=False)
    s.path([(144, 186), (166, 186), (166, 128)], arrow=False)
    # 로그인
    s.box(196, 102, 128, 52, ["사내 Google", "계정 로그인"])
    # 서버
    s.rect(364, 20, 344, 224, fill=ORANGE_SOFT, stroke="none", r=18)
    s.text(384, 46, "서버", 12, ORANGE, 700, "start")
    s.box(390, 62, 292, 42, "① 신원 확인", stroke=ORANGE, weight=600, size=13.5)
    s.box(390, 118, 292, 42, "② 역할·조직 관계로 볼 수 있는 범위 판정", stroke=ORANGE, weight=600, size=13.5)
    s.box(390, 174, 292, 42, "③ 권한 밖 답변·비공개 문항 제외", stroke=ORANGE, weight=600, size=13.5)
    s.path([(536, 104), (536, 114)], color=ORANGE)
    s.path([(536, 160), (536, 170)], color=ORANGE)
    s.path([(324, 128), (344, 128), (344, 83), (386, 83)])
    # 저장소 (읽기·쓰기)
    s.box(752, 62, 184, 52, ["평가 데이터", "스프레드시트 → DB"], size=13)
    s.add(f'<line x1="708" y1="88" x2="752" y2="88" stroke="{LINE}" stroke-width="1.5" stroke-linecap="round"/>')
    # 결과
    s.box(752, 169, 184, 52, ["본인 권한의 결과만", "화면에 표시"], fill=ORANGE, stroke=ORANGE, color="#fff", weight=700, size=13)
    s.path([(682, 195), (748, 195)], color=ORANGE, sw=1.8)

    # 관리 흐름
    s.rect(16, 276, 928, 80, fill="#fff", stroke=STROKE, r=16)
    s.text(36, 302, "관리", 12, SUB, 600, "start")
    s.box(196, 292, 200, 48, ["조직 개편·평가자 재지정", "평가 주기 발행"], size=13)
    s.box(452, 292, 160, 48, "변경 적용")
    s.box(668, 292, 196, 48, "모든 변경을 감사 기록으로", stroke=ORANGE, color=ORANGE, weight=700, size=13.5)
    s.path([(84, 212), (84, 316), (192, 316)])
    s.path([(396, 316), (448, 316)])
    s.path([(612, 316), (664, 316)], color=ORANGE)
    return s


# ─────────────────────────────────────────────
# 2. 주소 입력 개선: 오류를 거르는 지점 (개편 전 / 개편 후)
# ─────────────────────────────────────────────
ADDR_TXT = {
    "ko": {
        "title": "주소 오류를 거르는 지점, 개편 전과 후",
        "desc": "개편 전에는 결제 화면에서 주소를 한 번에 입력하고 저장한 뒤 어드민을 거쳐 송장을 발급할 때 처음 오류가 드러났고, 물류팀이 한 건씩 고쳐 송장을 다시 발행했습니다. "
                "개편 후에는 입력 팝업의 예시와 입력 가이드, 저장할 때의 주소 정규화, 결제 전 고객의 영문 주소 확인까지 세 번 오류를 거른 뒤 어드민과 송장으로 넘어갑니다.",
        "before": "개편 전", "after": "개편 후",
        "b": [["결제 화면에서", "모든 칸을 한 번에"], ["저장"], ["어드민"], ["송장 발급에서", "오류 처음 발견"], ["물류팀이 한 건씩", "고쳐 재발행"]],
        "a": [["① 입력 팝업", "국가 선택, 예시와 가이드"], ["② 저장할 때", "주소 정규화"], ["③ 결제 전", "영문 주소 확인"], ["어드민"], ["송장 발급"]],
        "gate": "오류를 거르는 세 번의 관문",
    },
    "en": {
        "title": "Where address errors get caught, before and after",
        "desc": "Before, customers filled every field at once on the payment screen, and errors first surfaced when labels were issued after the admin step, so Logistics fixed and reissued labels one by one. "
                "After, errors are filtered three times, by examples and guides in the entry popup, by normalization on save, and by the customer checking the English address before payment, before reaching admin and labels.",
        "before": "Before", "after": "After",
        "b": [["Every field at once", "on the payment screen"], ["Save"], ["Admin"], ["Errors first found", "at label issuing"], ["Logistics fixes", "and reissues each"]],
        "a": [["① Entry popup", "country, examples, guides"], ["② On save", "address normalized"], ["③ Before payment", "English address check"], ["Admin"], ["Label issued"]],
        "gate": "Three gates that filter errors",
    },
    "ja": {
        "title": "住所エラーを止める地点、改修前と改修後",
        "desc": "改修前は決済画面ですべての欄を一度に入力して保存し、管理画面を経て送り状を発行するときに初めてエラーが見つかり、物流チームが1件ずつ直して送り状を再発行していました。"
                "改修後は入力ポップアップの例と入力ガイド、保存時の住所の正規化、決済前にお客様が英語住所を確認する段階の3回でエラーを止めてから、管理画面と送り状へ渡ります。",
        "before": "改修前", "after": "改修後",
        "b": [["決済画面で", "全欄を一度に入力"], ["保存"], ["管理画面"], ["送り状発行で", "初めてエラー発覚"], ["物流チームが", "1件ずつ直して再発行"]],
        "a": [["① 入力ポップアップ", "国の選択、例とガイド"], ["② 保存時に", "住所を正規化"], ["③ 決済前に", "英語住所を確認"], ["管理画面"], ["送り状発行"]],
        "gate": "エラーを止める3つの関門",
    },
}


def address_flow(lang):
    t = ADDR_TXT[lang]
    s = Svg(960, 300, t["title"], t["desc"], f"af{lang}")
    W, G, X0 = 164, 27, 24
    xs = [X0 + i * (W + G) for i in range(5)]
    # 개편 전
    s.text(24, 30, t["before"], 12, SUB, 600, "start")
    for i, rows in enumerate(t["b"]):
        if i == 3:
            s.box(xs[i], 44, W, 60, rows, stroke=ORANGE, color=ORANGE, weight=700, size=13)
        elif i == 4:
            s.box(xs[i], 44, W, 60, rows, fill=SOFT, color=SUB, size=13)
        else:
            s.box(xs[i], 44, W, 60, rows, size=13)
        if i:
            s.path([(xs[i - 1] + W, 74), (xs[i] - 4, 74)])
    # 개편 후
    s.text(24, 146, t["after"], 12, SUB, 600, "start")
    s.rect(xs[0] - 10, 158, 3 * W + 2 * G + 20, 116, fill=ORANGE_SOFT, stroke="none", r=16)
    for i, rows in enumerate(t["a"]):
        if i < 3:
            s.box(xs[i], 172, W, 60, rows, stroke=ORANGE, weight=600, size=13)
        elif i == 4:
            s.box(xs[i], 172, W, 60, rows, fill=ORANGE, stroke=ORANGE, color="#fff", weight=700, size=13)
        else:
            s.box(xs[i], 172, W, 60, rows, size=13)
        if i:
            s.path([(xs[i - 1] + W, 202), (xs[i] - 4, 202)], color=ORANGE if i < 3 else LINE)
    s.text(xs[0] + (3 * W + 2 * G) / 2, 258, t["gate"], 12.5, ORANGE, 700)
    return s


# ─────────────────────────────────────────────
# 3. 주소 입력 개선: 신규 사용자 주소 재입력률
# ─────────────────────────────────────────────
REENTRY_TXT = {
    "ko": {"title": "신규 사용자 주소 재입력률", "desc": "7~9월과 10월 15일~12월 11일을 비교했습니다. 일본 11.1%에서 0.5%, 중국 본토 6.8%에서 3.8%로 줄었습니다.",
           "rows": ["일본", "중국 본토"], "lb": "7~9월", "la": "10/15~12/11 (1차 개편 후)"},
    "en": {"title": "Address re-entry rate of new users", "desc": "July to September compared with October 15 to December 11. Japan fell from 11.1% to 0.5%, mainland China from 6.8% to 3.8%.",
           "rows": ["Japan", "Mainland China"], "lb": "Jul–Sep", "la": "Oct 15–Dec 11 (after 1st revamp)"},
    "ja": {"title": "新規ユーザーの住所再入力率", "desc": "7〜9月と10月15日〜12月11日を比較しました。日本は11.1%から0.5%、中国本土は6.8%から3.8%に下がりました。",
           "rows": ["日本", "中国本土"], "lb": "7〜9月", "la": "10/15〜12/11(第1次改修後)"},
}


def _legend(s, x, y, items):
    for color, label in items:
        s.add(f'<rect x="{x}" y="{y - 9}" width="12" height="12" rx="3" fill="{color}"/>')
        s.text(x + 18, y + 1, label, 12.5, SUB, 500, "start")
        x += 30 + len(label) * 8.5


def reentry_chart(lang):
    t = REENTRY_TXT[lang]
    s = Svg(760, 250, t["title"], t["desc"], f"re{lang}")
    L, R = 130, 690
    sc = lambda v: L + (R - L) * v / 12
    _legend(s, L, 22, [(LINE, t["lb"]), (ORANGE, t["la"])])
    for g in (0, 5, 10):
        s.add(f'<line x1="{sc(g)}" y1="44" x2="{sc(g)}" y2="208" stroke="{STROKE}" stroke-width="1"/>')
        s.text(sc(g), 228, f"{g}%", 12, SUB, 500)
    data = [((11.1, "576 / 5,180"), (0.5, "25 / 4,591")), ((6.8, None), (3.8, None))]
    for gi, (name, pair) in enumerate(zip(t["rows"], data)):
        y0 = 56 + gi * 80
        s.text(L - 14, y0 + 30, name, 14, INK, 600, "end")
        for bi, (v, n) in enumerate(pair):
            y = y0 + bi * 30
            color = LINE if bi == 0 else ORANGE
            w = max(sc(v) - L, 3)
            tip = f"{name} {t['lb'] if bi == 0 else t['la']}: {v}%" + (f" ({n})" if n else "")
            s.add(f'<rect x="{L}" y="{y}" width="{w:.1f}" height="24" rx="4" fill="{color}"><title>{escape(tip)}</title></rect>')
            s.text(L + w + 8, y + 17, f"{v}%", 13, INK, 700, "start")
    return s


# ─────────────────────────────────────────────
# 4. 주소 입력 개선: UPS 송장 주소 길이 오류율
# ─────────────────────────────────────────────
UPS_TXT = {
    "ko": {"title": "UPS 송장 주소 길이 오류율", "desc": "7~9월 26.9%, 10월 1~14일 26.2%, 1차 개편 후 10월 15일~12월 2일 1.2%, 2차 개편 후 12월 3일부터 0.26%입니다.",
           "periods": [["7~9월"], ["10/1~14", "과도기"], ["10/15~12/2", "1차 개편 후"], ["12/3~", "2차 개편 후"]],
           "d1": "1차 배포 10/15", "d2": "2차 배포 12/3"},
    "en": {"title": "UPS label address-length error rate", "desc": "26.9% in July to September, 26.2% in October 1 to 14, 1.2% after the first revamp (October 15 to December 2), and 0.26% after the second revamp from December 3.",
           "periods": [["Jul–Sep"], ["Oct 1–14", "transition"], ["Oct 15–Dec 2", "after 1st"], ["Dec 3–", "after 2nd"]],
           "d1": "1st deploy Oct 15", "d2": "2nd deploy Dec 3"},
    "ja": {"title": "UPS送り状の住所文字数エラー率", "desc": "7〜9月26.9%、10月1〜14日26.2%、第1次改修後の10月15日〜12月2日1.2%、第2次改修後の12月3日以降0.26%です。",
           "periods": [["7〜9月"], ["10/1〜14", "移行期間"], ["10/15〜12/2", "第1次改修後"], ["12/3〜", "第2次改修後"]],
           "d1": "第1次リリース 10/15", "d2": "第2次リリース 12/3"},
}


def ups_chart(lang):
    t = UPS_TXT[lang]
    s = Svg(760, 300, t["title"], t["desc"], f"up{lang}")
    B, TOP = 236, 56
    sc = lambda v: (B - TOP) * v / 30
    vals = [26.9, 26.2, 1.2, 0.26]
    W, step, x0 = 96, 170, 92
    for g in (0, 10, 20, 30):
        y = B - sc(g)
        s.add(f'<line x1="56" y1="{y:.1f}" x2="736" y2="{y:.1f}" stroke="{STROKE}" stroke-width="1"/>')
        s.text(48, y + 4, f"{g}%", 12, SUB, 500, "end")
    for i, v in enumerate(vals):
        x = x0 + i * step
        h = max(sc(v), 3)
        color = LINE if i < 2 else ORANGE
        tip = f"{' '.join(t['periods'][i])}: {v}%"
        s.add(f'<rect x="{x}" y="{B - h:.1f}" width="{W}" height="{h:.1f}" rx="4" fill="{color}"><title>{escape(tip)}</title></rect>')
        s.text(x + W / 2, B - h - 10, f"{v}%", 15, INK, 700)
        s.lines(x + W / 2, B + 30, t["periods"][i], 12.5, SUB, 500, gap=17)
    for i, label in ((2, t["d1"]), (3, t["d2"])):
        xm = x0 + i * step - (step - W) / 2
        s.add(f'<line x1="{xm}" y1="{TOP - 16}" x2="{xm}" y2="{B}" stroke="{ORANGE}" stroke-width="1.5" stroke-dasharray="4 4"/>')
        s.text(xm + 6, TOP - 22, label, 12, ORANGE, 700, "start")
    return s


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in [("review-structure", review_structure)]:
        (OUT / f"{name}.svg").write_text(fn().render(), encoding="utf-8")
        print("wrote", OUT / f"{name}.svg")
    # 주소 입력 개선 (한국어, 영어, 일본어)
    for name, fn in [("address-flow", address_flow), ("address-reentry", reentry_chart), ("address-ups", ups_chart)]:
        for lang in ("ko", "en", "ja"):
            f = OUT / (f"{name}.svg" if lang == "ko" else f"{name}.{lang}.svg")
            f.write_text(fn(lang).render(), encoding="utf-8")
            print("wrote", f)


if __name__ == "__main__":
    main()
