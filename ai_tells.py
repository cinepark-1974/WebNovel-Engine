"""
👖 BLUE JEANS WEB NOVEL ENGINE — ai_tells.py  (v3.6.1 신설)
AI 문체 지문(指紋) 사전 + 검출기 — 단일 출처

같은 사전을 세 곳이 함께 쓴다.
  1) prompt.py   : A23 룰 본문 생성 (build_ai_tell_rule_block)
  2) engine_validator.py : 13번째 자가검수 축 AI_TELLS (detect_ai_tells → score)
  3) main.py     : 회차 집필 직후 자동 리포트 · 다음 회차 피드백 · 교정 제안 대상 추출

설계 원칙
  · 검출은 정규식만 사용 → API 호출 없음 (무비용)
  · 대사 줄은 검사하지 않는다 (인물의 말버릇은 작가 영역)
  · 패턴마다 회차당 허용 횟수(allow)가 있다. 한두 번은 문장이고, 반복되면 AI 문체다.
  · 본문을 자동으로 고치지 않는다. 검출 결과와 위치만 제공한다.
v3.8.0: FINAL_CRAFT_CHECK에서 "세어 본다" 제거 — 추론 단계 검토 반복(장시간 지연) 방지
© 2026 BLUE JEANS PICTURES
"""

import re
from collections import OrderedDict

# ─────────────────────────────────────────────────────────────────
# 카테고리
# ─────────────────────────────────────────────────────────────────
CATEGORIES = OrderedDict([
    ("GESTURE", {
        "name": "빈 몸짓",
        "why": "정보 없는 신체 반응으로 분량을 채움. 누가 해도 같은 동작이라 인물이 지워진다.",
        "fix": "이 인물만 할 행동으로 바꾸거나, 지우고 다음 대사로 바로 넘어간다.",
        "weight": 3,
    }),
    ("ATMOSPHERE", {
        "name": "공기·정적 클리셰",
        "why": "장면의 긴장을 '공기'에 떠넘김. 긴장은 인물의 선택에서 나와야 한다.",
        "fix": "정적을 깨는 구체적 소리·행동이나, 누군가 하지 않은 말로 바꾼다.",
        "weight": 4,
    }),
    ("NEGATION", {
        "name": "부정-정정 구문",
        "why": "'A가 아니었다. B였다.' — AI가 깊이를 흉내 낼 때 쓰는 대표 구문.",
        "fix": "B만 바로 쓴다. 대비가 꼭 필요하면 행동으로 보여 준다.",
        "weight": 5,
    }),
    ("VAGUE", {
        "name": "모호한 감정 라벨",
        "why": "'묘한 감정', '알 수 없는 무언가' — 감정을 정하지 못한 채 넘어감.",
        "fix": "무슨 감정인지 정하고, 그 감정이 시키는 행동 하나를 쓴다.",
        "weight": 4,
    }),
    ("APHORISM", {
        "name": "요약·잠언 마무리",
        "why": "문단 끝에 의미를 정리해 주는 한 줄. 독자가 느낄 몫을 빼앗는다.",
        "fix": "지운다. 문단은 사건이나 대사로 끝낸다.",
        "weight": 5,
    }),
    ("TRANSLATIONESE", {
        "name": "번역투·설명투 종결",
        "why": "'~것이었다' '~지 않을 수 없었다' — 화자가 한 발 물러서 해설함.",
        "fix": "평서 과거형으로 바로 쓴다.",
        "weight": 3,
    }),
    ("ADVERB", {
        "name": "습관 부사",
        "why": "'천천히·조용히·살짝·가만히' — 동사를 고르지 않고 부사로 때움.",
        "fix": "부사를 빼고 더 정확한 동사를 고른다.",
        "weight": 1,
    }),
    ("SIMILE", {
        "name": "비유·대시 과잉",
        "why": "'마치 ~처럼'과 대시(—)의 반복은 AI 문장의 리듬 표지.",
        "fix": "비유는 회차의 결정적 순간 1~2번만. 대시는 쉼표나 줄바꿈으로.",
        "weight": 2,
    }),
])

# ─────────────────────────────────────────────────────────────────
# 패턴 사전  (id, category, regex, label, allow=회차당 허용 횟수, example_fix)
# regex는 '대사가 아닌 줄'에만 적용된다.
# ─────────────────────────────────────────────────────────────────
AI_TELL_CATALOG = [
    # ── GESTURE ──
    ("G01", "GESTURE", r"숨을\s*(?:깊이\s*|크게\s*|길게\s*|짧게\s*|가늘게\s*)?(?:들이(?:켰|쉬었|마셨)|내(?:쉬었|뱉었)|삼켰|골랐|멈췄|참았|죽였)",
     "숨을 들이켰다/골랐다/삼켰다", 1, "삭제하거나, 숨 대신 하는 행동(물을 마신다, 휴대폰을 엎는다)"),
    ("G02", "GESTURE", r"(?:마른\s*)?침을\s*(?:꿀꺽\s*)?삼켰", "침을 삼켰다", 0, "삭제"),
    ("G03", "GESTURE", r"입술을\s*(?:꽉\s*|질끈\s*|살짝\s*)?(?:깨물|짓씹)", "입술을 깨물었다", 1, "이 인물의 버릇으로 교체"),
    ("G04", "GESTURE", r"주먹을\s*(?:꽉\s*|불끈\s*|세게\s*)?(?:쥐었|움켜쥐|말아쥐)", "주먹을 쥐었다", 1, "손에 든 물건으로 행동"),
    ("G05", "GESTURE", r"입꼬리가\s*(?:살짝\s*|슬며시\s*|미세하게\s*|저절로\s*)?(?:올라|씰룩|비틀|말려)", "입꼬리가 올라갔다", 1, "웃음이 보이는 대사나 행동으로"),
    ("G06", "GESTURE", r"눈동자가\s*(?:미세하게\s*|잘게\s*|크게\s*|흔들리듯\s*)?(?:흔들|떨)", "눈동자가 흔들렸다", 0, "삭제"),
    ("G07", "GESTURE", r"시선이\s*[가-힣\s]{0,8}?(?:머물렀|머물다|머무는|닿았|꽂혔|떨어지지\s*않)", "시선이 머물렀다/닿았다", 1, "무엇을 봤는지 대상만 쓴다"),
    ("G08", "GESTURE", r"손끝이\s*(?:미세하게\s*|가늘게\s*|잘게\s*)?(?:떨렸|떨려|떨리)", "손끝이 떨렸다", 0, "삭제"),
    ("G09", "GESTURE", r"미간(?:을|이)\s*(?:살짝\s*|잔뜩\s*|깊게\s*)?(?:찌푸|좁혀|좁아|구겨)", "미간을 찌푸렸다", 1, "불만을 대사로"),
    ("G10", "GESTURE", r"심장이\s*(?:쿵|덜컥|철렁|빠르게|세차게|미친\s*듯이|요동|두근)", "심장이 쿵/빠르게 뛰었다", 1, "심장 대신 저지르는 실수 하나"),
    ("G11", "GESTURE", r"어깨가\s*(?:움찔|들썩|굳|떨)", "어깨가 움찔했다", 1, "삭제"),
    ("G12", "GESTURE", r"고개를\s*(?:천천히\s*|작게\s*|가볍게\s*|살짝\s*)?끄덕", "고개를 끄덕였다", 3, "대답 대사로"),
    ("G13", "GESTURE", r"한숨을\s*(?:길게\s*|크게\s*|깊게\s*|푹\s*)?(?:내쉬|쉬었|쉬며|삼켰)", "한숨을 내쉬었다", 1, "한숨 섞인 대사로"),
    ("G14", "GESTURE", r"눈을\s*(?:가늘게\s*)?(?:좁혔|좁히|가늘게\s*(?:떴|뜨고|뜬))", "눈을 좁혔다", 1, "삭제"),
    ("G15", "GESTURE", r"(?:소름이|전율이)\s*(?:돋았|일었|흘렀|훑고)", "소름이 돋았다", 1, "몸 반응 대신 행동"),

    # ── ATMOSPHERE ──
    ("A01", "ATMOSPHERE", r"(?:정적|침묵|적막|고요)(?:이|가)\s*(?:흘렀|내려앉|감돌|찾아왔|이어졌|깔렸|맴돌)", "정적이 흘렀다", 0, "누가 먼저 입을 여는지 바로 쓴다"),
    ("A02", "ATMOSPHERE", r"공기가\s*(?:순식간에\s*|한순간\s*|갑자기\s*)?(?:무거워|얼어붙|싸늘해|팽팽해|달라졌|바뀌었|차가워|식었)", "공기가 무거워졌다/얼어붙었다", 0, "분위기를 바꾼 행동을 쓴다"),
    ("A03", "ATMOSPHERE", r"시간이\s*(?:멈춘|정지한|느려진|멎은)\s*(?:듯|것\s*같)", "시간이 멈춘 듯했다", 0, "삭제"),
    ("A04", "ATMOSPHERE", r"숨\s*막히는\s*(?:정적|침묵|긴장)", "숨 막히는 정적", 0, "삭제"),

    # ── NEGATION ──
    ("N01", "NEGATION", r"[가-힣]+(?:이|가)\s*아니었다\.\s*[^\n.]{1,40}(?:였다|이었다|였던\s*것이다)\.", "A가 아니었다. B였다.", 0, "B만 쓴다"),
    ("N02", "NEGATION", r"[가-힣]+(?:이|가)\s*아니라\s*[^\n.,]{1,30}(?:였다|이었다)\.", "A가 아니라 B였다", 1, "B만 쓴다"),
    ("N03", "NEGATION", r"(?:^|\n)\s*아니(?:,|다\.)\s*[^\n]{1,40}(?:였다|이었다)\.", "아니, ~였다 (지문 자기 정정)", 0, "정정 없이 처음부터 정확히"),

    # ── VAGUE ──
    ("V01", "VAGUE", r"(?:묘한|알\s*수\s*없는|형언할\s*수\s*없는|이름\s*모를|설명할\s*수\s*없는|정체\s*모를|기묘한)\s*(?:감정|기분|느낌|감각|무언가|떨림|열기)", "묘한 감정/알 수 없는 느낌", 0, "감정 이름을 정하고 행동 하나"),
    ("V02", "VAGUE", r"(?:무언가|뭔가)(?:가|이)?\s*[가-힣\s]{0,8}?(?:일렁|꿈틀|차올|스쳤|스치|치밀|무너졌|부서졌)", "무언가가 일렁였다", 0, "그 무언가를 명시"),
    ("V03", "VAGUE", r"가슴\s*(?:한구석|한켠|어딘가|깊은\s*곳)(?:이|에서|을)?", "가슴 한구석", 0, "삭제"),

    # ── APHORISM (줄 전체 매칭) ──
    ("S01", "APHORISM", r"^(?:그게|그것이|이게|그것은)\s*(?:전부|시작|끝|답|이유)(?:였다|이었다|였으니까|였다\.\s*적어도)", "그게 전부였다/시작이었다", 0, "삭제"),
    ("S02", "APHORISM", r"^적어도\s*(?:지금은|아직은|오늘은|그때는)\.?$", "적어도 지금은.", 0, "삭제"),
    ("S03", "APHORISM", r"^(?:그렇게|이렇게)\s*[^\n]{0,20}(?:시작되었다|시작됐다|끝났다|끝이\s*났다)\.$", "그렇게 ~가 시작되었다.", 0, "삭제"),
    ("S04", "APHORISM", r"^(?:모든\s*것이|모든\s*게|세상이)\s*(?:달라졌|바뀌었|변했|시작)", "모든 것이 달라졌다", 0, "무엇이 달라졌는지 하나만"),
    ("S05", "APHORISM", r"^(?:그때는\s*몰랐다|그때는\s*알지\s*못했다|아직\s*몰랐다)", "그때는 몰랐다 (예고성 회고)", 0, "삭제 — 복선은 사건으로"),

    # ── TRANSLATIONESE ──
    ("T01", "TRANSLATIONESE", r"(?:것이었다|터였다|셈이었다)\.", "~것이었다/~터였다", 0, "평서 과거형"),
    ("T02", "TRANSLATIONESE", r"지\s*않을\s*수\s*없었다", "~하지 않을 수 없었다", 0, "~했다"),
    ("T03", "TRANSLATIONESE", r"(?:그|그녀)의\s*그것", "그(녀)의 그것", 0, "명사를 쓴다"),
    ("T04", "TRANSLATIONESE", r"에\s*대해(?:서)?\s*생각(?:했|하)", "~에 대해 생각했다", 1, "~를 떠올렸다 / 생각 내용을 바로"),
    ("T05", "TRANSLATIONESE", r"할\s*수\s*밖에\s*없었다", "~할 수밖에 없었다", 1, "~했다"),

    # ── ADVERB ──
    ("D01", "ADVERB", r"천천히", "천천히", 3, "동사 교체"),
    ("D02", "ADVERB", r"조용히", "조용히", 2, "동사 교체"),
    ("D03", "ADVERB", r"살짝", "살짝", 2, "삭제"),
    ("D04", "ADVERB", r"가만히", "가만히", 2, "삭제"),
    ("D05", "ADVERB", r"미세하게|미묘하게|묘하게", "미세하게/묘하게", 1, "삭제"),

    # ── SIMILE ──
    ("M01", "SIMILE", r"마치\s", "마치 ~처럼", 2, "결정적 순간에만"),
    ("M02", "SIMILE", r"—|――", "대시(—)", 2, "쉼표·줄바꿈"),
]

_COMPILED = [(pid, cat, re.compile(rx, re.M), label, allow, fix)
             for pid, cat, rx, label, allow, fix in AI_TELL_CATALOG]

_DIALOGUE_START = ('"', "'", "“", "‘", "「", "『", "<", "【")


def _is_dialogue(line: str) -> bool:
    s = line.strip()
    return bool(s) and s[0] in _DIALOGUE_START


def _body_lines(text: str):
    """(줄 번호, 줄) — 대사 줄·빈 줄·인장/EP 제목 줄 제외."""
    lines = (text or "").split("\n")
    body_start = 0
    for i, ln in enumerate(lines[:6]):
        if ln.strip().startswith("EP"):
            body_start = i + 1
            break
    for i, ln in enumerate(lines):
        if i < body_start or not ln.strip() or _is_dialogue(ln):
            continue
        yield i, ln


def detect_ai_tells(text: str) -> dict:
    """AI 문체 지문 검출 (무비용).

    Returns:
        {
          "score": 0~100,
          "total_hits": int,          # 전체 검출 수
          "excess_hits": int,         # 허용치 초과분 합계
          "per_1k": float,            # 1,000자당 초과 수
          "by_pattern": [{id, category, label, count, allow, excess, fix}],
          "by_category": {cat: {"name", "count", "excess"}},
          "hits": [{id, category, label, line_no, line, match}],  # 초과 패턴의 위치
        }
    """
    if not text or not text.strip():
        return {"score": 100, "total_hits": 0, "excess_hits": 0, "per_1k": 0.0,
                "by_pattern": [], "by_category": {}, "hits": [], "empty": True}

    body = list(_body_lines(text))
    counts = {}
    positions = {}
    for line_no, ln in body:
        for pid, cat, rx, label, allow, fix in _COMPILED:
            target = ln.strip() if cat == "APHORISM" else ln
            for m in rx.finditer(target):
                counts[pid] = counts.get(pid, 0) + 1
                positions.setdefault(pid, []).append((line_no, ln, m.group(0)))

    # N01은 두 문장에 걸치므로 줄 묶음(문단)에서도 검사
    paragraphs = [p for p in re.split(r"\n\s*\n", text) if p.strip() and not _is_dialogue(p)]
    n01 = [c for c in _COMPILED if c[0] == "N01"][0]
    for p in paragraphs:
        flat = " ".join(x.strip() for x in p.split("\n") if not _is_dialogue(x))
        for m in n01[2].finditer(flat):
            already = any(m.group(0) in pos[2] for pos in positions.get("N01", []))
            if not already:
                counts["N01"] = counts.get("N01", 0) + 1
                first = m.group(0).split(".")[0]
                ln_no = next((i for i, l in body if first[:10] in l), -1)
                ln_txt = next((l for i, l in body if i == ln_no), first)
                positions.setdefault("N01", []).append((ln_no, ln_txt, m.group(0)))

    by_pattern, by_cat, hits = [], {}, []
    penalty = 0
    total = excess_total = 0
    for pid, cat, rx, label, allow, fix in _COMPILED:
        c = counts.get(pid, 0)
        if not c:
            continue
        ex = max(0, c - allow)
        total += c
        excess_total += ex
        penalty += ex * CATEGORIES[cat]["weight"]
        by_pattern.append({"id": pid, "category": cat, "label": label, "count": c,
                           "allow": allow, "excess": ex, "fix": fix})
        bc = by_cat.setdefault(cat, {"name": CATEGORIES[cat]["name"], "count": 0, "excess": 0})
        bc["count"] += c
        bc["excess"] += ex
        if ex > 0:
            for line_no, ln, mt in positions.get(pid, []):
                hits.append({"id": pid, "category": cat, "label": label,
                             "line_no": line_no, "line": ln.strip(), "match": mt})

    chars = max(len(text), 1)
    per_1k = round(excess_total / chars * 1000, 2)
    score = max(0, 100 - penalty)
    by_pattern.sort(key=lambda d: (-d["excess"] * CATEGORIES[d["category"]]["weight"], -d["count"]))
    hits.sort(key=lambda h: h["line_no"])
    return {"score": score, "total_hits": total, "excess_hits": excess_total,
            "per_1k": per_1k, "by_pattern": by_pattern, "by_category": by_cat, "hits": hits}


# ─────────────────────────────────────────────────────────────────
# 프롬프트용 블록
# ─────────────────────────────────────────────────────────────────
def build_ai_tell_rule_block() -> str:
    """A23 룰 본문 — 사전에서 자동 생성 (사전을 고치면 룰도 같이 바뀐다)."""
    lines = [
        "[★★★ A23. AI 문체 지문 금지 — v3.6.1 신규 ★★★]",
        "이 룰은 모든 회차·모든 장르에 적용된다. 엔진이 집필 직후 아래 사전으로 자동 검사한다.",
        "(대사 안의 말버릇은 검사하지 않는다. 지문만 검사한다.)",
        "",
        "분량은 사건·대사 교환·장면으로 채운다. 몸짓·정적·감각 묘사로 늘리지 않는다.",
        "아래 표현은 '회차당 허용 횟수'를 넘기면 AI가 쓴 문장으로 판정된다.",
        "",
    ]
    for cat, meta in CATEGORIES.items():
        items = [(label, allow) for pid, c, rx, label, allow, fix in AI_TELL_CATALOG if c == cat]
        lines.append(f"■ {meta['name']} — {meta['why']}")
        lines.append("  " + " / ".join(f"{lb}({al}회)" for lb, al in items))
        lines.append(f"  → {meta['fix']}")
        lines.append("")
    lines += [
        "[바꾸는 법 — 예시]",
        "❌ 정적이 흘렀다. 세라가 숨을 들이켰다. 시선이 바닥에 머물렀다.",
        "✅ 세라가 케이크 상자를 바닥에 내려놨다. \"그럼 지난 100일은 뭔데.\"",
        "",
        "❌ 그것은 분노가 아니었다. 수치심이었다.",
        "✅ 하늘은 단톡방을 나가는 버튼 위에서 엄지를 멈췄다.",
        "",
        "❌ 묘한 감정이 가슴 한구석에서 일렁였다. 그게 시작이었다.",
        "✅ 태오는 장부를 덮었다. 덮고 나서야 펜 뚜껑을 안 닫은 걸 알았다.",
    ]
    return "\n".join(lines)


def build_ai_tell_feedback_block(report: dict, ep_number: int, top_n: int = 6) -> str:
    """직전 회차 검출 결과 → 이번 회차 프롬프트에 넣을 짧은 경고 (추가 호출 없음)."""
    if not report or report.get("empty"):
        return ""
    over = [p for p in report.get("by_pattern", []) if p["excess"] > 0][:top_n]
    if not over:
        return ""
    rows = [f"- {p['label']}: {p['count']}회 (허용 {p['allow']}회) → {p['fix']}" for p in over]
    return (
        f"[직전 회차 EP{ep_number} AI 문체 검출 — 이번 회차에서 반복 금지]\n"
        + "\n".join(rows)
    )


FINAL_CRAFT_CHECK = """[출력 직전 최종 점검 — 가장 마지막에 읽는 지시]
1. 지문이 감정을 설명하는 곳이 있으면 지운다. 대사나 행동이 이미 보여 줬다.
2. 숨·시선·침·심장·정적·공기가 나오는 문장을 세어 본다. A23 허용 횟수를 넘으면 지운다.
3. 'A가 아니었다. B였다.'와 문단 끝 요약 한 줄('그게 전부였다' 등)은 0개여야 한다.
4. 몸짓 하나를 쓸 때는, 다른 인물이 같은 상황에서 하지 않을 동작인지 확인한다.
5. 분량이 모자라면 묘사를 늘리지 말고, 플롯 안에서 대사를 한 번 더 주고받게 한다."""


# ══════════════════════════════════════════════
# v3.10.0 — 회차 간 반복 (시리즈 단위 습관 동작 · 엔딩 모양)
#   실주행 EP1~15: 회차 안 A23은 100점인데, 회차를 건너
#   '보미가 마커 뚜껑을 이로 물었다'(10개 회차), '안경 없는 콧등을 밀어 올렸다'(8개 회차),
#   '보미가 책상을 두드렸다'(9개 회차)가 반복되고, 엔딩 15개 중 7개가 '손·펜이 멈추는' 정지 컷.
#   회차 하나만 보는 검사로는 안 잡힘 → 앞 회차들을 함께 보고 다음 회차 프롬프트에 넣는다. (무비용)
# ══════════════════════════════════════════════
_SERIES_STOP_GRAMS = ("있었다", "했다.", "였다.", "이었다", "말했다", "물었다.", "대답했")


def detect_series_repeats(episodes: dict, upto_ep: int, window: int = 5, min_eps: int = 3,
                          gram: int = 9, top_n: int = 8, exempt=None) -> list:
    """upto_ep 직전 window개 회차의 지문에서 min_eps개 이상 회차에 나온 구절 (무비용).

    Returns: [{"phrase": 구절, "eps": [회차...]}]  — 겹치는 구절은 가장 많이 나온 하나만.
    """
    eps = {}
    for k, v in (episodes or {}).items():
        try:
            k = int(k)
        except (TypeError, ValueError):
            continue
        if upto_ep - window <= k < upto_ep and v:
            eps[k] = v
    if len(eps) < min_eps:
        return []
    where = {}
    example = {}
    for k, text in eps.items():
        seen = set()
        for _, ln in _body_lines(text):
            s = re.sub(r"\s+", " ", ln.strip())
            for i in range(0, max(0, len(s) - gram + 1)):
                g = s[i:i + gram]
                if len(re.findall(r"[가-힣]", g)) >= gram - 3:
                    seen.add(g)
                    example.setdefault(g, (s, i))
        for g in seen:
            where.setdefault(g, set()).add(k)
    cands = [(g, sorted(e)) for g, e in where.items() if len(e) >= min_eps]
    # 흔한 서술 어미만으로 된 구절('~하고 있었다.')은 습관 동작이 아님
    cands = [(g, e) for g, e in cands if not any(g.strip().startswith(w) or g.strip() == w
                                                  for w in _SERIES_STOP_GRAMS)]
    cands.sort(key=lambda x: (-len(x[1]), x[0]))
    out = []
    for g, e in cands:
        core = _snap_words(*example[g], gram) if g in example else g.strip(" .,")
        if exempt and any(k and k in core for k in exempt):  # 포맷 장치(드럼롤 등)는 반복이 정상
            continue
        line = example.get(g, ("", 0))[0]
        if any(core in o["phrase"] or o["phrase"] in core or _overlap(core, o["phrase"], 4)
               or (line and line == o["_line"]) for o in out):
            continue
        out.append({"phrase": core, "eps": e, "_line": line})
        if len(out) >= top_n:
            break
    for o in out:
        o.pop("_line", None)
    return out


def _snap_words(line: str, i: int, gram: int) -> str:
    """잘린 n글자 조각을 어절 경계까지 넓힌다 ('미가 책상을 두드' → '보미가 책상을 두드렸다')."""
    a, b = i, i + gram
    while a > 0 and line[a - 1] != " ":
        a -= 1
    while b < len(line) and line[b] not in " .,!?…":
        b += 1
    return line[a:b].strip(" .,")


def _overlap(a: str, b: str, k: int = 6) -> bool:
    """두 구절이 k글자 이상 이어서 겹치는지 (같은 동작의 앞뒤 조각 묶기)."""
    for i in range(0, max(0, len(a) - k + 1)):
        if a[i:i + k] in b:
            return True
    return False


def recent_endings(episodes: dict, upto_ep: int, window: int = 5, n_lines: int = 2) -> list:
    """직전 window개 회차의 마지막 n_lines줄 (빈 줄 제외). [(회차, '줄 / 줄')]"""
    out = []
    for k in range(max(1, upto_ep - window), upto_ep):
        text = (episodes or {}).get(k) or (episodes or {}).get(str(k))
        if not text:
            continue
        lines = [ln.strip() for ln in text.strip().split("\n") if ln.strip()]
        if lines:
            out.append((k, " / ".join(lines[-n_lines:])))
    return out


def build_series_repeat_block(episodes: dict, ep_number: int, exempt=None) -> str:
    """다음 회차 집필 프롬프트용: 회차 간 반복 동작 + 최근 엔딩 모양. 비어 있으면 ''."""
    reps = detect_series_repeats(episodes, ep_number, exempt=exempt)
    ends = recent_endings(episodes, ep_number)
    if not reps and len(ends) < 3:
        return ""
    lines = [f"[회차 간 반복 — 직전 회차들에서 이미 여러 번 쓴 것 · EP{ep_number} 집필 전 확인]"]
    if reps:
        lines.append("아래 구절(인물 습관 동작 등)은 최근 회차마다 나왔다. 이번 회차에서는 쓰지 않는다. "
                     "같은 인물의 버릇을 보여 줘야 하면 새 동작을 만든다.")
        for r in reps:
            lines.append(f"- '{r['phrase']}' (EP{', EP'.join(map(str, r['eps']))})")
    if len(ends) >= 3:
        lines.append("최근 회차의 마지막 줄들이다. 이번 회차 엔딩은 이들과 모양이 달라야 한다 "
                     "(손·펜이 멈추는 정지 컷이 이어졌다면 대사·행동·새 정보 공개로 끊는다).")
        for k, e in ends:
            lines.append(f"- EP{k}: {e}")
    return "\n".join(lines)


def _self_test():
    ai = """차인부
블루진픽처스

EP1. 비참 배틀

정적이 흘렀다.
세라가 숨을 깊이 들이켰다.
시선이 바닥에 머물렀다.
그것은 분노가 아니었다. 수치심이었다.
묘한 감정이 가슴 한구석에서 일렁였다.
"아니, 그게 아니라 진짜였다니까."
공기가 순식간에 얼어붙었다.
그게 시작이었다.
마치 시간이 멈춘 듯했다."""
    human = """차인부
블루진픽처스

EP1. 비참 배틀

세라가 케이크 상자를 바닥에 내려놨다.
"우리 사귀었어? 이게 질문이냐고."
하늘이 손을 들었다.
"목격자 수는 내가 더 많아. 반 단톡방 서른두 명."
보미는 아무 말 없이 화이트보드에 점수표를 붙였다.
태오는 장부를 덮었다. 덮고 나서야 펜 뚜껑을 안 닫은 걸 알았다."""
    r1 = detect_ai_tells(ai)
    r2 = detect_ai_tells(human)
    ids = {p["id"] for p in r1["by_pattern"]}
    for need in ("A01", "G01", "G07", "N01", "V01", "V03", "A02", "S01", "M01", "A03"):
        assert need in ids, (need, ids)
    assert "N02" not in ids, "대사 줄은 검사하지 않아야 함"
    assert r1["score"] <= 75, r1["score"]  # 9줄 샘플 기준 (실제 회차는 누적되어 더 낮아짐)
    assert r2["total_hits"] == 0 and r2["score"] == 100, r2
    assert "A23" in build_ai_tell_rule_block()
    fb = build_ai_tell_feedback_block(r1, 1)
    assert "정적이 흘렀다" in fb
    _eps = {k: f"EP{k}. 제목\n\n보미가 마커 뚜껑을 이로 물었다.\n태오는 사과 {k}개를 셌다.\n\"대사 {k}\"\n태오의 펜이 장부 위에서 멈췄다."
            for k in range(1, 6)}
    _r = detect_series_repeats(_eps, 6)
    assert any("뚜껑을 이로" in x["phrase"] for x in _r), _r
    assert all("대사" not in x["phrase"] for x in _r)
    assert "EP5" in build_series_repeat_block(_eps, 6)
    assert build_ai_tell_feedback_block(r2, 1) == ""
    return r1, r2


if __name__ == "__main__":
    a, b = _self_test()
    print("AI 샘플 점수", a["score"], "검출", [p["id"] for p in a["by_pattern"]])
    print("사람 샘플 점수", b["score"])
    print("self-test OK")
