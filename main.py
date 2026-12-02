"""
👖 BLUE JEANS WEB NOVEL ENGINE v3.13.0 — main.py
3단계 파이프라인 (CONCEPT → BUILD-UP → WRITING) + EXTENSION
Core Arc 완결형 설계 + 인기 대응 확장 모드
v3.0: Phase A 데이터 모듈 통합 (motifs/character/market/strategy)
      Phase B 신규 5종 블록 빌더 활성화 (use_v3_blocks=True)
v3.2: 출력 위생 + 대사 환원 + 자가검수 10축
v3.3: ADULT_CONTENT_FIDELITY 11번째 축 + 등급별 동적 가중치 + A17·A18 룰
v3.4: 학술 논문 기반 메이저 업데이트 (백종인 2022 + 스나이더 + 프롭/보글러)
      · 모티프 사전 205종 통합 재구조화 (NARRATIVE_MOTIFS_205)
      · 첫 장면 9유형 (FIRST_SCENE_TYPES_9)
      · 1차/2차 위기 구조 (TWO_TIER_CRISIS_STRUCTURE)
      · 안 좋은 첫인상-한 공간 플롯 (BAD_FIRST_IMPRESSION_PLOT)
      · 버디러브 5단계 포뮬러 추가
      · 프롭 7원형 + 보글러 8원형 학술 안전망
      · A19·A20·A21 룰 본문 집필 프롬프트에 강제 주입
v3.4.1: [버그 수정] STEP 3-4 독자 시뮬레이터 multiselect 크래시 해결
        · concept_persona가 READER_PERSONAS 키와 불일치할 때 default 필터링
v3.5: 계측기 문체 차단 (수치 정밀 표현 절제)
      · A22. 수치 정밀 표현 금지 룰 본문 집필 프롬프트에 강제 주입
      · NUMERIC_PRECISION 12번째 자가검수 축 + UI 라벨 추가
      · 12축 가중치 재조정 (19금 0.05 / 15금 0.08)
v3.5.1: [안전 패치] 원고 손상 방지
        · 응답이 길이 한도에서 끊기면 한도를 늘려 1회 재시도, 그래도 끊기면 저장 안 함
        · 분량 보완 버튼 버그 수정 (집필 버튼 안쪽 중첩으로 실행되지 않던 문제)
          + 통째 재집필 → 모자란 분량만 장면 추가 (기존 문단 보존, 되돌리기 제공)
        · 반복 자동 정리 버튼 같은 버그 수정 → 원고 영역으로 이동
        · 개별 회차 DOCX 파일명에 날짜·시각 추가
v3.6.0: [비용 패치]
        · 모델 교체: claude-opus-4-7 → claude-opus-5-5 / claude-sonnet-4-6 → claude-sonnet-5-5
        · 추론 강도(effort) 기본 low + 추론 여유분(THINKING_HEADROOM) 자동 가산
        · 회차 집필·플롯 프롬프트 공통 블록 1시간 프롬프트 캐싱 (CACHE_SPLIT)
        · 호출별 토큰·금액 기록 + "💰 API 사용량 · 비용 설정" 패널 (프로젝트 JSON에 저장)
        · 비용이 드는 버튼에 "API n회" 표시
v3.6.1: [문장 품질 · AI 문체 차단 설계]
        · 원인 제거: 분량 규칙·집필 지시·미장센 체크리스트·몰입 규칙에 있던
          "감각 묘사·비언어 신호(시선·호흡·정적)로 분량 채우기" 지시를 삭제·개정
          → 분량은 사건·대사 교환·인물의 선택으로 채움
        · ai_tells.py 신설 — AI 문체 지문 사전(8유형 46패턴) 단일 출처
          (프롬프트 A23 룰 · 13번째 자가검수 축 · 화면 리포트가 같은 사전 사용)
        · 회차 집필 직후 자동 검사 패널 (무비용, 지문만 검사)
        · 직전 회차 검출 결과를 다음 회차 프롬프트에 자동 주입 (추가 호출 없음)
        · AI 문체 교정 제안: 검출된 줄만 보내 대안 받기 → 작가가 체크한 항목만 적용 · 되돌리기
        · 본문 집필(Opus) 추론 강도 기본값 low → medium (문장 품질 우선)
v3.7.0: [코미디 패치 — 「차인부」 대응]
        · STEP 1 "🎭 시리즈 포맷" 칸 신설: 회차 포맷(연속형/게스트형) · 포맷 장치 ·
          시점 인물 · 미성년 주요 인물 · 비밀 노출 단계(단계표·폭로 회차·누설 금지 표현)
        · 컨셉 카드 저장 시 폼에 없는 필드(serial_config 등) 보존 (이전: 덮어써서 유실)
        · 미성년 작품은 수위 모드와 무관하게 15금 집필 고정
        · 포맷 장치 키워드는 반복 검사·자동 정리에서 제외
        · 비밀 누설 검사: 폭로 회차 전 다른 인물의 대사에 누설 금지 표현이 나오면 경고 (무비용)
v3.7.1: 푸터 버전 표시를 하드코딩 "v2.6" → prompt.ENGINE_VERSION · 빌드 날짜로 교체
v3.8.0: [실사용 테스트 반영 — 차인부 EP1까지 직접 실행하며 찾은 문제]
        · 호출 중 실시간 진행 표시 (연결/추론/작성 · 경과 시간 · 받은 글자 수)
        · JSON 파싱: 문자열 안 따옴표 손상 json_repair 복구 (주연 바이블 1회 실패 사례), 디버그 원문 전체 표시
        · 비용 패널을 스크립트 끝에서 그려 방금 쓴 비용이 바로 보이게 함
        · 프로젝트 불러오기: 업로드 직후 패널이 접혀 버튼이 숨던 문제 / 완료 메시지가 사라지던 문제
        · 연재 설정: 저장된 값(불러온 JSON) 미리 채움, 미성년 작품 기본 15금만, 버튼 문구 정정
        · 상태 메시지의 '~' 두 개가 취소선으로 깨지던 문제
        · Core Arc 목록에 게스트·비밀 단계 표시, 탭/제목 '19금 집필' → '원고 집필'
        · Profession Pack: '학생 (고등학교 2학년)'이 교육직으로 잡히던 문제
        · 자동 저장·복구: 주소의 pid로 매 실행 끝마다 서버에 스냅샷 저장, 연결이 끊겨도 복구 버튼
          (실사용 테스트에서 긴 호출 중 세션이 초기화되어 STEP 2 결과물 전부 유실된 사례)
        · 호출 시간 상한 (Opus 12분 · Sonnet 6분) — 넘기면 중단·원인 안내, 저장 안 함
        · 본문 집필 추론 강도 기본값 medium → low (EP1 20분+ 지연 사례)
v3.8.1: 물결표 보호가 실제로 적용되지 않던 문제 수정(__wrapped__ 검사 오류) ·
        스피너에 경과 시간 표시(show_time) — 추론 단계에서도 시간이 계속 흐름
v3.8.2: 서술 인칭 고정(시리즈 포맷 '서술 인칭' 칸 + 직전 회차 자동 감지) ·
        15금 작품 다운로드 영역의 '19금' 라벨 정정
v3.8.3: 캐릭터 바이블 구조 정규화(normalize_character_bible) — JSON 복구가 villain을
        love_interests 안에 넣던 사고 대응 (저장·복원·집필 시점 모두 적용) · 스냅샷 버전 표기 정정
v3.9.0: [남은 문제 일괄 수정]
        · 설정 충돌 검사: 요약 호출 하나로 요약 + 확정 사실 대장(fact_ledger) + 충돌 검사
          → 대장을 다음 회차 플롯·본문 프롬프트에 주입, 충돌은 원고 영역에 표시 (추가 호출 없음)
        · 분량 초과: 줄이기 제안(문단별 축약·삭제안, 작가가 체크한 것만 적용 · 되돌리기)
        · "👉 지금 할 일" 한 줄 안내 (실행 끝에서 갱신)
        · 집필 완료 메시지에 원고 위치 안내, 주연 바이블 실패 시 재시도 안내
v3.9.1: [실주행 버그] 프로젝트 JSON을 불러온 뒤 STEP 1 직접 입력 양식의 주인공·시리즈 포맷·
        비밀 단계 칸이 빈 값으로 남음 (입력칸이 첫 화면 값을 기억) → '저장'을 누르면 카드가
        빈 값으로 덮어써짐. 카드가 바뀌면 양식 기억값을 비우고 새 카드 값으로 다시 채움
        (_reset_direct_form_if_card_changed). 작품 지향 라디오도 같은 원인으로 불러온 작품의
        지향(중립 등)을 매 실행 첫 화면 값(남성향 등)으로 몰래 덮어쓰던 문제 함께 해결
        · 회차 선택칸(플롯·집필)이 불러온 뒤에도 1화에 머물던 문제 → 다음에 할 회차로 맞춤
          (집필 직후에는 방금 쓴 회차에 머물러 보완·줄이기·AI 지문 점검을 이어서 할 수 있게 함)
        · 📒 앞 회차 사실 대장 채우기 — v3.9.0 이전에 쓴 회차(대장 비어 있음)를 한 번에 채움
          (실주행 EP4 충돌 검사 5건 중 4건이 'EP1~3 대장 없음'에서 나온 추측)
        · 최소 분량에 100자 이하로 모자라면 '분량 미달' 경고·Opus 보완 버튼 대신 안내만
          (실주행 EP5: 17자 모자란 원고에 미달 경고)
        · [실주행 버그] 3-1 '원고' 칸이 표시 전용 — 고쳐도 저장 안 되고 보완·줄이기 뒤에도 옛 원고 표시
          → 항상 최신 원고 + 직접 고친 내용 저장(칸 밖 클릭) + 되돌리기 백업
        · [실주행 버그] '💾 즉시 백업' JSON 두 곳이 키를 손으로 나열해 사실 대장·충돌·비용 기록 누락
          → build_project_snapshot()으로 통일
        · [실주행 버그] 상단 '프로젝트 JSON 다운로드'가 화면 맨 위에서 먼저 만들어져 집필 직후 받으면
          방금 쓴 회차가 빠짐 → 실행 끝에서 채움(_render_save_panel). 15금 작품 '19금 원고' 표기 정정
        · 분량 보완 요청량 ×1.3, 원고 제목 줄 표시 정정, 안내 문구 숫자 조사(6으로)
v3.9.2: [배포 후 실주행] v3.9.1의 양식 초기화가 실제 브라우저에선 효과 없음 (브라우저가 같은 칸의
        옛 빈 값을 다시 보내 옴 — 테스트 도구에선 재현 안 됨) → 칸 이름에 세대 번호(_dk)를 붙여
        카드가 바뀌면 새 칸으로 다시 만듦
        · GitHub 반영 시 main.py만 새로 읽히고 prompt.py는 옛 것이 남는 현상 → 버전 짝 불일치 알림
          (Manage app → Reboot app 안내)
v3.10.0: [15화 점검 결과 반영]
        · 🔁 회차 간 반복 — 앞 5회차 지문에 3번 이상 나온 동작(실주행: '마커 뚜껑을 이로 물었다' 10개 회차,
          '안경 없는 콧등을 밀어 올렸다' 8개 회차)과 최근 엔딩 모양(15개 중 7개가 손·펜이 멈추는 컷)을
          다음 회차 프롬프트에 넣어 피하게 함 + 원고 영역에 표시 (무비용 · 포맷 장치 낱말은 제외)
        · 🔐 비밀 단계 위반 — 요약 호출에서 단계표와 대조 (추가 호출 없음), 이전 회차는 점검 버튼(1회)
        · 게스트 과밀 방지 규칙 (prompt.py 참조)
v3.11.0: STEP 1 시리즈 포맷에 ⚡ 빠른 전개(1020 모드) · 서브 커플 · 게스트 사연 후보 칸
        · 🎭 세 장면(키득·공감·뭉클) 점검 — 요약 호출에서 함께 (추가 비용 없음), 빈 칸 표시
          (로코·코미디·1020 작품 + 모든 작품의 EP1~4)
v3.12.0: [이중 검수 · 앞 4화 관문]
        · 🧪 집필 직후 별도 검수 호출(Sonnet)이 채점 → 불합격이면 지적을 넣어 1회 다시 씀(기본: 앞 4화만),
          두 초고 중 점수 높은 쪽 채택 · 다른 하나는 보관(🔄 바꾸기)
        · 🚧 앞 4화 관문 — EP1~4가 검수를 통과해야 EP5 집필 버튼이 열림 (작가 무시 체크 가능)
        · 플롯 단계에서 키득·공감·뭉클 장면이 비면 1회 다시 설계 (싼 단계에서 먼저 거름)
v3.13.0: 이중 검수를 Fable 5.2(claude-fable-5-2)로 — 쓴 모델(Opus)보다 위 등급이 채점 ·
        추론 강도 low · 출력 상한 1,200토큰 · 가격표($8/$40) 추가
© 2026 BLUE JEANS PICTURES
"""

import streamlit as st
from bj_header import render_header  # 공통 헤더 (Writer Engine 기준)
import anthropic
import json
import re
import io
import zipfile
from datetime import datetime

from prompt import (
    SYSTEM_PROMPT, GENRE_RULES, WEB_NOVEL_FORMULAS, CLIFFHANGER_TYPES,
    PLATFORM_LENGTH, get_platform_length, NARRATIVE_MOTIFS, READER_PERSONAS,
    NARRATIVE_TONE_PRESETS, build_system_prompt,
    build_parse_brief_prompt, build_generate_concept_prompt, build_augment_concept_prompt,
    build_core_arc_prompt, build_extension_arc_prompt,
    build_plant_payoff_prompt, build_character_bible_prompt,
    build_main_character_bible_prompt, build_supporting_character_bible_prompt,
    build_episode_plot_prompt, build_episode_write_prompt,
    build_rating_convert_prompt, build_alternative_scene_prompt,
    build_quality_check_prompt, build_episode_summary_prompt,
    build_reader_simulation_prompt,
    # v2.6.4 — 컨텍스트 인식 묘사 시스템
    get_character_first_episodes, detect_scene_types,
    # v3.0 — IdeaSeed JSON → 콘셉트 카드 변환
    build_ideaseed_to_concept_prompt,
    # v3.0 Phase C — 자가 검수 + 핀포인트 재집필
    build_validation_prompt, build_episode_redo_prompt,
    build_episode_expand_prompt,  # v3.5.1
    build_ai_tell_fix_prompt,     # v3.6.1
    # v3.7.0 — 시리즈 포맷 · 미성년 보호 · 비밀 누설 검사
    is_minor_cast, format_device_keywords, detect_secret_leaks,
    detect_narration_person,  # v3.8.2
    parse_summary_output, format_fact_ledger, build_episode_trim_prompt,  # v3.9.0
    parse_secret_violations, build_secret_check_text,  # v3.10.0
    parse_beats, needs_beat_check, is_fast_mode,  # v3.11.0
    build_episode_review_prompt, judge_review, build_review_notes_block, REVIEW_KEYS,  # v3.12.0
    # v3.0 Phase D — 기획서 자동 변환
    build_brief_to_seed_prompt, build_brief_episode_extraction_prompt,
)
from profession_pack import (
    PROFESSION_PACK, PROFESSION_KEYWORDS,
    detect_profession_category, build_profession_block, build_multi_profession_block,
)
# v3.0 — 작품 지향 자동 추론 (4축 타겟팅의 1차 분류)
try:
    from data_character import detect_work_orientation, READER_CONSUMPTION_TIERS
    _V3_ORIENTATION_AVAILABLE = True
except ImportError:
    detect_work_orientation = lambda concept: "female"
    READER_CONSUMPTION_TIERS = {}
    _V3_ORIENTATION_AVAILABLE = False
# v3.0 Phase C — 자가 검수 + 전환점 자동 감지
try:
    from engine_validator import (
        VALIDATION_MODES,
        VALIDATION_THRESHOLDS,
        validate_planning_to_writing_mapping,
        compute_episode_validation_score,
        detect_transition_episodes,
        get_validation_mode_for_episode,
        generate_material_usage_report,
        summarize_cumulative_25,
    )
    _V3_VALIDATOR_AVAILABLE = True
except ImportError:
    VALIDATION_MODES = {}
    VALIDATION_THRESHOLDS = {"episode_pass": 75, "episode_warn": 65, "episode_redo": 55}
    validate_planning_to_writing_mapping = lambda *a, **kw: {}
    compute_episode_validation_score = lambda *a, **kw: {}
    detect_transition_episodes = lambda c, t=42: []
    get_validation_mode_for_episode = lambda *a, **kw: {"should_run_auto": False}
    generate_material_usage_report = lambda *a, **kw: ""
    summarize_cumulative_25 = lambda *a, **kw: {}
    _V3_VALIDATOR_AVAILABLE = False
from parser import parse_brief
# v3.0 Phase D — 기획서 회차 구조 자동 감지
try:
    from parser import detect_episode_structure, extract_episode_storylines
    _V3_PARSER_AVAILABLE = True
except ImportError:
    detect_episode_structure = lambda text: {"has_episode_structure": False, "act_markers": [], "episode_markers": [], "max_episode": 0}
    extract_episode_storylines = lambda text: []
    _V3_PARSER_AVAILABLE = False
from docx_builder import (
    build_episode_docx, build_season_docx, build_proposal_docx,
)

# ══════════════════════════════════════════════
# Page Config
# ══════════════════════════════════════════════
st.set_page_config(
    page_title="BLUE JEANS · Web Novel Engine",
    page_icon="👖",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ══════════════════════════════════════════════
# CSS — 블루진픽처스 디자인 시스템
# ══════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard.css');
@import url('https://cdn.jsdelivr.net/gh/projectnoonnu/2408-3@latest/Paperlogy.css');
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&display=swap');

:root {
    --navy: #191970;
    --y: #FFCB05;
    --bg: #F7F7F5;
    --card: #FFFFFF;
    --card-border: #E2E2E0;
    --t: #1A1A2E;
    --r: #D32F2F;
    --g: #2EC484;
    --dim: #8E8E99;
    --light-bg: #EEEEF6;
    --display: 'Playfair Display', 'Paperlogy', 'Georgia', serif;
    --heading: 'Paperlogy', 'Pretendard', sans-serif;
    --body: 'Pretendard', -apple-system, sans-serif;
}
html, body, [class*="css"] {
    font-family: var(--body) !important;
    color: var(--t);
}
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"],
[data-testid="stMainBlockContainer"], [data-testid="stHeader"],
[data-testid="stBottom"], [data-testid="stSidebar"] {
    background-color: var(--bg) !important;
    color: var(--t) !important;
}
.brand-header {
    text-align: center;
    padding: 2rem 0 1.5rem;
    border-bottom: 2px solid var(--y);
    margin-bottom: 1.5rem;
}
.brand-header .company {
    font-family: var(--display);
    font-weight: 900; font-size: 0.85rem;
    letter-spacing: 0.35em; color: var(--navy);
    margin-bottom: 0.25rem;
}
.brand-header .engine {
    font-family: var(--heading);
    font-weight: 700; font-size: 1.6rem;
    letter-spacing: 0.5em; color: var(--navy);
    margin-bottom: 0.3rem;
}
.brand-header .tagline {
    font-family: var(--body);
    font-weight: 300; font-size: 0.7rem;
    letter-spacing: 0.3em; color: var(--dim);
}
.section-header {
    background: var(--y);
    padding: 8px 16px; border-radius: 4px;
    margin: 1.2rem 0 0.6rem; display: inline-block;
}
.section-header span {
    font-family: var(--heading);
    font-weight: 700; color: var(--navy);
    font-size: 0.85rem; letter-spacing: 0.05em;
}
.stButton > button {
    background: var(--navy) !important;
    color: #FFFFFF !important;
    border: none !important;
    font-family: var(--heading) !important;
    font-weight: 600 !important;
    letter-spacing: 0.05em !important;
    border-radius: 6px !important;
    padding: 0.5rem 1.5rem !important;
}
.stButton > button:hover {
    background: var(--y) !important;
    color: var(--navy) !important;
}
.stTabs [data-baseweb="tab-list"] {
    gap: 0;
    border-bottom: 2px solid var(--card-border);
}
.stTabs [data-baseweb="tab"] {
    font-family: var(--heading) !important;
    font-weight: 600 !important;
    color: var(--dim) !important;
    font-size: 0.9rem !important;
    padding: 0.8rem 2rem !important;
}
.stTabs [aria-selected="true"] {
    color: var(--navy) !important;
    border-bottom: 3px solid var(--y) !important;
}
.stProgress > div > div {
    background-color: var(--y) !important;
}
textarea { font-family: var(--body) !important; font-size: 0.9rem !important; }
.rating-badge-19 {
    background: var(--r); color: white;
    padding: 2px 8px; border-radius: 4px;
    font-size: 0.75rem; font-weight: 700;
}
.rating-badge-15 {
    background: var(--g); color: white;
    padding: 2px 8px; border-radius: 4px;
    font-size: 0.75rem; font-weight: 700;
}
.seq {
    display: inline-block;
    background: var(--navy); color: #FFFFFF !important;
    padding: 2px 10px; border-radius: 12px;
    font-family: var(--heading);
    font-weight: 700; font-size: 0.75rem;
    letter-spacing: 0.03em; margin-right: 6px;
}
.sub-tab-header {
    font-family: var(--heading);
    font-weight: 700; color: var(--navy);
    font-size: 1rem; margin: 1rem 0 0.5rem;
    padding-bottom: 0.3rem;
    border-bottom: 1px solid var(--card-border);
}
.mode-card {
    background: var(--card);
    border: 1px solid var(--card-border);
    border-radius: 8px;
    padding: 1rem;
    margin: 0.5rem 0;
}
</style>
""", unsafe_allow_html=True)

# v3.8.0 — 상태 메시지의 물결표(~) 취소선 깨짐 방지
#   "EP26~50 … 1~2분"처럼 ~가 두 번 나오면 마크다운 취소선으로 렌더링되던 문제
def _tilde_safe(fn, is_spinner=False):
    def _w(body=None, *a, **kw):
        if isinstance(body, str):
            body = body.replace("\\~", "~").replace("~", "\\~")
        if is_spinner:
            # v3.8.1: 경과 시간을 브라우저에서 계속 표시 (모델이 추론 중이라 응답이 없어도 멈추지 않음)
            kw.setdefault("show_time", True)
        try:
            return fn(body, *a, **kw)
        except TypeError:
            kw.pop("show_time", None)
            return fn(body, *a, **kw)
    _w._bj_tilde = True
    return _w


# v3.8.1: Streamlit 함수에는 원래 __wrapped__가 있어 v3.8.0의 중복 방지 검사가
#         모든 함수를 건너뛰었음 → 전용 표식(_bj_tilde)으로 교체
for _n in ("spinner", "info", "success", "warning", "error", "caption"):
    if not getattr(getattr(st, _n), "_bj_tilde", False):
        setattr(st, _n, _tilde_safe(getattr(st, _n), is_spinner=(_n == "spinner")))

# v3.6.1 — AI 문체 지문 검출 (무비용)
try:
    from ai_tells import detect_ai_tells, build_ai_tell_feedback_block
except ImportError:
    detect_ai_tells = None
    build_ai_tell_feedback_block = lambda *a, **kw: ""
try:  # v3.10.0 회차 간 반복
    from ai_tells import detect_series_repeats, build_series_repeat_block
except ImportError:
    detect_series_repeats = lambda *a, **kw: []
    build_series_repeat_block = lambda *a, **kw: ""

# ══════════════════════════════════════════════
# Brand Header
# ══════════════════════════════════════════════
render_header("WEB NOVEL ENGINE", tagline="SERIALIZED WEB NOVEL")

# v3.9.2: Streamlit Cloud는 GitHub 반영 시 main.py만 새로 읽고, 이미 불러온 prompt.py 등은 옛 것을
#   그대로 쓰는 경우가 있음 (실주행: main은 v3.9.1, 푸터는 v3.9.0). 짝이 안 맞으면 알림.
MAIN_VERSION = "v3.13.0"
try:
    from prompt import ENGINE_VERSION as _PV
except ImportError:
    _PV = MAIN_VERSION
if _PV != MAIN_VERSION:
    st.warning(f"⚠️ 엔진 파일이 일부만 새 버전으로 바뀌었습니다 (화면 {MAIN_VERSION} · 프롬프트 {_PV}). "
               "앱 오른쪽 아래 **Manage app → ⋮ → Reboot app**을 한 번 눌러 주세요. "
               "작업 중이면 먼저 💾 프로젝트 JSON을 받아 두세요.")

# ══════════════════════════════════════════════
# API Client
# ══════════════════════════════════════════════
MODEL_OPUS = "claude-opus-5-5"      # v3.6.0: claude-opus-4-7 → claude-opus-5-5
MODEL_SONNET = "claude-sonnet-5-5"  # v3.6.0: claude-sonnet-4-6 → claude-sonnet-5-5
MAX_TOKENS_ARC = 12000
MAX_TOKENS_EPISODE = 16000   # v2.6.2: 8000→16000, 5,000~6,500자 안정 생성
# v3.0 수정: 본격 작품(시리즈 OTT, 50화 웹소설)의 풍부한 출력 대응
MAX_TOKENS_STRUCTURE = 8000        # 6000→8000 (콘셉트 카드, 보강)
MAX_TOKENS_CHARACTER_BIBLE = 14000 # 10000→14000 (일관성 규칙 추가로 출력 증가 대응)
MAX_TOKENS_PLANT_MAP = 16000       # 신설 — 떡밥 12~18개 풍부한 출력 (4명의 전남편들 검증)
MAX_TOKENS_EPISODE_PLOT = 4000     # 신설 — 회차 1개 플롯 (작은 출력)
MAX_TOKENS_ANALYSIS = 4000

# ── v3.6.0 비용 관리 ──────────────────────────────────────────
# Opus 5.5·Sonnet 5.5는 추론(thinking)이 꺼지지 않고, 추론 토큰도
# max_tokens 한도 안에서 쓰이며 출력 요금으로 과금된다.
#  · 추론 강도(effort)를 기본 "low"로 낮춰 추론 토큰을 줄인다.
#  · 각 호출의 max_tokens에 추론 여유분을 더해, 추론이 한도를 먹어
#    본문이 중간에 끊기는 일을 막는다. (실제 사용한 토큰만 과금)
THINKING_HEADROOM = 8000
MAX_TOKENS_CEILING = 64000
# v3.8.0 — 호출 1회 시간 상한 (초). 넘기면 중단하고 원인·대처를 안내
CALL_TIME_LIMIT = {"claude-opus-5-5": 720, "claude-sonnet-5-5": 360, "claude-fable-5-2": 360}
EFFORT_LEVELS = ["low", "medium", "high"]
DEFAULT_EFFORT = {"episode": "low", "other": "low"}  # v3.8.0: 실사용 테스트에서 medium이 EP1 20분+ 지연 → low

# 1M 토큰당 달러 (2026-12 공식 가격표 기준. 가격이 바뀌면 여기만 수정)
#  cache_write_1h = 1시간 캐시 저장 (입력가 2배), cache_read = 캐시 재사용
MODEL_PRICING = {
    "claude-opus-5-5":   {"input": 4.0, "output": 20.0, "cache_write_1h": 8.0, "cache_write_5m": 5.0, "cache_read": 0.20},
    "claude-sonnet-5-5": {"input": 2.0, "output": 10.0, "cache_write_1h": 4.0, "cache_write_5m": 2.5, "cache_read": 0.10},
    # v3.13.0 — 이중 검수용 (Anthropic 가격표 기준, 2026-11 확인)
    "claude-fable-5-2":  {"input": 8.0, "output": 40.0, "cache_write_1h": 16.0, "cache_write_5m": 10.0, "cache_read": 0.20},
}
REVIEW_MODEL = "claude-fable-5-2"  # v3.13.0 검수는 쓴 모델(Opus)보다 위 등급이 본다
MAX_TOKENS_REVIEW = 1200  # 점수·짧은 근거만 (불합격일 때만 고칠 장면)

# 프롬프트 안에 이 표식이 있으면, 표식 앞부분(모든 회차 공통 블록)을
# 1시간 프롬프트 캐시에 올린다. prompt.py의 build_episode_write_prompt 등이 삽입.
try:
    from prompt import CACHE_SPLIT
except ImportError:
    CACHE_SPLIT = "<<<BJ_CACHE_SPLIT>>>"


@st.cache_resource
def get_client():
    return anthropic.Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])


def _build_user_content(prompt):
    """CACHE_SPLIT 표식이 있으면 [공통 블록(캐시) + 회차별 블록] 2개 블록으로 나눈다."""
    if CACHE_SPLIT in prompt:
        common, per_call = prompt.split(CACHE_SPLIT, 1)
        common, per_call = common.strip(), per_call.strip()
        if common and per_call:
            return [
                {"type": "text", "text": common,
                 "cache_control": {"type": "ephemeral", "ttl": "1h"}},
                {"type": "text", "text": per_call},
            ]
        prompt = (common + "\n\n" + per_call).strip()
    return prompt


def _usage_val(obj, name):
    if obj is None:
        return 0
    if isinstance(obj, dict):
        return obj.get(name) or 0
    return getattr(obj, name, 0) or 0


def estimate_cost(model, usage):
    """usage 객체(또는 dict)로 달러 비용 계산."""
    price = MODEL_PRICING.get(model)
    if not price:
        return 0.0
    inp = _usage_val(usage, "input_tokens")
    out = _usage_val(usage, "output_tokens")
    read = _usage_val(usage, "cache_read_input_tokens")
    write_total = _usage_val(usage, "cache_creation_input_tokens")
    cc = _usage_val(usage, "cache_creation") or None
    w5 = _usage_val(cc, "ephemeral_5m_input_tokens") if cc else 0
    w1 = _usage_val(cc, "ephemeral_1h_input_tokens") if cc else 0
    if write_total and not (w5 or w1):
        w1 = write_total  # 이 엔진은 1시간 캐시만 사용
    return (
        inp * price["input"]
        + out * price["output"]
        + read * price["cache_read"]
        + w1 * price["cache_write_1h"]
        + w5 * price["cache_write_5m"]
    ) / 1_000_000


def _call_label(prompt, label):
    if label:
        return label
    first = prompt.strip().split("\n", 1)[0] if prompt else ""
    first = first.replace("[TASK]", "").strip()
    return (first[:40] or "기타")


def _record_usage(label, model, usage, stop_reason, ok):
    """호출 1건의 토큰·금액을 세션 로그에 남긴다 (프로젝트 JSON에도 저장됨)."""
    od = _usage_val(usage, "output_tokens_details") or None
    entry = {
        "time": datetime.now().strftime("%m-%d %H:%M:%S"),
        "label": label,
        "model": model,
        "input": _usage_val(usage, "input_tokens"),
        "cache_write": _usage_val(usage, "cache_creation_input_tokens"),
        "cache_read": _usage_val(usage, "cache_read_input_tokens"),
        "output": _usage_val(usage, "output_tokens"),
        "thinking": _usage_val(od, "thinking_tokens") if od else 0,
        "cost": round(estimate_cost(model, usage), 4),
        "stop_reason": stop_reason or "",
        "saved": bool(ok),
    }
    try:
        log = st.session_state.setdefault("api_usage_log", [])
        log.append(entry)
    except Exception:
        pass
    return entry


def _effort_for(model, effort):
    if effort in EFFORT_LEVELS:
        return effort
    try:
        if model == MODEL_OPUS:
            return (st.session_state.get("effort_episode_sel")
                    or st.session_state.get("effort_episode", DEFAULT_EFFORT["episode"]))
        return (st.session_state.get("effort_other_sel")
                or st.session_state.get("effort_other", DEFAULT_EFFORT["other"]))
    except Exception:
        return "low"


def call_claude(prompt, max_tokens=4096, model=None, system=None,
                effort=None, label=None):
    """API 호출 + 재시도 + 끊김 차단 + 사용량 기록.

    v3.0+:  에러 시 명확한 메시지 + 1회 자동 재시도 + 빈 문자열 반환
    v3.5.1: 응답이 길이 한도(max_tokens)에서 끊기면 → 한도를 늘려 1회 재시도
            → 그래도 끊기면 저장하지 않고 빈 문자열 반환 + 오류 표시
            (이전: 문장 중간에서 끊긴 원고가 그대로 회차로 저장됨)
    v3.6.0: 추론 강도(effort) 지정 · 추론 여유분 · 공통 블록 1시간 캐시 ·
            호출별 토큰·금액 기록 (st.session_state.api_usage_log)
    """
    import time

    if model is None:
        model = MODEL_SONNET
    if system is None:
        system = SYSTEM_PROMPT
    label = _call_label(prompt, label)
    eff = _effort_for(model, effort)
    content = _build_user_content(prompt)
    budget = min(max_tokens + THINKING_HEADROOM, MAX_TOKENS_CEILING)

    def _ui(kind, msg, caption=None):
        try:
            getattr(st, kind)(msg)
            if caption:
                st.caption(caption)
        except Exception:
            pass

    # v3.8.0 — 실시간 진행 표시 (추론 중 / 작성 중 · 경과 시간 · 현재 글자 수)
    #   이전: 스피너만 돌아 10분 넘게 멈춘 것인지 알 수 없었음
    try:
        _ph = st.empty()
    except Exception:
        _ph = None
    t_start = time.time()

    def _progress(phase, n_chars, attempt_no, force=False, _last=[0.0]):
        if _ph is None:
            return
        now = time.time()
        if not force and now - _last[0] < 1.0:
            return
        _last[0] = now
        el = int(now - t_start)
        mm, ss = divmod(el, 60)
        retry = f" · 재시도 {attempt_no + 1}/2" if attempt_no else ""
        tip = ""
        if phase == "추론 중" and el >= 60:
            tip = " — 모델이 쓰기 전에 구상하는 단계입니다. 추론 강도가 높을수록 길어집니다."
        try:
            _ph.caption(f"⏳ {label} · {phase} · {mm}분 {ss:02d}초 경과 · 받은 글 {n_chars:,}자{retry}{tip}")
        except Exception:
            pass

    last_error = None
    for attempt in range(2):  # 최대 2번 시도 (원본 + 재시도 1회)
        try:
            client = get_client()
            full = []
            n_chars = 0
            _progress("연결 중", 0, attempt, force=True)
            limit = CALL_TIME_LIMIT.get(model, 600)
            timed_out = False
            with client.messages.stream(
                model=model,
                max_tokens=budget,
                system=system,
                messages=[{"role": "user", "content": content}],
                extra_body={"output_config": {"effort": eff}},
            ) as stream:
                for event in stream:
                    if time.time() - t_start > limit:
                        timed_out = True
                        break
                    if getattr(event, "type", "") != "content_block_delta":
                        _progress("추론 중" if not n_chars else "작성 중", n_chars, attempt)
                        continue
                    delta = getattr(event, "delta", None)
                    dtype = getattr(delta, "type", "")
                    if dtype == "text_delta":
                        piece = getattr(delta, "text", "") or ""
                        full.append(piece)
                        n_chars += len(piece)
                        _progress("작성 중", n_chars, attempt)
                    else:
                        _progress("추론 중" if not n_chars else "작성 중", n_chars, attempt)
                final = None if timed_out else stream.get_final_message()
            if timed_out:
                if _ph is not None:
                    _ph.empty()
                _record_usage(label, model, None, "timeout", ok=False)
                _ui("error",
                    f"⏱️ {label}: {limit // 60}분 안에 끝나지 않아 중단했습니다. 결과는 저장하지 않았습니다.",
                    f"추론 강도({eff})가 높으면 모델이 쓰기 전 구상에 오래 머뭅니다. "
                    "💰 API 사용량 · 비용 설정에서 추론 강도를 low로 낮춘 뒤 다시 시도하세요.")
                return ""
            _progress("마무리", n_chars, attempt, force=True)

            result = "".join(full)
            stop_reason = getattr(final, "stop_reason", None)
            usage = getattr(final, "usage", None)

            # ★ v3.5.1 끊김 감지 — 길이 한도에서 멈춘 응답은 저장 금지
            if stop_reason == "max_tokens":
                _record_usage(label, model, usage, stop_reason, ok=False)
                if attempt == 0 and budget < MAX_TOKENS_CEILING:
                    budget = min(int(budget * 1.5), MAX_TOKENS_CEILING)
                    _ui("warning",
                        f"⚠️ 응답이 길이 한도에서 끊겼습니다. 한도를 {budget:,}토큰으로 늘려 1회 다시 시도합니다.")
                    continue
                _ui("error",
                    "❌ 응답이 두 번 모두 길이 한도에서 끊겼습니다. 끊긴 원고는 저장하지 않았습니다.",
                    "추론 강도를 낮추거나(💰 API 사용량 · 비용 설정), 잠시 후 다시 시도하세요.")
                return ""

            if stop_reason == "refusal":
                _record_usage(label, model, usage, stop_reason, ok=False)
                _ui("error", "❌ 모델이 응답을 거부했습니다 (안전 필터). 결과를 저장하지 않았습니다.")
                return ""

            # 빈 응답 체크
            if not result or len(result.strip()) < 50:
                _record_usage(label, model, usage, stop_reason, ok=False)
                last_error = f"API 응답 너무 짧음 ({len(result)}자) — 안전 필터 또는 토큰 부족 가능"
                if attempt == 0:
                    time.sleep(2)
                    continue  # 재시도
                _ui("error", f"⚠️ API 응답 부족 (2회 시도 모두 실패): {last_error}",
                    "프롬프트 길이·안전 필터·일시적 API 문제 가능. 잠시 후 다시 시도하세요.")
                return ""

            _record_usage(label, model, usage, stop_reason, ok=True)
            if _ph is not None:
                _ph.empty()
            return result

        except Exception as e:
            last_error = f"{type(e).__name__}: {str(e)[:200]}"
            if attempt == 0:
                # 첫 시도 실패 — 잠시 대기 후 재시도
                time.sleep(3)
                continue

            # 재시도도 실패 — UI에 명확히 표시
            _ui("error", f"❌ API 호출 실패 (2회 시도): {last_error}",
                "원인 가능성:\n"
                "- 네트워크 오류 (잠시 후 재시도)\n"
                "- API rate limit (1분 후 재시도)\n"
                "- 토큰 한도 초과 (입력 또는 출력)\n"
                "- 안전 필터 차단\n"
                "- API 키 인증 오류")
            return ""

    return ""


def call_claude_opus(prompt, max_tokens=8000, system=None, effort=None, label=None):
    return call_claude(prompt, max_tokens=max_tokens, model=MODEL_OPUS,
                       system=system, effort=effort, label=label)


def normalize_character_bible(bible):
    """v3.8.3 — 캐릭터 바이블 구조 바로잡기.

    JSON 복구(json_repair)가 닫는 괄호 위치를 잘못 추정하면 villain/supporting이
    love_interests 배열 안으로 들어가는 사고가 생김 (차인부 실사용 테스트: 한도윤이
    빌런 자리에서 빠짐). 배열 안의 '이름 없는 묶음'에서 최상위 키를 끌어올린다.
    """
    if not isinstance(bible, dict):
        return bible
    top_keys = ("protagonist", "villain", "supporting", "love_interests")
    lis = bible.get("love_interests")
    if isinstance(lis, list):
        kept = []
        for item in lis:
            if isinstance(item, dict) and not item.get("name") and any(k in item for k in top_keys):
                for k in top_keys:
                    if k not in item:
                        continue
                    v = item[k]
                    if k == "love_interests" and isinstance(v, list):
                        kept.extend(x for x in v if isinstance(x, dict))
                    elif k == "supporting" and isinstance(v, list):
                        cur = bible.get("supporting") or []
                        names = {x.get("name") for x in cur if isinstance(x, dict)}
                        bible["supporting"] = cur + [x for x in v if isinstance(x, dict) and x.get("name") not in names]
                    elif not bible.get(k):
                        bible[k] = v
            else:
                kept.append(item)
        bible["love_interests"] = kept
    return bible


def safe_json(raw):
    """
    LLM이 반환한 텍스트에서 JSON 추출 & 파싱.
    여러 단계 정제를 거침:
      1. 마크다운 코드블록 제거
      2. { ... } 또는 [ ... ] 블록만 추출 (JSON 앞뒤에 설명 섞여도 OK)
      3. 제어 문자 제거
      4. 끝부분 trailing comma 제거
    """
    if not raw:
        return None

    # 1단계: 마크다운 코드블록 제거
    cleaned = re.sub(r"```json\s*", "", raw)
    cleaned = re.sub(r"```\s*", "", cleaned).strip()

    # 2단계: 첫 { 부터 매칭되는 } 까지 추출 (또는 [ ... ])
    def extract_json_block(text):
        """중괄호/대괄호 균형 맞는 JSON 블록 추출."""
        for open_c, close_c in [("{", "}"), ("[", "]")]:
            start = text.find(open_c)
            if start < 0:
                continue
            depth = 0
            in_string = False
            escape = False
            for i in range(start, len(text)):
                ch = text[i]
                if escape:
                    escape = False
                    continue
                if ch == "\\":
                    escape = True
                    continue
                if ch == '"' and not escape:
                    in_string = not in_string
                    continue
                if in_string:
                    continue
                if ch == open_c:
                    depth += 1
                elif ch == close_c:
                    depth -= 1
                    if depth == 0:
                        return text[start:i + 1]
        return None

    block = extract_json_block(cleaned)
    if block:
        cleaned = block

    # 3단계: 문제되는 제어 문자 제거 (JSON 외 문자열 안 제어 문자는 유지)
    cleaned = "".join(
        ch for ch in cleaned
        if ch >= " " or ch in "\n\r\t"
    )

    # 4단계: trailing comma 제거
    cleaned = re.sub(r",(\s*[}\]])", r"\1", cleaned)

    try:
        result = json.loads(cleaned)
    except json.JSONDecodeError:
        # ★ v3.8.0 — 문자열 안의 이스케이프 안 된 큰따옴표("우리 사귀었어?") 등
        #   LLM JSON의 흔한 손상을 json_repair로 복구 (차인부 주연 바이블 실패 사례)
        result = None
        try:
            import json_repair
            base = re.sub(r"```(?:json)?", "", raw).strip()
            fixed = json_repair.loads(base)
            if isinstance(fixed, (dict, list)) and fixed:
                result = fixed
        except Exception:
            result = None
        if result is None:
            # ★ 자동 복구 시도 — 응답이 토큰 한도에서 잘려서 닫는 괄호 부족한 경우
            # 균형 안 맞는 { } [ ] 카운트 후 부족분 추가
            recovered = _try_recover_truncated_json(cleaned)
            if recovered is None:
                return None
            result = recovered
    
    # ★ v3.0 안전장치 — LLM이 [{...}] 배열로 감싸 응답한 경우 첫 dict 추출
    # 콘셉트 카드는 항상 dict이어야 함 (list로 받으면 다운스트림에서 .get() 호출 실패)
    if isinstance(result, list):
        # 빈 배열이면 None
        if not result:
            return None
        # 첫 번째 요소가 dict면 그것을 사용
        if isinstance(result[0], dict):
            return result[0]
        # 그 외는 None (예상 못한 구조)
        return None
    
    return result


def _try_recover_truncated_json(text):
    """잘린 JSON 자동 복구 시도.
    
    토큰 한도로 응답이 중간에 끊긴 경우 닫는 괄호를 추가해 파싱 시도.
    재귀적으로 마지막 미완성 토큰을 잘라내며 시도.
    """
    if not text:
        return None
    
    # 1) 균형 카운트
    open_brace = text.count("{")
    close_brace = text.count("}")
    open_bracket = text.count("[")
    close_bracket = text.count("]")
    
    # 2) 부족한 닫는 괄호 자동 추가 (간단 케이스)
    missing_braces = max(0, open_brace - close_brace)
    missing_brackets = max(0, open_bracket - close_bracket)
    
    # 끝부분의 미완성 문자열 제거 시도
    # 마지막 따옴표 매칭 안 되면 마지막 따옴표까지만 사용
    cleaned_text = text.rstrip().rstrip(",")
    
    # 짝 안 맞는 따옴표 처리 (간단)
    quote_count = 0
    in_escape = False
    for ch in cleaned_text:
        if in_escape:
            in_escape = False
            continue
        if ch == "\\":
            in_escape = True
            continue
        if ch == '"':
            quote_count += 1
    
    # 따옴표가 홀수 개면 미완성 문자열이 끝에 있음 — 마지막 따옴표 직전에서 자르기
    if quote_count % 2 != 0:
        last_complete_quote = cleaned_text.rfind('"')
        if last_complete_quote > 0:
            # 그 직전 콤마/콜론 이전까지 자르기
            for split_ch in [",", "{", "[", ":"]:
                idx = cleaned_text.rfind(split_ch, 0, last_complete_quote - 100)
                if idx > 0:
                    cleaned_text = cleaned_text[:idx + 1]
                    if split_ch == ":":
                        cleaned_text = cleaned_text.rstrip(":")
                    break
            cleaned_text = cleaned_text.rstrip(",").rstrip()
    
    # 부족한 닫는 괄호 다시 카운트
    open_brace = cleaned_text.count("{")
    close_brace = cleaned_text.count("}")
    open_bracket = cleaned_text.count("[")
    close_bracket = cleaned_text.count("]")
    
    # 닫는 괄호 추가 (안쪽부터 — 보통 array가 안쪽, dict가 바깥)
    cleaned_text = cleaned_text.rstrip(",").rstrip()
    cleaned_text += "]" * max(0, open_bracket - close_bracket)
    cleaned_text += "}" * max(0, open_brace - close_brace)
    
    try:
        return json.loads(cleaned_text)
    except json.JSONDecodeError:
        return None

# ══════════════════════════════════════════════
# Session State 초기화
# ══════════════════════════════════════════════
defaults = {
    "concept_card": {},
    "core_arc": [],
    "core_arc_summaries": [],
    "extension_arc": [],
    "extension_mode": "bridge",
    "extension_eps": 50,
    "reader_feedback": "",
    "plant_map_core": {},
    "plant_map_extension": {},
    "character_bible": {},
    "episode_plots": {},
    "episodes_19": {},
    "episodes_15": {},
    "episode_summaries": {},
    "producer_note": "",
    "style_dna": "",
    "style_strength": "중",
    "brief_text": "",
    "intimacy_schedule": None,
    # v3.0 Phase C — 자가 검수
    "validation_mode": "auto_until_25",  # 1~25화 자동 + 26화부터 결정
    "validation_results": {},            # {ep_num: result_dict}
    "post_25_decided": False,            # 25화 모니터링 후 모드 변경 여부
    # v3.0 Phase D — 기획서 회차 스토리라인 보존
    "brief_episode_storylines": {},      # {ep_num: {"label": "", "raw_summary": "", ...}}
    "brief_act_structure": [],           # ACT 구조 정보
    # v3.6.0 — 비용 관리
    "api_usage_log": [],                 # 호출별 토큰·금액 기록
    # v3.9.0 — 확정 사실 대장 · 회차별 설정 충돌
    "fact_ledger": [],                   # [{ep, fact}]
    "ledger_backfilled": [],             # v3.9.1 대장 채우기를 마친 회차
    "secret_reports": {},                # v3.10.0 회차별 비밀 단계 위반
    "beat_reports": {},                  # v3.11.0 회차별 키득·공감·뭉클
    "review_reports": {},                # v3.12.0 이중 검수
    "episode_drafts": {},                # v3.12.0 채택 안 된 초고
    "review_on": True,
    "review_auto": "앞 4화만",
    "continuity_reports": {},            # {ep: [충돌 설명]}
    "effort_episode": "low",             # 본문 집필(Opus) 추론 강도 (v3.8.0: low 기본)
    "effort_other": "low",               # 그 밖의 호출(Sonnet) 추론 강도
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ══════════════════════════════════════════════
# 프로듀서 노트 (전역)
# ══════════════════════════════════════════════
with st.expander("🎬 프로듀서 노트 (전역 적용)", expanded=False):
    st.session_state.producer_note = st.text_area(
        "세션 전체에 적용할 지시사항",
        value=st.session_state.producer_note,
        height=80,
        placeholder="예: 대사 짧고 건조하게. 관능 씬은 촉각 중심. 여주 내면 독백 비중 높게.",
        label_visibility="collapsed",
    )

# ══════════════════════════════════════════════
# v3.6.0 API 사용량 · 비용 설정 (전역)
# ══════════════════════════════════════════════
def _usage_summary(log):
    tot = {"calls": 0, "cost": 0.0, "input": 0, "cache_read": 0, "cache_write": 0,
           "output": 0, "thinking": 0}
    by_label = {}
    for e in log or []:
        tot["calls"] += 1
        for k in ("cost", "input", "cache_read", "cache_write", "output", "thinking"):
            tot[k] += e.get(k, 0) or 0
        b = by_label.setdefault(e.get("label", "기타"), {"calls": 0, "cost": 0.0})
        b["calls"] += 1
        b["cost"] += e.get("cost", 0) or 0
    return tot, by_label


# v3.8.0: 패널은 자리만 먼저 잡고(_usage_slot) 내용은 스크립트 맨 끝에서 그린다.
#         이전: 패널 제목이 호출 전에 계산되어, 방금 쓴 비용이 다음 클릭 전까지 0으로 보였음
_usage_slot = st.container()


def _plot_beats_missing(plot, ep, concept):
    """v3.12.0: 플롯 beats(키득·공감·뭉클)가 비었는지 — 로코·1020 작품과 모든 작품의 EP1~4만."""
    if not isinstance(plot, dict) or not (needs_beat_check(concept) or int(ep) <= 4):
        return []
    b = plot.get("beats") or {}
    if not isinstance(b, dict):
        return ["키득", "공감", "뭉클"]
    return [k for k in ("키득", "공감", "뭉클")
            if not str(b.get(k, "")).strip() or str(b.get(k, "")).strip() in ("없음", "-", "씬 번호와 장면")]


def _render_save_panel():
    """v3.9.1: 실행 끝에서 그림 — 집필 직후에도 방금 쓴 회차까지 담긴 JSON을 받게."""
    snapshot = build_project_snapshot()
    snapshot_json = json.dumps(snapshot, ensure_ascii=False, indent=2)

    title_for_file = st.session_state.concept_card.get("title", "webnovel")
    st.download_button(
        "⬇️ 프로젝트 JSON 다운로드",
        data=snapshot_json.encode("utf-8"),
        file_name=f"{title_for_file}_project_{datetime.now().strftime('%Y%m%d_%H%M')}.json",
        mime="application/json",
        key="proj_save",
    )

    # 상태 요약
    status_bits = []
    if st.session_state.concept_card.get("title"):
        status_bits.append(f"컨셉: {st.session_state.concept_card.get('title', '')}")
    if st.session_state.core_arc:
        n_eps = sum(len(b.get("episodes", [])) for b in st.session_state.core_arc)
        status_bits.append(f"Core Arc {n_eps}화")
    if st.session_state.plant_map_core:
        status_bits.append(f"떡밥 {len(st.session_state.plant_map_core.get('plants', []))}개")
    if st.session_state.character_bible:
        status_bits.append("바이블 ✓")
    if st.session_state.episode_plots:
        status_bits.append(f"플롯 {len(st.session_state.episode_plots)}개")
    if st.session_state.episodes_19:
        status_bits.append(("원고" if is_minor_cast(st.session_state.concept_card) or "19" not in st.session_state.concept_card.get("serial_config", {}).get("rating_mode", "듀얼") else "19금 원고") + f" {len(st.session_state.episodes_19)}회차")
    if st.session_state.episodes_15:
        status_bits.append(f"15금 원고 {len(st.session_state.episodes_15)}회차")
    if status_bits:
        st.info(" · ".join(status_bits))
    else:
        st.caption("아직 저장할 작업 없음")


def _render_usage_panel():
    _log = st.session_state.get("api_usage_log") or []
    _tot, _by = _usage_summary(_log)
    with st.expander(
        f"💰 API 사용량 · 비용 설정 — 누적 {_tot['calls']}회 · 약 ${_tot['cost']:.2f}",
        expanded=False,
    ):
        c_e1, c_e2 = st.columns(2)
        with c_e1:
            st.session_state.effort_episode = st.selectbox(
                "본문 집필(Opus) 추론 강도",
                EFFORT_LEVELS,
                index=EFFORT_LEVELS.index(st.session_state.get("effort_episode", "low")),
                help="Opus 5.5는 쓰기 전에 항상 추론하고, 추론 토큰도 출력 요금으로 과금됩니다. "
                     "기본 low. medium 이상은 회차당 수 분~수십 분이 걸리고 비용이 크게 늘 수 있습니다.",
                key="effort_episode_sel",
            )
        with c_e2:
            st.session_state.effort_other = st.selectbox(
                "기획·플롯·요약·검수(Sonnet) 추론 강도",
                EFFORT_LEVELS,
                index=EFFORT_LEVELS.index(st.session_state.get("effort_other", "low")),
                help="Sonnet 5.5의 기본값은 high입니다. 이 엔진은 비용을 위해 low로 둡니다.",
                key="effort_other_sel",
            )
        if _log:
            _cache_in = _tot["cache_read"] + _tot["cache_write"] + _tot["input"]
            _hit = (_tot["cache_read"] / _cache_in * 100) if _cache_in else 0
            st.caption(
                f"입력 {_cache_in:,}토큰 (캐시 재사용 {_hit:.0f}%) · 출력 {_tot['output']:,}토큰 "
                f"(그중 추론 {_tot['thinking']:,}) · 금액은 공식 가격표 기준 추정치입니다."
            )
            st.markdown("**작업별 합계**")
            st.dataframe(
                [{"작업": k, "호출": v["calls"], "금액($)": round(v["cost"], 3)}
                 for k, v in sorted(_by.items(), key=lambda kv: -kv[1]["cost"])],
                hide_index=True,
            )
            with st.expander(f"최근 호출 {min(len(_log), 30)}건"):
                st.dataframe(
                    [{"시각": e["time"], "작업": e["label"],
                      "모델": e["model"].replace("claude-", ""),
                      "입력": e["input"], "캐시읽기": e["cache_read"], "캐시쓰기": e["cache_write"],
                      "출력": e["output"], "추론": e["thinking"], "금액($)": e["cost"],
                      "저장": "O" if e.get("saved") else "X (끊김·실패)"}
                     for e in reversed(_log[-30:])],
                    hide_index=True,
                )
            if st.button("🧹 사용량 기록 비우기", key="clear_usage_log"):
                st.session_state.api_usage_log = []
                st.rerun()
        else:
            st.caption("아직 이 작품에서 API 호출 기록이 없습니다. 기록은 프로젝트 JSON에도 함께 저장됩니다.")



# ══════════════════════════════════════════════
# 프로젝트 Save/Load (전역)
# ══════════════════════════════════════════════
PROJECT_KEYS = [
    "concept_card", "core_arc", "core_arc_summaries",
    "extension_arc", "extension_mode", "extension_eps", "reader_feedback",
    "plant_map_core", "plant_map_extension", "character_bible",
    "episode_plots", "episodes_19", "episodes_15", "episode_summaries",
    "producer_note", "style_dna", "style_strength", "brief_text",
    "intimacy_schedule",
    "api_usage_log",  # v3.6.0 — 작품별 누적 비용
    "fact_ledger",          # v3.9.0
    "ledger_backfilled",    # v3.9.1
    "continuity_reports",   # v3.9.0
    "secret_reports",       # v3.10.0
    "beat_reports",         # v3.11.0
    "review_reports",       # v3.12.0
    "episode_drafts",       # v3.12.0
]


def build_project_snapshot():
    """현재 세션 상태 전체를 JSON-serializable dict로 변환."""
    try:
        from prompt import ENGINE_VERSION as _EV
    except ImportError:
        _EV = "?"
    snap = {"_engine_version": _EV, "_saved_at": datetime.now().isoformat()}  # v3.8.3: '2.1' 고정값 정정
    for k in PROJECT_KEYS:
        val = st.session_state.get(k)
        # episode_plots, episodes_19/15, episode_summaries는 int 키 → str 키
        if isinstance(val, dict) and val and all(isinstance(kk, int) for kk in val.keys()):
            snap[k] = {str(kk): vv for kk, vv in val.items()}
        else:
            snap[k] = val
    return snap


LENGTH_NEAR_MIN = 100   # v3.9.1: 최소 분량에 이만큼 이하로 모자라면 보완 버튼 대신 안내만


DIRECT_FORM_KEYS = (
    "pname", "pgoal", "pneed", "pflaw", "pprof",
    "sf_type", "sf_unit", "sf_pov", "sf_narr", "sf_minor", "sf_tpl", "sf_devices",
    "sf_fast", "sf_couples", "sf_pool",
    "st_secret", "st_holder", "st_seeker", "st_reveal", "st_stages", "st_leaks",
    "direct_primary_motif", "direct_secondary_motif", "direct_target_persona",
    "direct_narrative_tone", "direct_is_antihero", "direct_naming_style",
    "direct_empathy_points", "direct_inner_style",
    "orientation_mode_radio", "consumption_tier_multiselect",
)


def _card_signature(card):
    import hashlib as _hl
    try:
        # 작품 지향 라디오가 매 실행 카드에 직접 쓰는 키는 제외 (라디오 조작만으로 양식이 초기화되지 않게)
        _c = {k: v for k, v in (card or {}).items()
              if k not in ("work_orientation", "work_orientation_mode", "target_consumption_tier")}
        raw = json.dumps(_c, ensure_ascii=False, sort_keys=True, default=str)
    except Exception:
        raw = repr(card)
    return _hl.md5(raw.encode("utf-8")).hexdigest()


def _reset_direct_form_if_card_changed(card):
    """v3.9.1: 컨셉 카드가 바뀌었으면 직접 입력 양식의 위젯 기억값을 지운다."""
    sig = _card_signature(card)
    if st.session_state.get("_direct_form_sig") != sig:
        # 위젯 기억값을 지우는 것만으로는 부족 — 브라우저가 같은 칸의 옛 값을 다시 보내 옴.
        # 칸 이름에 세대 번호를 붙여 새 칸으로 만들어야 새 카드 값으로 채워진다.
        for k in DIRECT_FORM_KEYS:
            st.session_state.pop(_dk(k), None)
        st.session_state["_direct_form_gen"] = st.session_state.get("_direct_form_gen", 0) + 1
        st.session_state["_direct_form_sig"] = sig


def _dk(name):
    """직접 입력 양식 위젯 키 (세대 번호 포함, v3.9.1)."""
    return f"{name}__g{st.session_state.get('_direct_form_gen', 0)}"


def restore_project_snapshot(snap):
    """저장된 스냅샷을 세션 상태에 복원."""
    if not isinstance(snap, dict):
        return False
    for k in PROJECT_KEYS:
        if k not in snap:
            continue
        val = snap[k]
        # episodes_*, episode_plots는 키를 다시 int로
        if k in ("episode_plots", "episodes_19", "episodes_15", "episode_summaries", "continuity_reports",
                 "secret_reports", "beat_reports", "review_reports", "episode_drafts"):
            if isinstance(val, dict):
                try:
                    val = {int(kk): vv for kk, vv in val.items()}
                except (ValueError, TypeError):
                    pass
        if k == "character_bible":
            val = normalize_character_bible(val)  # v3.8.3
        st.session_state[k] = val
    st.session_state.pop("_direct_form_sig", None)  # v3.9.1: 양식 기억값 강제 초기화
    # v3.9.1: 회차 선택칸을 '다음에 할 회차'로 다시 맞춤 (불러온 뒤 1화에 머물던 문제)
    st.session_state["_reseat_plot_ep"] = True
    st.session_state["_reseat_write_ep"] = True
    return True


def _next_missing_ep(done, total):
    """1..total 중 아직 없는 첫 회차 (모두 있으면 total)."""
    keys = set()
    for k in (done or {}):
        try:
            keys.add(int(k))
        except (TypeError, ValueError):
            pass
    for n in range(1, int(total or 1) + 1):
        if n not in keys:
            return n
    return int(total or 1)


def _seat_ep_input(key, flag, default):
    """회차 number_input의 기억값을 처음 볼 때·불러온 직후에만 default로 맞춘다."""
    if key not in st.session_state or st.session_state.pop(flag, False):
        st.session_state[key] = default


# v3.8.0: 파일을 올린 직후 패널이 접혀 '불러오기 실행' 버튼이 숨던 문제 → 업로드 중엔 펼침
# ══════════════════════════════════════════════
# v3.8.0 자동 저장 · 복구
#   실사용 테스트에서 긴 호출 도중 브라우저 연결이 끊겨 새 세션이 열리며
#   Core Arc·떡밥·바이블·플롯(유료 결과물)이 전부 사라짐.
#   → 주소창의 pid(작품 작업 번호)로 서버에 매 실행 끝마다 스냅샷 저장,
#     같은 주소로 다시 들어오면 복구 버튼 제공. (서버 재배포 시에는 지워짐 → JSON 백업 병행)
# ══════════════════════════════════════════════
import os as _os
import uuid as _uuid

AUTOSAVE_DIR = _os.path.join(_os.environ.get("TMPDIR", "/tmp"), "bj_webnovel_autosave")


def _autosave_pid():
    try:
        pid = st.query_params.get("pid")
        if not pid:
            pid = _uuid.uuid4().hex[:12]
            st.query_params["pid"] = pid
        return "".join(ch for ch in str(pid) if ch.isalnum())[:32] or None
    except Exception:
        return None


def _autosave_path(pid):
    return _os.path.join(AUTOSAVE_DIR, f"{pid}.json") if pid else None


def _has_work():
    return bool(st.session_state.get("concept_card", {}).get("title"))


def autosave_now():
    pid = st.session_state.get("_autosave_pid")
    path = _autosave_path(pid)
    if not path or not _has_work():
        return
    try:
        _os.makedirs(AUTOSAVE_DIR, exist_ok=True)
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(build_project_snapshot(), f, ensure_ascii=False)
        _os.replace(tmp, path)
    except Exception:
        pass


if "_autosave_pid" not in st.session_state:
    st.session_state["_autosave_pid"] = _autosave_pid()
    st.session_state["_autosave_checked"] = False

if not st.session_state.get("_autosave_checked"):
    _ap = _autosave_path(st.session_state.get("_autosave_pid"))
    if _ap and _os.path.exists(_ap) and not _has_work():
        try:
            with open(_ap, encoding="utf-8") as _f:
                _auto_snap = json.load(_f)
            _t = _auto_snap.get("concept_card", {}).get("title", "(제목 없음)")
            _n_plot = len(_auto_snap.get("episode_plots") or {})
            _n_ep = len(_auto_snap.get("episodes_19") or {})
            st.warning(
                f"🛟 이 주소에 자동 저장본이 있습니다 — '{_t}' · 플롯 {_n_plot}개 · 원고 {_n_ep}회차 "
                f"(저장 시각 {str(_auto_snap.get('_saved_at', '?'))[:16]}). "
                "연결이 끊겨 작업이 사라졌다면 복구하세요."
            )
            c_r1, c_r2 = st.columns(2)
            with c_r1:
                if st.button("🛟 자동 저장본 복구", type="primary", key="autosave_restore"):
                    restore_project_snapshot(_auto_snap)
                    st.session_state["_autosave_checked"] = True
                    st.session_state["_flash_msg"] = f"✅ 자동 저장본 복구 완료 — '{_t}'"
                    st.rerun()
            with c_r2:
                if st.button("새로 시작 (자동 저장본 무시)", key="autosave_ignore"):
                    st.session_state["_autosave_checked"] = True
                    st.rerun()
        except Exception:
            st.session_state["_autosave_checked"] = True
    else:
        st.session_state["_autosave_checked"] = True

_up = st.session_state.get("proj_upload")
_proj_pending = _up is not None and getattr(_up, "name", None) != st.session_state.get("_proj_loaded_name")
_flash = st.session_state.pop("_flash_msg", None)
if _flash:
    st.success(_flash)
with st.expander("💾 프로젝트 저장 / 불러오기", expanded=bool(_proj_pending)):
    col_save, col_load = st.columns(2)

    with col_save:
        st.markdown("**💾 현재 작업 저장**")
        st.caption("지금까지의 모든 작업(컨셉 카드·아크·떡밥·바이블·플롯·원고)을 JSON 파일로 백업")
        _save_slot = st.container()  # v3.9.1: 내용은 실행 끝에서 채움 (_render_save_panel)

    with col_load:
        st.markdown("**📂 저장된 프로젝트 불러오기**")
        st.caption("이전에 저장한 프로젝트 JSON을 업로드하면 세션이 복원됨")
        uploaded_proj = st.file_uploader(
            "프로젝트 JSON 업로드",
            type=["json"],
            key="proj_upload",
            label_visibility="collapsed",
        )
        if uploaded_proj:
            try:
                snap_raw = uploaded_proj.getvalue().decode("utf-8")
                snap = json.loads(snap_raw)
                st.caption("⬇️ 아래 버튼을 눌러야 불러오기가 완료됩니다.")
                if st.button("📂 불러오기 실행", type="primary", key="proj_load_btn"):
                    if restore_project_snapshot(snap):
                        # v3.8.0: rerun 뒤에도 보이도록 플래시 메시지로 전달
                        st.session_state["_proj_loaded_name"] = uploaded_proj.name
                        st.session_state["_flash_msg"] = (
                            f"✅ 프로젝트 복원 완료 — "
                            f"'{snap.get('concept_card', {}).get('title', '(제목 없음)')}' "
                            f"(저장 시각: {snap.get('_saved_at', '?')[:16]}). "
                            f"이어서 할 일: 아래 STEP 탭에서 진행 중이던 단계로 이동하세요."
                        )
                        st.rerun()
                    else:
                        st.error("프로젝트 복원 실패 — JSON 형식을 확인해 주세요.")
            except Exception as e:
                st.error(f"JSON 파싱 실패: {e}")

# ══════════════════════════════════════════════
# 유틸
# ══════════════════════════════════════════════
def section_header(kr, en=""):
    label = f"{kr} {en}" if en else kr
    st.markdown(f'<div class="section-header"><span>{label}</span></div>', unsafe_allow_html=True)


def sub_header(text):
    st.markdown(f'<div class="sub-tab-header">{text}</div>', unsafe_allow_html=True)


def get_all_episodes(arc_blocks):
    episodes = []
    for block in arc_blocks:
        for ep in block.get("episodes", []):
            episodes.append(ep)
    return episodes


def get_prev_summary(ep_number, count=3):
    summaries = []
    for i in range(max(1, ep_number - count), ep_number):
        s = st.session_state.episode_summaries.get(i, "")
        if s:
            summaries.append(f"EP{i}: {s}")
    return "\n".join(summaries) if summaries else "첫 회차입니다."


# ── v3.5.1 분량 보완(장면 추가) 헬퍼 ─────────────────────────────
def split_paragraphs(text: str) -> list:
    """원고를 빈 줄 기준 문단으로 나눈다. 원래 줄바꿈을 그대로 보존.

    반환: [{"idx": i, "text": 문단, "sep": 뒤따르는 구분자, "body": 본문 여부}]
    인장(작품 제목·IP 홀더)과 'EP' 제목 줄은 body=False → 삽입 기준점에서 제외.
    """
    import re as _re
    parts = _re.split(r"(\n[ \t]*\n+)", text or "")
    paras = []
    for i in range(0, len(parts), 2):
        paras.append({"text": parts[i], "sep": parts[i + 1] if i + 1 < len(parts) else ""})
    body_start = 0
    for i, p in enumerate(paras[:4]):
        if p["text"].strip().startswith("EP"):
            body_start = i + 1
            break
    for i, p in enumerate(paras):
        p["idx"] = i
        p["body"] = i >= body_start and bool(p["text"].strip())
    return paras


def apply_paragraph_insertions(paras: list, insertions) -> tuple:
    """[{"after": 문단번호, "text": 새 문단}] 을 끼워 넣는다.

    안전 규칙: 기존 문단 텍스트는 수정하지 않음 · 마지막 문단(클리프행어) 뒤와
    인장/제목 앞에는 넣지 않음 · 범위 밖 번호는 무시.
    반환: (합친 원고, 실제 삽입 수)
    """
    if isinstance(insertions, dict):
        insertions = insertions.get("insertions") or []
    if not isinstance(insertions, list) or not paras:
        return "".join(p["text"] + p["sep"] for p in paras), 0
    body_idx = [p["idx"] for p in paras if p.get("body")]
    if not body_idx:
        return "".join(p["text"] + p["sep"] for p in paras), 0
    last_body = body_idx[-1]
    allowed = set(i for i in body_idx if i != last_body)
    add_map = {}
    count = 0
    for ins in insertions:
        if not isinstance(ins, dict):
            continue
        try:
            after = int(ins.get("after"))
        except (TypeError, ValueError):
            continue
        new_text = str(ins.get("text") or "").strip()
        if after not in allowed or not new_text:
            continue
        add_map.setdefault(after, []).append(new_text)
        count += 1
    out = []
    for p in paras:
        out.append(p["text"])
        for t in add_map.get(p["idx"], []):
            out.append("\n\n" + t)
        out.append(p["sep"])
    return "".join(out), count


def make_filename_prefix(concept: dict, max_len: int = 6) -> str:
    """[v3.0+] 작품 제목에서 파일명 prefix 자동 생성.
    
    우선순위:
    1) concept.title_short (작가가 STEP 1에서 입력한 영어 약어)
    2) 한글 제목 앞 N자 (조사·공백·특수문자 제거)
    3) "Untitled" fallback
    
    Args:
        concept: 콘셉트 카드 dict
        max_len: 최대 길이 (기본 6자)
    
    Returns:
        파일명 안전 prefix (예: "4명의전", "4Husbands", "만물탐정")
    
    Examples:
        "4명의 전남편들은 왜 나를 잊지 못할까" → "4명의전"
        "만물탐정" → "만물탐정"
        title_short="4Husbands" → "4Husbands"
    """
    if not concept:
        return "Untitled"
    
    # 1) 작가가 입력한 영어 약어 우선
    short = concept.get("title_short", "").strip()
    if short:
        # 영어/숫자/하이픈만 허용, 최대 15자
        import re
        cleaned = re.sub(r'[^A-Za-z0-9\-_]', '', short)[:15]
        if cleaned:
            return cleaned
    
    # 2) 한글 제목 앞부분
    title = concept.get("title", "").strip()
    if not title:
        return "Untitled"
    
    # 공백·특수문자 제거 후 앞 N자
    import re
    # 한글·영문·숫자만 남기기
    cleaned = re.sub(r'[^\w가-힣]', '', title.replace(" ", ""))
    # 윈도우 파일명 금지 문자 제거
    cleaned = re.sub(r'[<>:"/\\|?*]', '', cleaned)
    
    if not cleaned:
        return "Untitled"
    
    return cleaned[:max_len]


def detect_cliffhanger_type(text: str) -> str:
    """[v3.0+] 본문 마지막 부분에서 클리프행어 유형 자동 감지.
    
    7유형: Reveal·Tears·Threat·Choice·Reversal·Slap·Arrival
    """
    if not text:
        return "Choice"  # 기본값
    
    last_chunk = text[-600:] if len(text) > 600 else text
    
    signals = [
        ("Reveal", ["밝혀졌", "드러났", "알게 되", "그제야 알", "정체", "사실은"]),
        ("Tears", ["눈물", "흐느꼈", "울었", "흐려진", "젖은"]),
        ("Threat", ["위험", "위협", "노려보", "다가왔", "얼어붙"]),
        ("Slap", ["뺨", "쳤다", "후려", "주먹", "맞았"]),
        ("Reversal", ["뒤집힌", "달랐다", "정반대", "예상과 달", "착각"]),
        ("Arrival", ["도착했", "들어왔", "나타났", "마주쳤", "문이 열렸"]),
        ("Choice", ["선택", "결정해", "결정해야", "갈림길", "기로", "어떻게"]),
    ]
    
    best_type = None
    best_count = 0
    for ctype, patterns in signals:
        hits = sum(1 for p in patterns if p in last_chunk)
        if hits > best_count:
            best_count = hits
            best_type = ctype
    
    return best_type or "Choice"


def add_meta_inscription(
    text: str,
    concept: dict,
    rating: str = "19",
    platform: str = "카카오페이지",
) -> str:
    """[v3.0+ 단순화] 회차 본문 첫머리에 작품 제목 + IP 홀더만 삽입.
    
    형식:
        {작품 전체 제목}
        {IP 홀더}
        
        EP{N}. 회차 제목
        
        [본문]
    
    원칙:
    - 분량·수위·플랫폼 등 자동 감지 정보는 넣지 않음 (작가 요청)
    - 작품 제목과 IP 홀더만 — 나중에 일괄 수정 가능
    - 워드 스타일과 결합하면 51회차 한 번에 수정 가능
    
    이미 인장이 있으면 갱신, 없으면 추가.
    """
    if not text:
        return text
    
    work_title = ""
    if concept:
        work_title = concept.get("title", "").strip()
    if not work_title:
        work_title = "(제목 미지정)"
    
    ip_holder = "블루진픽처스"  # 기본 IP 홀더 — concept에 'ip_holder' 키 있으면 그것 사용
    if concept and concept.get("ip_holder"):
        ip_holder = concept["ip_holder"]
    
    lines = text.split('\n')
    if not lines:
        return text
    
    # 기존 인장 감지·제거 로직
    # 패턴 1: 작품 제목 + IP 홀더가 이미 있는 경우
    has_simple_inscription = (
        len(lines) >= 2 
        and lines[0].strip() and lines[1].strip()
        and not lines[0].strip().startswith("EP")  # 첫 줄이 EP가 아님 = 인장 있음
    )
    # 패턴 2: 과거 메타라인(장르·분량·수위) 있는 경우
    has_old_meta = False
    if len(lines) >= 2 and lines[0].strip().startswith("EP"):
        second = lines[1].strip()
        if "장르:" in second and "분량:" in second:
            has_old_meta = True
    
    # 회차 제목·본문 추출
    if has_simple_inscription:
        # 이미 작품제목 + IP홀더가 있으면 그 다음부터가 회차 제목
        body_start = 2
        while body_start < len(lines) and not lines[body_start].strip():
            body_start += 1
    elif has_old_meta:
        # 과거 메타라인 제거
        body_start = 2
        while body_start < len(lines) and not lines[body_start].strip():
            body_start += 1
    else:
        # 인장 없음 — 첫 줄이 EP 제목
        body_start = 0
    
    rest_lines = lines[body_start:]
    while rest_lines and not rest_lines[0].strip():
        rest_lines = rest_lines[1:]
    rest_text = '\n'.join(rest_lines).strip()
    
    return f"{work_title}\n{ip_holder}\n\n{rest_text}"


def get_relevant_plants(plant_map, ep_number):
    """[v3.0 떡밥 활용도 보강] 회차 집필 시 떡밥 맵 정보를 풍부하게 주입.
    
    이전 버전: 한 줄 키워드만 ("[심기] 떡밥명: 설명")
    이번 버전: 심기·힌트·회수 각각에 충분한 정보 + 작가 가이드 + 인접 회차 컨텍스트
    
    회수 회차는 payoff_description을 정확히 주입해 LLM이 의도된 회수 방식 구현 가능.
    """
    if not plant_map or "plants" not in plant_map:
        return "떡밥 맵 없음"
    
    plants = plant_map.get("plants", [])
    if not plants:
        return "떡밥 맵 비어있음"
    
    sections = []  # [심기], [힌트], [회수] 각 섹션 분리
    plants_to_plant = []
    plants_to_hint = []
    plants_to_payoff = []
    
    for p in plants:
        if p.get("plant_ep") == ep_number:
            plants_to_plant.append(p)
        elif ep_number in p.get("hints", []):
            plants_to_hint.append(p)
        elif p.get("payoff_ep") == ep_number:
            plants_to_payoff.append(p)
    
    # ─── [심기] 섹션 ───────────────────────
    if plants_to_plant:
        lines = ["▶ [심기] — 이번 회차에 새로 심을 떡밥"]
        for p in plants_to_plant:
            ptype = p.get("type", "")
            payoff_ep = p.get("payoff_ep", "?")
            desc = p.get("description", "")
            lines.append(f"  • {p['name']} ({ptype}, EP{payoff_ep}회수)")
            if desc:
                lines.append(f"    {desc}")
            lines.append(f"    [집필 지시] 이 떡밥은 본문에 자연스럽게 등장해야 함. 명시적 강조 금지, 행동·풍경·대사로 심을 것.")
        sections.append("\n".join(lines))
    
    # ─── [힌트] 섹션 ───────────────────────
    if plants_to_hint:
        lines = ["▶ [힌트] — 이전에 심은 떡밥을 은근히 상기시킬 회차"]
        for p in plants_to_hint:
            ptype = p.get("type", "")
            plant_ep = p.get("plant_ep", "?")
            payoff_ep = p.get("payoff_ep", "?")
            lines.append(f"  • {p['name']} ({ptype}, EP{plant_ep}심기→EP{payoff_ep}회수)")
            lines.append(f"    [집필 지시] 한두 줄 묘사·대사로 떡밥 존재를 환기. 회수 절대 금지.")
        sections.append("\n".join(lines))
    
    # ─── [회수] 섹션 (가장 중요) ───────────
    if plants_to_payoff:
        lines = ["▶ [회수] ★ — 이번 회차에서 정확히 회수해야 할 떡밥"]
        for p in plants_to_payoff:
            ptype = p.get("type", "")
            plant_ep = p.get("plant_ep", "?")
            desc = p.get("description", "")
            payoff_desc = p.get("payoff_description", "")
            lines.append(f"  • {p['name']} ({ptype}, EP{plant_ep}심기)")
            if desc:
                lines.append(f"    [원래 떡밥] {desc}")
            if payoff_desc:
                lines.append(f"    [회수 방식] {payoff_desc}")
                lines.append(f"    [집필 지시] 위 회수 방식을 본문에 정확히 구현. 카타르시스 + 독자 만족 보장.")
            else:
                lines.append(f"    [집필 지시] 이 떡밥을 자연스럽게 회수. 독자가 '아, 그게 이거였구나' 느낄 수 있게.")
        sections.append("\n".join(lines))
    
    # ─── 떡밥 맵 전체 컨텍스트 (간략) ──────
    # 회수 회차가 가까운 떡밥(±5화 이내) 미리보기 — 작가가 거시적 흐름 의식하도록
    upcoming_payoffs = []
    for p in plants:
        payoff_ep = p.get("payoff_ep", 0)
        if isinstance(payoff_ep, int) and 0 < payoff_ep - ep_number <= 5:
            upcoming_payoffs.append(f"  • EP{payoff_ep}: {p['name']} ({p.get('type','')})")
    if upcoming_payoffs:
        sections.append("▶ [예고] 곧 회수될 떡밥 (5화 이내) — 본 회차에 쐐기 박을 것\n" + "\n".join(upcoming_payoffs[:5]))
    
    if not sections:
        return "이번 회차 관련 떡밥 없음 (떡밥 맵의 다른 회차 활용)"
    
    return "\n\n".join(sections)


def render_concept_card(card):
    """컨셉 카드를 화면에 렌더링."""
    if not card:
        st.info("아직 컨셉 카드가 없습니다.")
        return
    
    # ★ v3.0 안전장치 — list로 잘못 저장된 경우 자동 복구 시도
    if isinstance(card, list):
        if card and isinstance(card[0], dict):
            # 첫 dict 요소를 콘셉트 카드로 사용 + session_state도 복구
            card = card[0]
            st.session_state.concept_card = card
            st.warning("⚠️ 콘셉트 카드가 list 형태로 저장되어 있어 첫 요소를 사용합니다. (자동 복구됨)")
        else:
            st.error("⚠️ 콘셉트 카드가 잘못된 형식입니다. 다시 변환해 주세요.")
            return
    
    # dict가 아니면 안전 종료
    if not isinstance(card, dict):
        st.error(f"⚠️ 콘셉트 카드가 dict 형식이 아닙니다 ({type(card).__name__}). 다시 변환해 주세요.")
        return

    with st.container():
        st.markdown(f"### {card.get('title', '(제목 없음)')}")
        st.markdown(f"**장르:** {card.get('genre', '')}  |  **로그라인:** {card.get('logline', '')}")

        tags = card.get("formula_tags", [])
        if tags:
            tag_html = " ".join([f'<span class="seq">{t}</span>' for t in tags])
            st.markdown(tag_html, unsafe_allow_html=True)

        # 서사 모티프 표시
        pm = card.get("primary_motif", "")
        sm = card.get("secondary_motif", "")
        tp = card.get("target_persona", "")
        if pm or sm or tp:
            motif_bits = []
            if pm:
                motif_bits.append(f'<span class="seq">1차: {pm}</span>')
            if sm:
                motif_bits.append(f'<span class="seq">2차: {sm}</span>')
            if tp:
                motif_bits.append(f'<span class="seq">🎯 {tp}</span>')
            st.markdown(" ".join(motif_bits), unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            sub_header("주인공")
            p = card.get("protagonist", {})
            antihero_badge = " 🎭 반동인물" if p.get("is_antihero") else ""
            # v2.6 버그픽스: age 문자열에 "세"가 중복되지 않도록 정제
            p_age = str(p.get("age", "")).strip()
            p_age_str = p_age if p_age.endswith("세") else f"{p_age}세" if p_age else ""
            st.markdown(f"**{p.get('name', '')}** ({p_age_str}, {p.get('role', '')}){antihero_badge}")
            # v2.6: 직업 표시
            prof = p.get("profession", "")
            if prof:
                cats = detect_profession_category(prof)
                cat_badge = f" 📚 {cats[0]}" if cats else ""
                st.caption(f"💼 {prof}{cat_badge}")
            st.markdown(f"- Goal: {p.get('goal', '')}")
            st.markdown(f"- Need: {p.get('need', '')}")
            st.markdown(f"- Fatal Flaw: {p.get('fatal_flaw', '')}")

            sub_header("빌런")
            v = card.get("villain", {})
            if v.get("name"):
                st.markdown(f"**{v.get('name', '')}** ({v.get('role', '')})")
                st.markdown(f"- Wants: {v.get('wants', '')}")
                st.markdown(f"- Justification: {v.get('justification', '')}")
                st.markdown(f"- Limits: {v.get('limits', '')}")
                st.markdown(f"- Win Rate: {v.get('win_rate', '')}")
            else:
                st.warning("빌런 미설정 (자동 보강 필요)")

        with col2:
            sub_header(f"상대역 ({len(card.get('love_interests', []))}명)")
            for i, li in enumerate(card.get("love_interests", []), 1):
                st.markdown(f"**{i}. {li.get('name', '')}** — {li.get('role', '')}")
                st.caption(f"매력: {li.get('appeal', '')}  |  갈등: {li.get('conflict', '')}")

            sub_header("시즌 질문")
            sq = card.get("season_questions", {})
            st.markdown(f"- 로맨스 축: {sq.get('romance', '')}")
            st.markdown(f"- 미스터리 축: {sq.get('mystery', '')}")

        sub_header("세계관 / 관계 구도")
        st.markdown(card.get("world", ""))
        st.markdown(card.get("relationships", ""))

        sub_header("시놉시스")
        st.markdown(card.get("synopsis", ""))


def render_arc_blocks(blocks, arc_label="Core Arc"):
    """아크 블록 리스트를 화면에 렌더링."""
    for block in blocks:
        block_no = block.get("block_no", "?")
        ep_range = block.get("ep_range", "")
        theme = block.get("theme", "")
        phase = block.get("phase", "")
        _esc = lambda x: str(x).replace("~", "\\~")  # v3.8.0 취소선 깨짐 방지
        st.markdown(_esc(f"**[{arc_label}] 블록 {block_no}** ({ep_range}) · {phase} — {theme}"))
        for ep in block.get("episodes", []):
            ep_num = ep.get("ep", "?")
            ep_title = ep.get("title", "")
            summary = ep.get("summary", "")
            cliff = ep.get("cliffhanger_type", "")
            plant = ep.get("plant_or_payoff", "")
            plant_tag = f" 🌱{plant}" if plant and plant != "없음" else ""
            # v3.8.0 — 게스트형 작품: 게스트 사연·비밀 단계 표시
            guest = ep.get("guest", "")
            stage = ep.get("secret_stage", "")
            extra = ""
            if guest and guest != "없음":
                extra += f" 👤{guest}"
            if stage:
                extra += f" 🔒{stage}"
            st.markdown(
                _esc(f'<span class="seq">EP{ep_num}</span> **{ep_title}** — {summary} [{cliff}]{plant_tag}{extra}'),
                unsafe_allow_html=True,
            )
        st.markdown("")

# ══════════════════════════════════════════════
# v3.9.0 "지금 할 일" — 다음 단계 한 줄 안내 (처음 쓰는 사람용)
# ══════════════════════════════════════════════
def _ro(n):
    """숫자 뒤 조사 '로/으로' (v3.9.1: '6로' → '6으로')."""
    last = str(n)[-1:]
    # 0영 3삼 6육 + 10·100… (십·백) 은 받침 있음(ㄹ 제외) → 으로
    if str(n).endswith(("10", "00")) or last in ("0", "3", "6"):
        return "으로"
    return "로"


def next_step_hint():
    ss = st.session_state
    cc = ss.get("concept_card") or {}
    if not cc.get("title"):
        return "STEP 1 CONCEPT에서 기획서 업로드 · 아이디어 생성 · 직접 입력 · IdeaSeed JSON 중 하나로 컨셉 카드를 만드세요. (작업하던 JSON이 있으면 위 💾 프로젝트 저장 / 불러오기)"
    if not cc.get("serial_config"):
        return "STEP 1 맨 아래 **연재 설정 SERIAL CONFIG**에서 플랫폼·회차·수위를 확인하고 **✅ 연재 설정 저장**을 누르세요."
    if not ss.get("core_arc"):
        return "**STEP 2 BUILD-UP → 2-1 Core Arc**에서 **🚀 Core Arc 생성**을 누르세요. (2~4분)"
    if not ss.get("plant_map_core"):
        return "**STEP 2 → 2-2 떡밥 맵**에서 **🌱 Core Arc 떡밥 맵 생성**을 누르세요."
    cb = ss.get("character_bible") or {}
    if not cb.get("protagonist"):
        return "**STEP 2 → 2-3 캐릭터 바이블**에서 **👑 1단계: 주연 바이블 생성**을 누르세요."
    if not cb.get("supporting"):
        return "**STEP 2 → 2-3 캐릭터 바이블**에서 **🎭 2단계: 조연 바이블 생성**을 누르세요."
    eps = ss.get("episodes_19") or {}
    core = int((cc.get("serial_config") or {}).get("core_eps") or 50)
    nxt = (max(eps) + 1) if eps else 1
    backup = ""
    if eps and len(eps) % 5 == 0:
        backup = " · 5회차마다 위 💾 **프로젝트 JSON 다운로드**로 백업하세요."
    if nxt > core:
        return f"Core Arc {core}화 집필 완료. **STEP 3 → 3-5 내보내기**로 통합본·종합 검증 보고서를 받으세요." + backup
    if nxt not in (ss.get("episode_plots") or {}):
        return (f"**STEP 2 → 2-4 회차 플롯**에서 **EP{nxt} 플롯 설계**를 누르세요 "
                f"(개별 회차 생성 · 또는 전체 일괄 생성)." + backup)
    return f"**STEP 3 WRITING → 3-1 원고 집필**에서 회차를 **{nxt}**{_ro(nxt)} 두고 **✍️ EP{nxt} 집필 시작**을 누르세요." + backup


_next_slot = st.container()  # 내용은 실행 끝에서 채움 (방금 끝난 단계를 반영)

# ══════════════════════════════════════════════
# 메인 탭 3개
# ══════════════════════════════════════════════
main_tabs = st.tabs([
    "STEP 1  CONCEPT",
    "STEP 2  BUILD-UP",
    "STEP 3  WRITING",
])

# ══════════════════════════════════════════════════════════════
# STEP 1: CONCEPT
# ══════════════════════════════════════════════════════════════
with main_tabs[0]:
    section_header("컨셉 설계", "CONCEPT")

    sub_tabs_1 = st.tabs(["📄 기획서 업로드", "💡 아이디어 생성", "✏️ 직접 입력", "🌱 IdeaSeed JSON"])

    # ── 1-A: 기획서 업로드 (v3.0 Phase D — 자동 변환 도구) ──
    with sub_tabs_1[0]:
        st.markdown("기획서 파일(DOCX/HWP/PDF/TXT)을 업로드하면 v3.0 콘셉트 카드가 자동으로 만들어집니다.")
        st.caption(
            "✨ v3.0 Phase D 자동 변환: 65,000자 이상의 긴 기획서도 안전 처리. "
            "회차별 스토리라인이 있으면 자동 추출해 STEP 2/3에서 활용 가능."
        )

        uploaded = st.file_uploader(
            "기획서 업로드",
            type=["docx", "hwp", "pdf", "txt", "md"],
            label_visibility="collapsed",
        )

        # 변환 모드 선택
        if uploaded:
            col_mode1, col_mode2 = st.columns([3, 2])
            with col_mode1:
                conversion_mode = st.radio(
                    "변환 방식",
                    [
                        "🔍 v3.0 자동 변환 (권장 — 회차 구조 자동 추출 포함)",
                        "🔧 기본 변환 (v2.6.4 호환 — 분량 압축)",
                    ],
                    index=0,
                    key="conversion_mode_radio",
                )
            with col_mode2:
                extract_episodes = st.checkbox(
                    "회차별 스토리라인 별도 추출",
                    value=True,
                    key="extract_episodes_chk",
                    help="기획서에 회차 구조가 있으면 별도 JSON으로 보존",
                    disabled=("기본 변환" in conversion_mode),
                )

            # 변환 실행 버튼
            button_label = (
                "✨ v3.0 자동 변환 → 콘셉트 카드 생성"
                if "v3.0" in conversion_mode
                else "📖 기본 변환 → 콘셉트 카드 생성"
            )
            if st.button(button_label, type="primary", key="parse_brief_btn"):
                with st.spinner("기획서 텍스트 추출 중..."):
                    brief_text = parse_brief(uploaded)
                st.session_state.brief_text = brief_text

                if len(brief_text) < 200:
                    st.error(f"추출된 텍스트가 너무 짧습니다 ({len(brief_text)}자). 파일을 확인해 주세요.")
                else:
                    st.success(f"✅ 텍스트 추출 완료 ({len(brief_text):,}자)")

                    # ─── v3.0 자동 변환 모드 ───────────────────
                    if "v3.0" in conversion_mode and _V3_PARSER_AVAILABLE:
                        # 1) 회차 구조 자동 감지
                        with st.spinner("회차 구조 자동 감지 중..."):
                            structure = detect_episode_structure(brief_text)
                        
                        if structure["has_episode_structure"]:
                            n_acts = len(structure["act_markers"])
                            n_eps = len(structure["episode_markers"])
                            max_ep = structure["max_episode"]
                            st.success(
                                f"📚 회차 구조 자동 감지: ACT {n_acts}개 / "
                                f"회차 마커 {n_eps}개 / 최대 EP{max_ep}"
                            )
                            with st.expander("🔍 감지된 회차 마커 미리보기", expanded=False):
                                for em in structure["episode_markers"][:20]:
                                    st.caption(f"EP{em['ep_num']:>2}: {em['label']}")
                                if len(structure["episode_markers"]) > 20:
                                    st.caption(f"... 외 {len(structure['episode_markers']) - 20}개")
                        else:
                            st.info("회차 구조가 감지되지 않았습니다 — 일반 시놉시스로 처리합니다.")
                            structure = None
                        
                        # 2) 콘셉트 카드 생성 (Sonnet 4.6 1M 컨텍스트 활용)
                        with st.spinner("v3.0 콘셉트 카드 생성 중... (긴 기획서는 30~60초 소요)"):
                            try:
                                raw = call_claude(
                                    build_brief_to_seed_prompt(brief_text, structure),
                                    max_tokens=8000,
                                )
                            except Exception as e:
                                st.error(f"❌ 콘셉트 카드 생성 실패: {type(e).__name__}")
                                st.code(str(e), language="text")
                                st.markdown(
                                    "**해결 방법:**\n"
                                    "1. '🔧 기본 변환' 모드로 다시 시도 (분량 압축 사용)\n"
                                    "2. 기획서 텍스트의 핵심만 추출해 .txt로 다시 업로드\n"
                                    "3. 직접 입력 탭에서 수동 입력"
                                )
                                raw = ""
                        
                        if raw:
                            card = safe_json(raw)
                            if card:
                                st.session_state.concept_card = card
                                st.success(f"✅ 콘셉트 카드 생성 완료 — '{card.get('title', '')}'")
                                
                                # 3) 회차별 스토리라인 별도 추출 (선택)
                                if extract_episodes and structure and structure["has_episode_structure"]:
                                    with st.spinner("회차별 스토리라인 구조화 중..."):
                                        try:
                                            ep_raw = call_claude(
                                                build_brief_episode_extraction_prompt(brief_text, structure),
                                                max_tokens=8000,
                                            )
                                            ep_data = safe_json(ep_raw)
                                            if ep_data:
                                                episodes = ep_data.get("episodes", [])
                                                if episodes:
                                                    # session_state에 저장
                                                    storyline_dict = {}
                                                    for ep in episodes:
                                                        ep_num = ep.get("ep_num", 0)
                                                        if ep_num > 0:
                                                            storyline_dict[ep_num] = ep
                                                    st.session_state.brief_episode_storylines = storyline_dict
                                                    st.session_state.brief_act_structure = ep_data.get("act_structure", [])
                                                    
                                                    quality = ep_data.get("structure_quality", "?")
                                                    st.success(
                                                        f"📖 회차 스토리라인 {len(storyline_dict)}개 추출 완료 "
                                                        f"(자세함: {quality}). STEP 2 빌드업·STEP 3 회차 플롯에서 활용됩니다."
                                                    )
                                        except Exception as e:
                                            st.warning(f"⚠️ 회차 추출 실패 (콘셉트 카드는 생성 완료): {e}")
                            else:
                                st.error("콘셉트 카드 파싱 실패. 응답 원본을 확인해 주세요.")
                                with st.expander("🔍 디버깅 — LLM 응답 원본"):
                                    st.code(raw if raw else "응답 없음", language="json")  # v3.8.0: 전체 표시
                    
                    # ─── 기본 변환 모드 (v2.6.4 호환 — 분량 압축) ───────
                    else:
                        if len(brief_text) > 12000:
                            st.info(
                                f"📌 기획서가 깁니다 ({len(brief_text):,}자 → 12,000자로 자동 압축). "
                                f"앞부분(약 10,000자) + 끝부분(2,000자)만 분석에 사용됩니다. "
                                f"누락된 정보가 있으면 직접 입력 탭에서 보강하세요."
                            )
                        
                        with st.spinner("컨셉 카드 생성 중..."):
                            try:
                                raw = call_claude(
                                    build_parse_brief_prompt(brief_text),
                                    max_tokens=8000,
                                )
                            except Exception as e:
                                st.error(f"❌ 콘셉트 카드 생성 실패: {type(e).__name__}")
                                st.code(str(e), language="text")
                                st.markdown(
                                    "**해결 방법:**\n"
                                    "1. 기획서가 매우 길면 핵심 부분만 텍스트(.txt)로 다시 만들어 업로드\n"
                                    "2. 직접 입력 탭에서 수동 입력\n"
                                    "3. 아이디어 생성 탭에서 한 줄 아이디어로 시작"
                                )
                                raw = ""
                        
                        if raw:
                            card = safe_json(raw)
                            if card:
                                st.session_state.concept_card = card
                                st.success(f"✅ 컨셉 카드 생성 완료 — '{card.get('title','')}'")
                            else:
                                st.error("컨셉 카드 파싱 실패. 아래 응답을 확인하시고 다시 시도해 주세요.")
                                with st.expander("🔍 디버깅 — LLM 응답 원본"):
                                    st.code(raw if raw else "응답 없음", language="json")  # v3.8.0: 전체 표시

    # ── 1-B: 아이디어 생성 ──
    with sub_tabs_1[1]:
        st.markdown("한 줄 아이디어를 입력하면 컨셉 카드가 자동 생성됩니다.")

        idea = st.text_area(
            "아이디어",
            height=100,
            placeholder="예: 모태솔로가 4번 이혼녀 몸으로 환생해서 전남편 4명과 얽히는 치정 로맨스",
        )
        genre_hint = st.selectbox("장르 (선택)", [""] + list(GENRE_RULES.keys()), key="idea_genre")

        if st.button("💡 아이디어 → 컨셉 카드 생성 · API 1회", type="primary", key="gen_concept_btn"):
            if not idea.strip():
                st.error("아이디어를 입력해 주세요.")
            else:
                with st.spinner("컨셉 카드 생성 중..."):
                    raw = call_claude(
                        build_generate_concept_prompt(idea, genre_hint),
                        MAX_TOKENS_STRUCTURE,
                    )
                card = safe_json(raw)
                if card:
                    st.session_state.concept_card = card
                    st.success(f"✅ 컨셉 카드 생성 완료 — '{card.get('title','')}'")
                else:
                    st.error("컨셉 카드 파싱 실패. 아래 응답을 확인하시고 다시 시도해 주세요.")
                    with st.expander("🔍 디버깅 — LLM 응답 원본"):
                        st.code(raw if raw else "응답 없음", language="json")  # v3.8.0: 전체 표시

    # ── 1-C: 직접 입력 ──
    with sub_tabs_1[2]:
        st.markdown("9칸 양식에 직접 입력합니다.")

        card = st.session_state.concept_card
        # v3.9.1: 프로젝트 불러오기·IdeaSeed 변환 등으로 카드가 바뀌면 입력칸 기억값을 비워
        #   새 카드 값으로 다시 채운다. (이전엔 첫 화면의 빈 값이 남아 '저장'을 누르면
        #   주인공·시리즈 포맷·비밀 단계가 빈 값으로 덮어써지는 사고가 있었음)
        _reset_direct_form_if_card_changed(card)
        col1, col2 = st.columns(2)
        with col1:
            title = st.text_input("가제", value=card.get("title", ""))
            genre = st.selectbox(
                "장르",
                list(GENRE_RULES.keys()),
                index=list(GENRE_RULES.keys()).index(card.get("genre")) if card.get("genre") in GENRE_RULES else 0,
            )
            logline = st.text_area("로그라인", height=80, value=card.get("logline", ""))
            synopsis = st.text_area("시놉시스", height=120, value=card.get("synopsis", ""))
            world = st.text_area("세계관/배경", height=80, value=card.get("world", ""))

        with col2:
            p = card.get("protagonist", {})
            st.markdown("**주인공**")
            p_name = st.text_input("이름", value=p.get("name", ""), key=_dk("pname"))
            p_goal = st.text_input("Goal", value=p.get("goal", ""), key=_dk("pgoal"))
            p_need = st.text_input("Need", value=p.get("need", ""), key=_dk("pneed"))
            p_flaw = st.text_input("Fatal Flaw", value=p.get("fatal_flaw", ""), key=_dk("pflaw"))
            # v2.6: 주인공 직업
            p_profession = st.text_input(
                "직업 / 직종 (Profession Pack 자동 감지)",
                value=p.get("profession") or p.get("role", ""),
                placeholder="예: 재벌 2세, S급 헌터, 회귀한 공작영애, 오너 셰프, 변호사...",
                key=_dk("pprof"),
                help="한국 전문직 23개 카테고리 + 판타지/헌터/회빙환 자동 감지",
            )
            if p_profession:
                cats = detect_profession_category(p_profession)
                if cats:
                    st.caption(f"📚 감지된 카테고리: {', '.join(cats)}")

            sq = card.get("season_questions", {})
            romance_q = st.text_input("시즌 질문 — 로맨스 축", value=sq.get("romance", ""))
            mystery_q = st.text_input("시즌 질문 — 미스터리 축", value=sq.get("mystery", ""))

        # ── v3.7.0 시리즈 포맷 (게스트형 회차 · 포맷 장치 · 비밀 노출 단계 · 미성년 보호) ──
        sf = card.get("series_format", {}) or {}
        st_track = sf.get("secret_track", {}) or {}
        with st.expander("🎭 시리즈 포맷 (v3.7.0) — 게스트형 회차 · 포맷 장치 · 비밀 노출 단계",
                         expanded=bool(sf)):
            st.caption("비워 두면 기존 연속형 작품과 똑같이 동작합니다. "
                       "여기 넣은 내용은 Core Arc·회차 플롯·본문 집필 프롬프트에 모두 들어갑니다.")
            c_sf1, c_sf2 = st.columns(2)
            with c_sf1:
                sf_type = st.selectbox("회차 포맷", ["연속형", "게스트형"],
                                       index=1 if sf.get("episode_type") == "게스트형" else 0,
                                       key=_dk("sf_type"))
                sf_unit = st.text_input("사연 1개 분량 (게스트형)", value=sf.get("guest_unit", "1~2화"),
                                        key=_dk("sf_unit"))
                sf_pov = st.text_input("시점 인물", value=sf.get("pov_character", ""), key=_dk("sf_pov"),
                                       placeholder="예: 태오 — 룰의 '여주' 지시를 이 인물에게 적용")
                _narr_opts = ["자동 (1화 인칭을 이후 회차에 유지)", "3인칭 제한 시점", "1인칭"]
                _narr_cur = sf.get("narration") or ""
                sf_narr = st.selectbox("서술 인칭 (v3.8.2)", _narr_opts,
                                       index=_narr_opts.index(_narr_cur) if _narr_cur in _narr_opts else 0,
                                       key=_dk("sf_narr"))
                sf_minor = st.checkbox("미성년 주요 인물 (고등학생 등) — 19금 관능 룰 전면 차단",
                                       value=bool(sf.get("minor_cast")), key=_dk("sf_minor"))
                sf_fast = st.checkbox("⚡ 빠른 전개 (1020 모드) — 앞 4화 엑기스 · 회차마다 판 전환 · 장면 4~5개 · 대사 50%",
                                      value=bool(sf.get("fast_pace")), key=_dk("sf_fast"),
                                      help="타겟 독자를 '1020 여성 (학원·로코)'로 고르면 자동으로 켜집니다.")
            with c_sf2:
                sf_tpl = st.text_area("사연 회차 구성", value=sf.get("episode_template", ""), height=68,
                                      key=_dk("sf_tpl"),
                                      placeholder="예: 새 부원 사연 → 비참 배틀 → 순위 변동 → 태오 정체 한 걸음")
                sf_dev_text = st.text_area(
                    "포맷 장치 (한 줄에 하나: 이름 | 규칙 | 빈도)",
                    value="\n".join(f"{d.get('name','')} | {d.get('rule','')} | {d.get('frequency','')}"
                                    for d in sf.get("format_devices", []) if isinstance(d, dict)),
                    height=100, key=_dk("sf_devices"),
                    placeholder="비참 배틀 | 가장 비참하게 차인 사람이 부장, 소파 차지 | 사연마다",
                )
                sf_couples_text = st.text_area(
                    "서브 커플 (한 줄에 하나: 인물A × 인물B | 시작 계기 | 진전 방식) · v3.11.0",
                    value="\n".join(f"{c.get('pair','')} | {c.get('start','')} | {c.get('progress','')}"
                                    for c in sf.get("sub_couples", []) if isinstance(c, dict)),
                    height=80, key=_dk("sf_couples"),
                    placeholder="세라 × 태양 | 점수 심사로 서로의 사연을 깎아내림 | 둘 다 '도윤 때문에 비참'에서 통함",
                )
                sf_pool_text = st.text_area(
                    "게스트 사연 후보 (한 줄에 하나 · Core Arc가 앞 회차부터 우선 사용) · v3.11.0",
                    value="\n".join(str(x) for x in sf.get("guest_pool", [])),
                    height=80, key=_dk("sf_pool"),
                    placeholder="모이솔: '급식 먼저 드세요'를 거절인 줄 모르고 한 달간 급식 줄 양보",
                )
            st.markdown("**비밀 노출 단계** — 주인공이 숨기는 비밀이 언제, 얼마나 드러나는지")
            c_st1, c_st2 = st.columns(2)
            with c_st1:
                st_secret = st.text_input("비밀", value=st_track.get("secret", ""), key=_dk("st_secret"))
                st_holder = st.text_input("숨기는 사람", value=st_track.get("holder", ""), key=_dk("st_holder"))
                st_seeker = st.text_input("추적하는 사람", value=st_track.get("seeker", ""), key=_dk("st_seeker"))
                st_reveal = st.number_input("완전 폭로 회차 (0 = 미정)", min_value=0, max_value=300,
                                            value=int(st_track.get("reveal_ep") or 0), key=_dk("st_reveal"))
            with c_st2:
                st_stage_text = st.text_area(
                    "단계표 (한 줄에 하나: 회차범위 | 단계 | 허용 | 금지)",
                    value="\n".join(f"{x.get('ep_range','')} | {x.get('stage','')} | {x.get('allowed','')} | {x.get('forbidden','')}"
                                    for x in st_track.get("stages", []) if isinstance(x, dict)),
                    height=120, key=_dk("st_stages"),
                )
                st_leak_text = st.text_input("누설 금지 표현 (쉼표 구분)",
                                             value=", ".join(st_track.get("leak_phrases", [])), key=_dk("st_leaks"))

        def _rows(text, n):
            out = []
            for ln in (text or "").split("\n"):
                if not ln.strip():
                    continue
                cells = [c.strip() for c in ln.split("|")] + [""] * n
                out.append(cells[:n])
            return out

        series_format_new = {}
        if (sf_type == "게스트형" or sf_dev_text.strip() or st_secret.strip()
                or sf_pov.strip() or sf_minor or not sf_narr.startswith("자동")
                or sf_fast or sf_couples_text.strip() or sf_pool_text.strip()):
            series_format_new = {
                "episode_type": sf_type,
                "guest_unit": sf_unit,
                "episode_template": sf_tpl,
                "format_devices": [{"name": a, "rule": b, "frequency": c}
                                   for a, b, c in _rows(sf_dev_text, 3) if a],
                "pov_character": sf_pov,
                "narration": "" if sf_narr.startswith("자동") else sf_narr,
                "minor_cast": sf_minor,
                "fast_pace": sf_fast,  # v3.11.0
                "sub_couples": [{"pair": a, "start": b, "progress": c}
                                for a, b, c in _rows(sf_couples_text, 3) if a],
                "guest_pool": [ln.strip() for ln in sf_pool_text.split("\n") if ln.strip()],
                "secret_track": {
                    "secret": st_secret, "holder": st_holder, "seeker": st_seeker,
                    "reveal_ep": int(st_reveal) or None,
                    "stages": [{"ep_range": a, "stage": b, "allowed": c, "forbidden": d}
                               for a, b, c, d in _rows(st_stage_text, 4) if a],
                    "leak_phrases": [x.strip() for x in st_leak_text.split(",") if x.strip()],
                },
            }
            # 기존 카드의 장치별 keywords 등 화면에 없는 세부 필드 보존
            _old_dev = {d.get("name"): d for d in sf.get("format_devices", []) if isinstance(d, dict)}
            for d in series_format_new["format_devices"]:
                if d["name"] in _old_dev:
                    d.update({k: v for k, v in _old_dev[d["name"]].items() if k not in d})

        valid_tags = list(WEB_NOVEL_FORMULAS.keys())
        raw_tags = card.get("formula_tags", [])
        safe_default_tags = [t for t in raw_tags if t in valid_tags]
        tags = st.multiselect(
            "웹소설 공식 태그",
            valid_tags,
            default=safe_default_tags,
        )

        # ── 서사 모티프 이중 구조 ──
        st.markdown("**서사 모티프**")
        col_m1, col_m2 = st.columns(2)
        with col_m1:
            primary_opts = [""] + list(NARRATIVE_MOTIFS["primary"].keys())
            cur_primary = card.get("primary_motif", "")
            p_idx = primary_opts.index(cur_primary) if cur_primary in primary_opts else 0
            primary_motif = st.selectbox(
                "1차 모티프 (시공간 이동)",
                primary_opts,
                index=p_idx,
                help="회빙환 계열. 없으면 '일상' 선택",
                key=_dk("direct_primary_motif"),
            )
        with col_m2:
            secondary_opts = [""] + list(NARRATIVE_MOTIFS["secondary"].keys())
            cur_secondary = card.get("secondary_motif", "")
            s_idx = secondary_opts.index(cur_secondary) if cur_secondary in secondary_opts else 0
            secondary_motif = st.selectbox(
                "2차 모티프 (소재 결합)",
                secondary_opts,
                index=s_idx,
                help="성장물/사이다물/시스템물 등 '~물' 분류",
                key=_dk("direct_secondary_motif"),
            )

        # ── 타겟 독자 페르소나 ──
        st.markdown("**타겟 독자 페르소나**")
        persona_opts = [""] + list(READER_PERSONAS.keys())
        cur_persona = card.get("target_persona", "")
        pers_idx = persona_opts.index(cur_persona) if cur_persona in persona_opts else 0
        target_persona = st.selectbox(
            "타겟 독자층",
            persona_opts,
            index=pers_idx,
            help="독자의 소비 동기·선호 훅·동일시 필요도가 집필 프롬프트에 자동 주입됨",
            key=_dk("direct_target_persona"),
        )
        if target_persona:
            pdat = READER_PERSONAS[target_persona]
            st.caption(
                f"소비 동기: {pdat['motivation']} · "
                f"선호 훅: {pdat['preferred_hooks']} · "
                f"동일시: {pdat['identification']}"
            )

        # ── ⭐ 작품 지향점 (v2.5 신규) ──
        st.markdown("**⭐ 작품 지향점 (작가 페르소나 + 수위 톤)**")
        tone_opts = [""] + list(NARRATIVE_TONE_PRESETS.keys())
        cur_tone = card.get("narrative_tone", "")
        tone_idx = tone_opts.index(cur_tone) if cur_tone in tone_opts else 0
        narrative_tone = st.selectbox(
            "작품 지향점",
            tone_opts,
            index=tone_idx,
            help="집필 시 작가 페르소나·수위 톤·서사 기능 체크가 자동 주입. '포르노 아닌 장르 픽션'의 상업 표준 적용.",
            key=_dk("direct_narrative_tone"),
        )
        if narrative_tone:
            tdat = NARRATIVE_TONE_PRESETS[narrative_tone]
            st.caption(f"📖 {tdat['description']}")
            st.caption(f"🎬 참고작: {tdat['reference_works']}")
            if tdat.get("allowed_elements"):
                with st.expander("🔓 허용 소재 (장르 필수 요소)"):
                    for el in tdat['allowed_elements']:
                        st.markdown(f"- {el}")

        # ── 반동인물 주인공 체크 ──
        is_antihero = st.checkbox(
            "주인공이 반동인물적 성향 (실리적·계산적·도덕적으로 완벽하지 않음)",
            value=card.get("protagonist", {}).get("is_antihero", False),
            help="박자희 2024 연구 기반. 착하기만 한 주인공보다 실리 따지는 주인공을 선호하는 독자 경향",
            key=_dk("direct_is_antihero"),
        )

        # ── 동일시 전략 ──
        with st.expander("🎭 주인공 동일시 전략 (독자 몰입 장치)"):
            id_strategy = card.get("protagonist", {}).get("identification_strategy", {})
            naming_opts = ["실명 사용", "일반명사 통일", "애칭 중심"]
            cur_naming = id_strategy.get("naming_style", "실명 사용")
            if cur_naming not in naming_opts:
                cur_naming = "실명 사용"
            naming_style = st.selectbox(
                "호칭 처리 방식",
                naming_opts,
                index=naming_opts.index(cur_naming),
                help="'일반명사 통일'은 여주를 '그녀'로만 부르는 방식 — 독자 자기 투영 강화 (로판 기법)",
                key=_dk("direct_naming_style"),
            )
            empathy_text = st.text_area(
                "공감 포인트 (독자가 공감할 감정/상황, 콤마로 구분)",
                value=", ".join(id_strategy.get("empathy_points", [])),
                height=60,
                placeholder="예: 직장 상사 스트레스, 가족 갈등, 외로움",
                key=_dk("direct_empathy_points"),
            )
            inner_monologue_style = st.text_input(
                "내면 독백 스타일",
                value=id_strategy.get("inner_monologue_style", ""),
                placeholder="예: 냉소적 자기 관찰 / 체념적 짧은 사유",
                key=_dk("direct_inner_style"),
            )

        if st.button("✅ 직접 입력 컨셉 카드 저장", key="save_direct"):
            empathy_list = [x.strip() for x in empathy_text.split(",") if x.strip()]
            # v3.7.0: 폼에 없는 필드(serial_config 등)는 기존 카드에서 보존
            st.session_state.concept_card = {
                **card,
                "series_format": series_format_new,
                "title": title, "genre": genre, "logline": logline,
                "formula_tags": tags,
                "primary_motif": primary_motif,
                "secondary_motif": secondary_motif,
                "target_persona": target_persona,
                "narrative_tone": narrative_tone,
                "protagonist": {
                    "name": p_name, "age": p.get("age", 0), "role": p.get("role", ""),
                    "profession": p_profession,
                    "goal": p_goal, "need": p_need, "fatal_flaw": p_flaw,
                    "is_antihero": is_antihero,
                    "identification_strategy": {
                        "naming_style": naming_style,
                        "empathy_points": empathy_list,
                        "inner_monologue_style": inner_monologue_style,
                    },
                },
                "love_interests": card.get("love_interests", []),
                "villain": card.get("villain", {}),
                "world": world, "relationships": card.get("relationships", ""),
                "season_questions": {"romance": romance_q, "mystery": mystery_q},
                "synopsis": synopsis,
            }
            st.success("✅ 컨셉 카드 저장 완료")

    # ── 1-D: IdeaSeed JSON 업로드 (v3.0 신규) ──
    with sub_tabs_1[3]:
        st.markdown(
            "**Idea Engine 산출물(IdeaSeed JSON)을 업로드하면, "
            "확정된 로그라인·장르·테마·참조작은 그대로 보존하고 "
            "v3.0 신규 분류(포뮬러·모티프·이동코드 등)만 자동 추론합니다.**"
        )
        st.caption("OTT 시리즈·드라마 등 다른 매체용 IP를 웹소설로 확장할 때 사용하세요.")

        ideaseed_file = st.file_uploader(
            "IdeaSeed JSON 업로드",
            type=["json"],
            key="ideaseed_uploader",
            help="Idea Engine v1.0이 생성한 JSON 파일",
        )

        # IdeaSeed 파싱 + 미결정 사항 노출
        if ideaseed_file:
            try:
                ideaseed_data = json.loads(ideaseed_file.read().decode("utf-8"))
                st.session_state.ideaseed_data = ideaseed_data
                
                # 메타 정보 요약 카드
                meta = ideaseed_data.get("_idea_engine_meta", {})
                title = ideaseed_data.get("title", "(제목 미정)")
                
                st.success(f"✅ IdeaSeed 로드 완료 — '{title}'")
                
                col_m1, col_m2, col_m3 = st.columns(3)
                with col_m1:
                    st.metric("판정", meta.get("verdict", "-"))
                with col_m2:
                    st.metric("Hook 점수", meta.get("hook_score", "-"))
                with col_m3:
                    st.metric("Engine 버전", meta.get("version", "-"))
                
                # locked 필드 미리보기
                locked = ideaseed_data.get("locked_seed", {})
                with st.expander("🔒 확정 사항 (locked_seed) — 그대로 보존됨", expanded=False):
                    if locked.get("locked_logline"):
                        st.markdown(f"**로그라인:** {locked['locked_logline']}")
                    if locked.get("locked_genre"):
                        g = locked["locked_genre"]
                        genre_str = f"{g.get('primary', '')} / {g.get('secondary', '')} / {g.get('tertiary', '')}"
                        st.markdown(f"**장르 (3중):** {genre_str}")
                    if locked.get("locked_theme"):
                        t = locked["locked_theme"]
                        st.markdown(f"**표면 주제:** {t.get('surface', '')}")
                        st.markdown(f"**심층 주제:** {t.get('deep', '')}")
                    if locked.get("locked_format"):
                        fmt = locked["locked_format"]
                        st.markdown(f"**1차 매체:** {fmt.get('primary', '')}")
                        if fmt.get("ip_strategy"):
                            st.markdown(f"**IP 전략:** {fmt['ip_strategy']}")
                    if locked.get("locked_references"):
                        st.markdown("**참조작:**")
                        for ref in locked["locked_references"]:
                            st.markdown(f"- {ref}")
                
                # ── 미결정 사항 (pending_decisions) 처리 ──
                pending = ideaseed_data.get("pending_decisions", [])
                resolved_decisions = []
                
                if pending:
                    st.divider()
                    st.markdown("### 🤔 미결정 사항 — 콘셉트 확정 전 결정")
                    st.caption(
                        "Idea Engine이 작가의 결정을 요청한 항목입니다. "
                        "각 항목마다 자동 제안을 받거나, 직접 답변을 입력하세요."
                    )
                    
                    for i, decision in enumerate(pending):
                        # decision은 문자열 또는 dict일 수 있음
                        if isinstance(decision, str):
                            question = decision
                        elif isinstance(decision, dict):
                            question = decision.get("question", str(decision))
                        else:
                            question = str(decision)
                        
                        st.markdown(f"**Q{i+1}.** {question}")
                        
                        decision_mode = st.radio(
                            f"답변 방식 (Q{i+1})",
                            ["자동 제안 (AI가 IdeaSeed 맥락 보고 결정)", "직접 입력"],
                            horizontal=True,
                            key=f"ideaseed_decision_mode_{i}",
                        )
                        
                        if decision_mode == "직접 입력":
                            answer = st.text_area(
                                f"답변 (Q{i+1})",
                                height=80,
                                key=f"ideaseed_decision_answer_{i}",
                                placeholder="작가의 결정을 자유롭게 입력하세요",
                            )
                        else:
                            answer = "[AI 자동 결정 — IdeaSeed의 맥락·참조작·타겟·리스크를 종합해 가장 적합한 선택]"
                        
                        resolved_decisions.append({"question": question, "answer": answer})
                        st.markdown("")
                
                # ── 변환 실행 버튼 ──
                st.divider()
                if st.button("🌱 IdeaSeed → v3.0 콘셉트 카드 변환", type="primary", key="convert_ideaseed_btn"):
                    # 직접 입력 모드인데 답변 없으면 경고
                    missing_answers = [
                        i+1 for i, d in enumerate(resolved_decisions)
                        if "[AI 자동 결정" not in d["answer"] and not d["answer"].strip()
                    ]
                    if missing_answers:
                        st.warning(f"직접 입력으로 설정된 Q{missing_answers}의 답변이 비어있습니다. 자동 제안 또는 답변 입력 후 다시 시도하세요.")
                    else:
                        with st.spinner("v3.0 콘셉트 카드 변환 중..."):
                            ideaseed_str = json.dumps(ideaseed_data, ensure_ascii=False, indent=2)
                            # max_tokens=8000 — 사랑 상대 다수·풍부한 콘셉트 카드 여유 확보
                            raw = call_claude(
                                build_ideaseed_to_concept_prompt(
                                    ideaseed_str,
                                    pending_decisions_resolved=resolved_decisions if resolved_decisions else None,
                                ),
                                max_tokens=8000,
                            )
                        
                        # 응답 잘림 감지 — 끝에 닫는 } 없으면 토큰 부족 의심
                        is_truncated = bool(raw) and not raw.rstrip().endswith(("}", "```", "}\n"))
                        if is_truncated:
                            st.warning(
                                "⚠️ 응답이 중간에 잘린 것 같습니다 (끝에 닫는 괄호 누락). "
                                "사랑 상대가 너무 많거나 콘셉트 카드가 풍부해 토큰 한도 초과 가능성. "
                                "다시 시도하시면 보통 해결됩니다."
                            )
                        
                        card = safe_json(raw)
                        # ★ v3.0 안전장치 — dict 형태인지 한 번 더 검증
                        if card and not isinstance(card, dict):
                            st.error(
                                f"콘셉트 카드 변환 결과가 예상치 못한 형식입니다 ({type(card).__name__}). "
                                f"dict가 아니라 {type(card).__name__}로 반환됨. 다시 시도해 주세요."
                            )
                            with st.expander("🔍 디버깅 — LLM 응답 원본"):
                                st.code(raw if raw else "응답 없음", language="json")  # v3.8.0: 전체 표시
                            card = None
                        
                        if card:
                            st.session_state.concept_card = card
                            st.success(
                                f"✅ 콘셉트 카드 변환 완료 — '{card.get('title', '')}'\n\n"
                                f"확정 사항(logline, genre, theme, references)은 그대로 보존되었고, "
                                f"v3.0 신규 분류(포뮬러·모티프·이동코드·소비자 분화)가 자동 추론되었습니다."
                            )
                        else:
                            st.error("콘셉트 카드 변환 실패. 아래 원본 응답을 확인해 주세요.")
                            with st.expander("🔍 디버깅 — LLM 응답 원본"):
                                st.code(raw if raw else "응답 없음", language="json")  # v3.8.0: 전체 표시
            
            except json.JSONDecodeError as e:
                st.error(f"JSON 파싱 실패: {e}")
            except Exception as e:
                st.error(f"파일 처리 중 오류: {e}")

    # ── 컨셉 카드 표시 + 보강 ──
    if st.session_state.concept_card:
        st.divider()
        section_header("현재 컨셉 카드", "CURRENT CARD")
        render_concept_card(st.session_state.concept_card)
        
        # ── 파일명 약어 설정 (v3.0+) ──
        with st.expander("📝 파일명 약어 설정 (회차 다운로드 시 파일명 앞에 붙음)"):
            current_short = st.session_state.concept_card.get("title_short", "")
            current_prefix = make_filename_prefix(st.session_state.concept_card)
            
            st.caption(
                f"현재 파일명 prefix: **{current_prefix}** "
                f"(예: {current_prefix}_EP001_19금.docx)"
            )
            
            col_pf1, col_pf2 = st.columns([2, 1])
            with col_pf1:
                new_short = st.text_input(
                    "영어 약어 (선택, 영문/숫자만)",
                    value=current_short,
                    placeholder="예: 4Husbands, Detective, SecretQueen",
                    key="title_short_input",
                    help=(
                        "비워두면 한글 제목 앞 6자가 자동 적용됩니다. "
                        "윈도우/맥에서 한글 파일명이 깨지는 경우 영어 약어 권장."
                    ),
                )
            with col_pf2:
                if st.button("💾 약어 저장", key="save_title_short", use_container_width=True):
                    st.session_state.concept_card["title_short"] = new_short.strip()
                    new_prefix = make_filename_prefix(st.session_state.concept_card)
                    st.success(f"적용됨: {new_prefix}")
                    st.rerun()
        
        # ── v3.0+ IP 홀더 설정 (작품 인장에 사용) ──
        with st.expander("🏢 IP 홀더 설정 (회차 본문 인장 — 회차마다 자동 삽입)"):
            current_holder = st.session_state.concept_card.get("ip_holder", "블루진픽처스")
            
            st.caption(
                "회차 집필 시 본문 첫머리에 자동 삽입되는 정보입니다. "
                "워드 스타일이 적용되어 나중에 일괄 수정 가능합니다.\n\n"
                f"**현재 인장 형식**:\n"
                f"```\n{st.session_state.concept_card.get('title', '')}\n{current_holder}\n\nEP1. 회차 제목\n```"
            )
            
            col_ip1, col_ip2 = st.columns([2, 1])
            with col_ip1:
                new_holder = st.text_input(
                    "IP 홀더 (저작권 표기)",
                    value=current_holder,
                    placeholder="예: 블루진픽처스, 작가명, 회사명",
                    key="ip_holder_input",
                )
            with col_ip2:
                if st.button("💾 IP 홀더 저장", key="save_ip_holder", use_container_width=True):
                    st.session_state.concept_card["ip_holder"] = new_holder.strip()
                    st.success(f"적용됨: {new_holder.strip()}")
                    st.rerun()

        # ── v3.0 4축 타겟팅 — 작품 지향 + 소비자 분화 ──
        if _V3_ORIENTATION_AVAILABLE:
            st.divider()
            section_header("v3.0 타겟팅 — 작품 지향 + 소비자", "ORIENTATION & CONSUMER")
            st.caption(
                "v3.0의 1차 분류축. 자동 추론 결과를 그대로 사용하거나 직접 지정할 수 있습니다. "
                "이 결정에 따라 마음 흐름 단계 시스템이 자동 선택됩니다 "
                "(여성향=5단계 / 남성향=3단계)."
            )

            col_o1, col_o2 = st.columns(2)

            # 작품 지향 (남성향/여성향/중립)
            with col_o1:
                st.markdown("**🎯 작품 지향** (마음 흐름 시스템 결정)")
                
                # 자동 추론 결과 미리 계산
                auto_orientation = detect_work_orientation(st.session_state.concept_card)
                orientation_label_map = {
                    "female": "여성향 (5단계)",
                    "male": "남성향 (3단계)",
                    "neutral": "중립",
                }
                auto_label = orientation_label_map.get(auto_orientation, "여성향 (5단계)")
                
                # 현재 저장된 작품 지향 모드
                current_mode = st.session_state.concept_card.get("work_orientation_mode", "auto")
                current_explicit = st.session_state.concept_card.get("work_orientation", "")
                
                # 모드 라벨
                mode_options = [
                    f"자동 (현재 분류: {auto_label})",
                    "🚺 여성향 (5단계 — 불안→각성→자립→방향분노→회복)",
                    "🚹 남성향 (3단계 — 각성→관문통과→목표진화)",
                    "⚖️ 중립",
                ]
                # 기본 인덱스 결정
                if current_mode == "manual":
                    if current_explicit == "female":
                        default_idx = 1
                    elif current_explicit == "male":
                        default_idx = 2
                    elif current_explicit == "neutral":
                        default_idx = 3
                    else:
                        default_idx = 0
                else:
                    default_idx = 0
                
                selected_mode = st.radio(
                    "작품 지향 입력 방식",
                    mode_options,
                    index=default_idx,
                    label_visibility="collapsed",
                    key=_dk("orientation_mode_radio"),
                )
                
                # 라디오 → 콘셉트 카드 필드 반영
                if selected_mode.startswith("자동"):
                    # 자동 모드: work_orientation 키 제거, mode를 auto로
                    st.session_state.concept_card["work_orientation_mode"] = "auto"
                    st.session_state.concept_card.pop("work_orientation", None)
                    final_orientation = auto_orientation
                else:
                    # 수동 모드: work_orientation 키에 값 저장
                    st.session_state.concept_card["work_orientation_mode"] = "manual"
                    if "여성향" in selected_mode:
                        st.session_state.concept_card["work_orientation"] = "female"
                        final_orientation = "female"
                    elif "남성향" in selected_mode:
                        st.session_state.concept_card["work_orientation"] = "male"
                        final_orientation = "male"
                    else:
                        st.session_state.concept_card["work_orientation"] = "neutral"
                        final_orientation = "neutral"
                
                # 최종 적용 결과 표시
                final_label = orientation_label_map.get(final_orientation, "여성향")
                if selected_mode.startswith("자동"):
                    st.info(f"✅ 자동 분류 적용 중 → **{final_label}**")
                else:
                    if final_orientation != auto_orientation:
                        st.warning(
                            f"⚠️ 수동 오버라이드 → **{final_label}** "
                            f"(자동 분류는 {orientation_label_map.get(auto_orientation, '여성향')}이었음)"
                        )
                    else:
                        st.info(f"✅ 수동 지정 → **{final_label}**")

            # 소비자 분화 (팬/매니아/오타쿠)
            with col_o2:
                st.markdown("**👥 소비자 분화** (결제 강도·플랫폼 매핑)")
                
                tier_options = list(READER_CONSUMPTION_TIERS.keys()) if READER_CONSUMPTION_TIERS else ["팬", "매니아", "오타쿠"]
                current_tiers = st.session_state.concept_card.get("target_consumption_tier", []) or []
                # 유효한 값만 default로
                safe_default_tiers = [t for t in current_tiers if t in tier_options]
                
                selected_tiers = st.multiselect(
                    "타겟 소비자 (1~2개 권장)",
                    tier_options,
                    default=safe_default_tiers,
                    max_selections=3,
                    label_visibility="collapsed",
                    key=_dk("consumption_tier_multiselect"),
                    help=(
                        "팬: 무료/화제작 결제 (가벼운 소비) / "
                        "매니아: 작가 충성도, 신간 즉시 결제 / "
                        "오타쿠: 특정 모티프 깊은 몰입, 전 회차 일괄 결제"
                    ),
                )
                
                # 콘셉트 카드에 반영
                st.session_state.concept_card["target_consumption_tier"] = selected_tiers
                
                # 각 분화의 정보 노출
                if selected_tiers and READER_CONSUMPTION_TIERS:
                    with st.expander("선택된 소비자 분화 상세", expanded=False):
                        for tier in selected_tiers:
                            t_info = READER_CONSUMPTION_TIERS.get(tier, {})
                            if t_info:
                                st.markdown(f"**{tier}** (월 결제 {t_info.get('spending_monthly_won', '-')}원)")
                                st.markdown(f"- 행동: {t_info.get('behavior', '-')}")
                                st.markdown(f"- 결정 요인: {t_info.get('decision_factor', '-')}")
                                pf = t_info.get("platform_preference", [])
                                if pf:
                                    st.markdown(f"- 선호 플랫폼: {', '.join(pf)}")

        st.divider()
        section_header("자동 보강", "AUTO-AUGMENT")
        st.markdown("빈 필드 또는 약한 필드를 엔진이 자동으로 보강합니다. 특히 빌런, Fatal Flaw, 미스터리 질문이 약하면 강화.")

        if st.button("🔧 컨셉 카드 보강 실행 · API 1회"):
            with st.spinner("보강 중..."):
                raw = call_claude(
                    build_augment_concept_prompt(
                        json.dumps(st.session_state.concept_card, ensure_ascii=False, indent=2)
                    ),
                    MAX_TOKENS_STRUCTURE,
                )
            augmented = safe_json(raw)
            if augmented:
                st.session_state.concept_card = augmented
                st.success("✅ 보강 완료")
                st.rerun()

        # ── 연재 설정 ──
        st.divider()
        section_header("연재 설정", "SERIAL CONFIG")

        # v3.8.0 — 저장된 연재 설정(불러온 JSON 포함)을 화면 기본값으로 사용
        _sc = st.session_state.concept_card.get("serial_config", {}) or {}
        _plats = list(PLATFORM_LENGTH.keys())
        _rmodes = ["듀얼(19+15)", "19금만", "15금만"]
        _def_rmode = _sc.get("rating_mode") if _sc.get("rating_mode") in _rmodes else (
            "15금만" if is_minor_cast(st.session_state.concept_card) else "듀얼(19+15)")
        col_s1, col_s2, col_s3 = st.columns(3)
        with col_s1:
            platform = st.selectbox(
                "플랫폼",
                _plats,
                index=_plats.index(_sc["platform"]) if _sc.get("platform") in _plats else 0,
                help="플랫폼별 표준 분량이 자동 설정됩니다",
            )
            lp = get_platform_length(platform)
            st.caption(f"표준: {lp['min']:,}~{lp['max']:,}자 (공백 포함)")
            core_eps = st.number_input("Core Arc 회차", min_value=20, max_value=100,
                                       value=int(_sc.get("core_eps") or 50), step=10)
        with col_s2:
            max_extension = st.number_input("최대 Extension 회차", min_value=0, max_value=100,
                                            value=int(_sc.get("max_extension", 50) or 0), step=10)
            rating_mode = st.selectbox("수위 모드", _rmodes, index=_rmodes.index(_def_rmode))
            if is_minor_cast(st.session_state.concept_card) and rating_mode != "15금만":
                st.caption("🔒 미성년 주요 인물 작품 — 어떤 모드를 골라도 15금으로 집필됩니다.")
        with col_s3:
            paywall_ep = st.number_input("과금 전환 회차", min_value=5, max_value=40,
                                         value=int(_sc.get("paywall_ep") or 25), step=5)
            style_strength = st.selectbox("문체 강도", ["약", "중", "강"], index=1)
            st.session_state.style_strength = style_strength

        style_sample = st.text_area("문체 샘플 (선택)", height=80, value=st.session_state.style_dna,
                                    placeholder="작가 고유 문체 샘플 500자 이상")

        if st.button("✅ 연재 설정 저장", type="primary"):
            st.session_state.concept_card["serial_config"] = {
                "platform": platform,
                "core_eps": core_eps,
                "max_extension": max_extension,
                "target_length": lp["target"],
                "rating_mode": rating_mode,
                "paywall_ep": paywall_ep,
            }
            st.session_state.style_dna = style_sample
            st.success(f"✅ 연재 설정 저장 완료 ({platform} · {lp['min']:,}~{lp['max']:,}자). "
                       f"다음 단계: 화면 위쪽의 **STEP 2 BUILD-UP** 탭을 누르고 'Core Arc 생성'부터 진행하세요.")


# ══════════════════════════════════════════════════════════════
# STEP 2: BUILD-UP
# ══════════════════════════════════════════════════════════════
with main_tabs[1]:
    section_header("빌드업", "BUILD-UP")

    if not st.session_state.concept_card.get("title"):
        st.info("STEP 1에서 컨셉 카드를 먼저 완성해 주세요.")
    else:
        sub_tabs_2 = st.tabs([
            "2-1 Core Arc",
            "2-2 떡밥 맵",
            "2-3 캐릭터 바이블",
            "2-4 회차 플롯",
            "2-5 🆙 Extension",
        ])

        concept = st.session_state.concept_card
        config = concept.get("serial_config", {})
        core_eps = config.get("core_eps", 50)

        # ── 2-1 Core Arc ──
        with sub_tabs_2[0]:
            sub_header(f"Core Arc — {core_eps}화 완결형")
            st.markdown(f"**{concept['title']}** · {concept['genre']} · 25화 × 2청크 순차 생성")

            if st.button(f"🚀 Core Arc 생성 · API {max(1, core_eps // 25)}회", type="primary"):
                all_blocks, all_summaries = [], []
                prev_summary = ""
                total_chunks = max(1, core_eps // 25)
                progress = st.progress(0)
                status = st.empty()

                for chunk in range(1, total_chunks + 1):
                    start_ep = (chunk - 1) * 25 + 1
                    end_ep = min(chunk * 25, core_eps)
                    status.info(f"🔄 청크 {chunk}/{total_chunks} 생성 중... (EP{start_ep}~{end_ep})")

                    with st.spinner(f"청크 {chunk}/{total_chunks} (EP{start_ep}~{end_ep}) Claude API 호출 중... (1~2분 소요)"):
                        raw = call_claude(
                            build_core_arc_prompt(
                                concept, core_eps,
                                producer_note=st.session_state.producer_note,
                                chunk=chunk, total_chunks=total_chunks,
                                prev_summary=prev_summary,
                            ),
                            MAX_TOKENS_ARC,
                        )
                    result = safe_json(raw)
                    if not result:
                        st.error(f"청크 {chunk} 생성 실패.")
                        with st.expander(f"🔍 디버깅 — 청크 {chunk} LLM 응답 원본"):
                            st.code(raw if raw else "응답 없음", language="json")  # v3.8.0: 전체 표시
                        break

                    all_blocks.extend(result.get("blocks", []))
                    all_summaries.append(result.get("chunk_summary", ""))
                    prev_summary = result.get("chunk_summary", "")
                    # v2.4: 19금 관능 스케줄 추출 (첫 청크에만 있음)
                    if chunk == 1 and result.get("intimacy_schedule"):
                        st.session_state.intimacy_schedule = result.get("intimacy_schedule")
                    progress.progress(chunk / total_chunks)

                st.session_state.core_arc = all_blocks
                st.session_state.core_arc_summaries = all_summaries
                ep_count = sum(len(b.get('episodes', [])) for b in all_blocks)
                status.success(
                    f"✅ Core Arc 완성 — {len(all_blocks)}블록, {ep_count}회차"
                )
                # v2.4: 관능 스케줄 안내
                if st.session_state.get("intimacy_schedule"):
                    with st.expander(f"⭐ 19금 관능 축 스케줄 ({len(st.session_state.intimacy_schedule)}지점)"):
                        for item in st.session_state.intimacy_schedule:
                            st.markdown(
                                f"- **EP {item.get('ep_range','')}** · "
                                f"`{item.get('level','')}` — {item.get('description','')}"
                            )

            if st.session_state.core_arc:
                st.divider()
                render_arc_blocks(st.session_state.core_arc, "Core")

        # ── 2-2 떡밥 맵 ──
        with sub_tabs_2[1]:
            sub_header("떡밥 맵 (Plant & Payoff)")

            if not st.session_state.core_arc:
                st.info("Core Arc를 먼저 생성하세요.")
            else:
                # ★ 사전 체크 — Core Arc 데이터 검증
                core_arc = st.session_state.core_arc
                if isinstance(core_arc, list) and len(core_arc) == 0:
                    st.warning("⚠️ Core Arc가 비어있습니다. STEP 2-1에서 다시 생성해 주세요.")
                
                if st.button("🌱 Core Arc 떡밥 맵 생성 · API 1회", type="primary"):
                    arc_text = json.dumps(st.session_state.core_arc, ensure_ascii=False, indent=2)
                    chars = json.dumps({
                        "protagonist": concept.get("protagonist", {}),
                        "love_interests": concept.get("love_interests", []),
                        "villain": concept.get("villain", {}),
                    }, ensure_ascii=False)

                    # ★ 입력 분량 사전 체크
                    input_size = len(arc_text) + len(chars)
                    if input_size > 30000:
                        st.warning(
                            f"⚠️ 입력 데이터가 큽니다 ({input_size:,}자). "
                            f"Core Arc가 너무 풍부하면 떡밥 맵 응답이 잘릴 수 있습니다. "
                            f"실패 시 STEP 2-1에서 Core Arc를 더 간결하게 다시 생성해 주세요."
                        )

                    with st.spinner("떡밥 설계 중... (떡밥 12~18개, 30~60초 소요)"):
                        try:
                            raw = call_claude(
                                build_plant_payoff_prompt(arc_text, chars, arc_type="core"),
                                MAX_TOKENS_PLANT_MAP,  # ★ 16000 — 풍부한 떡밥 맵 보장
                            )
                        except Exception as e:
                            st.error(f"❌ LLM 호출 실패: {type(e).__name__}")
                            st.code(str(e), language="text")
                            st.markdown(
                                "**해결 방법:**\n"
                                "1. API 크레딧 확인 (console.anthropic.com)\n"
                                "2. 잠시 후 재시도\n"
                                "3. Core Arc를 더 간결하게 재생성"
                            )
                            raw = ""
                    
                    if raw:
                        # 응답 잘림 자동 감지
                        is_truncated = not raw.rstrip().endswith(("}", "```", "}\n"))
                        if is_truncated:
                            st.warning(
                                "⚠️ 응답이 중간에 잘린 것 같습니다 (끝에 닫는 괄호 누락). "
                                "다시 시도하시면 보통 해결됩니다. "
                                "또는 Core Arc를 더 간결하게 다시 만드시면 안전합니다."
                            )
                        
                        result = safe_json(raw)
                        # ★ 검증 — dict이고 plants 키가 있는지
                        if result and isinstance(result, dict) and "plants" in result:
                            st.session_state.plant_map_core = result
                            st.success(f"✅ 떡밥 {len(result.get('plants', []))}개 설계")
                        elif result and isinstance(result, dict):
                            # dict이지만 plants 키가 없음 — 부분 복구 시도
                            st.warning(
                                "⚠️ 응답에 'plants' 키가 없습니다. 응답 구조가 예상과 다릅니다."
                            )
                            with st.expander("🔍 디버깅 — 받은 데이터 구조"):
                                st.code(json.dumps(result, ensure_ascii=False, indent=2)[:3000], language="json")
                        else:
                            st.error("떡밥 맵 생성 실패. 아래 원본 응답을 확인해 주세요.")
                            with st.expander("🔍 디버깅 — LLM 응답 원본"):
                                st.code(raw if raw else "응답 없음", language="json")  # v3.8.0: 전체 표시

                pm = st.session_state.plant_map_core
                if pm and "plants" in pm:
                    for p in pm["plants"]:
                        ptype = p.get("type", "")
                        color = {
                            "핵심": "🔴", "중기": "🟡", "단기": "🟢",
                            "미끼": "⚫", "Extension예비": "🟣",
                        }.get(ptype, "⚪")
                        hints = ", ".join([f"EP{h}" for h in p.get("hints", [])])
                        st.markdown(
                            f'{color} **{p["name"]}** ({ptype}) — '
                            f'심기 EP{p.get("plant_ep","?")} → 힌트 [{hints}] → '
                            f'회수 EP{p.get("payoff_ep","?")}'
                        )
                        st.caption(p.get("description", ""))

        # ── 2-3 캐릭터 바이블 ──
        with sub_tabs_2[2]:
            sub_header("캐릭터 바이블")

            # v2.6: 컨셉 카드에서 각 인물의 직업 정보를 추출해 Profession Pack 블록 생성
            def _collect_characters_for_prof(concept_d):
                chars = []
                p = concept_d.get("protagonist", {}) or {}
                if p.get("profession") or p.get("role"):
                    chars.append({
                        "name": p.get("name", "주인공"),
                        "profession": p.get("profession") or p.get("role", ""),
                    })
                for li in concept_d.get("love_interests", []) or []:
                    if li.get("profession") or li.get("role"):
                        chars.append({
                            "name": li.get("name", ""),
                            "profession": li.get("profession") or li.get("role", ""),
                        })
                v = concept_d.get("villain", {}) or {}
                if v.get("profession") or v.get("role"):
                    chars.append({
                        "name": v.get("name", "빌런"),
                        "profession": v.get("profession") or v.get("role", ""),
                    })
                return chars

            # ── v3.0+ 분할 생성 안내 ──
            st.markdown("**캐릭터 바이블 생성 — 주연·조연 분할 (★ v3.0+ 안정성 강화)**")
            st.caption(
                "토큰 한도 영구 해결 + 더 풍부한 캐릭터를 위해 두 단계로 분리. "
                "1) 주연(주인공+사랑상대+빌런) 먼저 생성 → 2) 검토 후 조연 생성"
            )
            
            # 두 컬럼 — 주연 / 조연 버튼
            col_bible_1, col_bible_2 = st.columns(2)
            
            with col_bible_1:
                # ── 1단계: 주연 생성 ──
                main_done = bool(
                    st.session_state.character_bible
                    and st.session_state.character_bible.get("protagonist")
                    and st.session_state.character_bible.get("love_interests") is not None
                )
                
                btn_label = ("👑 1단계: 주연 바이블 생성" if not main_done else "👑 1단계: 주연 재생성") + " · API 1회"
                if st.button(btn_label, type="primary" if not main_done else "secondary", key="gen_main_bible"):
                    prof_chars = _collect_characters_for_prof(concept)
                    prof_blocks_text = build_multi_profession_block(prof_chars) if prof_chars else ""
                    
                    if prof_blocks_text:
                        detected_profs = []
                        for c in prof_chars:
                            cats = detect_profession_category(c["profession"])
                            if cats:
                                detected_profs.append(f"{c['name']}({cats[0]})")
                        if detected_profs:
                            st.info(f"📚 Profession Pack 적용: {' · '.join(detected_profs)}")
                    
                    with st.spinner("주연 바이블 생성 중... (주인공+사랑상대+빌런, 30~60초)"):
                        try:
                            raw = call_claude(
                                build_main_character_bible_prompt(
                                    json.dumps(concept, ensure_ascii=False, indent=2),
                                    profession_blocks=prof_blocks_text,
                                ),
                                MAX_TOKENS_CHARACTER_BIBLE,  # 10000 — 주연 7~8명 충분
                            )
                        except Exception as e:
                            st.error(f"❌ 주연 바이블 생성 실패: {type(e).__name__}")
                            st.code(str(e), language="text")
                            raw = ""
                    
                    if raw:
                        if not raw.rstrip().endswith(("}", "```", "}\n")):
                            st.warning("⚠️ 응답이 중간에 잘렸을 수 있습니다. 다시 시도 권장.")
                    
                    result = safe_json(raw) if raw else None
                    if result and isinstance(result, dict) and result.get("protagonist"):
                        # 기존 supporting 보존 + 주연 부분만 교체
                        existing_supporting = (
                            st.session_state.character_bible.get("supporting", [])
                            if st.session_state.character_bible else []
                        )
                        result["supporting"] = existing_supporting  # 조연이 이미 있으면 보존
                        st.session_state.character_bible = normalize_character_bible(result)
                        
                        # 주연 인원 카운트
                        n_main = 1  # protagonist
                        n_main += len(result.get("love_interests", []))
                        if result.get("villain", {}).get("name"):
                            n_main += 1
                        st.success(f"✅ 주연 {n_main}명 바이블 완성 — 검토 후 조연 생성하세요")
                    else:
                        st.error("주연 바이블 생성 실패.")
                        st.info("💡 모델 응답이 매번 달라 대부분 한 번 더 누르면 성공합니다. "
                                "같은 버튼을 다시 눌러 보세요. 두 번 연속 실패하면 아래 디버깅 원문을 확인하세요.")
                        with st.expander("🔍 디버깅 — LLM 응답 원본"):
                            st.code(raw if raw else "응답 없음", language="json")  # v3.8.0: 전체 표시
            
            with col_bible_2:
                # ── 2단계: 조연 생성 ──
                main_done = bool(
                    st.session_state.character_bible
                    and st.session_state.character_bible.get("protagonist")
                )
                supporting_done = bool(
                    st.session_state.character_bible
                    and st.session_state.character_bible.get("supporting")
                )
                
                btn_label = ("🎭 2단계: 조연 바이블 생성" if not supporting_done else "🎭 2단계: 조연 재생성") + " · API 1회"
                btn_disabled = not main_done
                
                if btn_disabled:
                    st.caption("⏸️ 1단계 주연 생성 후 활성화")
                
                if st.button(
                    btn_label,
                    type="primary" if main_done and not supporting_done else "secondary",
                    disabled=btn_disabled,
                    key="gen_supporting_bible",
                ):
                    main_bible = st.session_state.character_bible or {}
                    # 주연만 추출 (조연 제외한 컨텍스트 전달)
                    main_bible_for_context = {
                        "protagonist": main_bible.get("protagonist", {}),
                        "love_interests": main_bible.get("love_interests", []),
                        "villain": main_bible.get("villain", {}),
                    }
                    
                    # ★ Creator Engine v2.3.1 패턴 — 일관성 사실 자동 추출
                    try:
                        from prompt import extract_char_consistency_facts
                        prior_facts = extract_char_consistency_facts(main_bible_for_context)
                        if prior_facts:
                            st.info(f"🔗 일관성 검증: 주연 {len(prior_facts)}명의 핵심 사실(가족·학력·나이)을 조연 생성에 주입")
                    except (ImportError, AttributeError):
                        prior_facts = None
                    
                    prof_chars = _collect_characters_for_prof(concept)
                    prof_blocks_text = build_multi_profession_block(prof_chars) if prof_chars else ""
                    
                    with st.spinner("조연 바이블 생성 중... (조연 3~8명 + 일관성 검증, 30~45초)"):
                        try:
                            raw = call_claude(
                                build_supporting_character_bible_prompt(
                                    concept_card_json=json.dumps(concept, ensure_ascii=False, indent=2),
                                    main_bible_json=json.dumps(main_bible_for_context, ensure_ascii=False, indent=2),
                                    profession_blocks=prof_blocks_text,
                                    prior_facts=prior_facts,  # ★ 일관성 사실 주입
                                ),
                                10000,  # 조연 전용 — 일관성 블록 추가로 8000→10000
                            )
                        except Exception as e:
                            st.error(f"❌ 조연 바이블 생성 실패: {type(e).__name__}")
                            st.code(str(e), language="text")
                            raw = ""
                    
                    if raw:
                        if not raw.rstrip().endswith(("}", "```", "}\n")):
                            st.warning("⚠️ 응답이 중간에 잘렸을 수 있습니다. 다시 시도 권장.")
                    
                    result = safe_json(raw) if raw else None
                    if result and isinstance(result, dict) and "supporting" in result:
                        # 주연 보존 + 조연만 교체
                        main_bible["supporting"] = result["supporting"]
                        st.session_state.character_bible = normalize_character_bible(main_bible)
                        n_supp = len(result.get("supporting", []))
                        st.success(f"✅ 조연 {n_supp}명 바이블 완성")
                    else:
                        st.error("조연 바이블 생성 실패.")
                        with st.expander("🔍 디버깅 — LLM 응답 원본"):
                            st.code(raw if raw else "응답 없음", language="json")  # v3.8.0: 전체 표시
            
            # ── 기존 버튼은 호환용으로 expander에 보존 ──
            with st.expander("🔧 기타 — 기존 통합 생성 (작은 작품 ≤3명일 때)"):
                st.caption("주연 3명 이하의 작은 작품에는 한 번에 생성도 가능합니다.")
                if st.button("👥 통합 캐릭터 바이블 생성 (legacy) · API 1회", key="gen_unified_bible"):
                    prof_chars = _collect_characters_for_prof(concept)
                    prof_blocks_text = build_multi_profession_block(prof_chars) if prof_chars else ""
                    
                    with st.spinner("통합 바이블 생성 중..."):
                        try:
                            raw = call_claude(
                                build_character_bible_prompt(
                                    json.dumps(concept, ensure_ascii=False, indent=2),
                                    profession_blocks=prof_blocks_text,
                                ),
                                MAX_TOKENS_CHARACTER_BIBLE,
                            )
                        except Exception as e:
                            st.error(f"❌ 생성 실패: {type(e).__name__}")
                            raw = ""
                    
                    if raw:
                        if not raw.rstrip().endswith(("}", "```", "}\n")):
                            st.warning("⚠️ 응답이 중간에 잘렸을 수 있습니다. 분할 생성 권장.")
                    
                    result = safe_json(raw) if raw else None
                    if result:
                        st.session_state.character_bible = normalize_character_bible(result)
                        st.success("✅ 통합 바이블 완성")
                    else:
                        st.error("생성 실패. 분할 생성을 사용하세요.")

            cb = st.session_state.character_bible
            if cb:
                # ── 다운로드 + Raw JSON 토글 ──
                col_cb1, col_cb2 = st.columns([3, 1])
                with col_cb1:
                    st.caption("아래는 생성된 캐릭터 바이블 요약입니다. Raw JSON은 '원본 JSON 보기'에서.")
                with col_cb2:
                    cb_json_str = json.dumps(cb, ensure_ascii=False, indent=2)
                    st.download_button(
                        "⬇️ JSON",
                        data=cb_json_str.encode("utf-8"),
                        file_name=f"{concept.get('title','wn')}_character_bible.json",
                        mime="application/json",
                        key="dl_cb_json",
                    )

                # ── 카드 형태로 렌더링 ──
                def _render_character(char, role_label, badge_class="seq"):
                    """개별 캐릭터를 카드로 렌더링."""
                    if not isinstance(char, dict):
                        return
                    name = char.get("name", "(이름 없음)")
                    age = char.get("age", "")
                    occupation = char.get("occupation", "")
                    appearance = char.get("appearance", "")

                    # v2.6 버그픽스: age 필드에 "32세" 같은 문자열이 들어와도 "세세" 중복 방지
                    age_str = ""
                    if age:
                        age_clean = str(age).strip()
                        # 이미 "세"로 끝나면 그대로, 아니면 "세" 추가
                        if age_clean.endswith("세"):
                            age_str = age_clean
                        else:
                            age_str = f"{age_clean}세"

                    header = f"**{name}**"
                    if age_str:
                        header += f" · {age_str}"
                    if occupation:
                        header += f" · {occupation}"

                    st.markdown(
                        f'<span class="{badge_class}">{role_label}</span> {header}',
                        unsafe_allow_html=True,
                    )
                    if appearance:
                        st.caption(f"🎭 {appearance}")

                    # 말투 패턴
                    speech = char.get("speech_patterns", [])
                    if speech:
                        with st.expander(f"💬 말투 패턴 ({len(speech)}개)"):
                            for s in speech:
                                st.markdown(f'- "{s}"')

                    # 주요 필드를 2열로
                    col_a, col_b = st.columns(2)
                    with col_a:
                        bp = char.get("behavioral_patterns", "")
                        if bp:
                            st.markdown("**행동 패턴**")
                            st.markdown(f"_{bp}_")
                        sw = char.get("secret_wound", "")
                        if sw:
                            st.markdown("**상처/비밀**")
                            st.markdown(f"_{sw}_")
                    with col_b:
                        dg = char.get("desire_goal", "")
                        if dg:
                            st.markdown("**욕망/목표**")
                            st.markdown(f"_{dg}_")
                        ca = char.get("character_arc", "")
                        if ca:
                            st.markdown("**캐릭터 아크**")
                            st.markdown(f"_{ca}_")
                    st.divider()

                # 주인공
                if cb.get("protagonist"):
                    st.markdown("### 🎯 주인공")
                    _render_character(cb["protagonist"], "PROTAGONIST")

                # 상대역(들)
                love_interests = cb.get("love_interests", [])
                if love_interests:
                    st.markdown(f"### 💕 상대역 ({len(love_interests)}명)")
                    for i, li in enumerate(love_interests, 1):
                        _render_character(li, f"LI #{i}")

                # 빌런
                if cb.get("villain"):
                    st.markdown("### ⚔️ 빌런")
                    _render_character(cb["villain"], "VILLAIN")

                # 조연
                supporting = cb.get("supporting", [])
                if supporting:
                    st.markdown(f"### 🎭 조연 ({len(supporting)}명)")
                    for i, sup in enumerate(supporting, 1):
                        _render_character(sup, f"조연 #{i}")

                # Raw JSON은 접어두기
                with st.expander("📄 원본 JSON 보기 (개발자용)"):
                    st.json(cb)

        # ── 2-4 회차 플롯 ──
        with sub_tabs_2[3]:
            sub_header("회차별 플롯")

            if not st.session_state.core_arc:
                st.info("Core Arc를 먼저 생성하세요.")
            else:
                all_eps = get_all_episodes(st.session_state.core_arc)
                total_plot_eps = len(all_eps)

                plot_mode = st.radio(
                    "플롯 생성 방식",
                    ["🚀 전체 일괄 생성", "📋 개별 회차 생성/재생성"],
                    horizontal=True,
                    key="plot_mode_radio",
                )

                # ── 모드 A: 전체 일괄 생성 ──
                if plot_mode == "🚀 전체 일괄 생성":
                    done_count = len(st.session_state.episode_plots)
                    st.markdown(
                        f"**Core Arc {total_plot_eps}회차** · "
                        f"현재 완료: {done_count}/{total_plot_eps}회차"
                    )

                    col_bat1, col_bat2 = st.columns([2, 1])
                    with col_bat1:
                        skip_existing = st.checkbox(
                            "이미 생성된 회차는 건너뛰기",
                            value=True,
                            key="skip_done_plots",
                        )
                    with col_bat2:
                        pass

                    if st.button(
                        f"🚀 {total_plot_eps}회차 플롯 일괄 생성 · API 최대 {total_plot_eps}회",
                        type="primary",
                        key="batch_plot_btn",
                    ):
                        progress_plot = st.progress(0)
                        status_plot = st.empty()
                        fail_count = 0

                        for idx, ep_data in enumerate(all_eps, 1):
                            ep_num = ep_data.get("ep", idx)

                            # 이미 생성된 회차 건너뛰기
                            if skip_existing and ep_num in st.session_state.episode_plots:
                                progress_plot.progress(idx / total_plot_eps)
                                continue

                            status_plot.info(f"📋 EP{ep_num} 플롯 설계 중... ({idx}/{total_plot_eps})")

                            target_block = None
                            for block in st.session_state.core_arc:
                                for ep in block.get("episodes", []):
                                    if ep.get("ep") == ep_num:
                                        target_block = block
                                        break
                            block_text = json.dumps(target_block, ensure_ascii=False) if target_block else ""
                            plant_rel = get_relevant_plants(st.session_state.plant_map_core, ep_num)
                            prev_sum = get_prev_summary(ep_num)

                            with st.spinner(f"EP{ep_num} 플롯 설계 중..."):
                                raw = call_claude(
                                    build_episode_plot_prompt(
                                        block_text, plant_rel, ep_num, prev_sum,
                                        st.session_state.producer_note,
                                        concept_dict=concept,
                                        total_eps=total_plot_eps,
                                        intimacy_schedule=concept.get("intimacy_schedule") or st.session_state.get("intimacy_schedule"),
                                        fact_ledger=format_fact_ledger(st.session_state.get("fact_ledger"), upto_ep=ep_num),  # v3.9.0
                                    ),
                                    MAX_TOKENS_EPISODE_PLOT,
                                )
                            result = safe_json(raw)
                            # v3.12.0 — 플롯 단계에서 먼저 거름: 키득·공감·뭉클 장면이 비면 1회 다시 설계 (Sonnet · 싼 단계)
                            _bm = _plot_beats_missing(result, ep_num, concept)
                            if result and _bm:
                                _raw2 = call_claude(
                                    build_episode_plot_prompt(
                                        block_text, plant_rel, ep_num, prev_sum,
                                        (st.session_state.producer_note or "") + f"\n[플롯 재설계] 직전 설계에 {', '.join(_bm)} 장면이 비어 있었다. "
                                        "씬 안에 구체적으로 넣고 beats 항목에 씬 번호와 장면을 적는다.",
                                        concept_dict=concept,
                                        total_eps=total_plot_eps,
                                        intimacy_schedule=concept.get("intimacy_schedule") or st.session_state.get("intimacy_schedule"),
                                        fact_ledger=format_fact_ledger(st.session_state.get("fact_ledger"), upto_ep=ep_num),
                                    ),
                                    MAX_TOKENS_EPISODE_PLOT, label=f"EP{ep_num} 플롯 재설계(장면 보강)",
                                )
                                _r2 = safe_json(_raw2) if _raw2 else None
                                if _r2 and len(_plot_beats_missing(_r2, ep_num, concept)) < len(_bm):
                                    result = _r2
                            if result:
                                st.session_state.episode_plots[ep_num] = result
                            else:
                                fail_count += 1

                            progress_plot.progress(idx / total_plot_eps)
                            
                            # ★ v3.0+ 안전망 — 5회차마다 진행 상황 실시간 표시
                            done_count = len(st.session_state.episode_plots)
                            if done_count > 0 and done_count % 5 == 0:
                                status_plot.info(
                                    f"💾 진행 중: {done_count}회차 완료 — "
                                    f"이 시점에서 작업이 끊겨도 {done_count}회차 데이터는 유지됩니다. "
                                    f"불안하시면 잠시 후 [💾 즉시 백업 JSON] 버튼으로 백업하세요."
                                )

                        final_done = len(st.session_state.episode_plots)
                        if fail_count == 0:
                            status_plot.success(
                                f"✅ 플롯 일괄 생성 완료 — {final_done}/{total_plot_eps}회차"
                            )
                        else:
                            status_plot.warning(
                                f"⚠️ 완료: {final_done}/{total_plot_eps} · 실패: {fail_count}회차 "
                                "(개별 재생성 탭에서 실패한 회차만 다시 시도하세요)"
                            )
                        
                        # ★ v3.0+ 자동 백업 — 일괄 생성 완료 직후 즉시 다운로드 버튼 노출
                        if final_done > 0:
                            st.markdown("---")
                            st.markdown("### 💾 ★ 즉시 백업 권장")
                            st.warning(
                                f"**{final_done}회차 플롯이 생성되었습니다.** "
                                "지금 백업하지 않고 페이지 새로고침/탭 닫기/30분 방치 시 데이터가 사라집니다. "
                                "아래 버튼으로 즉시 백업하세요."
                            )
                            
                            # 프로젝트 전체 백업 JSON 생성
                            try:
                                project_backup = {**build_project_snapshot(),  # v3.9.1 키 목록 통일
                                    "_save_reason": f"플롯 {final_done}회차 일괄 생성 직후 자동 백업"}
                                from datetime import datetime
                                ts = datetime.now().strftime("%Y%m%d_%H%M")
                                title = (st.session_state.concept_card or {}).get("title", "프로젝트")[:20]
                                fname = f"{title}_플롯완료_{final_done}화_{ts}.json"
                                
                                col_bk1, col_bk2 = st.columns([2, 1])
                                with col_bk1:
                                    st.download_button(
                                        f"💾 즉시 백업 JSON ({final_done}회차 플롯 포함)",
                                        data=json.dumps(project_backup, ensure_ascii=False, indent=2),
                                        file_name=fname,
                                        mime="application/json",
                                        key="instant_backup_after_plot",
                                        type="primary",
                                    )
                                with col_bk2:
                                    st.caption(f"파일명: {fname}")
                            except Exception as e:
                                st.error(f"백업 JSON 생성 중 오류: {e}")

                    # ── 플롯 일괄 다운로드 ──
                    if st.session_state.episode_plots:
                        st.divider()
                        st.markdown("**📦 전체 플롯 다운로드**")
                        col_dl_p1, col_dl_p2 = st.columns(2)
                        with col_dl_p1:
                            plots_json = json.dumps(
                                {str(k): v for k, v in sorted(st.session_state.episode_plots.items())},
                                ensure_ascii=False,
                                indent=2,
                            )
                            st.download_button(
                                "⬇️ 전체 플롯 JSON",
                                data=plots_json.encode("utf-8"),
                                file_name=f"{concept.get('title','wn')}_플롯_전체_{datetime.now().strftime('%Y%m%d')}.json",
                                mime="application/json",
                                key="dl_all_plots_json",
                            )
                        with col_dl_p2:
                            # DOCX: 플롯 리스트를 컨셉 카드 기획서에 추가
                            plot_lines = []
                            for ep_num in sorted(st.session_state.episode_plots.keys()):
                                p = st.session_state.episode_plots[ep_num]
                                plot_lines.append(f"EP{ep_num:03d}. {p.get('title', '')}")
                                plot_lines.append(f"  유형: {p.get('title_type', '')}")
                                cliff = p.get("cliffhanger", {})
                                plot_lines.append(f"  클리프행어: [{cliff.get('type','')}] {cliff.get('content','')}")
                                plot_lines.append("")
                            plots_txt = "\n".join(plot_lines)
                            st.download_button(
                                "⬇️ 플롯 요약 TXT",
                                data=plots_txt.encode("utf-8"),
                                file_name=f"{concept.get('title','wn')}_플롯_요약_{datetime.now().strftime('%Y%m%d')}.txt",
                                mime="text/plain",
                                key="dl_all_plots_txt",
                            )

                    # ── 생성된 플롯 리스트 미리보기 ──
                    if st.session_state.episode_plots:
                        st.divider()
                        st.markdown(f"**📋 생성된 플롯 ({len(st.session_state.episode_plots)}/{total_plot_eps}회차)**")
                        for ep_num in sorted(st.session_state.episode_plots.keys()):
                            p = st.session_state.episode_plots[ep_num]
                            title_t = p.get("title_type", "")
                            cliff_t = p.get("cliffhanger", {}).get("type", "")
                            st.markdown(
                                f'<span class="seq">EP{ep_num}</span> '
                                f'**{p.get("title", "")}** '
                                f'<span class="seq">{title_t}</span> '
                                f'[{cliff_t}]',
                                unsafe_allow_html=True,
                            )

                # ── 모드 B: 개별 회차 생성/재생성 ──
                else:
                    _seat_ep_input("plot_ep_num", "_reseat_plot_ep",
                                   min(_next_missing_ep(st.session_state.episode_plots, total_plot_eps),
                                       total_plot_eps))
                    ep_select = st.number_input(
                        "회차 번호",
                        min_value=1,
                        max_value=total_plot_eps,
                        key="plot_ep_num",
                    )

                    exists = ep_select in st.session_state.episode_plots
                    btn_label = (f"🔄 EP{ep_select} 재생성" if exists else f"📋 EP{ep_select} 플롯 설계") + " · API 1회"

                    if st.button(btn_label, type="primary"):
                        target_block = None
                        for block in st.session_state.core_arc:
                            for ep in block.get("episodes", []):
                                if ep.get("ep") == ep_select:
                                    target_block = block
                                    break
                        block_text = json.dumps(target_block, ensure_ascii=False) if target_block else ""
                        plant_rel = get_relevant_plants(st.session_state.plant_map_core, ep_select)
                        prev_sum = get_prev_summary(ep_select)

                        with st.spinner(f"EP{ep_select} 플롯 설계 중..."):
                            raw = call_claude(
                                build_episode_plot_prompt(
                                    block_text, plant_rel, ep_select, prev_sum,
                                    st.session_state.producer_note,
                                    concept_dict=concept,
                                    total_eps=total_plot_eps,
                                    intimacy_schedule=concept.get("intimacy_schedule") or st.session_state.get("intimacy_schedule"),
                                    fact_ledger=format_fact_ledger(st.session_state.get("fact_ledger"), upto_ep=ep_select),  # v3.9.0
                                ),
                                MAX_TOKENS_EPISODE_PLOT,
                            )
                        result = safe_json(raw)
                        # v3.12.0 — 플롯 단계에서 먼저 거름: 키득·공감·뭉클 장면이 비면 1회 다시 설계 (Sonnet · 싼 단계)
                        _bm = _plot_beats_missing(result, ep_select, concept)
                        if result and _bm:
                            _raw2 = call_claude(
                                build_episode_plot_prompt(
                                    block_text, plant_rel, ep_select, prev_sum,
                                    (st.session_state.producer_note or "") + f"\n[플롯 재설계] 직전 설계에 {', '.join(_bm)} 장면이 비어 있었다. "
                                    "씬 안에 구체적으로 넣고 beats 항목에 씬 번호와 장면을 적는다.",
                                    concept_dict=concept,
                                    total_eps=total_plot_eps,
                                    intimacy_schedule=concept.get("intimacy_schedule") or st.session_state.get("intimacy_schedule"),
                                    fact_ledger=format_fact_ledger(st.session_state.get("fact_ledger"), upto_ep=ep_select),
                                ),
                                MAX_TOKENS_EPISODE_PLOT, label=f"EP{ep_select} 플롯 재설계(장면 보강)",
                            )
                            _r2 = safe_json(_raw2) if _raw2 else None
                            if _r2 and len(_plot_beats_missing(_r2, ep_select, concept)) < len(_bm):
                                result = _r2
                        if result:
                            st.session_state.episode_plots[ep_select] = result
                            st.success(f"✅ EP{ep_select} 플롯 완료")
                        else:
                            st.error(f"EP{ep_select} 플롯 생성 실패.")
                            with st.expander(f"🔍 디버깅 — EP{ep_select} 응답 원본"):
                                st.code(raw if raw else "응답 없음", language="json")  # v3.8.0: 전체 표시

                    if ep_select in st.session_state.episode_plots:
                        plot = st.session_state.episode_plots[ep_select]
                        title_type = plot.get("title_type", "")
                        title_badge = f' <span class="seq">{title_type}</span>' if title_type else ""
                        st.markdown(
                            f"### EP{ep_select}. {plot.get('title','')}{title_badge}",
                            unsafe_allow_html=True,
                        )
                        opening = plot.get("opening", {})
                        dev = plot.get("development", {})
                        cliff = plot.get("cliffhanger", {})

                        st.markdown("**도입**")
                        st.markdown(f"- 첫 문장: {opening.get('hook_line','')}")
                        st.markdown(f"- 리캡 방식: {opening.get('recap_method','')}")
                        st.markdown(f"- 독자 질문: {opening.get('question','')}")

                        st.markdown("**전개**")
                        for scene in dev.get("scenes", []):
                            st.markdown(
                                f"  씬 {scene.get('scene_no','')}: "
                                f"{scene.get('location','')} — {scene.get('conflict','')} → "
                                f"{scene.get('outcome','')}"
                            )
                        st.markdown(f"- 감정 곡선: {dev.get('emotion_arc','')}")

                        st.markdown("**클리프행어**")
                        st.markdown(f"- 유형: {cliff.get('type','')}")
                        st.markdown(f"- 내용: {cliff.get('content','')}")

        # ── 2-5 Extension ──
        with sub_tabs_2[4]:
            sub_header("🆙 Extension Arc — 인기 확장 모드")

            if not st.session_state.core_arc:
                st.info("Core Arc를 먼저 생성하세요.")
            else:
                st.markdown("""
                Core Arc가 독자 반응이 좋아 연장이 필요한 경우 사용합니다.
                현재 집필 완료 회차와 확장 모드를 선택하세요.
                """)

                col_e1, col_e2 = st.columns(2)
                with col_e1:
                    current_ep = st.number_input(
                        "현재 집필 완료 회차",
                        min_value=1, max_value=core_eps, value=min(30, core_eps),
                    )
                    ext_mode = st.selectbox(
                        "확장 모드",
                        ["bridge", "late", "season"],
                        format_func=lambda x: {
                            "bridge": "Bridge Extension (중반 30~35화)",
                            "late": "Late Extension (후반 45화)",
                            "season": "Season Break (완결 후 시즌2)",
                        }[x],
                    )
                with col_e2:
                    ext_eps = st.number_input(
                        "Extension 분량",
                        min_value=15, max_value=100, value=50, step=5,
                    )
                    st.session_state.extension_eps = ext_eps
                    st.session_state.extension_mode = ext_mode

                reader_feedback = st.text_area(
                    "독자 반응 데이터 (선택)",
                    value=st.session_state.reader_feedback,
                    height=100,
                    placeholder=(
                        "예시:\n"
                        "- 유료 전환율: 23%\n"
                        "- 인기 캐릭터: 이준호 (전남편1)\n"
                        "- 댓글 반응: 김지훈의 정체가 궁금하다는 의견 많음\n"
                        "- 독자들이 가장 좋아한 장면: EP15 일기장 발견"
                    ),
                )
                st.session_state.reader_feedback = reader_feedback

                if st.button(f"🚀 Extension Arc 생성 · API {max(1, ext_eps // 25)}회", type="primary"):
                    total_ext_chunks = max(1, ext_eps // 25)
                    all_ext_blocks = []
                    prev_summary = ""
                    core_arc_text = json.dumps(st.session_state.core_arc, ensure_ascii=False, indent=2)

                    progress = st.progress(0)
                    status = st.empty()

                    for chunk in range(1, total_ext_chunks + 1):
                        start_ep = core_eps + (chunk - 1) * 25 + 1
                        end_ep = core_eps + min(chunk * 25, ext_eps)
                        status.info(f"🔄 Extension 청크 {chunk}/{total_ext_chunks} (EP{start_ep}~{end_ep})")

                        with st.spinner(f"Extension 청크 {chunk}/{total_ext_chunks} (EP{start_ep}~{end_ep}) 생성 중... (1~2분 소요)"):
                            raw = call_claude(
                                build_extension_arc_prompt(
                                    concept, core_arc_text, current_ep, ext_eps,
                                    mode=ext_mode,
                                    reader_feedback=reader_feedback,
                                    producer_note=st.session_state.producer_note,
                                    chunk=chunk, total_chunks=total_ext_chunks,
                                    prev_summary=prev_summary,
                                ),
                                MAX_TOKENS_ARC,
                            )
                        result = safe_json(raw)
                        if not result:
                            st.error(f"청크 {chunk} 실패.")
                            with st.expander(f"🔍 디버깅 — Extension 청크 {chunk} 응답 원본"):
                                st.code(raw if raw else "응답 없음", language="json")  # v3.8.0: 전체 표시
                            break

                        all_ext_blocks.extend(result.get("blocks", []))
                        prev_summary = result.get("chunk_summary", "")
                        progress.progress(chunk / total_ext_chunks)

                        # Bridge 재설계 정보 표시 (첫 청크에만)
                        if chunk == 1:
                            bridge_eps = result.get("bridge_episodes", [])
                            reused = result.get("reused_plants", [])
                            new_plants = result.get("new_plants", [])
                            new_chars = result.get("new_characters", [])
                            if bridge_eps:
                                st.info(f"🌉 Bridge 회차: {bridge_eps}")
                            if reused:
                                st.info(f"♻️ 재활용 떡밥: {', '.join(reused)}")
                            if new_plants:
                                st.info(f"🌱 신규 떡밥: {', '.join(new_plants)}")
                            if new_chars:
                                names = [c.get('name', '') for c in new_chars]
                                st.info(f"👤 신규 캐릭터: {', '.join(names)}")

                    st.session_state.extension_arc = all_ext_blocks
                    status.success(
                        f"✅ Extension Arc 완성 — {len(all_ext_blocks)}블록, "
                        f"{sum(len(b.get('episodes', [])) for b in all_ext_blocks)}회차"
                    )

                if st.session_state.extension_arc:
                    st.divider()
                    render_arc_blocks(st.session_state.extension_arc, "Extension")


# ══════════════════════════════════════════════════════════════
# STEP 3: WRITING
# ══════════════════════════════════════════════════════════════
with main_tabs[2]:
    section_header("집필", "WRITING")

    concept = st.session_state.concept_card
    if not concept.get("title"):
        st.info("STEP 1 → STEP 2 순서로 먼저 진행하세요.")
    elif not st.session_state.core_arc:
        st.info("STEP 2에서 Core Arc를 먼저 생성하세요.")
    else:
        sub_tabs_3 = st.tabs([
            "3-1 원고 집필",  # v3.8.0: 15금 작품에서도 '19금 집필'로 보이던 라벨
            "3-2 15금 변환",
            "3-3 품질 체크",
            "🔍 3-4 독자 시뮬레이터",
            "3-5 내보내기",
        ])

        # 전체 에피소드 리스트 (Core + Extension)
        all_eps = get_all_episodes(st.session_state.core_arc)
        if st.session_state.extension_arc:
            all_eps += get_all_episodes(st.session_state.extension_arc)
        total_eps = len(all_eps)

        config = concept.get("serial_config", {})
        rating_mode = config.get("rating_mode", "듀얼(19+15)")
        platform = config.get("platform", "카카오페이지")
        target_length = config.get("target_length", 5200)

        # ── 3-1 19금 집필 ──
        with sub_tabs_3[0]:
            sub_header("원고 집필 (Opus)" if is_minor_cast(st.session_state.concept_card)
                       or "19" not in st.session_state.concept_card.get("serial_config", {}).get("rating_mode", "듀얼")
                       else "19금 원고 집필 (Opus)")

            _done_eps = {**(st.session_state.get("episodes_19") or {}),
                         **(st.session_state.get("episodes_15") or {})}
            _seat_ep_input("ep_write_num", "_reseat_write_ep",
                           min(_next_missing_ep(_done_eps, total_eps), total_eps))
            ep_write = st.number_input(
                "집필할 회차",
                min_value=1, max_value=total_eps,
                key="ep_write_num",
            )

            if ep_write not in st.session_state.episode_plots:
                st.warning(f"EP{ep_write} 플롯이 없습니다. STEP 2 → 회차 플롯에서 먼저 설계하세요.")
            else:
                write_rating = "19" if "19" in rating_mode else "15"
                if is_minor_cast(concept):  # v3.7.0 — 미성년 작품은 15금 고정
                    write_rating = "15"

                # ── v3.12.0 이중 검수 설정 + 앞 4화 관문 ──
                _rc1, _rc2 = st.columns([1, 2])
                with _rc1:
                    st.checkbox("🧪 이중 검수 (Fable 1회 · 회차당 약 $0.08)", key="review_on",
                                help="원고를 쓴 호출과 다른 호출이 타겟 독자 입장에서 키득·공감·뭉클·로맨스·속도·"
                                     "클리프행어를 0~10점으로 채점합니다. 합격 판정은 점수 기준으로 엔진이 합니다.")
                with _rc2:
                    st.radio("불합격이면 검수 지적을 넣어 1회 다시 쓰기 (Opus 1회)", ["앞 4화만", "모든 회차", "끔"],
                             key="review_auto", horizontal=True)
                _rr = st.session_state.get("review_reports") or {}
                _front_fail = [k for k in range(1, 5) if not (_rr.get(k) or {}).get("pass")]
                _gate_closed = (ep_write >= 5 and _front_fail and not st.session_state.get("front_gate_override"))
                if ep_write >= 5 and _front_fail:
                    st.warning(f"🚧 앞 4화 관문 — EP{', EP'.join(map(str, _front_fail))}가 이중 검수를 통과하지 못했거나 "
                               "검수 전입니다. 1~4화가 재미없으면 뒤를 써도 소용없으니 먼저 1~4화를 통과시키세요.")
                    st.checkbox("관문을 무시하고 이 회차를 씁니다 (작가 판단)", key="front_gate_override")

                if st.button(f"✍️ EP{ep_write} 집필 시작 ({write_rating}금) · API 3회~ (Opus 본문 + Sonnet 요약·검수)",
                             type="primary", disabled=bool(_gate_closed)):
                    plot_text = json.dumps(st.session_state.episode_plots[ep_write], ensure_ascii=False, indent=2)
                    chars = json.dumps(st.session_state.character_bible or {
                        "protagonist": concept.get("protagonist", {}),
                        "love_interests": concept.get("love_interests", []),
                        "villain": concept.get("villain", {}),
                    }, ensure_ascii=False)

                    prev_3 = get_prev_summary(ep_write, count=3)
                    # 떡밥 맵: Core 또는 Extension 선택
                    pm = st.session_state.plant_map_core
                    if ep_write > config.get("core_eps", 50) and st.session_state.plant_map_extension:
                        pm = st.session_state.plant_map_extension
                    plant_rel = get_relevant_plants(pm, ep_write)

                    # v2.6: 이번 회차 등장 캐릭터의 Profession Pack 블록 생성
                    # 회차 플롯에서 등장 캐릭터 추출
                    ep_chars = set()
                    plot_data = st.session_state.episode_plots.get(ep_write, {})
                    for scene in plot_data.get("development", {}).get("scenes", []):
                        for c in scene.get("characters", []):
                            ep_chars.add(c.strip())
                    # 컨셉 카드 직업 매칭
                    prof_chars_ep = []
                    p = concept.get("protagonist", {}) or {}
                    p_name = p.get("name", "")
                    if p_name and any(p_name in ch for ch in ep_chars):
                        if p.get("profession") or p.get("role"):
                            prof_chars_ep.append({"name": p_name, "profession": p.get("profession") or p.get("role", "")})
                    for li in concept.get("love_interests", []) or []:
                        li_name = li.get("name", "")
                        if li_name and any(li_name in ch for ch in ep_chars):
                            if li.get("profession") or li.get("role"):
                                prof_chars_ep.append({"name": li_name, "profession": li.get("profession") or li.get("role", "")})
                    v = concept.get("villain", {}) or {}
                    v_name = v.get("name", "")
                    if v_name and any(v_name in ch for ch in ep_chars):
                        if v.get("profession") or v.get("role"):
                            prof_chars_ep.append({"name": v_name, "profession": v.get("profession") or v.get("role", "")})
                    prof_blocks_ep = build_multi_profession_block(prof_chars_ep) if prof_chars_ep else ""

                    # v2.6.4: 컨텍스트 인식 묘사 시스템 자동 계산
                    # ① 캐릭터별 첫 등장 회차 매핑 (전체 회차 플롯 스캔)
                    char_first_eps_map = get_character_first_episodes(
                        st.session_state.episode_plots
                    )
                    # ② 이번 회차 씬별 타입 자동 분류 (키워드 휴리스틱)
                    scene_types_list = detect_scene_types(
                        plot_data, ep_number=ep_write
                    )
                    # ③ 이번 회차 등장 캐릭터의 바이블 풀 데이터 추출
                    cb_data = normalize_character_bible(st.session_state.character_bible or {})
                    chars_full_data_ep = []
                    # protagonist
                    p_full = cb_data.get("protagonist", {}) or {}
                    if p_full.get("name") and any(p_full["name"] in ch for ch in ep_chars):
                        chars_full_data_ep.append(p_full)
                    # love_interests
                    for li_full in cb_data.get("love_interests", []) or []:
                        if isinstance(li_full, dict) and li_full.get("name"):
                            if any(li_full["name"] in ch for ch in ep_chars):
                                chars_full_data_ep.append(li_full)
                    # villain
                    v_full = cb_data.get("villain", {}) or {}
                    if v_full.get("name") and any(v_full["name"] in ch for ch in ep_chars):
                        chars_full_data_ep.append(v_full)
                    # supporting
                    for sup_full in cb_data.get("supporting", []) or []:
                        if isinstance(sup_full, dict) and sup_full.get("name"):
                            if any(sup_full["name"] in ch for ch in ep_chars):
                                chars_full_data_ep.append(sup_full)

                    def _mk_write_prompt(_notes=""):
                        return build_episode_write_prompt(
                            episode_plot=plot_text,
                            characters=chars,
                            style_dna=st.session_state.style_dna,
                            genre=concept.get("genre", ""),
                            rating=write_rating,
                            prev_3_episodes=prev_3,
                            plant_map_relevant=plant_rel,
                            formula_tags=concept.get("formula_tags", []),
                            producer_note=st.session_state.producer_note,
                            style_strength=st.session_state.style_strength,
                            target_length=target_length,
                            platform=platform,
                            primary_motif=concept.get("primary_motif", ""),
                            secondary_motif=concept.get("secondary_motif", ""),
                            target_persona=concept.get("target_persona", ""),
                            concept_dict=concept,
                            ep_number=ep_write,
                            total_eps=total_eps,
                            intimacy_schedule=concept.get("intimacy_schedule") or st.session_state.get("intimacy_schedule"),
                            narrative_tone=concept.get("narrative_tone", ""),
                            profession_blocks=prof_blocks_ep,
                            # v2.6.4: 컨텍스트 인식 묘사 시스템
                            characters_full_data=chars_full_data_ep,
                            char_first_eps=char_first_eps_map,
                            scene_types=scene_types_list,
                            # v3.0: Phase B 신규 5종 블록 활성화
                            # (concept_dict / characters_full_data에 v3.0 신규 필드가
                            #  있으면 자동으로 추가 주입됨. 비어있으면 v2.6.4 동작)
                            use_v3_blocks=True,
                            # v3.6.1: 직전 회차 AI 문체 검출 → 이번 회차 경고 (추가 호출 없음)
                            prev_ai_feedback=(
                                build_ai_tell_feedback_block(
                                    detect_ai_tells(st.session_state.episodes_19[ep_write - 1]),
                                    ep_write - 1,
                                )
                                if detect_ai_tells and (ep_write - 1) in st.session_state.episodes_19
                                else ""
                            ),
                            # v3.8.2: 직전 회차 서술 인칭 유지
                            prev_narration_person=detect_narration_person(
                                st.session_state.episodes_19.get(ep_write - 1, "")
                            ),
                            # v3.9.0: 앞 회차 확정 사실 대장
                            fact_ledger=format_fact_ledger(
                                st.session_state.get("fact_ledger"), upto_ep=ep_write
                            ),
                            # v3.10.0: 회차 간 반복 동작·엔딩 모양 (무비용)
                            series_repeat_block=build_series_repeat_block(
                                st.session_state.episodes_19, ep_write,
                                exempt=format_device_keywords(concept),
                            ),
                            review_notes=_notes,  # v3.12.0
                        )

                    def _write_once(_notes="", _tag="본문 집필"):
                        return call_claude_opus(
                            _mk_write_prompt(_notes),
                            MAX_TOKENS_EPISODE,
                            system=build_system_prompt(
                                narrative_tone=concept.get("narrative_tone", ""),
                                for_episode_write=True,
                            ),
                            label=f"EP{ep_write} {_tag}",
                        )

                    with st.spinner(f"EP{ep_write} 집필 중 (Opus)..."):
                        result = _write_once()

                    # ── v3.12.0 이중 검수 — 쓴 호출과 분리된 Sonnet이 독자 입장에서 채점, 불합격이면 1회 다시 쓰기 ──
                    _rev_on = st.session_state.get("review_on", True)
                    _auto = st.session_state.get("review_auto", "앞 4화만")
                    if result and _rev_on:
                        def _review(_txt):
                            _raw = call_claude(
                                build_episode_review_prompt(_txt, ep_write, concept,
                                                            st.session_state.episode_plots.get(ep_write)),
                                MAX_TOKENS_REVIEW, model=REVIEW_MODEL, effort="low", label=f"EP{ep_write} 이중 검수(Fable)",
                            )
                            _rv = safe_json(_raw) if _raw else None
                            _ok, _low = judge_review(_rv, ep_write)
                            return _rv, _ok, _low

                        def _score(_rv):
                            try:
                                return sum(float((_rv or {}).get("scores", {}).get(k, 0)) for k in REVIEW_KEYS)
                            except Exception:
                                return 0

                        _rv1, _ok1, _low1 = _review(result)
                        _final = (result, _rv1, _ok1, _low1)
                        _do_retry = (not _ok1 and _rv1 is not None
                                     and (_auto == "모든 회차" or (_auto == "앞 4화만" and ep_write <= 4)))
                        if _do_retry:
                            st.info(f"🧪 EP{ep_write} 이중 검수 불합격 ({', '.join(_low1)}) — 지적을 넣어 한 번 더 씁니다 (Opus 1회).")
                            _r2 = _write_once(build_review_notes_block(_rv1, _low1), "재집필(검수 지적 반영)")
                            if _r2:
                                _rv2, _ok2, _low2 = _review(_r2)
                                # 점수가 더 높은 원고를 채택, 다른 하나는 초고 보관함에 남김
                                if _ok2 or _score(_rv2) > _score(_rv1):
                                    st.session_state.setdefault("episode_drafts", {})[ep_write] = result
                                    _final = (_r2, _rv2, _ok2, _low2)
                                else:
                                    st.session_state.setdefault("episode_drafts", {})[ep_write] = _r2
                        result = _final[0]
                        st.session_state.setdefault("review_reports", {})[ep_write] = {
                            "review": _final[1], "pass": _final[2], "low": _final[3], "retried": _do_retry,
                        }

                    if result:
                        # v2.6.2: 분량 자동 검증
                        platform_spec = PLATFORM_LENGTH.get(platform, PLATFORM_LENGTH["카카오페이지"])
                        min_required = platform_spec["min"]
                        target_len = platform_spec["target"]
                        result_len = len(result)

                        # ★ v3.0+ 메타라인 인장 자동 삽입
                        result = add_meta_inscription(
                            result, concept, rating="19", platform=platform
                        )

                        st.session_state.episodes_19[ep_write] = result
                        # v3.9.0 — 요약 호출 하나로 요약 + 확정 사실 대장 + 설정 충돌 검사
                        _ledger = st.session_state.get("fact_ledger") or []
                        summary_raw = call_claude(
                            build_episode_summary_prompt(
                                result, ep_write,
                                fact_ledger=format_fact_ledger(_ledger, upto_ep=ep_write),
                                secret_check=build_secret_check_text(concept, ep_write),  # v3.10.0
                                beat_check=needs_beat_check(concept) or ep_write <= 4,  # v3.11.0
                            ),
                            MAX_TOKENS_ANALYSIS,
                            label=f"EP{ep_write} 요약·사실 대장·충돌 검사",
                        )
                        _sum, _facts, _conf = parse_summary_output(summary_raw)
                        st.session_state.episode_summaries[ep_write] = _sum
                        # 같은 회차를 다시 쓰면 그 회차의 사실은 새로 교체
                        st.session_state.fact_ledger = (
                            [x for x in _ledger if int(x.get("ep", 0) or 0) != ep_write]
                            + [{"ep": ep_write, "fact": f} for f in _facts]
                        )
                        st.session_state.setdefault("continuity_reports", {})[ep_write] = _conf
                        st.session_state.setdefault("secret_reports", {})[ep_write] = \
                            parse_secret_violations(summary_raw)  # v3.10.0
                        _beats = parse_beats(summary_raw)  # v3.11.0
                        if _beats is not None:
                            st.session_state.setdefault("beat_reports", {})[ep_write] = _beats
                        
                        # ★ v3.0+ 회차마다 즉시 백업 다운로드 버튼 노출
                        # 회차 집필이 가장 큰 작업이므로 매 회차 백업 권장
                        ep_count = len(st.session_state.episodes_19)
                        with st.container():
                            st.markdown("---")
                            col_bk_msg, col_bk_btn = st.columns([2, 1])
                            with col_bk_msg:
                                if ep_count % 5 == 0:
                                    st.warning(
                                        f"💾 ★ **{ep_count}회차 집필 완료 — 백업 권장 시점** "
                                        f"오른쪽 버튼으로 즉시 백업하세요. 페이지 새로고침/탭 닫기/30분 방치 시 데이터 손실됩니다."
                                    )
                                else:
                                    st.info(
                                        f"💾 현재 {ep_count}회차 집필 완료. "
                                        f"5회차마다 백업 권장. 다음 백업: {((ep_count // 5) + 1) * 5}회차"
                                    )
                            with col_bk_btn:
                                # 즉시 백업 JSON 생성
                                try:
                                    project_backup = {**build_project_snapshot(),  # v3.9.1: 손으로 나열하던 키 목록이 사실 대장·비용 기록을 빠뜨려 백업에서 사라짐
                                        "_save_reason": f"EP{ep_write} 집필 직후 즉시 백업"}
                                    from datetime import datetime
                                    ts = datetime.now().strftime("%Y%m%d_%H%M")
                                    title = (st.session_state.concept_card or {}).get("title", "프로젝트")[:20]
                                    fname = f"{title}_EP{ep_write}완료_{ep_count}화_{ts}.json"
                                    st.download_button(
                                        f"💾 즉시 백업 ({ep_count}화)",
                                        data=json.dumps(project_backup, ensure_ascii=False, indent=2),
                                        file_name=fname,
                                        mime="application/json",
                                        key=f"instant_backup_ep_{ep_write}",
                                        type="primary" if ep_count % 5 == 0 else "secondary",
                                    )
                                except Exception as e:
                                    st.error(f"백업 생성 오류: {e}")
                            st.markdown("---")

                        # ★ v3.0+ 반복·중복 자동 탐지·정리
                        try:
                            from repetition_filter import (
                                detect_repetitions,
                                auto_clean_safe_repetitions,
                                generate_repetition_report,
                            )
                            
                            detection = detect_repetitions(result, exempt=format_device_keywords(concept))  # v3.7.0
                            auto_count = len(detection.get("auto_clean_targets", []))
                            review_count = len(detection.get("review_targets", []))
                            
                            if auto_count > 0:
                                # 자동 정리 가능한 경우
                                with st.container():
                                    st.warning(
                                        f"🔁 **반복 자동 탐지 — 정리 가능 {auto_count}개**, "
                                        f"검토 필요 {review_count}개"
                                    )
                                    
                                    st.caption(
                                        "LLM이 분량 채우려 동일 줄을 반복한 케이스. "
                                        "아래 원고 영역의 '🧹 반복 자동 정리' 버튼으로 정리할 수 있습니다."
                                    )
                            
                            # 검토 리포트 (자동·검토 항목 모두)
                            if auto_count > 0 or review_count > 0:
                                with st.expander(f"🔍 반복 탐지 상세 리포트 ({auto_count + review_count}건)"):
                                    report = generate_repetition_report(detection)
                                    st.markdown(report)
                            elif review_count == 0 and auto_count == 0:
                                st.success("✅ 반복·중복 패턴 없음. 본문 깨끗합니다.")
                        
                        except ImportError:
                            pass  # 모듈 없으면 조용히 패스

                        # 분량 충족 여부 표시
                        if 0 < min_required - result_len <= LENGTH_NEAR_MIN:
                            # v3.9.1: 수십 자 모자란 것은 보완 호출(Opus) 대상이 아님
                            st.info(f"✅ EP{ep_write} 집필 완료 — {result_len:,}자 "
                                    f"(최소 {min_required:,}자에 {min_required - result_len}자 모자람 · "
                                    "보완 없이 진행해도 됩니다. 필요하면 원고 칸에서 한두 문장 보태세요)")
                        elif result_len < min_required:
                            shortage = min_required - result_len
                            st.error(
                                f"⚠️ EP{ep_write} 분량 미달: {result_len:,}자 "
                                f"(목표 {target_len:,}자, 최소 {min_required:,}자, "
                                f"부족 {shortage:,}자)"
                            )
                            st.warning(
                                f"💡 **분량 미달 원인:** LLM이 짧게 종결한 경향. "
                                f"아래 원고 영역의 '분량 보완(장면 추가)' 버튼을 사용하세요."
                            )
                        elif result_len > platform_spec["max"]:
                            st.warning(
                                f"⚠️ EP{ep_write} 분량 초과: {result_len:,}자 "
                                f"(최대 {platform_spec['max']:,}자)"
                            )
                            st.success(f"✅ EP{ep_write} 집필 완료 ({result_len:,}자) — 원고는 이 화면 맨 아래 '원고' 칸에 있습니다.")
                        else:
                            st.success(
                                f"✅ EP{ep_write} 집필 완료 — "
                                f"{result_len:,}자 (목표 {target_len:,}자, 적정 분량)"
                            )

                # ── v3.5.1 분량 보완 (장면 추가 방식) ─────────────────────
                # 이전: 이 버튼이 '집필 시작' 버튼 안쪽에 있어서, 누르면 화면이
                #       다시 그려지며 바깥 조건이 풀려 실행되지 않았음.
                #       또 원고 전체를 통째로 다시 써서 비용이 컸음.
                # 이번: 원고 영역에 항상 표시 · 기존 문단은 한 글자도 바꾸지 않고
                #       모자란 분량만큼 새 장면/문단을 끼워 넣음 · 되돌리기 제공
                if ep_write in st.session_state.episodes_19:
                    _cur = st.session_state.episodes_19[ep_write]
                    _spec = PLATFORM_LENGTH.get(platform, PLATFORM_LENGTH["카카오페이지"])
                    _cur_len = len(_cur)
                    _backups = st.session_state.setdefault("episode_pre_expand", {})
                    if 0 < _spec["min"] - _cur_len <= LENGTH_NEAR_MIN:
                        st.caption(f"📏 EP{ep_write} {_cur_len:,}자 — 최소 분량에 "
                                   f"{_spec['min'] - _cur_len}자 모자라지만 보완 호출 없이 진행해도 됩니다.")
                    elif _cur_len < _spec["min"]:
                        _short = _spec["target"] - _cur_len
                        st.warning(
                            f"⚠️ EP{ep_write} 분량 미달: {_cur_len:,}자 "
                            f"(최소 {_spec['min']:,}자 · 목표 {_spec['target']:,}자)"
                        )
                        if st.button(
                            f"➕ EP{ep_write} 분량 보완 — 약 {_short:,}자 장면 추가 (Opus · API 1회)",
                            key=f"expand_v351_{ep_write}",
                        ):
                            _paras = split_paragraphs(_cur)
                            with st.spinner(f"EP{ep_write} 추가 장면 집필 중 (Opus)..."):
                                _raw = call_claude_opus(
                                    build_episode_expand_prompt(
                                        _paras, shortage=int(_short * 1.3),  # v3.9.1: 모델이 요청량의 6~7할만 채움(실주행 EP8 1,062→702자)
                                        min_len=_spec["min"], target_len=_spec["target"],
                                        style_dna=st.session_state.style_dna,
                                        concept=concept,  # v3.7.0
                                    ),
                                    max_tokens=max(3000, int(_short * 1.6)),
                                    system=build_system_prompt(
                                        narrative_tone=concept.get("narrative_tone", ""),
                                        for_episode_write=True,
                                    ),
                                    label=f"EP{ep_write} 분량 보완",
                                )
                            _ins = safe_json(_raw) if _raw else None
                            _merged, _n = apply_paragraph_insertions(_paras, _ins)
                            if _n > 0:
                                _backups[ep_write] = _cur
                                st.session_state.episodes_19[ep_write] = _merged
                                st.success(
                                    f"✅ EP{ep_write} 장면 {_n}곳 추가: "
                                    f"{_cur_len:,}자 → {len(_merged):,}자 (기존 문단은 그대로)"
                                )
                                st.rerun()
                            else:
                                st.error("❌ 추가할 장면을 받지 못했습니다. 원고는 바뀌지 않았습니다.")
                    # v3.5.1: 반복 자동 정리도 같은 이유(집필 버튼 안쪽 중첩)로 작동하지
                    #         않았으므로 원고 영역으로 이동. API 호출 없음.
                    try:
                        from repetition_filter import detect_repetitions, auto_clean_safe_repetitions
                        _det = detect_repetitions(_cur, exempt=format_device_keywords(concept))
                        _auto_n = len(_det.get("auto_clean_targets", []))
                    except Exception:
                        _auto_n = 0
                    if _auto_n > 0:
                        if st.button(f"🧹 EP{ep_write} 반복 자동 정리 — {_auto_n}곳 (API 호출 없음)",
                                     key=f"clean_rep_v351_{ep_write}"):
                            _cleaned, _log = auto_clean_safe_repetitions(_cur, exempt=format_device_keywords(concept))
                            _backups[ep_write] = _cur
                            st.session_state.episodes_19[ep_write] = _cleaned
                            st.success(
                                f"✅ {_log.get('removed_count', 0)}개 반복 정리 — "
                                f"{len(_cur):,} → {len(_cleaned):,}자"
                            )
                            st.rerun()
                    # ── v3.9.1 사실 대장이 빈 이전 회차 채우기 (v3.9.0 이전에 쓴 회차) ──
                    _led_now = st.session_state.get("fact_ledger") or []
                    _led_eps = {int(x.get("ep", 0) or 0) for x in _led_now}
                    _missing_led = sorted(k for k in st.session_state.episodes_19
                                          if isinstance(k, int) and k < ep_write and k not in _led_eps
                                          and k not in (st.session_state.get("ledger_backfilled") or []))
                    if _missing_led:
                        st.caption(f"📒 EP{', EP'.join(map(str, _missing_led))}는 확정 사실 대장이 비어 있어 "
                                   "설정 충돌 검사의 비교 기준이 약합니다.")
                        if st.button(f"📒 앞 회차 사실 대장 채우기 — {len(_missing_led)}회차 "
                                     f"(Sonnet · API {len(_missing_led)}회 · 원고는 바뀌지 않음)",
                                     key=f"ledger_backfill_{ep_write}"):
                            _bf_failed = False
                            for _k in _missing_led:
                                _raw = call_claude(
                                    build_episode_summary_prompt(
                                        st.session_state.episodes_19[_k], _k,
                                        fact_ledger=format_fact_ledger(
                                            st.session_state.get("fact_ledger") or [], upto_ep=_k),
                                    ),
                                    MAX_TOKENS_ANALYSIS,
                                    label=f"EP{_k} 사실 대장 채우기",
                                )
                                if not _raw:
                                    st.error(f"EP{_k} 사실 대장 채우기 실패 — 다시 눌러 주세요. "
                                             "(앞서 채운 회차는 저장됨)")
                                    _bf_failed = True
                                    break
                                _s2, _f2, _c2 = parse_summary_output(_raw)
                                if not st.session_state.episode_summaries.get(_k) and _s2:
                                    st.session_state.episode_summaries[_k] = _s2
                                st.session_state.fact_ledger = (
                                    [x for x in (st.session_state.get("fact_ledger") or [])
                                     if int(x.get("ep", 0) or 0) != _k]
                                    + [{"ep": _k, "fact": f} for f in _f2]
                                )
                                st.session_state.setdefault("continuity_reports", {})[_k] = _c2
                                # 사실이 하나도 안 나온 회차는 다시 묻지 않도록 기록
                                st.session_state.setdefault("ledger_backfilled", []).append(_k)
                            if not _bf_failed:  # 실패 메시지가 화면에서 사라지지 않게
                                st.rerun()

                    # ── v3.9.0 설정 충돌 검사 결과 (요약 호출에서 함께 나옴 · 추가 비용 없음) ──
                    _conf_list = (st.session_state.get("continuity_reports") or {}).get(ep_write)
                    if _conf_list:
                        with st.expander(f"🧩 설정 충돌 {len(_conf_list)}건 — EP{ep_write} (사실이 서로 맞지 않는 곳)",
                                         expanded=True):
                            st.caption("원고 안, 또는 앞 회차에서 확정된 사실과 맞지 않는 곳입니다. "
                                       "원고는 바뀌지 않았습니다. 아래 원고 칸에서 직접 고치세요.")
                            for _c in _conf_list:
                                st.markdown(f"- {_c}")
                    elif _conf_list is not None:
                        st.caption(f"🧩 EP{ep_write} 설정 충돌 없음 (확정 사실 대장 {len(st.session_state.get('fact_ledger') or [])}건과 대조)")

                    # ── v3.9.0 분량 초과 — 줄이기 제안 (작가가 체크한 문단만 적용) ──
                    if _cur_len > _spec["max"]:
                        _excess = _cur_len - _spec["max"]
                        _trim_store = st.session_state.setdefault("trim_suggestions", {})
                        _tg = _trim_store.get(ep_write)
                        if _tg and _tg.get("base") != _cur:
                            _trim_store.pop(ep_write, None)
                            _tg = None
                        st.warning(f"⚠️ EP{ep_write} 분량 초과: {_cur_len:,}자 (최대 {_spec['max']:,}자 · {_excess:,}자 초과)")
                        if not _tg:
                            if st.button(f"✂️ EP{ep_write} 줄이기 제안 받기 — 약 {_excess:,}자 (Sonnet · API 1회)",
                                         key=f"trim_req_{ep_write}"):
                                _paras_t = split_paragraphs(_cur)
                                with st.spinner("줄이기 제안 받는 중..."):
                                    _raw_t = call_claude(
                                        build_episode_trim_prompt(
                                            _paras_t, _excess, _spec["max"],
                                            style_dna=st.session_state.style_dna,
                                        ),
                                        max_tokens=max(3000, int(_excess * 1.5)),
                                        label=f"EP{ep_write} 줄이기 제안",
                                    )
                                _jt = safe_json(_raw_t) if _raw_t else None
                                _cuts = (_jt or {}).get("cuts", []) if isinstance(_jt, dict) else (_jt or [])
                                _by_idx = {p["idx"]: p for p in _paras_t if p.get("body")}
                                _last = max(_by_idx) if _by_idx else -1
                                _rows_t = []
                                for c in _cuts:
                                    try:
                                        i = int(c.get("idx"))
                                    except (TypeError, ValueError, AttributeError):
                                        continue
                                    if i in _by_idx and i != _last:
                                        _new = str(c.get("new") or "").strip()
                                        if len(_new) < len(_by_idx[i]["text"].strip()):
                                            _rows_t.append({"idx": i, "orig": _by_idx[i]["text"].strip(),
                                                            "new": _new, "why": str(c.get("why") or "")})
                                if _rows_t:
                                    _trim_store[ep_write] = {"base": _cur, "rows": _rows_t}
                                    st.rerun()
                                else:
                                    st.error("❌ 줄이기 제안을 받지 못했습니다. 원고는 바뀌지 않았습니다.")
                        else:
                            st.markdown("**줄이기 제안 — 적용할 문단만 체크하세요**")
                            _sel_t, _saved = [], 0
                            for i, r in enumerate(_tg["rows"]):
                                _gain = len(r["orig"]) - len(r["new"])
                                _lbl = f"[{r['idx']}] {r['orig'][:60]}{'…' if len(r['orig']) > 60 else ''}  →  " + (
                                    r["new"][:60] + ("…" if len(r["new"]) > 60 else "") if r["new"] else "(문단 삭제)"
                                ) + f"   · -{_gain}자"
                                if st.checkbox(_lbl, key=f"trim_{ep_write}_{i}"):
                                    _sel_t.append(r)
                                    _saved += _gain
                            st.caption(f"선택한 문단으로 {_saved:,}자 줄어듭니다 (필요 {_excess:,}자).")
                            c_t1, c_t2 = st.columns(2)
                            with c_t1:
                                if st.button(f"✅ 체크한 {len(_sel_t)}개 적용", key=f"trim_apply_{ep_write}",
                                             disabled=not _sel_t):
                                    _ps = split_paragraphs(_cur)
                                    _map = {r["idx"]: r["new"] for r in _sel_t}
                                    _out = []
                                    for p in _ps:
                                        if p["idx"] in _map and p["text"].strip() == next(
                                                r["orig"] for r in _sel_t if r["idx"] == p["idx"]):
                                            if _map[p["idx"]]:
                                                _out.append(_map[p["idx"]] + p["sep"])
                                            # 삭제: 문단과 뒤 구분자 함께 제거
                                        else:
                                            _out.append(p["text"] + p["sep"])
                                    _backups[ep_write] = _cur
                                    st.session_state.episodes_19[ep_write] = "".join(_out).rstrip() + "\n"
                                    _trim_store.pop(ep_write, None)
                                    st.rerun()
                            with c_t2:
                                if st.button("🗑️ 제안 버리기", key=f"trim_discard_{ep_write}"):
                                    _trim_store.pop(ep_write, None)
                                    st.rerun()

                    # ── v3.7.0 비밀 누설 검사 — 폭로 회차 전 누설 금지 표현 (무비용) ──
                    _leaks = detect_secret_leaks(concept, _cur, ep_write)
                    if _leaks:
                        st.error(
                            f"🔓 EP{ep_write} 비밀 누설 의심 — 폭로 회차 전인데 다른 인물의 대사에 누설 금지 표현이 있습니다: "
                            + ", ".join(f"'{x['phrase']}' {x['count']}줄" for x in _leaks)
                        )
                        for _x in _leaks:
                            for _ln in _x.get("lines", []):
                                st.caption(f"· {_ln}")

                    # ── v3.10.0 비밀 단계 위반 (요약 호출에서 함께 나옴 · 추가 비용 없음) ──
                    _sv = (st.session_state.get("secret_reports") or {}).get(ep_write)
                    _sc_text = build_secret_check_text(concept, ep_write)
                    if _sv is None and _sc_text:
                        # v3.10.0 이전에 쓴 회차 — 비밀 단계 점검만 따로 (원고·요약·대장은 그대로)
                        if st.button(f"🔐 EP{ep_write} 비밀 단계 점검 (Sonnet · API 1회 · 원고는 바뀌지 않음)",
                                     key=f"secret_check_{ep_write}"):
                            _raw_sc = call_claude(
                                build_episode_summary_prompt(_cur, ep_write, secret_check=_sc_text),
                                MAX_TOKENS_ANALYSIS, label=f"EP{ep_write} 비밀 단계 점검",
                            )
                            if _raw_sc:
                                st.session_state.setdefault("secret_reports", {})[ep_write] = \
                                    parse_secret_violations(_raw_sc)
                                st.rerun()
                    elif _sv == [] and _sc_text:
                        st.caption(f"🔐 EP{ep_write} 비밀 단계 위반 없음")
                    if _sv:
                        with st.expander(f"🔐 비밀 단계 위반 {len(_sv)}건 — EP{ep_write} "
                                         "(아직 드러나면 안 되는 것·다음 단계 비트를 앞당긴 곳)", expanded=True):
                            st.caption("STEP 1 시리즈 포맷의 비밀 노출 단계표와 비교한 결과입니다. "
                                       "원고는 바뀌지 않았습니다. 고칠지는 작가가 정합니다.")
                            for _x in _sv:
                                st.markdown(f"- {_x}")

                    # ── v3.12.0 이중 검수 결과 ──
                    _rvr = (st.session_state.get("review_reports") or {}).get(ep_write)
                    if not _rvr:
                        # 이중 검수 전에 쓴 회차 — 검수만 따로 (원고는 바뀌지 않음)
                        if st.button(f"🧪 EP{ep_write} 이중 검수만 받기 (Fable · API 1회 · 원고는 바뀌지 않음)",
                                     key=f"review_only_{ep_write}"):
                            _raw_rv = call_claude(
                                build_episode_review_prompt(_cur, ep_write, concept,
                                                            st.session_state.episode_plots.get(ep_write)),
                                MAX_TOKENS_REVIEW, model=REVIEW_MODEL, effort="low", label=f"EP{ep_write} 이중 검수(Fable)",
                            )
                            _rvx = safe_json(_raw_rv) if _raw_rv else None
                            if _rvx:
                                _okx, _lowx = judge_review(_rvx, ep_write)
                                st.session_state.setdefault("review_reports", {})[ep_write] = {
                                    "review": _rvx, "pass": _okx, "low": _lowx, "retried": False}
                                st.rerun()
                    if _rvr:
                        _rvd = _rvr.get("review") or {}
                        _sc = _rvd.get("scores") or {}
                        _ttl = ("✅ 이중 검수 통과" if _rvr.get("pass")
                                else f"❌ 이중 검수 불합격 — 낮은 항목: {', '.join(_rvr.get('low') or [])}")
                        if _rvr.get("retried"):
                            _ttl += " · 지적 반영해 1회 다시 씀"
                        with st.expander(f"🧪 {_ttl} (EP{ep_write})", expanded=not _rvr.get("pass")):
                            st.markdown(" · ".join(f"**{k}** {_sc.get(k, '-')}" for k in REVIEW_KEYS))
                            _ev = _rvd.get("evidence") or {}
                            for k in REVIEW_KEYS:
                                if _ev.get(k):
                                    st.caption(f"{k}: {_ev[k]}")
                            if _rvd.get("fixes"):
                                st.markdown("**다시 쓸 때 넣을 장면**")
                                for _f in _rvd["fixes"][:5]:
                                    st.markdown(f"- {_f}")
                    _drafts = st.session_state.get("episode_drafts") or {}
                    if ep_write in _drafts:
                        if st.button(f"🔄 EP{ep_write} 다른 초고와 바꾸기 (검수 점수가 낮았던 쪽 · 원고는 보관함과 맞바꿈)",
                                     key=f"swap_draft_{ep_write}"):
                            # 인장은 있으면 갱신·없으면 추가 (add_meta_inscription)
                            _incoming = add_meta_inscription(_drafts[ep_write], concept, rating="19", platform=platform)
                            _drafts[ep_write], st.session_state.episodes_19[ep_write] = \
                                st.session_state.episodes_19[ep_write], _incoming
                            st.rerun()

                    # ── v3.11.0 세 장면 — 키득·공감·뭉클 (요약 호출에서 함께 나옴 · 추가 비용 없음) ──
                    _bt = (st.session_state.get("beat_reports") or {}).get(ep_write)
                    if _bt:
                        _miss = [k for k in ("키득", "공감", "뭉클") if not _bt.get(k)]
                        _lab = (f"🎭 세 장면 — {', '.join(_miss)} 없음" if _miss else "🎭 세 장면 — 키득·공감·뭉클 모두 있음")
                        with st.expander(_lab + f" (EP{ep_write})", expanded=bool(_miss)):
                            st.caption("독자가 웃고(키득), 자기 일처럼 느끼고(공감), 마음이 움직이는(뭉클) 장면입니다. "
                                       "빈 칸은 원고에서 약하거나 없는 쪽입니다." + (" 앞 4화는 셋 다 있어야 합니다." if ep_write <= 4 else ""))
                            for _k in ("키득", "공감", "뭉클"):
                                st.markdown(f"- **{_k}**: {_bt.get(_k) or '— 없음'}")

                    # ── v3.10.0 회차 간 반복 — 앞 회차들에 이미 나온 습관 동작이 이번 회차에도 (무비용) ──
                    _sr = [r for r in detect_series_repeats(st.session_state.episodes_19, ep_write,
                                                 exempt=format_device_keywords(concept))
                           if r["phrase"] in _cur]
                    if _sr:
                        with st.expander(f"🔁 회차 간 반복 {len(_sr)}개 — 앞 회차들에서 이미 여러 번 쓴 동작이 EP{ep_write}에도 있음"):
                            st.caption("회차 하나만 보면 문제없지만, 연재로 이어 읽으면 같은 버릇이 반복돼 보입니다. "
                                       "다음 회차 집필 때는 자동으로 피하도록 지시가 들어갑니다.")
                            for _r in _sr:
                                st.markdown(f"- '{_r['phrase']}' — EP{', EP'.join(map(str, _r['eps']))}에 이어 EP{ep_write}에도")

                    # ── v3.6.1 AI 문체 검사 (A23) — 집필 직후 자동 · 무비용 ──
                    if detect_ai_tells:
                        _ai = detect_ai_tells(_cur)
                        _over = [x for x in _ai["by_pattern"] if x["excess"] > 0]
                        _ai_title = (
                            f"🤖 AI 문체 검사 (A23) — {_ai['score']}점 · "
                            + (f"허용치 초과 {_ai['excess_hits']}곳" if _over else "초과 없음")
                        )
                        with st.expander(_ai_title, expanded=bool(_over)):
                            if not _over:
                                st.success("AI 문체 지문이 허용치 안에 있습니다.")
                            else:
                                st.caption(
                                    "지문만 검사합니다 (대사 제외). 패턴마다 회차당 허용 횟수가 있고, "
                                    "넘긴 만큼 감점됩니다. 이 결과는 다음 회차 집필 프롬프트에 자동으로 들어갑니다."
                                )
                                st.dataframe(
                                    [{"유형": x["label"], "횟수": x["count"], "허용": x["allow"],
                                      "고치는 법": x["fix"]} for x in _over],
                                    hide_index=True,
                                )
                                _sugg_store = st.session_state.setdefault("ai_fix_suggestions", {})
                                _sg = _sugg_store.get(ep_write)
                                if _sg and _sg.get("base") != _cur:
                                    _sugg_store.pop(ep_write, None)
                                    _sg = None
                                _seen, _targets = set(), []
                                for h in _ai["hits"]:
                                    if h["line_no"] in _seen or h["line_no"] < 0:
                                        continue
                                    _seen.add(h["line_no"])
                                    _targets.append(h)
                                _targets = _targets[:25]
                                if not _sg and _targets:
                                    st.caption(
                                        "교정 제안은 검출된 줄만 보내고 줄마다 대안 한 줄만 받습니다. "
                                        "원고는 작가가 체크한 항목만 바뀝니다."
                                    )
                                    if st.button(
                                        f"🎯 AI 문체 교정 제안 받기 — {len(_targets)}줄 (Opus · API 1회)",
                                        key=f"ai_fix_req_{ep_write}",
                                    ):
                                        _lines_all = _cur.split("\n")
                                        def _ctx(i):
                                            prev = next((_lines_all[j] for j in range(i - 1, -1, -1) if _lines_all[j].strip()), "")
                                            nxt = next((_lines_all[j] for j in range(i + 1, len(_lines_all)) if _lines_all[j].strip()), "")
                                            return f"{prev.strip()} / (원문) / {nxt.strip()}"
                                        _items = [{"key": k, "line": h["line"], "label": h["label"],
                                                   "context": _ctx(h["line_no"])}
                                                  for k, h in enumerate(_targets)]
                                        with st.spinner("교정 제안 받는 중 (Opus)..."):
                                            _raw_fix = call_claude_opus(
                                                build_ai_tell_fix_prompt(
                                                    _items, style_dna=st.session_state.style_dna,
                                                    style_strength=st.session_state.style_strength,
                                                ),
                                                max_tokens=max(2000, 120 * len(_items)),
                                                system=build_system_prompt(
                                                    narrative_tone=concept.get("narrative_tone", ""),
                                                    for_episode_write=True,
                                                ),
                                                label=f"EP{ep_write} AI 문체 교정 제안",
                                            )
                                        _fx = safe_json(_raw_fix) if _raw_fix else None
                                        _fx = (_fx or {}).get("fixes", []) if isinstance(_fx, dict) else (_fx or [])
                                        _rows = []
                                        for f in _fx:
                                            try:
                                                k = int(f.get("key"))
                                            except (TypeError, ValueError, AttributeError):
                                                continue
                                            if 0 <= k < len(_targets):
                                                h = _targets[k]
                                                _rows.append({"line_no": h["line_no"], "orig": h["line"],
                                                              "new": str(f.get("new") or "").strip(),
                                                              "why": str(f.get("why") or ""), "label": h["label"]})
                                        if _rows:
                                            _sugg_store[ep_write] = {"base": _cur, "rows": _rows}
                                            st.rerun()
                                        else:
                                            st.error("❌ 교정 제안을 받지 못했습니다. 원고는 바뀌지 않았습니다.")
                                if _sg:
                                    st.markdown("**교정 제안 — 적용할 항목만 체크하세요**")
                                    _all = st.checkbox("모두 선택", key=f"ai_fix_all_{ep_write}")
                                    _chosen = []
                                    for i, r in enumerate(_sg["rows"]):
                                        _new_disp = r["new"] if r["new"] else "(이 줄 삭제)"
                                        if st.checkbox(
                                            f"{r['orig']}  →  {_new_disp}   · {r['label']}",
                                            value=_all, key=f"ai_fix_{ep_write}_{i}",
                                        ):
                                            _chosen.append(r)
                                    c_ap, c_dc = st.columns(2)
                                    with c_ap:
                                        if st.button(f"✅ 체크한 {len(_chosen)}개 적용",
                                                     key=f"ai_fix_apply_{ep_write}",
                                                     disabled=not _chosen):
                                            _ls = _cur.split("\n")
                                            _applied = 0
                                            for r in sorted(_chosen, key=lambda x: -x["line_no"]):
                                                i = r["line_no"]
                                                if 0 <= i < len(_ls) and _ls[i].strip() == r["orig"]:
                                                    if r["new"]:
                                                        _lead = _ls[i][: len(_ls[i]) - len(_ls[i].lstrip())]
                                                        _ls[i] = _lead + r["new"]
                                                    else:
                                                        _ls.pop(i)
                                                        if 0 < i < len(_ls) and not _ls[i - 1].strip() and not _ls[i].strip():
                                                            _ls.pop(i)
                                                    _applied += 1
                                            if _applied:
                                                _backups[ep_write] = _cur
                                                st.session_state.episodes_19[ep_write] = "\n".join(_ls)
                                                _sugg_store.pop(ep_write, None)
                                                st.success(f"✅ {_applied}개 교정 적용")
                                                st.rerun()
                                    with c_dc:
                                        if st.button("🗑️ 제안 버리기", key=f"ai_fix_discard_{ep_write}"):
                                            _sugg_store.pop(ep_write, None)
                                            st.rerun()

                    if ep_write in _backups:
                        if st.button(f"↩️ EP{ep_write} 직전 보완·정리 이전으로 되돌리기",
                                     key=f"expand_undo_{ep_write}"):
                            st.session_state.episodes_19[ep_write] = _backups.pop(ep_write)
                            st.rerun()

                if ep_write in st.session_state.episodes_19:
                    text = st.session_state.episodes_19[ep_write]
                    # 첫 줄에서 제목 추출
                    lines = text.strip().split("\n")
                    # v3.9.1: 첫 줄은 작품 인장(작품명)이라 'EP7. 제목' 줄을 찾아 쓴다
                    title_line = next((l.strip() for l in lines[:8] if l.strip().startswith(f"EP{ep_write}")),
                                      lines[0].strip() if lines else f"EP{ep_write}")

                    # ★ v3.0+ 다운로드 권장 안내 강화
                    st.markdown("---")
                    # v3.8.2 — 15금 집필 작품에서 '19금'으로 표시되던 라벨 정정
                    _rl = "15금" if write_rating == "15" else "19금"
                    st.markdown(
                        f"### 📥 EP{ep_write} {_rl} — 다운로드 권장"
                    )
                    st.caption(
                        "**DOCX(본문 검토용)와 JSON 백업(위 ⬆️ 즉시 백업 버튼)을 함께 받아 두세요.**"
                        + (" 듀얼 트랙이면 STEP 3-2에서 15금 변환 후 15금 DOCX도 받으세요." if _rl == "19금" else "")
                    )
                    
                    col_title, col_dl = st.columns([2, 1])
                    with col_title:
                        st.markdown(
                            f'<span class="rating-badge-{"15" if _rl == "15금" else "19"}">{_rl}</span> '
                            f'**{title_line}** · {len(text):,}자',
                            unsafe_allow_html=True,
                        )
                    with col_dl:
                        # 개별 DOCX 다운로드 — 강조 (★ 작품 인장 + 워드 스타일 적용)
                        plot_data = st.session_state.episode_plots.get(ep_write, {})
                        try:
                            from docx_typeset import build_styled_episode_docx
                            docx_bytes = build_styled_episode_docx(text, f"EP{ep_write}")
                        except ImportError:
                            docx_bytes = build_episode_docx(
                                text, ep_write, concept, plot_data, "19", platform,
                            )
                        st.download_button(
                            f"📄 EP{ep_write} {_rl} DOCX 다운로드",
                            data=docx_bytes,
                            file_name=f"{make_filename_prefix(concept)}_EP{ep_write:03d}_{_rl}_{datetime.now().strftime('%Y%m%d_%H%M')}.docx",
                            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                            key=f"dlx19_{ep_write}",
                            type="primary",
                            use_container_width=True,
                        )
                    # v3.9.1: 이전엔 표시 전용(고쳐도 저장 안 됨)이었고, 보완·줄이기·정리 뒤에도
                    #   옛 원고를 그대로 보여 줬다(입력칸이 첫 값을 기억). → 원고 내용으로 칸을 구분해
                    #   항상 최신 원고를 보여 주고, 작가가 고친 내용은 저장한다.
                    import hashlib as _hl
                    _ta_key = f"ep19_{ep_write}_{_hl.md5(text.encode('utf-8')).hexdigest()[:10]}"

                    def _save_manual_edit(_ep=ep_write, _k=_ta_key, _old=text):
                        _new = st.session_state.get(_k, _old)
                        if _new != _old:
                            st.session_state.setdefault("episode_pre_expand", {})[_ep] = _old
                            st.session_state.episodes_19[_ep] = _new
                            st.session_state["_manual_edit_saved"] = _ep

                    if st.session_state.pop("_manual_edit_saved", None) == ep_write:
                        st.success(f"✏️ EP{ep_write} 직접 고친 원고를 저장했습니다. "
                                   "(위 '되돌리기'로 고치기 전 원고로 돌아갈 수 있습니다)")
                    st.caption("✏️ 이 칸에서 직접 고칠 수 있습니다. 칸 밖을 클릭하면 저장됩니다.")
                    st.text_area("원고", value=text, height=500, key=_ta_key, on_change=_save_manual_edit)

        # ── 3-2 15금 변환 ──
        with sub_tabs_3[1]:
            sub_header("15금 변환")

            if "15" not in rating_mode and "듀얼" not in rating_mode:
                st.info("수위 모드가 '19금만'으로 설정됨.")
            else:
                written = sorted(st.session_state.episodes_19.keys())
                if not written:
                    st.info("STEP 3-1 원고 집필에서 먼저 회차를 집필하세요.")
                else:
                    ep_conv = st.selectbox("변환할 회차", written, key="ep_conv_select")

                    if st.button(f"🔄 EP{ep_conv} → 15금 변환 · API 1회", type="primary"):
                        text_19 = st.session_state.episodes_19[ep_conv]
                        with st.spinner(f"EP{ep_conv} 변환 중..."):
                            result = call_claude(
                                build_rating_convert_prompt(text_19),
                                MAX_TOKENS_EPISODE,
                                label=f"EP{ep_conv} 15금 변환",
                            )
                        if result and len(result.strip()) >= 100:
                            # ★ v3.0+ 메타라인 인장 자동 삽입
                            result = add_meta_inscription(
                                result, concept, rating="15", platform=platform
                            )
                            st.session_state.episodes_15[ep_conv] = result
                            st.success(f"✅ EP{ep_conv} 15금 변환 완료 ({len(result)}자)")
                        else:
                            # ★ silent fail 방지 — 결과 없으면 명확하게 알림
                            st.error(
                                f"❌ EP{ep_conv} 15금 변환 실패. "
                                f"응답 길이: {len(result) if result else 0}자.\n\n"
                                "**해결 방법:**\n"
                                "1. 브라우저 새로고침 후 재시도\n"
                                "2. PC 휴면 모드 해제 (Streamlit 세션 끊김 방지)\n"
                                "3. 잠시 대기 후 재시도 (API rate limit 가능)\n"
                                "4. 19금 본문이 너무 짧거나 비어있는지 확인"
                            )

                    if ep_conv in st.session_state.episodes_19 and ep_conv in st.session_state.episodes_15:
                        # ★ 15금 다운로드 권장 안내
                        text_15 = st.session_state.episodes_15[ep_conv]
                        st.markdown("---")
                        st.markdown(f"### 📥 EP{ep_conv} 15금 — 다운로드 권장")
                        
                        col_15dl_1, col_15dl_2 = st.columns([2, 1])
                        with col_15dl_1:
                            st.caption(
                                f"15금 변환 완료 ({len(text_15):,}자). "
                                "**아래 버튼으로 즉시 DOCX 다운로드**하세요. "
                                "그래야 19금/15금 두 파일이 모두 작가 PC에 보존됩니다."
                            )
                        with col_15dl_2:
                            plot_data_dl = st.session_state.episode_plots.get(ep_conv, {})
                            try:
                                from docx_typeset import build_styled_episode_docx
                                docx_bytes_15_top = build_styled_episode_docx(text_15, f"EP{ep_conv}")
                            except ImportError:
                                docx_bytes_15_top = build_episode_docx(
                                    text_15, ep_conv, concept, plot_data_dl, "15", platform,
                                )
                            st.download_button(
                                f"📄 EP{ep_conv} 15금 DOCX",
                                data=docx_bytes_15_top,
                                file_name=f"{make_filename_prefix(concept)}_EP{ep_conv:03d}_15금_{datetime.now().strftime('%Y%m%d_%H%M')}.docx",
                                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                                key=f"dlx15_top_{ep_conv}",
                                type="primary",
                                use_container_width=True,
                            )
                        st.markdown("---")
                        
                        col19, col15 = st.columns(2)
                        with col19:
                            text_19 = st.session_state.episodes_19[ep_conv]
                            title_19 = text_19.strip().split("\n")[0] if text_19.strip() else ""
                            st.markdown(
                                f'<span class="rating-badge-19">19금 원본</span> {title_19}',
                                unsafe_allow_html=True,
                            )
                            st.text_area("19금", value=text_19,
                                         height=400, key=f"cmp19_{ep_conv}")
                        with col15:
                            text_15 = st.session_state.episodes_15[ep_conv]
                            title_15 = text_15.strip().split("\n")[0] if text_15.strip() else ""
                            col_h1, col_h2 = st.columns([3, 1])
                            with col_h1:
                                st.markdown(
                                    f'<span class="rating-badge-15">15금 변환</span> {title_15}',
                                    unsafe_allow_html=True,
                                )
                            with col_h2:
                                plot_data = st.session_state.episode_plots.get(ep_conv, {})
                                try:
                                    from docx_typeset import build_styled_episode_docx
                                    docx_bytes_15 = build_styled_episode_docx(text_15, f"EP{ep_conv}")
                                except ImportError:
                                    docx_bytes_15 = build_episode_docx(
                                        text_15, ep_conv, concept, plot_data, "15", platform,
                                    )
                                st.download_button(
                                    "📄 DOCX",
                                    data=docx_bytes_15,
                                    file_name=f"{make_filename_prefix(concept)}_EP{ep_conv:03d}_15금_{datetime.now().strftime('%Y%m%d_%H%M')}.docx",
                                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                                    key=f"dlx15_{ep_conv}",
                                )
                            st.text_area("15금", value=text_15,
                                         height=400, key=f"cmp15_{ep_conv}")

        # ── 3-3 품질 체크 ──
        with sub_tabs_3[2]:
            sub_header("품질 체크")

            all_written = sorted(set(list(st.session_state.episodes_19.keys()) +
                                     list(st.session_state.episodes_15.keys())))
            if not all_written:
                st.info("집필된 회차가 없습니다.")
            else:
                ep_check = st.selectbox("검사할 회차", all_written, key="ep_check_sel")
                check_rating = st.radio("검사 대상", ["19금", "15금"], horizontal=True, key="check_rt")

                if st.button(f"🔍 EP{ep_check} 품질 검사 · API 1회", type="primary"):
                    text = (st.session_state.episodes_19.get(ep_check, "") if check_rating == "19금"
                            else st.session_state.episodes_15.get(ep_check, ""))
                    if not text:
                        st.warning(f"EP{ep_check} {check_rating} 원고 없음.")
                    else:
                        chars = json.dumps(st.session_state.character_bible or {}, ensure_ascii=False)
                        plant_text = json.dumps(st.session_state.plant_map_core, ensure_ascii=False)
                        prev_sum = get_prev_summary(ep_check)
                        rating_num = "19" if check_rating == "19금" else "15"

                        with st.spinner("품질 검사 중..."):
                            raw = call_claude(
                                build_quality_check_prompt(
                                    text, ep_check, chars, plant_text, prev_sum, rating_num,
                                ),
                                MAX_TOKENS_ANALYSIS,
                            )
                        result = safe_json(raw)
                        if result:
                            score = result.get("overall_score", 0)
                            color = "🟢" if score >= 80 else "🟡" if score >= 60 else "🔴"
                            st.markdown(f"### {color} 종합 점수: {score}/100")

                            violations = result.get("ai_antipattern_violations", [])
                            if violations:
                                st.markdown("**AI Anti-Pattern 위반:**")
                                for v in violations:
                                    st.markdown(f"- {v.get('rule','')}: {v.get('suggestion','')}")
                            else:
                                st.markdown("✅ AI Anti-Pattern 위반 없음")

                            improvements = result.get("top_3_improvements", [])
                            if improvements:
                                st.markdown("**Top 3 개선:**")
                                for i, imp in enumerate(improvements, 1):
                                    st.markdown(f"{i}. {imp}")

                # ─── v3.0 Phase C — 자가 검수 (5축 + 재료 활용) ──────
                if _V3_VALIDATOR_AVAILABLE:
                    st.divider()
                    st.markdown("### ⚙️ v3.0 자가 검수 — 재료 활용 + 5축 종합")
                    st.caption(
                        "기획에서 정한 v3.0 재료(포뮬러·모티프·9종 인물 역할·마음 흐름·시장 트리거)가 "
                        "본문에 실제로 작동했는지 검수합니다. "
                        "기존 품질 검사가 '본문 품질'을 본다면, 자가 검수는 'v3.0 사양 충족도'를 봅니다."
                    )

                    # 검수 모드 설정
                    col_m1, col_m2 = st.columns([3, 2])
                    with col_m1:
                        mode_options = list(VALIDATION_MODES.keys())
                        mode_labels = {
                            k: f"{v['name']}" for k, v in VALIDATION_MODES.items()
                        }
                        cur_mode = st.session_state.get("validation_mode", "auto_until_25")
                        cur_idx = mode_options.index(cur_mode) if cur_mode in mode_options else 0
                        
                        new_mode = st.selectbox(
                            "🎚️ 검수 모드",
                            mode_options,
                            format_func=lambda k: mode_labels.get(k, k),
                            index=cur_idx,
                            key="v3_validation_mode_sel",
                            help="회차 진행에 따라 자가 검수를 자동/수동 어떻게 실행할지",
                        )
                        if new_mode != cur_mode:
                            st.session_state.validation_mode = new_mode
                            st.rerun()
                        
                        # 모드 설명
                        st.caption(VALIDATION_MODES[new_mode]["description"])
                    
                    with col_m2:
                        # 전환점 회차 표시
                        concept = st.session_state.concept_card or {}
                        total_eps_for_t = (
                            concept.get("serial_config", {}).get("core_eps", 0)
                            + concept.get("serial_config", {}).get("max_extension", 0)
                            or 42
                        )
                        try:
                            transitions = detect_transition_episodes(concept, total_eps_for_t)
                        except Exception:
                            transitions = []
                        if transitions:
                            st.markdown(f"**🔀 전환점 회차** (총 {total_eps_for_t}회 기준)")
                            st.markdown(", ".join([f"EP{t}" for t in transitions]))
                        else:
                            st.caption("전환점 정보 없음 (콘셉트 카드 확인)")
                    
                    # 현재 회차 검수 모드 안내
                    decision = get_validation_mode_for_episode(
                        ep_check, new_mode, concept, total_eps_for_t
                    )
                    auto_emoji = "🤖" if decision["should_run_auto"] else "👤"
                    st.info(f"{auto_emoji} **EP{ep_check}**: {decision['reason']}")
                    
                    # 자가 검수 실행 버튼
                    if st.button(
                        f"⚙️ EP{ep_check} 자가 검수 실행 (5축 종합) · API 호출 없음",
                        type="primary",
                        key="run_v3_validation_btn",
                    ):
                        text = (
                            st.session_state.episodes_19.get(ep_check, "") if check_rating == "19금"
                            else st.session_state.episodes_15.get(ep_check, "")
                        )
                        if not text:
                            st.warning(f"EP{ep_check} {check_rating} 원고 없음.")
                        else:
                            chars_data = st.session_state.character_bible or {}
                            # ★ v3.0+ PLANT_USAGE 검수용 떡밥 맵
                            plant_map_for_val = st.session_state.plant_map_core or None
                            # ★ v3.3+ ADULT_CONTENT_FIDELITY 검수용
                            intimacy_for_val = st.session_state.get("intimacy_schedule", []) or concept.get("intimacy_schedule", [])
                            rating_mode_for_val = concept.get("serial_config", {}).get("rating_mode", "")
                            # 19금 트랙 검수 시에만 ADULT_CONTENT_FIDELITY 측정 의미
                            # (15금 트랙은 가중치 0으로 자동 처리)
                            
                            # 1차: 패턴 매칭 검수 (빠름·무비용)
                            with st.spinner(f"1차 패턴 매칭 검수 중... (13축 v3.6.1 — 19금 충실도 + A22 + A23 AI 문체 포함, {check_rating} 트랙)"):
                                rule_result = compute_episode_validation_score(
                                    concept=concept,
                                    character_bible=chars_data,
                                    written_text=text,
                                    ep_number=ep_check,
                                    total_eps=total_eps_for_t,
                                    plant_map=plant_map_for_val,
                                    intimacy_schedule=intimacy_for_val,        # ★ v3.3
                                    rating_mode=rating_mode_for_val if check_rating == "19금" else "15금만",  # ★ v3.3 트랙별 분기
                                )
                            
                            # 결과 저장
                            if "validation_results" not in st.session_state:
                                st.session_state.validation_results = {}
                            st.session_state.validation_results[ep_check] = rule_result
                            
                            # 가시화 리포트
                            report_md = generate_material_usage_report(rule_result, ep_check)
                            st.markdown(report_md)
                            
                            # 등급별 후속 안내
                            grade = rule_result.get("grade", "?")
                            if grade == "REDO":
                                st.error(
                                    "🔴 재집필이 권장되는 회차입니다. "
                                    "위 핵심 누락 항목을 본문에 반영해 EP를 다시 집필하시거나, "
                                    "Sonnet 깊이 검수 후 핀포인트 재집필을 진행하세요."
                                )
                            elif grade == "WARN":
                                st.warning(
                                    "🟡 보강이 권장되는 회차입니다. "
                                    "약축 항목을 다음 회차에 보충하거나, 본 회차 일부만 수정하세요."
                                )
                            else:
                                st.success("🟢 자가 검수 통과 — v3.0 사양 충족됨.")
                    
                    # 25화 모니터링 알림
                    has_25 = sum(
                        1 for ep in (
                            list(st.session_state.episodes_19.keys()) +
                            list(st.session_state.episodes_15.keys())
                        ) if ep <= 25
                    )
                    val_count = len(st.session_state.get("validation_results", {}))
                    if (
                        new_mode == "auto_until_25"
                        and val_count >= 25
                        and not st.session_state.get("post_25_decided", False)
                    ):
                        st.divider()
                        st.markdown("### 📊 25화 누적 모니터링 — 26화 이후 모드 결정")
                        st.caption("1~25화 자동 검수 결과를 종합한 누적 대시보드입니다. 26화 이후 검수 모드를 결정하세요.")
                        
                        # 누적 요약
                        history = [
                            {"ep": ep, "result": res}
                            for ep, res in st.session_state.validation_results.items()
                            if ep <= 25
                        ]
                        summary = summarize_cumulative_25(history, total_eps=total_eps_for_t)
                        
                        col_d1, col_d2, col_d3 = st.columns(3)
                        with col_d1:
                            st.metric("누적 평균", f"{summary['avg_overall']}/100")
                        with col_d2:
                            st.metric("검수 완료", f"{summary['n_episodes']}/25")
                        with col_d3:
                            weakest = summary.get("weakest_episodes", [])
                            if weakest:
                                w = weakest[0]
                                st.metric("최저 회차", f"EP{w['ep']} ({w['overall']})")
                        
                        # 5축 평균
                        st.markdown("**13축 누적 평균** (v3.6.1)")
                        axis_labels = {
                            "MATERIAL_USAGE": "재료 활용",
                            "CHARACTER_CONSISTENCY": "캐릭터 차별화",
                            "CLIFFHANGER_STRENGTH": "클리프행어",
                            "MISE_EN_SCENE": "묘사·장면",
                            "MARKET_VIABILITY": "시장 트리거",
                            "PLANT_USAGE": "떡밥 활용",
                            "DIALOGUE_RATIO": "대사 비율",
                            "NAMING_DISCIPLINE": "호명·정체성 절제 (A15·A16)",
                            "PROSE_HYGIENE": "지문 위생 (A1·반복)",
                            "LENGTH_DISCIPLINE": "분량 규율",
                            "ADULT_CONTENT_FIDELITY": "19금 콘텐츠 충실도",
                            "NUMERIC_PRECISION": "수치 정밀 표현 절제 (A22)",
                            "AI_TELLS": "AI 문체 지문 (A23)",
                        }
                        for ax, score in summary.get("axis_avgs", {}).items():
                            label = axis_labels.get(ax, ax)
                            emoji = "🟢" if score >= 75 else "🟡" if score >= 65 else "🔴"
                            st.markdown(f"- {emoji} **{label}**: {score}/100")
                        
                        # 위험 회차 + 빈번 누락
                        col_w1, col_w2 = st.columns(2)
                        with col_w1:
                            st.markdown("**⚠️ 위험 회차 Top 3**")
                            for w in summary.get("weakest_episodes", [])[:3]:
                                st.markdown(f"- EP{w['ep']} ({w['overall']}/100, {w['grade']})")
                        with col_w2:
                            st.markdown("**❌ 빈번 누락 패턴**")
                            for fm in summary.get("frequent_missing", [])[:5]:
                                st.markdown(f"- {fm['key']} ({fm['count']}회)")
                        
                        # 권장 모드
                        st.info(summary.get("recommendation", ""))
                        
                        # 작가 결정 버튼
                        st.markdown("**26화 이후 검수 모드 결정**")
                        col_b1, col_b2, col_b3 = st.columns(3)
                        with col_b1:
                            if st.button("🤖 전환점 자동 (권장)", key="post25_transition"):
                                st.session_state.validation_mode = "transition_only"
                                st.session_state.post_25_decided = True
                                st.success("✅ 26화 이후: 전환점 회차만 자동 검수")
                                st.rerun()
                        with col_b2:
                            if st.button("🤖 전체 자동", key="post25_all_auto"):
                                st.session_state.validation_mode = "all_auto"
                                st.session_state.post_25_decided = True
                                st.success("✅ 26화 이후: 모든 회차 자동 검수")
                                st.rerun()
                        with col_b3:
                            if st.button("👤 수동만", key="post25_manual"):
                                st.session_state.validation_mode = "all_manual"
                                st.session_state.post_25_decided = True
                                st.success("✅ 26화 이후: 수동 검수만")
                                st.rerun()

        # ── 3-4 독자 시뮬레이터 ──
        with sub_tabs_3[3]:
            sub_header("독자 시뮬레이터 — 몰입 경험 피드백")
            st.caption(
                "독자 몰입(Flow) 이론 기반. "
                "회차 원고를 실제 독자 페르소나 관점에서 읽고 몰입 진입/이탈/결제 의사를 시뮬레이션."
            )

            sim_written = sorted(set(
                list(st.session_state.episodes_19.keys()) +
                list(st.session_state.episodes_15.keys())
            ))
            if not sim_written:
                st.info("집필된 회차가 없습니다. STEP 3-1에서 먼저 집필하세요.")
            else:
                col_sim1, col_sim2 = st.columns([1, 1])
                with col_sim1:
                    sim_ep = st.selectbox(
                        "시뮬레이션할 회차",
                        sim_written,
                        key="sim_ep_select",
                    )
                with col_sim2:
                    sim_rating = st.radio(
                        "버전",
                        ["19금", "15금"],
                        horizontal=True,
                        key="sim_rating_select",
                    )

                # 타겟 페르소나 선택 (컨셉 카드 기본값 + 수동 추가 선택 가능)
                concept_persona = concept.get("target_persona", "")
                st.markdown("**시뮬레이션할 독자 페르소나 (복수 선택 가능)**")
                # concept_persona가 READER_PERSONAS 키와 정확히 일치할 때만 기본값으로 사용
                default_personas = (
                    [concept_persona]
                    if concept_persona in READER_PERSONAS
                    else []
                )
                sim_personas = st.multiselect(
                    "독자층",
                    list(READER_PERSONAS.keys()),
                    default=default_personas,
                    help="여러 페르소나를 선택하면 각각의 관점에서 피드백을 받습니다",
                    key="sim_personas_select",
                )

                if st.button(
                    f"🔍 EP{sim_ep} ({sim_rating}) 독자 시뮬레이션 실행 · API {len(sim_personas)}회",
                    type="primary",
                    key="run_sim_btn",
                    disabled=not sim_personas,
                ):
                    text = (
                        st.session_state.episodes_19.get(sim_ep, "")
                        if sim_rating == "19금"
                        else st.session_state.episodes_15.get(sim_ep, "")
                    )
                    if not text:
                        st.error(f"EP{sim_ep} {sim_rating} 원고가 없습니다.")
                    else:
                        results_by_persona = {}
                        for pers in sim_personas:
                            with st.spinner(f"'{pers}' 독자 시뮬레이션 중..."):
                                raw = call_claude(
                                    build_reader_simulation_prompt(
                                        text, pers, genre=concept.get("genre", "")
                                    ),
                                    MAX_TOKENS_ANALYSIS,
                                )
                            result = safe_json(raw)
                            if result:
                                results_by_persona[pers] = result
                            else:
                                results_by_persona[pers] = {"_error": True, "_raw": raw}

                        st.session_state["last_sim_results"] = {
                            "ep": sim_ep,
                            "rating": sim_rating,
                            "results": results_by_persona,
                        }

                # 결과 표시
                last_sim = st.session_state.get("last_sim_results", {})
                if last_sim and last_sim.get("ep") == sim_ep and last_sim.get("rating") == sim_rating:
                    st.divider()
                    for pers, result in last_sim.get("results", {}).items():
                        st.markdown(f"### 🎯 {pers}")

                        if result.get("_error"):
                            st.error(f"{pers} 시뮬레이션 파싱 실패.")
                            with st.expander("디버깅 — 원본 응답"):
                                st.code(result.get("_raw", "")[:2000], language="json")
                            continue

                        # 총평
                        score = result.get("flow_score", 0)
                        color = "🟢" if score >= 8 else "🟡" if score >= 5 else "🔴"
                        verdict = result.get("honest_verdict", "")
                        st.markdown(f"{color} **몰입 점수: {score}/10** · _{verdict}_")

                        # 몰입 진입
                        flow_entry = result.get("flow_entry", {})
                        entry_icon = "✅" if flow_entry.get("success") else "❌"
                        st.markdown(
                            f"**{entry_icon} 몰입 진입:** "
                            f"{flow_entry.get('entry_point', '')} "
                            f"(명확도 {flow_entry.get('clarity_score', 0)}/10)"
                        )

                        # 동일시
                        ident = result.get("identification", {})
                        ident_icon = "✅" if ident.get("works") else "❌"
                        st.markdown(f"**{ident_icon} 동일시 작동:** {ident.get('evidence', '')}")

                        # 결제 의사
                        payment = result.get("payment_intent", {})
                        pay_icon = "💰" if payment.get("next_episode") else "🚫"
                        st.markdown(
                            f"**{pay_icon} 다음 회차 결제 의사:** "
                            f"{'Y' if payment.get('next_episode') else 'N'} — "
                            f"{payment.get('reason', '')}"
                        )

                        # 이탈 지점
                        dropouts = result.get("dropout_points", [])
                        if dropouts:
                            with st.expander(f"⚠️ 이탈 가능 지점 ({len(dropouts)}곳)"):
                                for d in dropouts:
                                    st.markdown(f"- **{d.get('location', '')}:** {d.get('reason', '')}")

                        # 댓글 유발 포인트
                        comments = result.get("comment_worthy", [])
                        if comments:
                            with st.expander(f"💬 댓글 유발 포인트 ({len(comments)}개)"):
                                for c in comments:
                                    st.markdown(f"- {c}")

                        st.divider()

        # ── 3-5 내보내기 ──
        with sub_tabs_3[4]:
            sub_header("내보내기")

            eps_19 = st.session_state.episodes_19
            eps_15 = st.session_state.episodes_15
            plots = st.session_state.episode_plots

            if not eps_19 and not eps_15:
                st.info("집필된 회차가 없습니다.")
            else:
                st.markdown(f"**19금:** {len(eps_19)}회차 · **15금:** {len(eps_15)}회차 · **플랫폼:** {platform}")

                # ── 3가지 다운로드 옵션 ──
                col_dl1, col_dl2, col_dl3 = st.columns(3)

                # v2.6.1: 프로젝트 스냅샷 (모든 탭에서 공유)
                snapshot = build_project_snapshot()
                snapshot_json = json.dumps(snapshot, ensure_ascii=False, indent=2)
                date_tag = datetime.now().strftime('%Y%m%d')

                # 1. 기획서 DOCX + JSON
                with col_dl1:
                    st.markdown("**📘 기획서 DOCX**")
                    st.caption("투자/피칭용 · 컨셉+캐릭터+아크+떡밥")
                    proposal_bytes = build_proposal_docx(
                        concept,
                        character_bible=st.session_state.character_bible,
                        core_arc=st.session_state.core_arc,
                        plant_map=st.session_state.plant_map_core,
                    )
                    title = concept.get("title", "webnovel")
                    st.download_button(
                        "⬇️ 기획서 DOCX",
                        data=proposal_bytes,
                        file_name=f"{title}_기획서_{date_tag}.docx",
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                        key="dl_proposal",
                        use_container_width=True,
                    )
                    st.download_button(
                        "💾 프로젝트 JSON",
                        data=snapshot_json.encode("utf-8"),
                        file_name=f"{title}_project_{date_tag}.json",
                        mime="application/json",
                        key="dl_json_col1",
                        use_container_width=True,
                        help="엔진 재접속 시 이 JSON을 업로드하면 모든 작업 복원",
                    )

                # 2. 시즌 전체 DOCX + JSON (19금/15금 각각)
                with col_dl2:
                    st.markdown("**📚 시즌 전체 DOCX**")
                    st.caption("회차 통합 · 커버+목차+본문")
                    
                    # ★ v3.0+ 회차별 분량 검증 — 통합본 생성 전 사전 점검
                    short_eps_19 = [
                        ep for ep in eps_19 
                        if isinstance(eps_19[ep], str) and len(eps_19[ep]) < 4000
                    ]
                    short_eps_15 = [
                        ep for ep in eps_15
                        if isinstance(eps_15[ep], str) and len(eps_15[ep]) < 4000
                    ]
                    
                    if short_eps_19 or short_eps_15:
                        st.warning(
                            f"⚠️ **분량 미달 회차 감지** — 통합본 생성 전 검토 권장\n\n"
                            + (f"- 19금: EP{short_eps_19}\n" if short_eps_19 else "")
                            + (f"- 15금: EP{short_eps_15}\n" if short_eps_15 else "")
                            + "\n4,000자 미만은 정상 회차의 절반 이하입니다. "
                            "STEP 3-1로 돌아가 재집필하세요."
                        )
                    
                    if eps_19:
                        try:
                            from docx_typeset import build_safe_season_docx
                            season_19_bytes = build_safe_season_docx(
                                eps_19, concept, "19", platform,
                            )
                        except Exception as e:
                            # 폴백: 기존 빌더
                            st.caption(f"⚠️ 안전 빌더 실패, 기본 빌더 사용: {e}")
                            season_19_bytes = build_season_docx(eps_19, concept, "19", platform)
                        st.download_button(
                            f"⬇️ 19금 시즌 전체 ({len(eps_19)}화) DOCX",
                            data=season_19_bytes,
                            file_name=f"{title}_시즌1_19금_{date_tag}.docx",
                            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                            key="dl_season_19",
                            use_container_width=True,
                        )
                    if eps_15:
                        try:
                            from docx_typeset import build_safe_season_docx
                            season_15_bytes = build_safe_season_docx(
                                eps_15, concept, "15", platform,
                            )
                        except Exception as e:
                            st.caption(f"⚠️ 안전 빌더 실패, 기본 빌더 사용: {e}")
                            season_15_bytes = build_season_docx(eps_15, concept, "15", platform)
                        st.download_button(
                            f"⬇️ 15금 시즌 전체 ({len(eps_15)}화) DOCX",
                            data=season_15_bytes,
                            file_name=f"{title}_시즌1_15금_{date_tag}.docx",
                            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                            key="dl_season_15",
                            use_container_width=True,
                        )
                    # 시즌 DOCX와 짝을 이루는 JSON
                    st.download_button(
                        "💾 프로젝트 JSON",
                        data=snapshot_json.encode("utf-8"),
                        file_name=f"{title}_project_{date_tag}.json",
                        mime="application/json",
                        key="dl_json_col2",
                        use_container_width=True,
                        help="엔진 재접속 시 이 JSON을 업로드하면 모든 작업 복원",
                    )

                # 3. 전체 ZIP + JSON
                with col_dl3:
                    st.markdown("**📦 전체 ZIP**")
                    st.caption("모든 회차 TXT+DOCX+프로젝트 JSON")
                    if st.button("🗂️ ZIP 생성", type="primary", key="make_zip", use_container_width=True):
                        buf = io.BytesIO()
                        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
                            # v2.6.1: 프로젝트 JSON을 ZIP 루트에 포함 (재접속용)
                            zf.writestr(
                                f"{title}_project_{date_tag}.json",
                                snapshot_json,
                            )
                            # 19금 TXT + DOCX
                            for ep_num in sorted(eps_19.keys()):
                                text = eps_19[ep_num]
                                zf.writestr(f"19금/TXT/EP{ep_num:03d}.txt", text)
                                plot_data = plots.get(ep_num, {})
                                ep_docx = build_episode_docx(
                                    text, ep_num, concept, plot_data, "19", platform,
                                )
                                zf.writestr(f"19금/DOCX/EP{ep_num:03d}.docx", ep_docx)
                            # 15금 TXT + DOCX
                            for ep_num in sorted(eps_15.keys()):
                                text = eps_15[ep_num]
                                zf.writestr(f"15금/TXT/EP{ep_num:03d}.txt", text)
                                plot_data = plots.get(ep_num, {})
                                ep_docx = build_episode_docx(
                                    text, ep_num, concept, plot_data, "15", platform,
                                )
                                zf.writestr(f"15금/DOCX/EP{ep_num:03d}.docx", ep_docx)

                            # 기획서 DOCX
                            zf.writestr(
                                f"{title}_기획서.docx",
                                build_proposal_docx(
                                    concept,
                                    character_bible=st.session_state.character_bible,
                                    core_arc=st.session_state.core_arc,
                                    plant_map=st.session_state.plant_map_core,
                                ),
                            )

                            # 시즌 전체 DOCX
                            if eps_19:
                                zf.writestr(
                                    f"{title}_시즌1_19금_전체.docx",
                                    build_season_docx(eps_19, concept, "19", platform),
                                )
                            if eps_15:
                                zf.writestr(
                                    f"{title}_시즌1_15금_전체.docx",
                                    build_season_docx(eps_15, concept, "15", platform),
                                )

                            # 메타데이터 JSON
                            zf.writestr("metadata/concept_card.json",
                                        json.dumps(concept, ensure_ascii=False, indent=2))
                            if st.session_state.core_arc:
                                zf.writestr("metadata/core_arc.json",
                                            json.dumps(st.session_state.core_arc, ensure_ascii=False, indent=2))
                            if st.session_state.extension_arc:
                                zf.writestr("metadata/extension_arc.json",
                                            json.dumps(st.session_state.extension_arc, ensure_ascii=False, indent=2))
                            if st.session_state.plant_map_core:
                                zf.writestr("metadata/plant_map_core.json",
                                            json.dumps(st.session_state.plant_map_core, ensure_ascii=False, indent=2))
                            if st.session_state.character_bible:
                                zf.writestr("metadata/character_bible.json",
                                            json.dumps(st.session_state.character_bible, ensure_ascii=False, indent=2))
                            if plots:
                                zf.writestr("metadata/episode_plots.json",
                                            json.dumps({str(k): v for k, v in plots.items()},
                                                       ensure_ascii=False, indent=2))

                        st.download_button(
                            f"⬇️ 전체 ZIP 다운로드",
                            data=buf.getvalue(),
                            file_name=f"{title}_{date_tag}.zip",
                            mime="application/zip",
                            key="dl_zip",
                            use_container_width=True,
                        )
                    # ZIP 컬럼에도 JSON 단독 다운로드 제공
                    st.download_button(
                        "💾 프로젝트 JSON",
                        data=snapshot_json.encode("utf-8"),
                        file_name=f"{title}_project_{date_tag}.json",
                        mime="application/json",
                        key="dl_json_col3",
                        use_container_width=True,
                        help="엔진 재접속 시 이 JSON을 업로드하면 모든 작업 복원",
                    )

                # ── ★ v3.0+ 시즌 종합 검증 보고서 ─────────────────
                st.divider()
                sub_header("🎯 시즌 종합 검증 — 일괄 퍼블리싱 점검")
                
                n_eps_19 = len([k for k, v in eps_19.items() if v])
                n_eps_15 = len([k for k, v in eps_15.items() if v])
                
                if n_eps_19 < 5:
                    st.caption(
                        "5화 이상 집필 후 활성화됩니다. "
                        "현재 19금 " + str(n_eps_19) + "화 / 15금 " + str(n_eps_15) + "화."
                    )
                else:
                    st.caption(
                        f"네이버 시리즈·카카오페이지 등 **일괄 공개 플랫폼 입점 전 점검** 도구. "
                        f"독자가 5~10화를 연달아 읽을 때 체감될 반복·균형·피로 패턴을 진단해 "
                        f"약 4-5쪽 보고서로 출력. 출판사·플랫폼 미팅 시 부가 자료로도 활용 가능."
                    )
                    
                    col_rpt1, col_rpt2 = st.columns([1, 2])
                    with col_rpt1:
                        if st.button(
                            "🎯 종합 검증 실행",
                            type="primary",
                            key="run_season_report",
                            use_container_width=True,
                        ):
                            with st.spinner(f"{n_eps_19}화 분석 중..."):
                                try:
                                    from season_report import analyze_season, build_season_report_docx
                                    
                                    analysis = analyze_season(
                                        eps_19,
                                        eps_15,
                                        character_bible=st.session_state.character_bible,
                                        plant_map=st.session_state.plant_map_core,
                                    )
                                    
                                    if analysis:
                                        work_title = concept.get("title", "(제목 미지정)")
                                        ip_holder = concept.get("ip_holder", "블루진픽처스")
                                        
                                        report_bytes = build_season_report_docx(
                                            analysis, work_title, ip_holder
                                        )
                                        
                                        # session_state에 저장 (다운로드용)
                                        st.session_state["_season_report_bytes"] = report_bytes
                                        st.session_state["_season_report_analysis"] = analysis
                                        
                                        st.success(
                                            f"✅ 검증 완료! 종합 점수 "
                                            f"**{analysis['scores']['overall']}/100**"
                                        )
                                    else:
                                        st.error("분석 실패 — 회차 본문 없음")
                                except Exception as e:
                                    st.error(f"보고서 생성 실패: {e}")
                    
                    with col_rpt2:
                        if "_season_report_bytes" in st.session_state:
                            analysis = st.session_state.get("_season_report_analysis", {})
                            scores = analysis.get("scores", {})
                            
                            # 점수 5개 한 줄에 표시
                            st.markdown(
                                f"분량 **{scores.get('length', 0)}** · "
                                f"정체성 **{scores.get('identity', 0)}** · "
                                f"클리프 **{scores.get('duplication', 0)}** · "
                                f"일괄독서 **{scores.get('binge', 0)}** · "
                                f"종합 **{scores.get('overall', 0)}**"
                            )
                            
                            st.download_button(
                                "📥 보고서 DOCX 다운로드",
                                data=st.session_state["_season_report_bytes"],
                                file_name=f"{title}_시즌1_종합검증보고서_{date_tag}.docx",
                                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                                key="dl_season_report",
                                use_container_width=True,
                            )

                # ── ★ v3.0+ 마일스톤 조판 다운로드 ────────────────
                st.divider()
                sub_header("📚 마일스톤 조판 다운로드 (모바일 리더용)")
                st.caption(
                    "함초롬바탕 폰트 · 카카오페이지/리디 모바일 리더 사이즈 · 양쪽 정렬. "
                    "25화·50화 시점에 일괄 변환해서 작가 검토용으로 사용. "
                    "회차별 집필은 지금처럼 일반 양식으로 진행하시면 됩니다."
                )
                
                # 작품 진행 상황 — 조판 가능 여부 결정
                eps_19_count = len(eps_19) if eps_19 else 0
                eps_15_count = len(eps_15) if eps_15 else 0
                max_count = max(eps_19_count, eps_15_count)
                
                col_ms_19, col_ms_15 = st.columns(2)
                
                # 19금 마일스톤
                with col_ms_19:
                    st.markdown("**19금 조판**")
                    if eps_19_count == 0:
                        st.info("19금 회차가 없습니다.")
                    else:
                        # 25화 마일스톤
                        if eps_19_count >= 25:
                            try:
                                from docx_typeset import build_typeset_milestone
                                ms_25_19 = build_typeset_milestone(
                                    eps_19, concept, rating="19", milestone=25, platform=platform
                                )
                                st.download_button(
                                    f"📚 1~25화 조판 (19금)",
                                    data=ms_25_19,
                                    file_name=f"{title}_1-25화_19금_조판_{date_tag}.docx",
                                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                                    key="dl_typeset_25_19",
                                    use_container_width=True,
                                )
                            except ImportError:
                                st.error("docx_typeset 모듈이 없습니다. GitHub에 추가 필요.")
                        else:
                            st.button(
                                f"📚 1~25화 조판 ({eps_19_count}/25화)",
                                disabled=True,
                                use_container_width=True,
                                help=f"25화 완료 후 활성화 (현재 {eps_19_count}화)",
                                key="btn_disabled_25_19",
                            )
                        
                        # 50화 마일스톤
                        if eps_19_count >= 50:
                            try:
                                from docx_typeset import build_typeset_milestone
                                ms_50_19 = build_typeset_milestone(
                                    eps_19, concept, rating="19", milestone=50, platform=platform
                                )
                                st.download_button(
                                    f"📚 1~50화 조판 (19금)",
                                    data=ms_50_19,
                                    file_name=f"{title}_1-50화_19금_조판_{date_tag}.docx",
                                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                                    key="dl_typeset_50_19",
                                    use_container_width=True,
                                    type="primary",
                                )
                            except ImportError:
                                pass
                        else:
                            st.button(
                                f"📚 1~50화 조판 ({eps_19_count}/50화)",
                                disabled=True,
                                use_container_width=True,
                                help=f"50화 완료 후 활성화 (현재 {eps_19_count}화)",
                                key="btn_disabled_50_19",
                            )
                
                # 15금 마일스톤
                with col_ms_15:
                    st.markdown("**15금 조판**")
                    if eps_15_count == 0:
                        st.info("15금 회차가 없습니다.")
                    else:
                        # 25화 마일스톤
                        if eps_15_count >= 25:
                            try:
                                from docx_typeset import build_typeset_milestone
                                ms_25_15 = build_typeset_milestone(
                                    eps_15, concept, rating="15", milestone=25, platform=platform
                                )
                                st.download_button(
                                    f"📚 1~25화 조판 (15금)",
                                    data=ms_25_15,
                                    file_name=f"{title}_1-25화_15금_조판_{date_tag}.docx",
                                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                                    key="dl_typeset_25_15",
                                    use_container_width=True,
                                )
                            except ImportError:
                                pass
                        else:
                            st.button(
                                f"📚 1~25화 조판 ({eps_15_count}/25화)",
                                disabled=True,
                                use_container_width=True,
                                help=f"25화 완료 후 활성화 (현재 {eps_15_count}화)",
                                key="btn_disabled_25_15",
                            )
                        
                        # 50화 마일스톤
                        if eps_15_count >= 50:
                            try:
                                from docx_typeset import build_typeset_milestone
                                ms_50_15 = build_typeset_milestone(
                                    eps_15, concept, rating="15", milestone=50, platform=platform
                                )
                                st.download_button(
                                    f"📚 1~50화 조판 (15금)",
                                    data=ms_50_15,
                                    file_name=f"{title}_1-50화_15금_조판_{date_tag}.docx",
                                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                                    key="dl_typeset_50_15",
                                    use_container_width=True,
                                    type="primary",
                                )
                            except ImportError:
                                pass
                        else:
                            st.button(
                                f"📚 1~50화 조판 ({eps_15_count}/50화)",
                                disabled=True,
                                use_container_width=True,
                                help=f"50화 완료 후 활성화 (현재 {eps_15_count}화)",
                                key="btn_disabled_50_15",
                            )
                
                # ── 개별 회차 다운로드 ──
                st.divider()
                sub_header("개별 회차 다운로드")

                col_ind1, col_ind2 = st.columns(2)
                with col_ind1:
                    st.markdown("**19금 회차별**")
                    for ep_num in sorted(eps_19.keys()):
                        text = eps_19[ep_num]
                        title_line = text.strip().split("\n")[0] if text.strip() else f"EP{ep_num}"
                        plot_data = plots.get(ep_num, {})
                        try:
                            from docx_typeset import build_styled_episode_docx
                            ep_docx_bytes = build_styled_episode_docx(text, f"EP{ep_num}")
                        except ImportError:
                            ep_docx_bytes = build_episode_docx(
                                text, ep_num, concept, plot_data, "19", platform,
                            )
                        st.download_button(
                            f"EP{ep_num:03d}. {title_line[:20]}",
                            data=ep_docx_bytes,
                            file_name=f"{make_filename_prefix(concept)}_EP{ep_num:03d}_19금.docx",
                            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                            key=f"dl_ind_19_{ep_num}",
                        )

                with col_ind2:
                    st.markdown("**15금 회차별**")
                    for ep_num in sorted(eps_15.keys()):
                        text = eps_15[ep_num]
                        title_line = text.strip().split("\n")[0] if text.strip() else f"EP{ep_num}"
                        plot_data = plots.get(ep_num, {})
                        try:
                            from docx_typeset import build_styled_episode_docx
                            ep_docx_bytes = build_styled_episode_docx(text, f"EP{ep_num}")
                        except ImportError:
                            ep_docx_bytes = build_episode_docx(
                                text, ep_num, concept, plot_data, "15", platform,
                            )
                        st.download_button(
                            f"EP{ep_num:03d}. {title_line[:20]}",
                            data=ep_docx_bytes,
                            file_name=f"{make_filename_prefix(concept)}_EP{ep_num:03d}_15금.docx",
                            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                            key=f"dl_ind_15_{ep_num}",
                        )

with _usage_slot:
    _render_usage_panel()

with _save_slot:
    _render_save_panel()

with _next_slot:
    st.info("👉 **지금 할 일** — " + next_step_hint())

# v3.8.0 — 매 실행 끝에 자동 저장 (복구 대기 중에는 덮어쓰지 않음)
if st.session_state.get("_autosave_checked"):
    autosave_now()

# ══════════════════════════════════════════════
# Footer — v3.7.1: 하드코딩 "v2.6" → prompt.py의 실제 버전 표시
# ══════════════════════════════════════════════
try:
    from prompt import ENGINE_VERSION as _ENGINE_VERSION, ENGINE_BUILD_DATE as _ENGINE_BUILD_DATE
except ImportError:
    _ENGINE_VERSION, _ENGINE_BUILD_DATE = "", ""
st.markdown("---")
st.markdown(
    '<p style="text-align:center;font-family:var(--body);font-size:0.7rem;color:var(--dim);">'
    f'© 2026 BLUE JEANS PICTURES · Web Novel Engine {_ENGINE_VERSION} · build {_ENGINE_BUILD_DATE}'
    '</p>',
    unsafe_allow_html=True,
)
