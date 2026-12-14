"""프로필 배너 SVG(라이트/다크)를 만든다. 실행: python banner/build_svg.py"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "light": dict(bg="#F8F9FF", line="#DDE1F5", ink="#1E1B4B", accent="#4F46E5",
                  muted="#5B6475", node="#FFFFFF", on_accent="#FFFFFF", rail="#A5B4FC"),
    "dark": dict(bg="#0F1226", line="#2A2F57", ink="#EEF2FF", accent="#818CF8",
                 muted="#A3A9C4", node="#171B3A", on_accent="#0F1226", rail="#3C4380"),
}

# (단계, 증명하는 프로젝트, 핵심 단계 여부)
STEPS = [
    ("분석 · 피처", "Bearing RUL", False),
    ("모델링", "Five Weathers", False),
    ("검증", "Bearing RUL · Walk-forward", True),
    ("서비스 연결", "semi-ai", False),
]
FONT = "'Pretendard','Segoe UI','Apple SD Gothic Neo','Malgun Gothic','Noto Sans KR',sans-serif"


def build(t: dict) -> str:
    w, h = 1200, 330
    xs = [180, 460, 740, 1020]
    y = 232
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
        f'aria-label="이유림 · AI / 데이터 분석. 좋은 숫자보다, 믿을 수 있는 숫자를 만듭니다. '
        f'분석·피처, 모델링, 검증, 서비스 연결 네 단계와 각 단계를 증명하는 프로젝트">',
        f'<rect width="{w}" height="{h}" rx="16" fill="{t["bg"]}" stroke="{t["line"]}"/>',
        f'<g font-family="{FONT}">',
        f'<text x="64" y="66" font-size="18" font-weight="600" fill="{t["accent"]}">이유림 · AI / 데이터 분석</text>',
        f'<text x="64" y="126" font-size="42" font-weight="700" fill="{t["ink"]}" letter-spacing="-0.5">'
        f'좋은 숫자보다, 믿을 수 있는 숫자를 만듭니다.</text>',
        f'<text x="64" y="166" font-size="17" fill="{t["muted"]}">'
        f'분석하고, 모델로 검증하고, 한계까지 적은 뒤 서비스로 연결합니다.</text>',
        '</g>',
    ]
    # 연결선
    for a, b in zip(xs, xs[1:]):
        parts.append(f'<line x1="{a + 26}" y1="{y}" x2="{b - 26}" y2="{y}" stroke="{t["rail"]}" '
                     f'stroke-width="3" stroke-linecap="round"/>')
    # 노드와 라벨
    for i, (x, (name, proj, core)) in enumerate(zip(xs, STEPS), 1):
        fill = t["accent"] if core else t["node"]
        num = t["on_accent"] if core else t["accent"]
        parts.append(f'<circle cx="{x}" cy="{y}" r="24" fill="{fill}" stroke="{t["accent"]}" stroke-width="3"/>')
        parts.append(f'<g font-family="{FONT}" text-anchor="middle">'
                     f'<text x="{x}" y="{y + 6}" font-size="17" font-weight="700" fill="{num}">{i}</text>'
                     f'<text x="{x + 0}" y="{y + 52}" font-size="17" font-weight="700" fill="{t["ink"]}">{name}</text>'
                     f'<text x="{x}" y="{y + 74}" font-size="14" fill="{t["muted"]}">{proj}</text></g>')
    parts.append('</svg>')
    return "\n".join(parts) + "\n"


if __name__ == "__main__":
    for name, theme in THEMES.items():
        (OUT / f"banner-{name}.svg").write_text(build(theme), encoding="utf-8")
        print("wrote", OUT / f"banner-{name}.svg")
