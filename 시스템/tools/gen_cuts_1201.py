# -*- coding: utf-8 -*-
"""12/1 「각 구단 보류명단 떴다」 롱폼(2026-11-30_롱폼) → 구단별 컷 쇼츠 10편(세로 vglass vF — 11/24 기아 중간점검 쇼츠 틀).
사용자 08:44 "숏폼으로 쪼개보자" · 08:45 제목 "(구단) 보류권 떴다" · 08:46 기아 중간점검 틀, 이름 바로, 10편(KIA·롯데·삼성은 롱폼 끝 보류 설명 줄로 채움)
08:56 첫 줄 '화면 하단에 있는 관련 영상' · 08:57 롱폼 첫 줄(11월 30일 KBO 공시)도 넣기.
새 줄 2개(첫 줄·끝 줄)는 컷1에서만 합성 → 컷2~10은 voiceFrom2 로 컷1 음성을 복사(재합성 0)."""
import json, io, os, copy, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/bl/2026-11-30_롱폼.json'
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'episodes')
DATE = '2026-12-01'; LONGKEY = '2026-11-30_롱폼'
LONG = json.load(io.open(SRC, encoding='utf-8')); LN = LONG['lines']
REL_IMG = '상황별/썸네일_롱폼_2027보류선수명단'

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

def pieces(narr): return [p.lstrip('+') for p in narr.split(' / ')]
def NEW(narr, sub, scene, **k):
    narr = narr.replace(' /+ ', ' / +')
    pcs = [wrap16(x) for x in sub.split('|')]
    assert len(pcs) == len(narr.split(' / ')), (narr, sub)
    d = {'narr': narr, 'sub': '|'.join(pcs)}; d.update(k)
    return (None, d, scene)
def OLD(n, scene):   # n = 롱폼 대본 줄 번호(1부터)
    i = n - 1
    d = {'narr': LN[i]['narr'], 'sub': '|'.join(wrap16(x.replace('\n', ' ')) for x in LN[i]['sub'].split('|'))}
    for k in ('gapAfter', 'pauseMax'):
        if k in LN[i]: d[k] = LN[i][k]
    assert len(d['sub'].split('|')) == len(d['narr'].split(' / ')), n
    sc = scene(n) if callable(scene) else scene
    return (i, d, sc)

def AT_(n, kw):
    """롱폼 n번 줄에서 kw 가 들어 있는 첫 숨(자막 조각) 번호. 못 찾으면 0"""
    if kw is None: return 0
    if isinstance(kw, (int, float)): return kw
    for j, p in enumerate(pieces(LN[n - 1]['narr'])):
        if kw in p: return j
    raise SystemExit(f'{n}번 줄에 "{kw}" 없음: {LN[n-1]["narr"]}')

# 사진 (롱폼과 같은 사진 — 위치표 MGF 는 롱폼 템플릿 값을 세로 템플릿에도 넣는다)
P = {
    '벤자민': '경기/벤자민_투구_0527_뉴스1', '잭로그': '경기/잭로그_투구_0505_뉴스1', '세베리노': '경기/세베리노_안타_0823_뉴스1', '타카다': '경기/타카다_영입_0529_두산제공',
    '스기모토': '경기/스기모토_포효_crop', '로건': '경기/로건_투구_1005_뉴스1_c', '대니엘': '경기/대니엘_주먹_KT제공', '힐리어드': '경기/힐리어드_포효_KT제공_1280',
    '테일러': '경기/테일러_0424_NC제공_c', '블레인': '경기/블레인_영입_0701_NC제공_c', '라일리': '경기/라일리_포효_NC제공_c', '토다': '경기/도다_0128_NC제공_c',
    '데이비슨': '경기/데이비슨_손짓_키움제공', '화이트': '경기/화이트_투구_0621_뉴스1', '짐머맨': '경기/짐머맨_한화_뉴스1', '페라자': '경기/페라자_맹타_0426_뉴스1',
    '왕옌청': '경기/왕옌청_역투_0729_뉴스1', '왓슨': '경기/왓슨_계약_1111_한화제공_c', '숄텐스': '경기/숄텐스_AFP뉴스1_1120_c2',
    '타케다': '경기/타케다쇼타_SSG_뉴스1', '해치': '경기/해치_AFP뉴스1', '아빌라': '경기/아빌라_투구_0829_뉴스1_c', '에레디아': '경기/에레디아_주루_251014_뉴스1_c',
    '카라스코': '경기/카라스코_투구_LG제공', '톨허스트': '경기/톨허스트_역투_0716_뉴스1_c', '오스틴': '경기/오스틴_포효_LG제공', '케네디': '경기/케네디_역투_1014_뉴스1',
    '유토': '경기/유토_0722_뉴스1', '알칸타라': '경기/알칸타라_주먹_키움제공', '히우라': '경기/히우라_세리머니_키움제공',
    '네일': '경기/네일_주먹환호_KIA제공', '올러': '경기/올러_포효_0929_KIA제공', '카스트로': '경기/카스트로_홈런세리머니_1010_KIA제공', '시라카와': '경기/시라카와_투구_KIA제공',
    '레이예스': '경기/레이예스_211안타_1012_롯데제공', '로드리게스': 'KBO프로필/로드리게스_2026프로필', '비슬리': '경기/비슬리_박수_롯데제공', '이이무라': '경기/이이무라_롯데제공',
    '디아즈': '경기/디아즈_만루포세리머니_삼성제공', '후라도': '경기/후라도_박수_삼성제공', '페덱': '경기/페덱_환호_삼성제공', '사토시': '경기/사토시_삼성제공',
    '수아레즈': '경기/수아레즈_계약_1124_두산제공', '이와시타': '경기/이와시타_영입_1129_SSG제공', '리차드슨': '경기/리차드슨_계약_1112_SSG제공', '벡': '경기/벡_계약_1105_LG제공', '후쿠타니': '경기/후쿠타니_영입_1119_키움제공_c',
}
NM = {'벤자민': '웨스 벤자민', '로건': '로건 앨런', '테일러': '커티스 테일러', '블레인': '블레인 크림', '화이트': '오웬 화이트', '타케다': '타케다 쇼타', '해치': '토마스 해치',
      '카라스코': '카를로스 카라스코', '유토': '가나쿠보 유토', '왓슨': '트로이 왓슨', '수아레즈': '호세 수아레즈', '이와시타': '이와시타 다이키', '벡': '트리스탄 벡', '후쿠타니': '후쿠타니 고지'}
nm = lambda k: NM.get(k, k)

def CARD(who, team, eyebrow, cells, n):
    """cells = [(칸 이름, 값, 말하는 낱말)] — 낱말이 나오는 숨에 칸이 뜬다. 칸은 2개까지"""
    cs = [dict(l=l, v=v, at=(-1 if kw == -1 else AT_(n, kw))) for l, v, kw in cells][-2:]
    return dict(type='v_card', img=P[who], team=team, name=nm(who), eyebrow=eyebrow, cells=cs, focus='50% 22%')
def DUO(whos, team, tag, kw, n, dim=None, cardAt=None):
    cs = []
    for k, w in enumerate(whos):
        c = dict(name=nm(w) if len(whos) < 3 else w, img=P[w], team=team, at=(AT_(n, cardAt[k]) if cardAt else 0))
        if dim: c['dim'] = w not in dim
        cs.append(c)
    s = dict(type='v_duo', cards=cs)
    if tag: s.update(tag=tag, tagAt=AT_(n, kw))
    return s
def GRID(team, whos, n, tags=None):
    """팀 외국인 네 명 2×2 — 제목은 늘 '<팀> 외국인'(제목이 같아야 사진이 다시 안 뜬다). tags = {이름: (글, 낱말)}"""
    cs = []
    for w in whos:
        c = dict(img=P[w], name=w, team=team, at=-1)
        if tags and w in tags:
            t, kw = tags[w]; c.update(tag=t, tagAt=(-1 if kw == -1 else AT_(n, kw)))
        cs.append(c)
    return dict(type='v_grid', title=f'{team} 외국인', cards=cs)
def g(team, whos, tags=None, first=False):
    def f(n):
        s = GRID(team, whos, n, tags)
        if first:
            for c in s['cards']: c['at'] = 0
        return s
    return f

REL = dict(type='v_rel', img=REL_IMG, text='「각 구단 보류명단 떴다」', chain='rel', relArrow=True)
INTRO = NEW('열 개 구단 보류선수 명단은 / 화면 하단에 있는 /+ 관련 영상에서 볼 수 있어요', '10개 구단 보류선수 명단은|화면 하단에 있는|관련 영상에서 볼 수 있어요', REL, ttsTempo=1.4)
END = NEW('다른 아홉 개 구단 명단은 / 화면 하단에 있는 /+ 관련 영상에서 볼 수 있어요', '다른 9개 구단 명단은|화면 하단에 있는|관련 영상에서 볼 수 있어요', dict(REL))
OUTT, KEEPT = '명단 제외', '명단에 남음'

TEAM4 = {'두산': ['벤자민', '잭로그', '세베리노', '타카다'], 'KT': ['스기모토', '로건', '대니엘', '힐리어드'], 'NC': ['테일러', '블레인', '라일리', '토다'],
         '한화': ['화이트', '짐머맨', '페라자', '왕옌청'], 'SSG': ['타케다', '해치', '아빌라', '에레디아'], 'LG': ['카라스코', '톨허스트', '오스틴', '케네디'],
         '키움': ['유토', '알칸타라', '히우라', '데이비슨'], 'KIA': ['네일', '올러', '카스트로', '시라카와'], '롯데': ['레이예스', '로드리게스', '비슬리', '이이무라'],
         '삼성': ['디아즈', '후라도', '페덱', '사토시']}

CUTS = []
def cut(team, sub2, rows, tags, ytags):
    CUTS.append(dict(team=team, vtitle=[f'{team} 보류권 떴다', sub2], rows=rows, tags=ytags,
                     title=f'{team} 보류권 떴다 | {sub2}'))
OPEN = lambda team: OLD(1, g(team, TEAM4[team], first=True))   # 롱폼 1번 줄: 11월 30일 KBO 공시 — 그 팀 외국인 네 명

# ── 1. 두산 ──
T4 = TEAM4['두산']; X3 = {w: (OUTT, -1) for w in T4[:3]}
cut('두산', '외국인 3명 전원 제외', [
    OPEN('두산'),
    NEW('외국인이 /+ 가장 많이 빠진 팀은 / 두산인데요', '외국인이|가장 많이 빠진 팀은|두산인데요', g('두산', T4)(7)),   # 09:04 사용자: '자,' 빼고 '두산인데요'
    OLD(8, g('두산', T4, {w: (OUTT, '전부') for w in T4[:3]})),
    OLD(11, lambda n: CARD('벤자민', '두산', '두산 · 투수', [('4월 말', '플렉센 부상', '플렉센'), ('대체 선수', '6주짜리', '육 주')], n)),
    OLD(13, lambda n: CARD('벤자민', '두산', '두산 · 투수', [('대체 기간', '연장', '늘렸'), ('7월 2일 정식 계약', '45만 달러', '사십오만')], n)),
    OLD(14, lambda n: CARD('벤자민', '두산', '두산 · 투수', [('24경기', '9승 7패', '스물네'), ('평균자책점', '2.31', '평균자책점')], n)),
    OLD(15, lambda n: CARD('벤자민', '두산', '두산 · 투수', [('평균자책점 2.31', '빠진 투수 중 가장 낮음', '가장')], n)),
    OLD(16, lambda n: CARD('잭로그', '두산', '두산 · 투수', [('31경기 165이닝', '8승', '서른한'), ('평균자책점', '4점대', '평균자책점')], n)),
    OLD(17, lambda n: CARD('세베리노', '두산', '두산 · 타자', [('7월', '카메론 대신', '카메론'), ('몸값', '20만 달러', '이십만')], n)),
    OLD(18, lambda n: CARD('세베리노', '두산', '두산 · 타자', [('46경기', '타율 .289', '마흔여섯'), ('홈런', '7개', '홈런')], n)),
    OLD(20, g('두산', T4, X3)),
    OLD(78, lambda n: CARD('수아레즈', '두산', '두산 · 새 외국인 투수', [('메이저리그', '23승', '메이저리그'), ('계약', '100만 달러', '백만')], n)),
], None, ['두산 베어스', '두산 외국인', '보류선수 명단', '웨스 벤자민', '잭로그', '세베리노', '타카다', '호세 수아레즈', 'KBO', '프로야구'])

# ── 2. KT ──
T4 = TEAM4['KT']
cut('KT', '홀드왕 스기모토 빠졌다', [
    OPEN('KT'),
    OLD(22, g('KT', T4, {'스기모토': (OUTT, '빠졌')})),
    OLD(23, lambda n: CARD('스기모토', 'KT', 'KT · 투수', [('처음 생긴 자리', '아시아쿼터', '아시아쿼터')], n)),
    OLD(24, lambda n: CARD('스기모토', 'KT', 'KT · 투수', [('73경기', '25홀드', '홀드'), ('아시아쿼터 처음', '홀드왕', '처음')], n)),
    OLD(25, lambda n: CARD('스기모토', 'KT', 'KT · 투수', [('소프트뱅크', '육성 3순위 지명', '육성')], n)),
    OLD(26, g('KT', T4, {'스기모토': (OUTT, -1), '로건': (OUTT, '뺐')})),
    OLD(28, lambda n: CARD('로건', 'KT', 'KT · 투수', [('보쉴리 부상', '6주 대체 선수', '육 주'), ('7월 18일 정식 계약', '42만 5천 달러', '사십이만')], n)),
    OLD(29, lambda n: CARD('로건', 'KT', 'KT · 투수', [('17경기 7승 5패', '평균자책점 3.59', '열일곱'), ('KT', '다시 잡지 않음', '다시')], n)),
    OLD(30, g('KT', T4, {'스기모토': (OUTT, -1), '로건': (OUTT, -1), '대니엘': (KEEPT, '대니엘'), '힐리어드': (KEEPT, '힐리어드')})),
], None, ['KT 위즈', 'KT 외국인', '보류선수 명단', '스기모토', '로건 앨런', '대니엘', '힐리어드', '홀드왕', 'KBO', '프로야구'])

# ── 3. NC ──
T4 = TEAM4['NC']
cut('NC', '테일러·블레인 빠졌다', [
    OPEN('NC'),
    OLD(32, g('NC', T4, {'테일러': (OUTT, '테일러'), '블레인': (OUTT, '블레인')})),
    OLD(33, lambda n: CARD('테일러', 'NC', 'NC · 투수', [('23경기', '7승', '스물세'), ('8월 30일 등판 뒤', '어깨 부상', '어깨')], n)),
    OLD(34, lambda n: CARD('테일러', 'NC', 'NC · 투수', [('남은 시즌', '클레빈저', '클레빈저')], n)),
    OLD(35, lambda n: DUO(['데이비슨', '블레인'], 'NC', '7월에 바꾼 타자', '칠월', n)),
    OLD(36, lambda n: CARD('블레인', 'NC', 'NC · 타자', [('66경기', '10홈런', '예순여섯'), ('타율', '.254', '타율')], n)),
    OLD(37, lambda n: CARD('데이비슨', '키움', '키움 · 타자', [('키움에서', '61경기 20홈런', '키움')], n)),
    OLD(38, lambda n: CARD('데이비슨', '키움', '키움 · 타자', [('9월부터', '타율 .366', '구월'), ('홈런', '12개', '홈런')], n)),
    OLD(39, lambda n: DUO(['데이비슨', '블레인'], 'NC', '블레인도 명단 제외', '대신', n)),
    OLD(40, g('NC', T4, {'테일러': (OUTT, -1), '블레인': (OUTT, -1), '라일리': (KEEPT, '라일리'), '토다': (KEEPT, '토다')})),
], None, ['NC 다이노스', 'NC 외국인', '보류선수 명단', '커티스 테일러', '블레인 크림', '데이비슨', '라일리', '토다', '클레빈저', 'KBO', '프로야구'])

# ── 4. 한화 ──
T4 = TEAM4['한화']
cut('한화', '화이트·짐머맨 빠졌다', [
    OPEN('한화'),
    OLD(42, lambda n: DUO(['숄텐스', '왓슨'], '한화', '명단 발표 전에 계약한 새 투수', '계약', n)),
    OLD(43, lambda n: DUO(['숄텐스', '왓슨'], '한화', '왓슨 100만 · 숄텐스 87만 5천 달러', 0, n)),
    OLD(44, g('한화', T4, {'화이트': (OUTT, '화이트'), '짐머맨': (OUTT, '짐머맨')})),
    OLD(45, lambda n: CARD('화이트', '한화', '한화 · 투수', [('25경기', '8승 12패', '스물다섯'), ('평균자책점', '3.98', '평균자책점')], n)),
    OLD(46, lambda n: CARD('짐머맨', '한화', '한화 · 투수', [('14경기', '0승', '열네'), ('평균자책점', '10점대', '평균자책점')], n)),
    OLD(47, g('한화', T4, {'화이트': (OUTT, -1), '짐머맨': (OUTT, -1), '페라자': (KEEPT, '페라자'), '왕옌청': (KEEPT, '왕옌청')})),
    OLD(79, lambda n: DUO(['숄텐스', '왓슨'], '한화', '새 투수 둘로 두 자리', '두 자리', n)),
], None, ['한화 이글스', '한화 외국인', '보류선수 명단', '오웬 화이트', '짐머맨', '페라자', '왕옌청', '숄텐스', '트로이 왓슨', 'KBO', '프로야구'])

# ── 5. SSG ──
T4 = TEAM4['SSG']
cut('SSG', '타케다·해치 빠졌다', [
    OPEN('SSG'),
    OLD(49, g('SSG', T4, {'타케다': (OUTT, '빠졌')})),
    OLD(50, lambda n: CARD('타케다', 'SSG', 'SSG · 투수', [('일본에서', '66승', -1), ('일본시리즈', '우승 6번', '일본시리즈')], n)),
    OLD(51, lambda n: CARD('타케다', 'SSG', 'SSG · 투수', [('KBO 28경기', '2승 10패', '스물여덟'), ('평균자책점', '7점대', '평균자책점')], n)),
    OLD(52, lambda n: CARD('타케다', 'SSG', 'SSG · 투수', [('8월', '2군행', '이군'), ('9월부터', '불펜 등판', '불펜')], n)),
    OLD(53, g('SSG', T4, {'타케다': (OUTT, -1), '해치': (OUTT, '해치')})),
    OLD(54, lambda n: CARD('해치', 'SSG', 'SSG · 투수', [('미치 화이트 부상', '대체 영입', '미치'), ('6월 6일', '59만 달러', '오십구만')], n)),
    OLD(55, lambda n: CARD('해치', 'SSG', 'SSG · 투수', [('8경기', '2승 4패', '여덟'), ('평균자책점', '6점대', '평균자책점')], n)),
    OLD(56, g('SSG', T4, {'타케다': (OUTT, -1), '해치': (OUTT, -1), '아빌라': (KEEPT, '아빌라'), '에레디아': (KEEPT, '에레디아')})),
    OLD(80, lambda n: DUO(['리차드슨', '이와시타'], 'SSG', '리차드슨 100만 · 이와시타 15만 달러', '이와시타', n, cardAt=['리차드슨', '이와시타'])),
], None, ['SSG 랜더스', 'SSG 외국인', '보류선수 명단', '타케다 쇼타', '토마스 해치', '아빌라', '에레디아', '리차드슨', '이와시타 다이키', 'KBO', '프로야구'])

# ── 6. LG ──
T4 = TEAM4['LG']
cut('LG', '카라스코 빠졌다', [
    OPEN('LG'),
    OLD(58, lambda n: CARD('카라스코', 'LG', 'LG · 투수', [('7월 22일', 'LG 영입', '칠월'), ('메이저리그', '112승', '메이저리그')], n)),
    OLD(59, lambda n: CARD('카라스코', 'LG', 'LG · 투수', [('8월 1일 데뷔전', '7이닝 퍼펙트', '퍼펙트')], n)),
    OLD(60, lambda n: CARD('카라스코', 'LG', 'LG · 투수', [('11경기 6승 3패', '평균자책점 4점대', '열한'), ('결국', '명단 제외', '명단')], n)),
    OLD(61, g('LG', T4, {'카라스코': (OUTT, -1), '톨허스트': (KEEPT, '톨허스트'), '오스틴': (KEEPT, '오스틴'), '케네디': (KEEPT, '케네디')})),
    OLD(81, lambda n: CARD('벡', 'LG', 'LG · 새 외국인 투수', [('최고', '158km', '최고'), ('계약', '87만 8천 달러', '팔십칠만')], n)),
], None, ['LG 트윈스', 'LG 외국인', '보류선수 명단', '카를로스 카라스코', '톨허스트', '오스틴', '케네디', '트리스탄 벡', 'KBO', '프로야구'])

# ── 7. 키움 ──
T4 = TEAM4['키움']
cut('키움', '유토 빠졌다', [
    OPEN('키움'),
    OLD(63, g('키움', T4, {'유토': (OUTT, '유토')})),
    OLD(64, lambda n: CARD('유토', '키움', '키움 · 투수', [('몸값', '13만 달러', '십삼만')], n)),
    OLD(65, lambda n: CARD('유토', '키움', '키움 · 투수', [('59경기', '14세이브 12홀드', '쉰아홉'), ('외국인 처음', '10세이브 10홀드', '처음')], n)),
    OLD(66, lambda n: CARD('유토', '키움', '키움 · 투수', [('8월 이후', '평균자책점 12점대', '팔월')], n)),
    OLD(67, g('키움', T4, {'유토': (OUTT, -1), '알칸타라': (KEEPT, '알칸타라'), '히우라': (KEEPT, '히우라'), '데이비슨': (KEEPT, '데이비슨')})),
    OLD(82, lambda n: CARD('후쿠타니', '키움', '키움 · 새 아시아쿼터 투수', [('일본에서', '28승', '일본'), ('계약', '20만 달러', '이십만')], n)),
    OLD(86, g('키움', T4, {'유토': (OUTT, -1), '알칸타라': ('재계약 완료', '알칸타라'), '히우라': ('재계약 완료', '히우라'), '데이비슨': ('재계약 완료', '데이비슨')})),
], None, ['키움 히어로즈', '키움 외국인', '보류선수 명단', '가나쿠보 유토', '알칸타라', '히우라', '데이비슨', '후쿠타니 고지', 'KBO', '프로야구'])

# ── 8~10. KIA·롯데·삼성 (전원 보류) — 롱폼 끝 보류 설명 줄로 채움 ──
EXPL = {89: [('보류선수 명단', '계약할 권리', '권리')],
        90: [('명단에 남으면', '다시 잡을 뜻', '다시'), ('재계약', '아직 아님', '재계약')],
        74: [('네 명 모두', '재계약 의사', '재계약'), ('남은 것', '연봉 협상', '연봉')],
        75: [('거절하면 5년간', 'KBO 다른 팀 불가', '오 년'), ('미국·일본', '갈 수 있음', '미국')]}
def allkeep(team, n_line, kw):
    return {w: (KEEPT, kw) for w in TEAM4[team]}
for team, main, sub_rows, yt in (
    ('KIA', '네일', [70], ['KIA 타이거즈', '기아 외국인', '보류선수 명단', '네일', '올러', '카스트로', '시라카와', '재계약', 'KBO', '프로야구']),
    ('롯데', '비슬리', [71, 72], ['롯데 자이언츠', '롯데 외국인', '보류선수 명단', '레이예스', '로드리게스', '비슬리', '이이무라', '재계약', 'KBO', '프로야구']),
    ('삼성', '디아즈', [73], ['삼성 라이온즈', '삼성 외국인', '보류선수 명단', '디아즈', '후라도', '페덱', '사토시', '재계약', 'KBO', '프로야구'])):
    T4 = TEAM4[team]; K = {w: (KEEPT, -1) for w in T4}
    rows = [OPEN(team)]   # 09:09 사용자: 롱폼 69번('기아, 롯데, 삼성은 외국인을 전부 명단에 남겼어요') 빼기
    for r in sub_rows:
        if r == 70: tg = dict({w: (KEEPT, '남았') for w in T4}, 네일=('13승', '네일'), 올러=('11승', '올러'))
        elif r == 71: tg = {w: (KEEPT, '남겼') for w in T4}
        elif r == 72: tg = dict(K, 레이예스=('180만 달러 재계약', '백팔십만'))
        elif r == 73: tg = dict({w: (KEEPT, '남겼') for w in T4}, 디아즈=('26홈런 129타점', '디아즈'))
        if r == 73:   # 09:10 사용자 OK: 69번 줄을 빼서 '삼성도' → '삼성은'(새 합성)
            rows.append(NEW('삼성은 / 홈런 스물여섯 개에 /+ 백이십구 타점을 올린 /+ 디아즈와 / 후라도, / 페덱, / 사토시까지 /+ 모두 남겼어요',
                            '|'.join(LN[72]['sub'].split('|')).replace('삼성도', '삼성은'), g(team, T4, tg)(73)))
        else: rows.append(OLD(r, g(team, T4, tg)))
    seq = [89, 90, 74, 75] if team != '롯데' else [89, 90, 75]
    ey = {'KIA': 'KIA · 투수', '롯데': '롯데 · 투수', '삼성': '삼성 · 타자'}[team]
    for r in seq:
        rows.append(OLD(r, (lambda rr: (lambda n: CARD(main, team, ey, EXPL[rr], n)))(r)))
    cut(team, '외국인 4명 전원 보류', rows, None, yt)

# ---------- 콘티 쓰기 ----------
TC = {'두산': '#1D2C5E', 'KT': '#3B3B42', 'NC': '#1F3F75', '한화': '#D9661F', 'SSG': '#C8102E', 'LG': '#B3123F', '키움': '#6B1E2E', 'KIA': '#D81E37', '롯데': '#0E2C5C', '삼성': '#1554A6'}
PREV = '각 구단 보류명단 떴다 | 외국인 13명 풀렸다'
ORDER = ['두산', 'KT', 'NC', '한화', 'SSG', 'LG', '키움', 'KIA', '롯데', '삼성']
assert [c['team'] for c in CUTS] == ORDER
os.makedirs(OUT, exist_ok=True)
tot = 0; summary = []
for k, cu in enumerate(CUTS):
    n_ = k + 1; team = cu['team']
    rows = [INTRO] + cu['rows'] + [END]; lines, scenes, vf, vf2 = [], [], [], []
    for i, (src, d, sc) in enumerate(rows):
        sc = copy.deepcopy(sc); sc['startLine'] = i; sc.pop('cont', None)
        lines.append(d); scenes.append(sc); vf.append(src)
        vf2.append(0 if i == 0 else (None if i < len(rows) - 1 else None))
    # 새 줄(첫 줄·끝 줄)은 컷1 음성: 컷1 의 끝 줄 번호
    if n_ == 1: END_IDX1 = len(rows) - 1
    vf2 = [0] + [None] * (len(rows) - 2) + [END_IDX1]
    for i in range(1, len(scenes)):
        a, b = scenes[i - 1], scenes[i]
        same = a['type'] == b['type'] and (
            (a['type'] == 'v_card' and a.get('img') == b.get('img')) or a['type'] == 'v_rel' or
            (a['type'] == 'v_duo' and [x['img'] for x in a['cards']] == [x['img'] for x in b['cards']]) or
            (a['type'] == 'v_grid' and a.get('title') == b.get('title') and [x['img'] for x in a['cards']] == [x['img'] for x in b['cards']]))
        if same:
            if b['type'] == 'v_duo':
                for x in b['cards']: x['at'] = -1
            b['cont'] = True; b.setdefault('chain', a.get('chain') or f"c{i}"); a.setdefault('chain', b['chain'])
    nc = sum(len(d['narr'].replace(' / ', ' ').replace('+', '')) for s_, d, _ in rows if s_ is None) if n_ == 1 else 0; tot += nc
    players = []
    for (s_, d, sc) in rows:
        for x in ([sc] + sc.get('cards', [])):
            if x.get('name') and x['name'] not in players: players.append(x['name'])
    EP = {"date": DATE, "gameDate": DATE, "series": "야구롱폼", "vertical": True, "theme": "mg", "vglass": True, "vF": True, "vtc": TC[team], "vtc2": "#B8892B",
          "railTitle": "", "focusTeam": "", "speed": 1.0, "ttsApi": True, "ttsTempo": LONG['ttsTempo'], "ttsTempoSlow": LONG.get('ttsTempoSlow', 1.15), "ttsVoice": LONG.get('ttsVoice', 'A'), "ttsWhole": False,
          "rev": f"1201-bocut{n_}-v1", "mascot": False, "topic": ' '.join(cu['vtitle']), "vtitle": cu['vtitle'],
          "gapScale": 1.1, "pauseMax": 0.4, "sentPauseMin": 0.4, "clausePauseMin": 0.3, "joinPauseMax": 0.06,
          "voiceFrom": {"ep": LONGKEY, "lines": vf},
          **({} if n_ == 1 else {"voiceFrom2": {"ep": f"{DATE}_롱폼컷1", "lines": vf2}}),
          "mgChapters": [{"from": 0, "short": team}],
          "source": "대사 = 롱폼 2026-11-30 · 근거 = claude/보류선수롱폼-근거-1130.md", "lines": lines, "scenes": scenes,
          "youtube": {"title": cu['title'], "prev": PREV, "tags": cu['tags'],
                      "hashtags": ['#보류선수', '#' + team.replace(' ', '') + '외국인', '#외국인선수', '#KBO', '#프로야구'],
                      "description": f"KBO 11월 30일 2027년 보류선수 명단 공시 기준이에요.\n{team} 외국인 중 누가 명단에서 빠지고 누가 남았는지 정리했어요.",
                      "cta": "응원하는 팀에 데려오고 싶은 선수가 있으면 댓글로 알려주세요.",
                      "teams": [team], "players": players}}
    fn = os.path.join(OUT, f"{DATE}_롱폼컷{n_}.json")
    json.dump(EP, io.open(fn, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    summary.append(f"컷{n_} {' / '.join(cu['vtitle'])} · {len(lines)}줄 · 롱폼 음성 {sum(1 for x in vf if x is not None)}줄 · 새 합성 {nc}자")
print('\n'.join(summary)); print('새 합성 합계', tot, '자')
