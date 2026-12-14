"""프로필 배너 SVG(라이트/다크)를 만든다. 실행: python banner/build_svg.py
왼쪽은 슬로건, 오른쪽은 기술(skills) ↔ 경험(experiences) N:M 관계도.
관계 데이터는 banner/graph.json (사이트의 assets/graph.json과 같은 내용)."""
import json
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "assets"
DATA = json.loads((HERE / "graph.json").read_text(encoding="utf-8"))

THEMES = {
    "light": dict(bg="#FAFCF5", card="#FFFFFF", line="#DFE6CF", ink="#1A2312", accent="#4D7C0F",
                  muted="#5F6A52", curve="#4D7C0F", tint="#EEF6DC"),
    "dark": dict(bg="#0F130B", card="#171C10", line="#2D3722", ink="#F1F6E6", accent="#A3E635",
                 muted="#A0AA8F", curve="#A3E635", tint="#222C12"),
}
SANS = "'Pretendard','Segoe UI','Apple SD Gothic Neo','Malgun Gothic','Noto Sans KR',sans-serif"
MONO = "'JetBrains Mono',Consolas,Menlo,monospace"

W, H = 1200, 560
SX, SW = 500, 230            # skills 박스
EX, EW = 860, 290            # experiences 박스
TOP, HEAD = 62, 38
SROW, EROW = 31, 71


def build(t: dict, graph_only: bool = False) -> str:
    skills, exps = DATA["skills"], DATA["experiences"]
    ids = {e["id"]: i for i, e in enumerate(exps)}
    s_h = HEAD + SROW * len(skills)
    e_h = HEAD + EROW * len(exps)
    s_top = TOP + 10
    e_top = TOP + 10 + (s_h - e_h) / 2

    def s_y(i): return s_top + HEAD + SROW * i + SROW / 2
    def e_y(i): return e_top + HEAD + EROW * i + EROW / 2

    vb = "486 30 674 506" if graph_only else f"0 0 {W} {H}"
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{674 if graph_only else W}" height="{506 if graph_only else H}" viewBox="{vb}" role="img" '
         f'aria-label="이유림 · AI / 데이터 분석. 좋은 숫자보다, 믿을 수 있는 숫자를 만듭니다. '
         f'기술 {len(skills)}개와 프로젝트 {len(exps)}개를 잇는 관계도">',
         ('' if graph_only else f'<rect width="{W}" height="{H}" rx="16" fill="{t["bg"]}" stroke="{t["line"]}"/>')]

    # 왼쪽 문구
    if not graph_only: o.append(f'<g font-family="{SANS}">'
             f'<text x="48" y="58" font-family="{MONO}" font-size="15" fill="{t["muted"]}">yurim6263 / <tspan fill="{t["ink"]}">README</tspan>.md</text>'
             f'<text x="48" y="124" font-size="22" font-weight="600" fill="{t["muted"]}">이유림 · AI / 데이터 분석</text>'
             f'<text font-size="42" font-weight="700" fill="{t["ink"]}" letter-spacing="-0.8">'
             f'<tspan x="48" y="196">좋은 숫자보다,</tspan><tspan x="48" y="252">믿을 수 있는</tspan>'
             f'<tspan x="48" y="308">숫자를</tspan><tspan x="48" y="364">만듭니다.</tspan></text>'
             f'<text x="48" y="{H - 52}" font-size="18" font-weight="700" fill="{t["accent"]}">yurim6263.github.io</text></g>')

    o.append(f'<text x="{(SX + SW + EX) / 2}" y="{TOP - 6}" text-anchor="middle" font-family="{MONO}" '
             f'font-size="14" fill="{t["accent"]}" letter-spacing="2">N : M</text>')

    # 연결선 (박스보다 먼저 그려 뒤로 보냄)
    x1, x2 = SX + SW, EX
    mid = (x2 - x1) * 0.5
    for i, s in enumerate(skills):
        for u in s["uses"]:
            j = ids[u]
            y1, y2 = s_y(i), e_y(j)
            o.append(f'<path d="M{x1},{y1:.1f} C{x1 + mid:.1f},{y1:.1f} {x2 - mid:.1f},{y2:.1f} {x2},{y2:.1f}" '
                     f'fill="none" stroke="{t["curve"]}" stroke-opacity="0.42" stroke-width="1.4"/>')

    # 박스
    def box(x, y, w, h, title, kor):
        return (f'<rect x="{x}" y="{y:.1f}" width="{w}" height="{h}" rx="10" fill="{t["card"]}" stroke="{t["line"]}"/>'
                f'<line x1="{x}" y1="{y + HEAD:.1f}" x2="{x + w}" y2="{y + HEAD:.1f}" stroke="{t["line"]}"/>'
                f'<text x="{x + 16}" y="{y + 25:.1f}" font-family="{MONO}" font-size="15" font-weight="700" fill="{t["ink"]}">{title}</text>'
                f'<text x="{x + w - 16}" y="{y + 25:.1f}" text-anchor="end" font-family="{SANS}" font-size="13" fill="{t["muted"]}">{kor}</text>')

    o.append(box(SX, s_top, SW, s_h, "skills", "기술"))
    o.append(box(EX, e_top, EW, e_h, "experiences", "경험"))

    o.append(f'<g font-family="{SANS}">')
    for i, s in enumerate(skills):
        y = s_top + HEAD + SROW * i
        if i:
            o.append(f'<line x1="{SX}" y1="{y:.1f}" x2="{SX + SW}" y2="{y:.1f}" stroke="{t["line"]}"/>')
        o.append(f'<text x="{SX + 16}" y="{y + SROW / 2 + 5:.1f}" font-size="15" fill="{t["ink"]}">{escape(s["name"])}</text>')
        o.append(f'<circle cx="{SX + SW}" cy="{y + SROW / 2:.1f}" r="3.5" fill="{t["accent"]}"/>')
    for j, e in enumerate(exps):
        y = e_top + HEAD + EROW * j
        if j:
            o.append(f'<line x1="{EX}" y1="{y:.1f}" x2="{EX + EW}" y2="{y:.1f}" stroke="{t["line"]}"/>')
        o.append(f'<text x="{EX + 18}" y="{y + 30:.1f}" font-size="17" font-weight="700" fill="{t["ink"]}">{escape(e["name"])}</text>')
        o.append(f'<text x="{EX + 18}" y="{y + 52:.1f}" font-size="13" fill="{t["muted"]}">{escape(e["sub"])}</text>')
        o.append(f'<circle cx="{EX}" cy="{y + EROW / 2:.1f}" r="3.5" fill="{t["accent"]}"/>')
    o.append('</g></svg>')
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    for name, theme in THEMES.items():
        (OUT / f"banner-{name}.svg").write_text(build(theme), encoding="utf-8")
        print("wrote", OUT / f"banner-{name}.svg")
    # 사이트 PDF(인쇄)용 관계도 이미지: 사이트 저장소가 옆에 있으면 함께 만든다
    site = HERE.parent.parent / "yurim6263.github.io" / "assets"
    if site.is_dir():
        (site / "graph-print.svg").write_text(build(THEMES["light"], graph_only=True), encoding="utf-8")
        print("wrote", site / "graph-print.svg")
