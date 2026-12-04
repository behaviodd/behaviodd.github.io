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


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in [("review-structure", review_structure)]:
        (OUT / f"{name}.svg").write_text(fn().render(), encoding="utf-8")
        print("wrote", OUT / f"{name}.svg")


if __name__ == "__main__":
    main()
