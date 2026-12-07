# 12/6 롱폼 「원태인 vs 구자욱」 — 모션그래픽(mg, 삼성 2027편 틀) 콘티 생성기. 대사·자막 = wg_common(대본 v1 확정본)
import json, re, copy, sys
sys.path.insert(0, '/home/claude/wg')
from wg_common5 import L, A, PCS

SS = '삼성'
TEAMC = {"삼성": "#0A5BD1", "LG": "#C30452", "SSG": "#CE0E2D", "한화": "#FF6600", "KIA": "#EA0029", "롯데": "#123E8C", "두산": "#3B3A9A", "KT": "#EB1C24", "NC": "#2F6FB0", "키움": "#8A1530"}
BG_NEU = {"css": "linear-gradient(115deg,#0E1016 0%,#1A1C24 50%,#1C2433 100%),repeating-linear-gradient(115deg,rgba(255,255,255,.035) 0 30px,rgba(0,0,0,0) 30px 90px)"}
def TBG(team):
    c = TEAMC.get(team)
    if not c: return BG_NEU
    r, g, b = int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16)
    d = "#%02X%02X%02X" % (int(r * .28) + 8, int(g * .28) + 8, int(b * .28) + 10)
    return {"css": "linear-gradient(115deg,#0E1016 0%%,#1A1C24 45%%,%s 100%%),repeating-linear-gradient(115deg,rgba(%d,%d,%d,.09) 0 30px,rgba(0,0,0,0) 30px 90px)" % (d, r, g, b)}
BLUR_F = "blur(12px) brightness(.42) saturate(1.2)"
P = {'구SSG': '경기/구자욱_SSG유니폼_1203_SSG제공_c', '구서명': '경기/구자욱_SSG계약서명_1203_SSG제공_c', '원계약': '경기/원태인_계약_1206_삼성제공_c',
     '이종열': '경기/이종열_원태인계약_1206_삼성제공_c', '구MVP': '경기/구자욱_KSMVP_1108', '원KS': '경기/원태인_KS5투구_뉴스1', '원투구': '경기/원태인_투구_0828_삼성제공',
     '구삼성': '경기/구자욱_세리머니_0827_삼성제공', '구KS': '경기/구자욱_KS5타격_뉴스1', '노시환': '경기/노시환_타격_세로_뉴시스', '류현진': 'KBO프로필/류현진', '페덱': '경기/페덱_환호_삼성제공',
     '홍창기': '경기/홍창기_타석_LG제공', '우승': '경기/삼성_KS우승_1108', 'p원태인': 'KBO프로필/원태인', 'p홍창기': 'KBO프로필/홍창기',
     'p박동원': 'KBO프로필/박동원', 'p정수빈': 'KBO프로필/정수빈', 'p최재훈': 'KBO프로필/최재훈', 'p배정대': 'KBO프로필/배정대_2024KT',
     '구KS득점': '경기/구자욱_KS5득점_뉴스1', '원KS5': '경기/원태인_KS5차전_1108', '구적시타': '경기/구자욱_적시타세리머니_스타뉴스', '원포효': '경기/원태인_포효_스타뉴스',
     '원손짓': '경기/원태인_손짓_삼성제공', '원결론': '경기/원태인_결론_삼성', '원투구2': '경기/원태인_투구_삼성제공', '원G': '경기/원태인_삼성_G', '원역투': '경기/원태인_역투_삼성제공', '홍주루': '경기/홍창기_주루_LG제공', '홍상체': '경기/홍창기_상체_0921_LG제공'}
def BGI(k, f=BLUR_F, pos="center 15%"): return dict(img=P[k], pos=pos, f=f)
SC = {}
def S(i, type_, **k): d = {"type": type_}; d.update(k); SC[i] = d; return d
def KEEP(i, j, **k):   # 이어지는 장면 — 앞 장면에서 보인 항목은 처음부터(at -1)
    sc = copy.deepcopy(SC[j])
    def f(o):
        if isinstance(o, dict):
            for kk in list(o):
                if kk in ('at', 'imgAt', 'nameAt', 'valAt', 'whoAt', 'tagAt', 'textAt', 'logoAt') and isinstance(o[kk], (int, float)) and o[kk] < 50: o[kk] = -1
                else: f(o[kk])
        elif isinstance(o, list):
            for v in o: f(v)
    f(sc); sc['cont'] = True; sc.update(k); SC[i] = sc; return sc
def V(v, k, at, hi=False, size=None): return dict(dict(v=v, k=k, at=at, hi=hi), **({"size": size} if size else {}))
def ST(k, v, at, hi=False): return dict(k=k, v=v, at=at, hi=hi)
def DC(img, name, at, stats=(), team=SS): return dict(img=P[img], name=name, team=team, at=at, stats=list(stats))
def DUO(i, title, cards, team=None, **k): return S(i, 'rf_duo', title=title, cards=cards, bg=TBG(team) if team else BG_NEU, noCenter=True, **k)
def BAND(i, who, vals, team='', bgk=None, **k): return S(i, 'rf_band', who=who, team=team, vals=vals, bg=BGI(bgk) if bgk else (TBG(team) if team else BG_NEU), noCenter=True, **k)
def BARS(i, title, items, mx, team=None, **k): return S(i, 'rf_bars', title=title, items=items, max=mx, bg=TBG(team) if team else BG_NEU, noCenter=True, **k)
def BI(label, v, txt, at, hi=False, valAt=None): return dict(dict(label=label, v=v, txt=txt, at=at, hi=hi), **({"valAt": valAt} if valAt is not None else {}))
def PS(i, img, name, sub, viz, stats=(), team=SS, imgAt=None, **k):
    sc = S(i, 'pstat', img=P[img], name=name, team=team, sub=sub, viz=viz, stats=list(stats), noCenter=True, bg=TBG(team), **k)
    if imgAt is not None: sc['imgAt'] = imgAt
    return sc
def STAMP(t, at=0, c='gold', size=56): return dict(type='stamp', t=t, at=at, c=c, size=size)
def STEPS(items): return dict(type='steps', items=items)
def STP(d, t, at=0, c=None): return dict(dict(d=d, t=t, at=at), **({"c": c} if c else {}))
def SP(i, img, name, bubbles, team=SS, **k): return S(i, 'speech', img=P[img], name=name, team=team, bubbles=bubbles, bg=TBG(team), **k)
def BB(date, text, at, hi=False): return dict(date=date, text=text, at=at, hi=hi)
def Q(i, text, logos, team=None, **k): return S(i, 'question', text=text, logos=logos, logoSize=k.pop('logoSize', 200), size=k.pop('size', 96), bg=TBG(team) if team else BG_NEU, **k)
def ROW(i, title, cards, **k): return S(i, 'photo_row', title=title, cards=cards, bg=BG_NEU, noCenter=True, **k)
def RC(img, name, at, **k): return dict(dict(img=P[img], name=name, at=at), **k)

P.update({'구결론': '경기/구자욱_결론_삼성', '구G': '경기/구자욱_삼성_G', '박진만': '경기/박진만_박수_0908_삼성제공', '최형우': '경기/최형우_만루포미소_0826_삼성제공', '이종열단장': '경기/이종열_단장_삼성', '구홈런': '경기/구자욱_홈런세리머니_삼성제공', 'p구자욱': 'KBO프로필/구자욱'})
def FC(img, name, at=None): return dict(dict(img=P[img], name=name), **({"at": at} if at is not None else {}))
def CNT(frm, to, at, **k): return dict(dict(type='count', **{'from': frm}, to=to, at=at), **k)
N = 66
# ── 오프닝 0~4
BAND(0, '구자욱 인스타그램 팔로워', [], bgk='구서명', fig=CNT(213000, 178000, 1, unit='명', lab0='12월 3일 이적 발표 전 · 213,000명', lab1='12월 5일 · 이틀 만에', delta='−3만 5천', dur=1.3), figY=330)
SP(1, '구삼성', '구자욱', [BB('11월 26일 · 인스타그램', '“작별 인사 아닙니다!”', 0), BB('일주일 뒤 · 12월 3일', 'SSG와 8년 308억 계약', A(1, '에스에스지와'), hi=True)])
DUO(2, '같은 겨울 · 정반대 선택', [DC('구SSG', '구자욱', 0, [ST('SSG 이적 · 8년', '308억', 0)], team='SSG'), DC('원계약', '원태인', A(2, '원태인은'), [ST('삼성 잔류 · 4년', '195억', A(2, '삼성에'), hi=True)])], chain='op')
KEEP(3, 2, title='1년에 받는 돈은 · 원태인이 더 많다')
Q(4, '팬들은 왜 화났고, 삼성은 왜 못 잡았나 · 홍창기는 어디로?', [], faces=[FC('구KS득점', '구자욱', A(4, '화가')), FC('이종열단장', '이종열 단장', A(4, '못 잡았는지')), FC('홍상체', '홍창기', A(4, '홍창기'))])
# ── 작별 인사 아닙니다 5~16 (구자욱 일주일 연표: 칸은 그 말을 할 때 하나씩)
ROWS = [('11월 26일', '“작별 인사 아닙니다” 글', 6, '작별', None), ('같은 날', 'SSG와 첫 만남', 7, '첫 만남', 'bad'), ('11월 29일', '우승 퍼레이드 불참', 8, '퍼레이드', None),
        ('12월 1일', '시상식 불참 · SSG 조건 제시', 9, '시상식', None), ('12월 2일', '단장 “내년에도” · 밤에 SSG에 OK', 10, '정작', 'bad'), ('12월 3일', '감독 잔류 호소 · SSG 발표', 11, '박진만', 'gold')]
for i in range(5, 12):   # 12/7: 연표 6칸이 두 줄 자막과 겹쳐 → 3칸씩 두 묶음(글씨 크게), 같은 사람·같은 사진이라 화면은 이어짐
    grp = ROWS[:3] if i <= 8 else ROWS[3:]
    its = [STP(d, tx, (0 if ln < i else (A(i, kw) if ln == i else 50)), c) for d, tx, ln, kw, c in grp]
    PS(i, '구KS', '구자욱', '삼성 주장 · FA', [STAMP('11월 26일 ~ 11월 29일' if i <= 8 else '12월 1일 ~ 12월 3일', 0, size=54), STEPS(its)], chain='wk')
    if i > 5: SC[i]['cont'] = True
PS(12, '구적시타', '구자욱', '삼성 · 2012~2026', [STAMP('“삼성 5번째 영구결번” 꿈', 0, size=56), STAMP('사자 문신', A(12, '사자'), size=56)])
BAND(13, '구자욱 인스타그램 팔로워', [V('21만 3천', '12월 3일 이적 전', 0), V('17만 8천', '12월 5일', A(13, '십칠만'), hi=True)], bgk='구삼성')
BAND(14, '중고거래 앱', [V('5번 유니폼', '구자욱 이름 새긴', 0), V('싸인볼', '매물 쏟아짐', A(14, '싸인볼'))], bgk='구G')
BAND(15, '삼성 팬 반응', [V('“끝맺음은 잘했어야”', '이적보다 떠나는 과정에 분노', A(15, '갈 땐'), hi=True)], team='삼성')
DUO(16, '구자욱 탓? · 삼성 탓?', [DC('구G', '구자욱', 0), DC('이종열단장', '이종열 단장', 0)], chain='bl')
# ── 삼성은 왜 못 잡았나 17~24
KEEP(17, 16, title='삼성의 마지막 제안'); SC[17]['cards'][1]['stats'] = [ST('보도 · SSG보다', '수십억 적게', A(17, '수십억'), hi=True)]
KEEP(18, 17); SC[18]['cards'][1]['stats'].append(ST('지적', '늦은 제시', A(18, '늦게')))
PS(19, '구서명', '구자욱', 'SSG · 8년 308억', [STAMP('구자욱이 꼽은 이유', 0.2, size=56), STEPS([STP('2027년', 'SSG 우승 의지', A(19, '이천이십칠')), STP('2028년', '인천 청라돔 개장', A(19, '이천이십팔'), c='gold')])], team='SSG')
SP(20, '최형우', '최형우', [BB('삼성 최고참', '“그 정도 금액이면 박수 치고 보내줘야”', A(20, '아쉽긴'), hi=True)])
BAND(21, '구자욱을 감싸는 반응', [V('“프로라면 당연”', '더 높이 평가한 팀으로', A(21, '프로'), hi=True), V('삼성 책임론', '구단에 화살', A(21, '오히려'))], team='삼성')
SP(22, '박진만', '박진만 감독', [BB('“우승이 위로가 되나?”', '“위로가 안 된다”', A(22, '우승한'), hi=True)])
SP(23, '이종열', '이종열 단장', [BB('구자욱과 마지막 통화', '“축하한다고 했다. 더 무슨 말을 하겠나”', A(23, '마지막'), hi=True)])
PS(24, '원G', '원태인', '삼성 · 투수 · FA', [STAMP('사흘 뒤, 다르게 움직인 삼성', A(24, '사흘'), size=56)])
# ── 원태인은 왜 남았나 25~35
PS(25, '원투구', '원태인', '삼성 · 투수 · FA', [STAMP('일찌감치 손 내민 NC', A(25, '엔씨'), size=58)])
BAND(26, 'NC 임선남 단장', [V('영입 추진 공개', '11월 24일', 0), V('“변수가 될 수 있다”', '구자욱 SSG행 뒤', A(26, '변수'), hi=True)], team='NC', bgk='원역투')
PS(27, '원손짓', '원태인', '삼성 · 투수 · FA', [STAMP('삼성의 제시액', 0.2, size=56), STEPS([STP('처음 · 보도', '4년 120억 안팎', A(27, '백이십')), STP('구자욱 떠난 뒤', '4년 195억', 50, c='gold')])], chain='won')
KEEP(28, 27); SC[28]['viz'][1]['items'][0]['at'] = 0; SC[28]['viz'][1]['items'][1]['at'] = A(28, '백구십오억')
BAND(29, '원태인을 데려가려면', [V('선수 1명 + 20억', '보호선수 밖 1명 + 보상금', A(29, '선수 한 명'), hi=True), V('30억', '선수 없이 보상금만', A(29, '아니면'))], bgk='원KS')
BAND(30, 'NC의 제시액', [V('195억 이상', '보도', A(30, '많은'), hi=True, size=190)], team='NC', bgk='원포효')
SP(31, '이종열', '이종열 단장', [BB('12월 6일', '“우리보다 금액이 많았던 팀이 있다고 하지 않나”', A(31, '우리보다')), BB('', '“그럼에도 우리 팀을 선택한 것은 의지다”', A(31, '원태인이'), hi=True)])
PS(32, '원투구2', '원태인', '삼성 · 투수', [STAMP('6살 · 대구 시민야구장 시구', A(32, '여섯'), size=56)])
SP(33, '원결론', '원태인', [BB('12월 6일', '“한 번도 이 유니폼을 벗고 다른 팀으로 가겠다는 생각이 없었다”', A(33, '삼성을')), BB('', '“팬들이 가장 큰 역할”', A(33, '팬들이'), hi=True)])
SP(34, 'p구자욱', '구자욱', [BB('이적 발표 전', '“원태인의 마음을 충분히 이해한다”', A(34, '원태인의')), BB('', '“행복하게 좋은 결정은 사실 없는 것 같다”', A(34, '행복'), hi=True)], team='SSG')
DUO(35, '야구 커뮤니티에서 나온 말', [DC('원KS5', '원태인', 0, [ST('삼성 잔류', '영구결번', A(35, '영구결번'), hi=True)]), DC('구KS득점', '구자욱', 0, [ST('SSG 이적', '영구결별', A(35, '영구결번'))], team='SSG')])
# ── 1년 몸값 36~45
Q(36, '1년에 받는 돈은 · 정말 원태인이 더 많을까?', [], faces=[FC('p원태인', '원태인'), FC('p구자욱', '구자욱')])
DUO(37, '총액 · 구자욱이 113억 더', [DC('구적시타', '구자욱', 0, [ST('SSG · 8년', '308억', A(37, '구자욱이'))], team='SSG'), DC('원포효', '원태인', 0, [ST('삼성 · 4년', '195억', A(37, '구자욱이'))])])
DUO(38, 'KBO 역대 최고액', [DC('구KS', '구자욱', 0, [ST('새 기록 · SSG', '8년 308억', A(38, '구자욱이'), hi=True)], team='SSG'), DC('노시환', '노시환', 0, [ST('원래 최고 · 한화', '11년 307억', A(38, '노시환'))], team='한화')])
DUO(39, '투수 역대 최고액', [DC('p원태인', '원태인', 0, [ST('새 기록 · 삼성', '4년 195억', A(39, '이십오억'), hi=True)]), DC('류현진', '류현진', 0, [ST('원래 최고 · 한화', '8년 170억', A(39, '류현진'))], team='한화')])
DUO(40, '계약 기간', [DC('구MVP', '구자욱', 0, [ST('SSG', '8년', A(40, '팔 년'))], team='SSG'), DC('원투구', '원태인', 0, [ST('삼성', '4년', A(40, '사 년'), hi=True)])])
BAND(41, '1년 평균 최고 기록', [V('37억 7500만', '김광현 · 원래 기록', A(41, '삼십칠억')), V('38억 5000만', '구자욱 · 12월 3일', 50), V('48억 7500만', '원태인 · 12월 6일', 50, hi=True)], chain='avg')
KEEP(42, 41); SC[42]['vals'][1]['at'] = A(42, '삼십팔억'); SC[42]['vals'][2]['at'] = 50
KEEP(43, 42); SC[43]['vals'][2]['at'] = A(43, '사십팔억')
DUO(44, '계약이 끝나는 해', [DC('구홈런', '구자욱', 0, [ST('2034년까지', '41살까지 보장', A(44, '마흔한'))], team='SSG'), DC('원투구2', '원태인', 0, [ST('2030년', '30살에 다시 FA', A(44, '서른'), hi=True)])])
Q(45, '삼성을 떠난 우승 멤버 · 구자욱만이 아니다', [], faces=[FC('구홈런', '구자욱'), FC('페덱', '?')])
# ── 삼성의 겨울 46~52
DUO(46, '삼성이 잃은 우승 멤버', [DC('구MVP', '구자욱', 0), DC('페덱', '페덱', A(46, '두 명'))], team=SS, chain='sw')
KEEP(47, 46); SC[47]['cards'][0]['stats'] = [ST('2026년', '타율·출루율 1위', A(47, '타율')), ST('한국시리즈', 'MVP', A(47, '엠브이피'), hi=True)]
KEEP(48, 47); SC[48]['cards'][1]['stats'] = [ST('2026년 13경기', '7승 · 2.95', A(48, '열세')), ST('12월 5일', '지바 롯데행', A(48, '지바'), hi=True)]
PS(49, '우승', '삼성', '구자욱 보상 · SSG에서', [STAMP('SSG → 삼성 보상', 0, size=60)], chain='comp')
PS(50, '우승', '삼성', '구자욱 보상 · SSG에서', [STAMP('보호선수 20명 밖 1명 + 10억', A(50, '선수 한 명'), size=58), STAMP('또는 선수 없이 15억', A(50, '선수 없이'), size=58)], chain='comp')
KEEP(51, 50); SC[51]['viz'] = SC[50]['viz'] + [STAMP('커뮤니티 · SSG 보호명단 예상', A(51, '야구 커뮤니티'), size=50)]
BAND(52, '남은 FA', [V('16명', '아직 계약 전', A(52, '남은'), hi=True, size=210)])
# ── 남은 FA·홍창기 53~63
BAND(53, 'FA 시장 3주', [V('6명 계약', '두 사람 포함', A(53, '여섯')), V('이적 1명', '구자욱', A(53, '팀을'), hi=True)])
BAND(54, 'SSG', [V('다른 팀 FA 영입 끝', '구자욱이 마지막', A(54, '다른 팀'), hi=True), V('갈 수 있는 팀 −1', '남은 16명', A(54, '남은'))], team='SSG')
ROW(55, '남은 FA 중', [RC('p배정대', 'KT 배정대 등', 0), RC('p박동원', 'LG 박동원', A(55, '박동원')), RC('p정수빈', '두산 정수빈', A(55, '정수빈')), RC('p최재훈', '한화 최재훈', A(55, '최재훈'))])
PS(56, '홍상체', '홍창기', 'LG · 외야수 · FA A등급', [STAMP('가장 관심이 쏠린 FA', A(56, '가장'), size=58)], team='LG', chain='hc', scols=3)
KEEP(57, 56); SC[57]['stats'] = [ST('2026 타율', '0.239', A(57, '타율')), ST('볼넷', '78개', A(57, '볼넷')), ST('출루율', '0.375', A(57, '볼넷'), hi=True)]
KEEP(58, 57); SC[58]['viz'] = [STAMP('2020~2026 리그 최다 볼넷 542개', A(58, '이천이십년'), size=52)]
BAND(59, '홍창기가 필요한 팀', [V('10팀 중 9위', '두산 · 1·2번 타자 득점', A(59, '두산')), V('0.203 · 최저', 'KIA · 가을야구 1·2번 출루율', 50, hi=True)], bgk='홍주루', chain='need')
KEEP(60, 59); SC[60]['vals'][1]['at'] = A(60, '기아')
DUO(61, 'KIA의 다음 목표', [DC('원KS5', '원태인', 0, [ST('KIA 제안 · 보도', '삼성 잔류', A(61, '원태인'))]), DC('홍창기', '홍창기', A(61, '홍창기'), [ST('다음 목표?', 'LG FA', A(61, '홍창기'), hi=True)], team='LG')], team='KIA')
PS(62, '홍창기', '홍창기', 'LG · 외야수 · FA A등급', [STAMP('선수 1명 + 연봉 200% 또는 연봉 300%', A(62, '엘지에'), size=48)], team='LG')
Q(63, '보상을 감수하고 · 홍창기를 데려갈 팀은?', [], faces=[FC('홍주루', '홍창기')])
# ── 마무리 64~65
DUO(64, '정리', [DC('구SSG', '구자욱', 0, [ST('KBO 최고 총액', '8년 308억', 0)], team='SSG'), DC('원계약', '원태인', A(64, '원태인은'), [ST('1년 평균 최고', '4년 195억', A(64, '원태인은'), hi=True)])], chain='end')
KEEP(65, 64, title='누구의 선택이 옳았을까요?')

def fix_duo_chains():
    i = 0
    while i < N:
        if SC[i]['type'] != 'rf_duo': i += 1; continue
        j = i
        while j + 1 < N and SC[j + 1]['type'] == 'rf_duo' and SC[j + 1].get('cont'): j += 1
        if j > i:
            fin = SC[j]['cards']
            for k in range(i, j):
                for ci, c in enumerate(SC[k]['cards']):
                    have = {(x['k'], x['v']) for x in c['stats']}
                    c['stats'] = [next(x for x in c['stats'] if (x['k'], x['v']) == (y['k'], y['v'])) if (y['k'], y['v']) in have else dict(y, at=50) for y in fin[ci]['stats']] + [x for x in c['stats'] if (x['k'], x['v']) not in {(y['k'], y['v']) for y in fin[ci]['stats']}]
        i = j + 1
fix_duo_chains()

def no_empty_start():
    for i in range(N):
        sc = SC[i]
        if sc.get('cont') or (i > 0 and sc.get('chain') and sc.get('chain') == SC[i - 1].get('chain')): continue
        if sc['type'] == 'rf_band' and sc.get('vals') and not sc.get('fig'):
            vis = [v for v in sc['vals'] if (v.get('at') or 0) < 50]
            if vis and all((v.get('at') or 0) > 0 for v in vis): vis[0]['at'] = 0
        if sc['type'] == 'speech' and sc.get('bubbles'): sc['bubbles'][0]['at'] = 0
        if sc['type'] == 'pstat' and sc.get('viz') and sc['viz'][0].get('type') == 'stamp' and (sc['viz'][0].get('at') or 0) < 50: sc['viz'][0]['at'] = 0
no_empty_start()
assert sorted(SC) == list(range(N)), [i for i in range(N) if i not in SC]
scenes = []
for i in range(N):
    sc = dict(SC[i]); sc['startLine'] = i; sc.setdefault('bg', BG_NEU)
    if sc.get('chain') is None: sc.pop('chain', None)
    scenes.append(sc)
lines = []
for d in L:
    x = {'narr': d['narr'], 'sub': d['sub']}
    if 'gapAfter' in d: x['gapAfter'] = d['gapAfter']
    lines.append(x)
lines[0]['holdAfter'] = 0.6  # 12/7 사용자: 팔로워 장면이 너무 빨리 지나감 → 숫자가 다 줄어든 화면을 2초 더
for x in lines:
    if x.get('gapAfter'): continue
    x['gapAfter'] = 0.4 if re.search(r'(요|죠|다|\?|!)$', x['narr'].strip()) else 0.3
base = json.load(open('/home/claude/wg/mg/2026-12-06_롱폼.json', encoding='utf-8'))
ep = {k: v for k, v in base.items() if k not in ('scenes', 'lines')}
ep['chapters'] = [dict(key='오프닝', title='308억 받고 욕먹는 구자욱', short='오프닝', **{'from': 0}, to=4), dict(key='작별', title='“작별 인사 아닙니다” 그 일주일', short='작별 인사', **{'from': 5}, to=16),
                  dict(key='삼성', title='삼성은 왜 못 잡았나', short='삼성', **{'from': 17}, to=24), dict(key='원태인', title='더 큰돈 마다한 원태인', short='원태인', **{'from': 25}, to=35),
                  dict(key='돈', title='1년 몸값은 원태인이 더 많다', short='1년 몸값', **{'from': 36}, to=45), dict(key='겨울', title='삼성의 겨울', short='삼성의 겨울', **{'from': 46}, to=52),
                  dict(key='FA', title='홍창기는 어디로', short='홍창기', **{'from': 53}, to=63), dict(key='마무리', title='누구의 선택이 옳았나', short='마무리', **{'from': 64}, to=65)]
ep['insertClip'] = dict(ep['insertClip'], afterLine=5)
ep['ttsTempo'] = 1.3
ep['subKeep'] = ['작별 인사 아닙니다', '영구결번과 영구결별', '수십억 원', '3만 명', '21만 명', '17만 명대', '37억 7500만', '38억 5000만', '48억 7500만', '4년, 120억', '4년, 195억', '8년, 308억', '11년, 307억', '8년, 170억', '2할 3푼 9리', '3할 7푼 5리', '2할 3리로', '1·2번 타자', '보호선수 20명', '보호선수 밖', '청라돔', '리얼글러브', '박수 치고', '5번 유니폼', '임선남 단장', '이종열 단장', '박진만 감독']
yt = dict(ep['youtube'])
yt['title'] = '"작별 인사 아닙니다" 일주일 뒤 SSG행… 삼성 팬이 분노한 진짜 이유'
yt['description'] = ('11월 26일 "작별 인사 아닙니다!"라고 글을 올린 삼성 주장 구자욱이 일주일 뒤 SSG와 8년 308억(KBO 역대 최고 총액)에 계약했어요. 이틀 만에 인스타그램 팔로워가 3만 명 넘게 줄었고, 중고거래 앱엔 구자욱 유니폼이 쏟아졌어요.\n'
                     '반면 원태인은 NC가 더 많은 금액을 불렀다는 보도에도 삼성과 4년 195억(투수 역대 최고)에 남았어요. 그런데 1년 평균으로 나누면 원태인이 48억 7500만 원으로 구자욱보다 10억 넘게 많아요.\n'
                     '삼성은 왜 구자욱을 못 잡았는지, 원태인은 왜 남았는지, 페덱까지 떠난 삼성의 겨울과 구자욱 보상, 다음 차례 홍창기의 행선지까지 정리했어요.')
yt['cta'] = '308억을 받고 떠난 구자욱과 더 큰돈을 마다하고 남은 원태인, 누구의 선택이 옳았다고 보세요? 댓글로 알려주세요.'
yt['players'] = ['구자욱', '원태인', '이종열', '박진만', '최형우', '임선남', '노시환', '류현진', '김광현', '페덱', '홍창기', '배정대', '박동원', '정수빈', '최재훈']
yt['tags'] = ['구자욱', '원태인', '구자욱 SSG', '구자욱 작별 인사', '구자욱 팔로워', '원태인 삼성 잔류', '구자욱 308억', '원태인 195억', '영구결번 영구결별', 'FA', '스토브리그', 'KBO', '프로야구', 'FA 보상선수', '남은 FA', '이종열', '박진만', '최형우', '임선남', '노시환', '류현진', '김광현', '페덱', '홍창기', '배정대', '박동원', '정수빈', '최재훈']
yt['hashtags'] = ['#구자욱', '#원태인', '#FA', '#스토브리그', '#KBO', '#프로야구', '#삼성라이온즈', '#SSG랜더스', '#홍창기', '#최형우', '#박진만', '#이종열', '#임선남', '#청라돔']
ep['youtube'] = yt
ep['source'] = '대사 = claude/원태인구자욱롱폼-대본v5-1207.md · 근거 = claude/원태인구자욱롱폼-근거-1206.md + 근거-1207추가.md'
ep.update({'mgWide': True, 'theme': 'mg', 'mgWord': 'KBO FA 2027', 'introChapter': '오프닝', 'rev': '1207-wg-v5-r1', 'lines': lines, 'scenes': scenes})
if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/wg/mg5/2026-12-06_롱폼.json'
    import os; os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump(ep, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('ok', len(lines), len(scenes))
