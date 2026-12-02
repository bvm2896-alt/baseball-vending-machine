# -*- coding: utf-8 -*-
"""12/2 쇼츠 「KBO 야구인 골프대회」 — 세로 vF 틀(보류명단 쇼츠와 같은 틀), 대본 v2(사용자 00:58 "v2버전이 낫다").
이름: 이범호는 첫 줄부터, 염경엽은 숨겼다 공개(사용자 23:2x '숨겼다가 공개'). KBO 대회 사진 4장 사용(사용자 '써도 됨').
근거: KBO 보도자료 「제43회 KBO 야구인 골프대회, KIA 이범호 감독 우승」(11/30) 수상자 표."""
import json, io, os, sys, re
OUT = sys.argv[1] if len(sys.argv) > 1 else 'episodes'
DATE = '2026-12-02'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# ---------- 자막 16자 두 줄 ----------
def WL(t): return sum(1 if ord(c) > 0x3000 else .32 if c == ' ' else .62 if c.isdigit() else .58 for c in t)
NOBRK_AFTER = {'새', '다른', '첫', '한', '두', '세', '네', '더', '못', '안', '잘', '좌완', '우완', '일본', '최고', '총', '약', '외국인', '평균자책점', '타율', '홈런', '대체', '정식', '육성', '메이저리그', '아시아쿼터', '일본인', '투수', '타자'}
def wrap16(s, M=15.5):
    s = s.strip()
    if WL(s) <= M: return s
    w = s.split(' '); best = None
    for k in range(1, len(w)):
        a, b = ' '.join(w[:k]), ' '.join(w[k:])
        if WL(a) > M or WL(b) > M: continue
        p = abs(WL(a) - WL(b))
        pw, nw = w[k - 1], w[k]
        if pw in NOBRK_AFTER or len(pw) == 1: p += 30
        if re.search(r'\d$', pw) and re.match(r'^(만|억|천|달러|승|패|경기|개|명|이닝|홀드|세이브|홈런|타점|순위|월|일|년|km)', nw): p += 60
        if re.search(r'(만|억)$', pw) and re.match(r'^(달러|원)', nw): p += 60
        if re.search(r'월$', pw) and re.match(r'^\d+일', nw): p += 60
        if re.search(r'(은|는|이|가|을|를|에|에서|와|과|로|으로|도)$', pw): p -= 3
        if best is None or p < best[0]: best = (p, a + '\n' + b)
    assert best, ('자막 너무 김', s)
    return best[1]


SUBMAP = [('십일월 삼십일', '11월 30일'), ('케이비오', 'KBO'), ('백십 명', '110명'), ('칠십일 타', '71타'), ('칠십 타', '70타'), ('다섯 개', '5개'),
          ('열두 홀', '12홀'), ('엘지', 'LG'), ('일등', '1등'), ('엔씨', 'NC'), ('이백육십오 미터', '265m'), ('케이티', 'KT'), ('영쩜오 미터', '0.5m'),
          ('에스에스지', 'SSG'), ('삼 위', '3위'), ('기아', 'KIA')]
def HG(t): return len(re.findall(r'[가-힣0-9]', t))
def tighten(narr):
    """12/2 사용자 '싱크 안 맞아': 0.45초 못 되는 짧은 자막 조각은 build 가 앞 자막과 합쳐 아직 안 한 말이 먼저 뜬다
       → '/+'(쉬지 않고 이어 읽는 자리, 자막만 나눔)로 붙은 조각 중 5글자 미만 쪽은 자막도 한 덩어리로 묶는다(말은 그대로)"""
    ps = narr.replace(' /+ ', ' / +').split(' / ')
    out = [ps[0]]
    for p_ in ps[1:]:
        if p_.startswith('+') and (HG(p_) < 5 or HG(out[-1].lstrip('+')) < 5) and WL(out[-1].lstrip('+') + ' ' + p_[1:]) <= 2 * 15.5:
            out[-1] = out[-1] + ' ' + p_[1:]
        else: out.append(p_)
    return ' / '.join(out).replace(' / +', ' /+ ')
def NEW(narr, sub, scene, **k):
    narr = tighten(narr).replace(' /+ ', ' / +')
    pcs = []
    for p in narr.split(' / '):
        p = p.lstrip('+')
        for a, b in SUBMAP: p = p.replace(a, b)
        pcs.append(wrap16(p))
    d = {'narr': narr, 'sub': '|'.join(pcs)}; d.update(k)
    return d, scene
def pieces(narr): return [p.lstrip('+') for p in narr.replace(' /+ ', ' / +').split(' / ')]
def AT(narr, kw):
    if kw == -1: return -1
    for j, p in enumerate(pieces(narr)):
        if kw in p: return j
    raise SystemExit(f'"{kw}" 없음: {narr}')

G_WIN, G_IN, G_FIELD, G_BAN = ('상황별/골프대회_우승_1130_KBO제공', '상황별/골프대회_실내단체_1130_KBO제공',
                               '상황별/골프대회_필드단체_1130_KBO제공', '상황별/골프대회_현수막단체_1130_KBO제공')
P = {'이범호': '경기/이범호_박수_0915_KIA제공', '염경엽': '경기/염경엽_덕아웃_1014_LG제공', '이호준': 'KBO프로필/이호준_감독'}
REL = lambda img, text: dict(type='v_rel', img=img, text=text, noArrow=True)   # noArrow = 사진 밑 화살표·화면 아래 관련영상 화살표 둘 다 없음
def CARD(who, team, eyebrow, cells):
    return lambda narr: dict(type='v_card', img=P[who], team=team, name=f'{who} 감독', eyebrow=eyebrow, focus='50% 22%',
                             cells=[dict(l=l, v=v, at=AT(narr, kw)) for l, v, kw in cells][-2:])

R = []
def L(narr, sub, scene, **k):
    d, _ = NEW(narr, sub, None, **k)
    R.append((d, scene(d['narr'].replace(' / +', ' /+ ')) if callable(scene) else scene))

def DUO(tag, tagkw, ats):
    return lambda narr: dict(type='v_duo', tag=tag, tagAt=AT(narr, tagkw),
                             cards=[dict(name=f'{w} 감독', img=P[w], team=t, at=AT(narr, kw)) for (w, t), kw in zip([('이범호', 'KIA'), ('염경엽', 'LG')], ats)])
B_CARD = lambda cells: CARD('이범호', 'KIA', 'KIA · 감독', cells)

# ---- 대본 v3 (사용자 16:59 OK) ----
L('기아 이범호 감독이 / 골프대회에서 /+ 우승을 차지했어요', '', REL(G_WIN, '제43회 KBO 야구인 골프대회'))
L('십일월 삼십일 / 경기도 이천에서 열린 /+ 케이비오 야구인 골프대회엔 / 감독과 코치 등 / 야구인 백십 명쯤이 /+ 나왔는데요', '',
  REL(G_BAN, '11월 30일 · 경기도 이천 · 약 110명'))
L('이범호 감독은 / 칠십 타로 /+ 우승하고 / 버디 다섯 개로 /+ 최다 버디상까지 / 혼자서 상을 두 개나 챙겼어요', '',
  B_CARD([('우승', '70타', '칠십'), ('최다 버디상', '5개', '최다')]))
L('이 정도면 / 감독 그만두고 /+ 골프선수 해야 하나 /+ 싶은데요', '',
  B_CARD([('우승 · 최다 버디상', '2관왕', -1), ('이 정도면', '골프선수 전향?', '골프선수')]))
L('근데 여기엔 /+ 반전이 하나 있어요', '', B_CARD([('우승 70타', '반전 있음', '반전')]))
L('이 칠십 타는 /+ 실제로 친 타수가 /+ 아니거든요', '', B_CARD([('우승 70타', '실제 친 타수 아님', '실제로')]))
L('이 대회는 / 실력 차이를 줄이려고 / 친 타수에서 /+ 핸디캡을 빼 주는 /+ 신페리오 방식으로 /+ 순위를 매겨요', '',
  B_CARD([('신페리오 방식', '친 타수 − 핸디캡', '핸디캡')]))
L('핸디캡은 / 무작위로 고른 /+ 열두 홀 성적으로 /+ 정해져서 / 운도 꽤 따라 줘야 하고요', '',
  B_CARD([('핸디캡', '무작위 12홀로 정함', '열두'), ('그래서', '운도 꽤 필요', '운도')]), gapAfter=0.5)
L('그럼 핸디캡 없이 /+ 진짜 제일 잘 친 사람은 /+ 누구였을까요?', '', REL(G_FIELD, '핸디캡 없이 진짜 1등은?'))
L('실제 타수 /+ 칠십일 타로 / 메달리스트상을 받은 사람은', '', REL(G_FIELD, '메달리스트 · 실제 타수 71타'))
L('바로, 엘지 염경엽 감독이에요', '', CARD('염경엽', 'LG', 'LG · 감독', [('메달리스트', '실제 타수 71타', '염경엽')]))
L('우승은 이범호, / 실제 타수 일등은 염경엽, / 골프장에서도 /+ 엘지와 기아가 /+ 붙은 셈이에요', '',
  DUO('골프장에서도 KIA vs LG', '골프장', ['우승은', '일등']))
L('현역 때 거포였던 / 엔씨 이호준 감독은 / 티샷을 이백육십오 미터나 날려서 / 롱기스트상을 받았고요', '',
  CARD('이호준', 'NC', 'NC · 감독', [('롱기스트', '265m', '이백')]))
L('투수 출신답게 / 케이티 전병두 코치는 / 티샷을 핀 영쩜오 미터 옆에 /+ 딱 붙여서 / 니어리스트상을 받았어요', '',
  REL(G_IN, '니어리스트 · KT 전병두 코치 0.5m'))
L('준우승은 / 에스에스지 송신영 코치, / 삼 위는 / 엔씨 김강민 코디네이터였어요', '', REL(G_IN, '준우승 SSG 송신영 · 3위 NC 김강민'), noMerge=True)
L('그래도 이범호 감독님, / 골프선수 전향은 /+ 일단 보류해 주세요', '', B_CARD([('골프선수 전향', '일단 보류', '보류')]))
L('채널 구독하고 / 매일 야구 이슈 받아보세요', '', B_CARD([('골프선수 전향', '일단 보류', -1)]))

# 같은 장면이 이어지면 다시 그리지 않음(같은 사진 카드·같은 사진 rel)
lines, scenes = [], []
for i, (d, sc) in enumerate(R):
    sc = dict(sc); sc['startLine'] = i
    if scenes:
        a = scenes[-1]
        if a['type'] == sc['type'] and a.get('img') == sc.get('img'):
            sc['cont'] = True; sc['chain'] = a.setdefault('chain', f'c{i}')
    lines.append(d); scenes.append(sc)

LONG = json.load(io.open('/home/claude/bl/2026-11-30_롱폼.json', encoding='utf-8'))
EP = {"date": DATE, "gameDate": DATE, "series": "야구롱폼", "vertical": True, "theme": "mg", "vglass": True, "vF": True,
      "vtc": "#1F6B4A", "vtc2": "#B8892B", "railTitle": "", "focusTeam": "", "speed": 1.0, "ttsApi": True,
      "ttsTempo": LONG['ttsTempo'], "ttsTempoSlow": LONG.get('ttsTempoSlow', 1.15), "ttsVoice": LONG.get('ttsVoice', 'A'), "ttsWhole": False,
      "rev": "1202-golf-v4", "mascot": False, "topic": "KBO 야구인 골프대회", "vtitle": ["이범호", "골프선수 전향!?"],
      "gapScale": 1.1, "pauseMax": 0.4, "sentPauseMin": 0.4, "clausePauseMin": 0.3, "joinPauseMax": 0.06,
      "mgChapters": [{"from": 0, "short": "골프대회"}],
      "source": "KBO 보도자료 11/30 「제43회 KBO 야구인 골프대회, KIA 이범호 감독 우승」 수상자 표", "lines": lines, "scenes": scenes,
      "youtube": {"title": "이범호 골프선수 전향!?",
                  "description": "11월 30일 경기도 이천에서 열린 제43회 KBO 야구인 골프대회 결과예요.\n우승은 핸디캡을 적용한 점수 70타의 KIA 이범호 감독(최다 버디상 포함 2관왕), 핸디캡 없이 가장 잘 친 메달리스트는 실제 타수 71타의 LG 염경엽 감독이에요.\n기준: KBO 11월 30일 보도자료 수상자 명단.",
                  "cta": "채널 구독하고 매일 야구 이슈 받아보세요.",
                  "prev": "각 구단 보류명단 떴다 | 외국인 13명 풀렸다",
                  "hashtags": ['#KBO', '#야구인골프대회', '#이범호', '#염경엽', '#골프'],
                  "teams": ['KIA 타이거즈', 'LG 트윈스', 'NC 다이노스', 'KT 위즈', 'SSG 랜더스'],
                  "players": ['이범호', '염경엽', '이호준', '전병두', '송신영', '김강민'],
                  "tags": ['KBO 야구인 골프대회', '야구인 골프대회', '이범호', '염경엽', '이호준', '전병두', '송신영', '김강민', '신페리오', '메달리스트', 'KBO', '프로야구']}}
os.makedirs(OUT, exist_ok=True)
fn = os.path.join(OUT, f'{DATE}_롱폼컷1.json')
json.dump(EP, io.open(fn, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(fn, len(lines), '줄 · 새 합성', sum(len(d['narr'].replace(' / ', ' ').replace('+', '')) for d in lines), '자')
