import json
L = json.load(open('lines.json'))
C = {'두산': ('#262A52', '#1C1F40'), 'KT': ('#3A3D46', '#2D3037'), 'NC': ('#2B4A73', '#213B5D'), '한화': ('#8F4A1E', '#763C17'),
     'SSG': ('#7A2420', '#621B18'), 'LG': ('#7A1F45', '#621737'), '키움': ('#5E2030', '#4A1825'), 'KIA': ('#7C2230', '#64192A'),
     '롯데': ('#1F3352', '#182842'), '삼성': ('#1F4A80', '#183B68'), 'N': ('#1E3B36', '#173029')}
ALL = ['두산', 'KT', 'NC', '한화', 'SSG', 'LG', '키움', 'KIA', '롯데', '삼성']
P = {  # photos (선수이미지 상대 경로)
    '벤자민': '경기/벤자민_투구_0527_뉴스1', '잭로그': '경기/잭로그_투구_0505_뉴스1', '세베리노': '경기/세베리노_안타_0823_뉴스1', '타카다': '경기/타카다_영입_0529_두산제공',
    '스기모토': '경기/스기모토_포효_crop', '로건': '경기/로건_투구_1005_뉴스1_c', '대니엘': '경기/대니엘_주먹_KT제공', '힐리어드': '경기/힐리어드_포효_KT제공_1280',
    '테일러': '경기/테일러_0424_NC제공_c', '블레인': '경기/블레인_영입_0701_NC제공_c', '라일리': '경기/라일리_포효_NC제공_c', '토다': '경기/도다_0128_NC제공_c',
    '데이비슨': '경기/데이비슨_손짓_키움제공', '화이트': '경기/화이트_투구_0621_뉴스1', '짐머맨': '경기/짐머맨_한화_뉴스1', '페라자': '경기/페라자_맹타_0426_뉴스1',
    '왕옌청': '경기/왕옌청_역투_0729_뉴스1', '왓슨': '경기/왓슨_계약_1111_한화제공_c', '숄텐스': '경기/숄텐스_AFP뉴스1_1120_c2',
    '타케다': '경기/타케다쇼타_SSG_뉴스1', '해치': '경기/해치_AFP뉴스1', '아빌라': '경기/아빌라_투구_0829_뉴스1_c', '에레디아': '경기/에레디아_주루_251014_뉴스1_c',
    '카라스코': '경기/카라스코_투구_LG제공', '톨허스트': '경기/톨허스트_역투_0716_뉴스1_c', '오스틴': '경기/오스틴_포효_LG제공', '케네디': '경기/케네디_역투_1014_뉴스1',
    '유토': '경기/유토_0722_뉴스1', '알칸타라': '경기/알칸타라_주먹_키움제공', '히우라': '경기/히우라_세리머니_키움제공',
    '네일': '경기/네일_주먹환호_KIA제공', '올러': '경기/올러_포효_0929_KIA제공', '카스트로': '경기/카스트로_홈런세리머니_1010_KIA제공', '시라카와': '경기/시라카와_투구_KIA제공',
    '레이예스': '경기/레이예스_211안타_1012_롯데제공', '로드리게스': 'KBO프로필/로드리게스_2026프로필', '수아레즈': '경기/수아레즈_계약_1124_두산제공', '이와시타': '경기/이와시타_영입_1129_SSG제공', '리차드슨': '경기/리차드슨_계약_1112_SSG제공', '벡': '경기/벡_계약_1105_LG제공', '후쿠타니': '경기/후쿠타니_영입_1119_키움제공_c', '비슬리': '경기/비슬리_박수_롯데제공', '이이무라': '경기/이이무라_롯데제공',
    '디아즈': '경기/디아즈_만루포세리머니_삼성제공', '후라도': '경기/후라도_박수_삼성제공', '페덱': '경기/페덱_환호_삼성제공', '사토시': '경기/사토시_삼성제공',
}
S = {}


def put(i, s, team='N'):
    s.setdefault('tc', C[team][0]); s.setdefault('tc2', C[team][1]); s['startLine'] = i; s['noCenter'] = True
    S[i] = s


def card(i, name, team, eb, tiles=(), nm=None, **kw):
    s = {'type': 'sb_card', 'img': P[name], 'team': team, 'eb': eb, 'name': nm or name, 'tiles': [dict(t) for t in tiles]}
    if len(tiles) > 2: s['tn'] = 3
    s.update(kw); put(i, s, team)


def T(l, v, at=-1, **k):
    d = {'l': l, 'v': v, 'at': at}; d.update(k); return d


OUT, KEEP = ('명단 제외', 'r'), ('보류', 'w')


def row(name, slot, at=-1, st=None, stAt=-1, team=None, val=None, nameAt=None):
    r = {'img': P[name], 'slot': slot, 'name': name, 'at': at}
    if team: r['team'] = team
    if val: r['val'] = val
    if nameAt is not None: r['nameAt'] = nameAt
    if st: r['st'], r['sc'] = st; r['stAt'] = stAt
    return r


def board(i, key, team, sub, rows, cont=False):
    s = {'type': 'sb_board', 'key': key, 'chain': key, 'team': team, 'title': team, 'sub': sub, 'rows': rows, 'wide': False}
    if cont: s['cont'] = True
    put(i, s, team)


def q(i, text, logos, ats=(0, 0), hl=(), size=None, cont=False, team='N', key=None):
    s = {'type': 'sb_q', 'text': text, 'logos': logos, 'ats': list(ats), 'hl': list(hl), 'logoAt': 0}
    if key: s['key'] = s['chain'] = key   # 21:20 사용자 '텍스트만 바뀌었는데 왜 다시 뜨냐' — 템플릿은 chain 이 같아야 화면 전환을 안 한다   # 같은 key 로 이어지면 로고·같은 글은 그대로, 바뀐 글만 나옴(20:46 사용자 '텍스트만 바뀌는데 왜 다시 생기냐')
    if size: s['logoSize'] = size
    if not logos: del s['logos']
    if cont: s['cont'] = True
    put(i, s, team)


def pan(i, key, title, els, team='N', cont=False, instant=False):
    s = {'type': 'sb_pan', 'key': key, 'chain': key, 'bk': key, 'title': title, 'ty': 158, 'els': els}
    if cont: s['cont'] = True
    if instant: s['instant'] = True
    put(i, s, team)


def tile(l, v, x, w, at, y=290, h=480, fz=150, yl=False, big=False):
    d = {'k': 'tile', 'l': l, 'x': x, 'y': y, 'w': w, 'h': h, 'vc': 'y' if yl else 'w', 'fz': fz, 'al': 'c', 'lf': 44, 'at': at, 'cur': True}
    if yl: d.update({'vz': v, 'vat': at, 'yl': True})
    else: d['v'] = v
    if big: d['big'] = True
    return d


def band(t, at, y=800):
    return {'k': 'band', 't': t, 'x': 120, 'y': y, 'w': 1680, 'h': 71, 'fz': 45, 'at': at}


def logo(team, at, x=140, y=330, w=380):
    return {'k': 'logo', 'team': team, 'x': x, 'y': y, 'w': w, 'at': at}


# ── 오프닝 0~5
op = [tile('KBO 공시', '11월 30일', 120, 820, 0), tile('명단에서 빠진 외국인', '13명', 980, 820, 1, yl=True, fz=260, big=True)]
pan(0, 'op', '2027 보류선수 명단', [op[0]], instant=True)
pan(1, 'op', '2027 보류선수 명단', [dict(op[0], at=-1), op[1]], cont=True)
pan(2, 'op', '2027 보류선수 명단', [dict(op[0], at=-1), dict(op[1], at=-1, vat=-1), band('평균자책점 2.31 투수도 명단 제외', 2)], cont=True)
q(3, '외국인을 전부 뺀 팀\n전원 남긴 팀', ALL, hl=[0], key='opq')
q(4, '우리 팀 외국인\n2027년에도 볼 수 있을까?', ALL, hl=[1], key='opq', cont=True)
q(5, '빠진 13명 중\n데려올 만한 선수는?', ALL, hl=[1], key='opq', cont=True)
# ── 보류 6~11
b6 = [tile('2026 등록', '621명', 120, 820, 1), tile('2027 보류선수 명단', '568명', 980, 820, 3, yl=True)]
pan(6, 'bo', '보류선수 명단', b6)
pan(7, 'bo', '보류선수 명단', [dict(b6[0], at=-1), dict(b6[1], at=-1, vat=-1), band('아직 계약하지 않은 FA는 명단에 없음', 1)], cont=True)
d8 = [{'k': 'doc', 't': '보류', 'x': 160, 'y': 300, 'w': 300, 'h': 320, 'at': 0}, tile('구단이 다음 시즌에도', '계약할 권리', 540, 400, 3, fz=96)]
pan(8, 'def', '보류선수 명단', d8)
pan(9, 'def', '보류선수 명단', [dict(d8[0], at=-1), dict(d8[1], at=-1), tile('명단에 남으면', '다시 잡을 뜻', 970, 400, 0, fz=96), tile('재계약', '아직 아님', 1400, 400, 4, fz=96, yl=True)], cont=True)
pan(10, 'out', '명단에서 빠진 선수', [{'k': 'pict', 'n': 4, 'x': 120, 'y': 330, 'sz': 120, 'c': 'w', 'gap': 20, 'w': 600, 'at': 1},
                                 {'k': 'ar', 'x': 800, 'y': 400, 'fz': 80, 'at': 2}, tile('어느 구단과도', '바로 계약 가능', 960, 840, 2, fz=120, yl=True)])
q(11, '외국인이\n가장 많이 빠진 팀', ['두산'], hl=[1], size=240); S[11]['logoAt'] = 3
# ── 두산 12~26
DS = '2027 보류선수 명단'
def dsrows(a0=-1, s_out=None, s_keep=None):
    return [row('벤자민', '투수', a0, st=OUT, stAt=s_out if s_out is not None else 50), row('잭로그', '투수', a0, st=OUT, stAt=s_out if s_out is not None else 50),
            row('세베리노', '타자', a0, st=OUT, stAt=s_out if s_out is not None else 50), row('타카다', '아시아쿼터', a0, st=KEEP, stAt=s_keep if s_keep is not None else 50)]
board(12, 'ds', '두산', DS, dsrows(0, s_out=1))
board(13, 'ds', '두산', DS, dsrows(-1, s_out=-1, s_keep=0), cont=True)
card(14, '타카다', '두산', '두산 · 아시아쿼터 · 보류', [T('2026', '39경기', 1), T('평균자책점', '3.21', 2, hl=True)])
# 11/30 20:18 사용자: 숨겼다가 '바로 OO예요'로 공개하지 않고 정보만 전달 → 16·29·57·68 줄 뺌(DROP)
card(15, '벤자민', '두산', '두산 · 투수 · 명단 제외', [T('4월 말', '플렉센 부상', 2), T('대체 선수', '6주짜리', 4)], nm='웨스 벤자민', chain='ben')
card(16, '벤자민', '두산', '두산 · 투수 · 명단 제외', [], nm='웨스 벤자민', chain='ben')
card(17, '벤자민', '두산', '두산 · 투수 · 명단 제외', [T('KT에서', '2022~2024', 1)], nm='웨스 벤자민', chain='ben', cont=True)
card(18, '벤자민', '두산', '두산 · 투수 · 명단 제외', [T('대체 기간', '연장', 3), T('7월 2일 정식 계약', '45만 달러', 5, hl=True)], nm='웨스 벤자민', chain='ben', cont=True)
ben = [T('2026', '24경기', 1), T('9승 7패', '', 2), T('평균자책점', '2.31', 4, hl=True)]
ben = [T('2026', '24경기', 1), T('승패', '9승 7패', 2), T('평균자책점', '2.31', 4, hl=True)]
card(19, '벤자민', '두산', '두산 · 투수 · 명단 제외', ben, nm='웨스 벤자민', chain='ben', cont=True)
card(20, '벤자민', '두산', '두산 · 투수 · 명단 제외', [dict(t, at=-1) for t in ben], nm='웨스 벤자민', chain='ben', cont=True, band={'t': '빠진 투수 중 평균자책점 가장 낮음', 'at': 2})
card(21, '잭로그', '두산', '두산 · 투수 · 명단 제외', [T('2026', '31경기', 1), T('이닝', '165.1', 2), T('평균자책점', '4.25', 5, hl=True)])
card(22, '세베리노', '두산', '두산 · 타자 · 명단 제외', [T('7월 영입', '카메론 대신', 2), T('몸값', '20만 달러', 3, hl=True)], chain='sev')
card(23, '세베리노', '두산', '두산 · 타자 · 명단 제외', [T('출신', '도미니카', 0), T('타율', '0.289', 4), T('홈런', '7개', 5, hl=True)], chain='sev', cont=True)
t24 = tile('언론 전망', '외국인 전부 교체 고민', 600, 1200, 3, y=270, h=250, fz=100)
pan(24, 'dsx', '두산 외국인', [logo('두산', 0), t24], team='두산')
pan(25, 'dsx', '두산 외국인', [dict(logo('두산', 0), at=-1), dict(t24, at=-1), tile('결국', '3명 모두 명단 제외', 600, 1200, 1, y=550, h=250, fz=110, yl=True)], team='두산', cont=True)
q(26, '외국인이\n2명씩 빠진 팀', [], hl=[1])
# ── KT 27~36
def ktrows(s_sug=50, s_log=50, s_keep=50, sug_name=True):
    r = [row('힐리어드', '타자', -1, st=KEEP, stAt=s_keep), row('대니엘', '투수', -1, st=KEEP, stAt=s_keep),
         row('로건', '투수', -1, st=OUT, stAt=s_log), row('스기모토', '아시아쿼터', -1, st=OUT, stAt=s_sug)]
    return r
kt0 = ktrows(); [r.update(at=0) for r in kt0]
HID = lambda slot, name, team, stAt: {'img': None, 'slot': slot, 'name': name, 'team': team, 'at': 0, 'st': OUT[0], 'sc': OUT[1], 'stAt': stAt}
k27 = [dict(r, at=0) for r in ktrows(s_sug=4)]
board(27, 'kt', 'KT', DS, k27)
card(28, '스기모토', 'KT', 'KT · 아시아쿼터 · 명단 제외', [], chain='sug', band={'t': '처음 생긴 아시아쿼터 자리로 입단', 'at': 1})
card(29, '스기모토', 'KT', 'KT · 아시아쿼터 · 명단 제외', [], chain='sug')
card(30, '스기모토', 'KT', 'KT · 아시아쿼터 · 명단 제외', [T('2026', '73경기', 1), T('홀드', '25개', 2, hl=True), T('아시아쿼터', '첫 타이틀', 5)], chain='sug', cont=True)
card(31, '스기모토', 'KT', 'KT · 아시아쿼터 · 명단 제외', [T('소프트뱅크', '육성 3순위 지명', 3, hl=True)], chain='sug', cont=True, band={'t': 'KT를 떠남', 'at': 5})  # 21:23 사용자 '홀드 25개는 왜 남긴거야?' — 이 줄 대사와 상관없는 칸은 남기지 않는다
board(32, 'kt2', 'KT', DS, ktrows(s_sug=-1, s_log=2))
put(32, dict(S[32], rows=[dict(r, at=0) for r in S[32]['rows']]), 'KT')
card(33, '로건', 'KT', 'KT · 투수 · 명단 제외', [T('2025', 'NC', 2)], nm='로건 앨런', chain='log')
card(34, '로건', 'KT', 'KT · 투수 · 명단 제외', [T('보쉴리 부상', '6주 대체', 2), T('7월 18일 정식 계약', '42만 5천 달러', 5, hl=True)], nm='로건 앨런', chain='log', cont=True)
card(35, '로건', 'KT', 'KT · 투수 · 명단 제외', [T('2026', '17경기', 0), T('승패', '7승 5패', 1), T('평균자책점', '3.59', 3, hl=True)], nm='로건 앨런', chain='log', cont=True)
board(36, 'kt3', 'KT', DS, [dict(r, at=0) for r in ktrows(s_sug=-1, s_log=-1, s_keep=1)])
S[36]['rows'][0]['val'] = '44홈런'
# ── NC 37~46
def ncrows(s_out=50, s_keep=50):
    return [row('라일리', '투수', -1, st=KEEP, stAt=s_keep), row('토다', '아시아쿼터', -1, st=KEEP, stAt=s_keep),
            row('테일러', '투수', -1, st=OUT, stAt=s_out), row('블레인', '타자', -1, st=OUT, stAt=s_out)]
board(37, 'nc', 'NC', DS, [dict(r, at=1) for r in ncrows()])
board(38, 'nc', 'NC', DS, ncrows(s_out=3), cont=True)
card(39, '테일러', 'NC', 'NC · 투수 · 명단 제외', [T('2026', '7승', 2), T('마지막 등판', '8월 30일', 3), T('부상', '어깨', 4, hl=True)], nm='커티스 테일러', chain='tay')
card(40, '테일러', 'NC', 'NC · 투수 · 명단 제외', [T('2026', '7승', -1), T('마지막 등판', '8월 30일', -1), T('부상', '어깨', -1, hl=True)], nm='커티스 테일러', chain='tay', cont=True, band={'t': '남은 시즌은 클레빈저', 'at': 1})
cds = lambda vA, vB, aA, aB, vat=50: {'type': 'sb_cards', 'key': 'nc2', 'chain': 'nc2', 'title': 'NC의 타자 교체', 'sub': '2026년 7월', 'cards': [
    {'img': P['데이비슨'], 'slot': '내보냄', 'name': '데이비슨', 'at': aA, 'valAt': vat, 'val': vA},
    {'img': P['블레인'], 'slot': '데려옴', 'name': '블레인 크림', 'at': aB, 'valAt': vat, 'val': vB}]}
put(41, cds('', '', 2, 3), 'NC')
card(42, '블레인', 'NC', 'NC · 타자 · 명단 제외', [T('2026', '66경기', 1), T('홈런', '10개', 2), T('타율', '0.254', 4)], nm='블레인 크림')
card(43, '데이비슨', '키움', '키움 · 타자 · 7월 NC에서 방출', [T('키움에서', '61경기', 2), T('홈런', '20개', 3, hl=True)], chain='dav')
card(44, '데이비슨', '키움', '키움 · 타자 · 7월 NC에서 방출', [T('9월 이후 타율', '0.366', 2, hl=True), T('9월 이후 홈런', '12개', 3)], chain='dav', cont=True)
# 11/30 20:23 사용자: '홈런 두 배' 하다 마는 줄 ✗ → 결과(데이비슨은 잘 쳤고 블레인은 빠짐)를 말함
s45 = cds('키움에서 20홈런', '10홈런 · 명단 제외', -1, -1); s45['title'] = 'NC 타자 교체 결과'; s45['key'] = s45['chain'] = 'nc3'
s45['cards'][0]['valAt'] = 2; s45['cards'][1]['valAt'] = 4
put(45, s45, 'NC')
board(46, 'nc4', 'NC', DS, [dict(r, at=0) for r in ncrows(s_out=-1, s_keep=4)])
S[46]['rows'][0]['val'] = '8승 1패 · 2.69'
# ── 한화 47~54
def hhrows(s_out=50, s_keep=50):
    return [row('페라자', '타자', -1, st=KEEP, stAt=s_keep), row('왕옌청', '아시아쿼터', -1, st=KEEP, stAt=s_keep),
            row('화이트', '투수', -1, st=OUT, stAt=s_out), row('짐머맨', '투수', -1, st=OUT, stAt=s_out)]
board(47, 'hh', '한화', DS, [dict(r, at=1) for r in hhrows()])
pan(48, 'hhr', '한화 정규시즌 순위', [logo('한화', 0), tile('2025', '2위', 600, 580, 2, fz=230), tile('2026', '9위', 1220, 580, 4, fz=230, yl=True)], team='한화')
hc = lambda vat, at: {'type': 'sb_cards', 'key': 'hhn', 'chain': 'hhn', 'title': '한화 새 외국인 투수', 'sub': '2027 시즌', 'cards': [
    {'img': P['숄텐스'], 'slot': '투수', 'name': '숄텐스', 'at': at[0], 'valAt': vat[1], 'val': '87만 5천 달러'},
    {'img': P['왓슨'], 'slot': '투수', 'name': '트로이 왓슨', 'at': at[1], 'valAt': vat[0], 'val': '100만 달러'}]}
put(49, hc((50, 50), (3, 4)), '한화')
# 20:5x 검수: '다음은 한화예요' 명단판이 1.4초 만에 카드로 바뀜 → 그 줄부터 같은 카드 화면(제목만 먼저), 다음 줄에서 카드가 나옴
put(47, dict(hc((50, 50), (50, 50))), '한화'); S[49]['cont'] = True
s50 = hc((1, 3), (-1, -1)); s50['cont'] = True; put(50, s50, '한화')
board(51, 'hh2', '한화', DS, [dict(r, at=0) for r in hhrows(s_out=4)])
card(52, '화이트', '한화', '한화 · 투수 · 명단 제외', [T('2026', '25경기', 1), T('승패', '8승 12패', 2), T('평균자책점', '3.98', 4)], nm='오웬 화이트')
card(53, '짐머맨', '한화', '한화 · 투수 · 명단 제외', [T('2026', '14경기', 1), T('승리', '0승', 2, hl=True), T('평균자책점', '10.23', 4)])
board(54, 'hh3', '한화', DS, [dict(r, at=0) for r in hhrows(s_out=-1, s_keep=1)])
S[54]['rows'][0]['val'] = '20홈런'; S[54]['rows'][1]['val'] = '11승'
# ── SSG 55~66
def ssrows(s_out=50, s_keep=50):
    return [row('아빌라', '투수', -1, st=KEEP, stAt=s_keep), row('에레디아', '타자', -1, st=KEEP, stAt=s_keep),
            row('타케다', '아시아쿼터', -1, st=OUT, stAt=s_out), row('해치', '투수', -1, st=OUT, stAt=s_out)]
s55 = [dict(r, at=1) for r in ssrows()]
board(55, 'ss', 'SSG', DS, s55)
s56 = [dict(r, at=-1) for r in s55]; s56[2]['stAt'] = 4
board(56, 'ss', 'SSG', DS, s56, cont=True)
card(57, '타케다', 'SSG', 'SSG · 아시아쿼터 · 명단 제외', [], nm='타케다 쇼타', chain='tak')
card(58, '타케다', 'SSG', 'SSG · 아시아쿼터 · 명단 제외', [T('일본 통산', '66승', 0), T('일본시리즈 우승', '6번', 2, hl=True)], nm='타케다 쇼타', chain='tak')
card(59, '타케다', 'SSG', 'SSG · 아시아쿼터 · 명단 제외', [T('KBO 2026', '28경기', 1), T('승패', '2승 10패', 2), T('평균자책점', '7.41', 4, hl=True)], nm='타케다 쇼타', chain='tak', cont=True)
card(60, '타케다', 'SSG', 'SSG · 아시아쿼터 · 명단 제외', [T('8월', '2군행', 0), T('9월부터', '불펜 등판', 2, hl=True)], nm='타케다 쇼타', chain='tak', cont=True)  # 21:23 대사와 상관없는 기록 칸 남기지 않기
card(61, '해치', 'SSG', 'SSG · 투수 · 명단 제외', [], nm='토마스 해치', chain='hat')
pan(62, 'ss13', 'SSG 2026', [logo('SSG', 0), tile('구단 역사상 최다', '13연패', 600, 1200, 2, fz=230, yl=True)], team='SSG')
card(63, '해치', 'SSG', 'SSG · 투수 · 명단 제외', [T('미치 화이트', '어깨 부상', 2), T('6월 6일 영입', '59만 달러', 4, hl=True)], nm='토마스 해치', chain='hat', cont=True)  # 20:32 사용자 '왜 보여주나 싶을 정도로 빠르게 지나가' → 해치 카드가 이어지게
card(64, '해치', 'SSG', 'SSG · 투수 · 명단 제외', [T('2026', '8경기', 2), T('승패', '2승 4패', 3), T('평균자책점', '6.02', 5, hl=True)], nm='토마스 해치', chain='hat', cont=True)
board(65, 'ss2', 'SSG', DS, [dict(r, at=0) for r in ssrows(s_out=-1, s_keep=3)])
S[65]['rows'][0]['val'] = '평균자책점 1.44'
q(66, '외국인이\n1명씩 빠진 팀', [], hl=[1])
# ── LG 67~71
card(67, '카라스코', 'LG', 'LG · 투수 · 명단 제외', [T('LG 영입', '7월 22일', 1), T('메이저리그 통산', '112승', 3, hl=True)], nm='카를로스 카라스코', chain='car')
card(68, '카라스코', 'LG', 'LG · 투수 · 명단 제외', [], nm='카를로스 카라스코', chain='car')
card(69, '카라스코', 'LG', 'LG · 투수 · 명단 제외', [T('8월 1일 데뷔전', '7이닝 퍼펙트', 3, hl=True)], nm='카를로스 카라스코', chain='car', cont=True)
card(70, '카라스코', 'LG', 'LG · 투수 · 명단 제외', [T('2026', '11경기', 2), T('승패', '6승 3패', 3), T('평균자책점', '4.05', 5)], nm='카를로스 카라스코', chain='car', cont=True)
board(71, 'lg2', 'LG', DS, [row('톨허스트', '투수', 1, st=KEEP, stAt=1, val='12승'), row('오스틴', '타자', 3, st=KEEP, stAt=3, val='41홈런'),
                            row('케네디', '아시아쿼터', 5, st=KEEP, stAt=5), row('카라스코', '투수', 0, st=OUT, stAt=0)])
# ── 키움 72~78
def kwrows(s_out=50, s_keep=50):
    return [row('알칸타라', '투수', -1, st=KEEP, stAt=s_keep), row('히우라', '타자', -1, st=KEEP, stAt=s_keep),
            row('데이비슨', '타자', -1, st=KEEP, stAt=s_keep), row('유토', '아시아쿼터', -1, st=OUT, stAt=s_out)]
board(72, 'kw', '키움', DS, [dict(r, at=1) for r in kwrows()])
board(73, 'kw', '키움', DS, kwrows(s_out=2), cont=True)
card(74, '유토', '키움', '키움 · 아시아쿼터 · 명단 제외', [T('몸값', '13만 달러', 1)], nm='가나쿠보 유토', chain='yu')
yut = [T('세이브', '14개', 1), T('홀드', '12개', 2)]
card(75, '유토', '키움', '키움 · 아시아쿼터 · 명단 제외', yut, nm='가나쿠보 유토', chain='yu', cont=True, band={'t': '외국인 첫 10세이브·10홀드', 'at': 5})
card(76, '유토', '키움', '키움 · 아시아쿼터 · 명단 제외', [T('세이브', '14개', -1), T('홀드', '12개', -1), T('8월 이후 평균자책점', '12.34', 3, hl=True)], nm='가나쿠보 유토', chain='yu', cont=True)
board(77, 'kw2', '키움', DS, [dict(r, at=0) for r in kwrows(s_out=-1)])
for k, r in enumerate(S[77]['rows'][:3]): r['stAt'] = [1, 2, 5][k]
card(78, '알칸타라', '키움', '키움 · 투수 · 보류', [T('2026', '9승 9패', 1), T('평균자책점', '3.87', 2, hl=True)])
q(79, '외국인을\n한 명도 빼지 않은 팀', [], hl=[1])
# ── 전원 보류 80~85
pan(80, 'all3', '외국인 전원 보류', [logo('KIA', 0, x=200, y=300, w=360), logo('롯데', 1, x=780, y=300, w=360), logo('삼성', 2, x=1360, y=300, w=360), dict(band('세 팀 모두 외국인을 한 명도 빼지 않음', 5, y=760), al='c')])
board(81, 'kia', 'KIA', DS, [row('네일', '투수', 3, st=KEEP, stAt=9), row('올러', '투수', 4, st=KEEP, stAt=9), row('카스트로', '타자', 6, st=KEEP, stAt=9), row('시라카와', '아시아쿼터', 7, st=KEEP, stAt=9)])
board(82, 'lt', '롯데', DS, [row('레이예스', '타자', 1, st=KEEP, stAt=5), row('로드리게스', '투수', 2, st=KEEP, stAt=5), row('비슬리', '투수', 3, st=KEEP, stAt=5), row('이이무라', '아시아쿼터', 4, st=KEEP, stAt=5)])
card(83, '레이예스', '롯데', '롯데 · 타자 · 재계약', [T('재계약 발표', '11월 26일', 1), T('총액', '180만 달러', 2, hl=True)], nm='빅터 레이예스')
board(84, 'sm', '삼성', DS, [row('디아즈', '타자', 3, st=KEEP, stAt=7, val='26홈런 · 129타점'), row('후라도', '투수', 4, st=KEEP, stAt=7), row('페덱', '투수', 5, st=KEEP, stAt=7), row('사토시', '아시아쿼터', 6, st=KEEP, stAt=7)])
pan(85, 'rule', 'KIA · 삼성', [logo('KIA', 0, x=180, y=270, w=240), logo('삼성', 1, x=180, y=540, w=240), tile('4명 모두에게', '재계약할 뜻 전달', 560, 1240, 3, h=230, fz=100, y=280), tile('이제 남은 것', '연봉 협상', 560, 1240, 6, h=230, fz=120, y=540, yl=True)])
pan(86, 'rule2', '선수가 재계약을 거절하면', [tile('원소속팀이 풀어 주지 않으면', 'KBO 다른 팀 5년 불가', 120, 1680, 4, h=250, fz=110, y=280),
                                     tile('미국 · 일본', '갈 수 있음', 120, 1680, 7, h=250, fz=110, y=560, yl=True)])
# ── 빈자리 87~97
q(87, '빠진 자리는\n누가 채울까?', ALL, hl=[1], key='gapq')
q(88, '벌써 새 외국인과\n계약한 팀', ALL, hl=[1], cont=True, key='gapq')
card(89, '수아레즈', '두산', '두산 · 새 외국인 투수 · 좌완', [T('메이저리그', '23승', 3), T('11월 24일 계약', '100만 달러', 5, hl=True)], nm='호세 수아레즈')
put(90, {'type': 'sb_cards', 'key': 'hhn2', 'chain': 'hhn2', 'title': '한화 새 외국인 투수', 'sub': '화이트 · 짐머맨 자리', 'cards': [
    {'img': P['숄텐스'], 'slot': '투수', 'name': '숄텐스', 'at': 2, 'valAt': 2, 'val': '87만 5천 달러'},
    {'img': P['왓슨'], 'slot': '투수', 'name': '트로이 왓슨', 'at': 3, 'valAt': 3, 'val': '100만 달러'}]}, '한화')
put(91, {'type': 'sb_cards', 'key': 'ssn', 'chain': 'ssn', 'title': 'SSG 새 외국인', 'sub': '2027 시즌', 'cards': [
    {'img': P['리차드슨'], 'slot': '투수', 'name': '리차드슨', 'at': 1, 'valAt': 2, 'val': '100만 달러'},
    {'img': P['이와시타'], 'slot': '아시아쿼터', 'name': '이와시타 다이키', 'at': 5, 'valAt': 6, 'val': '15만 달러'}]}, 'SSG')
card(92, '벡', 'LG', 'LG · 새 외국인 투수', [T('최고 구속', '158km', 1), T('11월 5일 계약', '87만 8천 달러', 3, hl=True)], nm='트리스탄 벡')
card(93, '후쿠타니', '키움', '키움 · 새 아시아쿼터 투수', [T('일본 통산', '28승', 4), T('연봉', '20만 달러', 6, hl=True)], nm='후쿠타니 고지')
pan(94, 'yet', '11월 30일 기준', [logo('KT', 1, x=200, y=300, w=340), logo('NC', 2, x=640, y=300, w=340), tile('새 외국인 계약 발표', '아직 없음', 1080, 720, 5, h=340, fz=120, y=300, yl=True)])
put(95, {'type': 'sb_cards', 'key': 're', 'chain': 're', 'title': '재계약을 마친 선수', 'sub': '명단에 남은 선수 중', 'cards': [
    {'img': P['오스틴'], 'slot': 'LG', 'name': '오스틴', 'at': 1, 'valAt': 50, 'val': '200만 달러'},
    {'img': P['아빌라'], 'slot': 'SSG', 'name': '아빌라', 'at': 1, 'valAt': 50, 'val': '2년 310만 달러'}]}, 'N')
put(96, {'type': 'sb_cards', 'key': 're', 'chain': 're', 'title': '재계약을 마친 선수', 'sub': '명단에 남은 선수 중', 'cont': True, 'cards': [
    {'img': P['오스틴'], 'slot': 'LG', 'name': '오스틴', 'at': -1, 'valAt': 1, 'val': '200만 달러'},
    {'img': P['아빌라'], 'slot': 'SSG', 'name': '아빌라', 'at': -1, 'valAt': 4, 'val': '2년 310만 달러'}]}, 'N')
put(97, {'type': 'sb_cards', 'key': 'rekw', 'chain': 'rekw', 'title': '키움 재계약', 'sub': '명단에 남은 세 명 모두', 'cards': [
    {'img': P['알칸타라'], 'slot': '투수', 'name': '알칸타라', 'at': 1, 'valAt': 50, 'val': ''},
    {'img': P['데이비슨'], 'slot': '타자', 'name': '데이비슨', 'at': 2, 'valAt': 50, 'val': ''},
    {'img': P['히우라'], 'slot': '타자', 'name': '히우라', 'at': 3, 'valAt': 50, 'val': ''}]}, '키움')
# ── 마무리 98~102
q(98, '2027 보류선수 명단\n정리', ALL, hl=[0])
# 21:31 사용자 '꼭 이렇게 작게 나오게 해야돼?'(엔딩 4명 줄 목록) → 화면 전체에 사진 액자 4개 + 아래 기록 칸, 크게
END4 = [('벤자민', '두산 · 투수', '평균자책점 2.31'), ('로건', 'KT · 투수', '7승'), ('테일러', 'NC · 투수', '7승'), ('카라스코', 'LG · 투수', '데뷔전 7이닝 퍼펙트')]
def endels(ph_at, v_at):
    els = []
    for k, (nm, sl, v) in enumerate(END4):
        x = 160 + k * 410
        els.append({'k': 'ph', 'img': P[nm], 'cap': nm, 'x': x, 'y': 250, 'w': 370, 'h': 450, 'at': ph_at[k]})
        els.append(dict(tile(sl, v, x, 370, v_at[k], y=720, h=160, fz=60), vc='y', al='c', cur=False))
    return els
pan(99, 'end', '명단에서 빠진 선수', endels([1, 1, 2, 2], [3, 3, 3, 3]))
pan(100, 'end', '명단에서 빠진 선수', [dict(e, at=-1) for e in endels([1, 1, 2, 2], [3, 3, 3, 3])], cont=True)
q(101, '여러분은\n누구를 데려오고 싶으세요?', ALL, hl=[1], key='endq')
q(102, '댓글로\n알려 주세요', ALL, hl=[1], cont=True, key='endq')

missing = [i for i in range(len(L)) if i not in S]
assert not missing, missing
# 11/30 20:00 사용자: 보류 설명(6~10)은 영상 맨 마지막(마무리 앞)으로
ORDER = list(range(0, 6)) + list(range(11, 98)) + list(range(6, 11)) + list(range(98, 103))
assert sorted(ORDER) == list(range(len(L)))
ORDER0 = ORDER[:]
ORDER = [i for i in ORDER if not L[i].get('drop')]
lines = []
for i in ORDER:
    d = L[i]; x = {'narr': d['narr'], 'sub': d['sub']}
    if 'gapAfter' in d: x['gapAfter'] = d['gapAfter']
    lines.append(x)
scenes = []
for n, i in enumerate(ORDER):
    s = dict(S[i]); s['startLine'] = n; scenes.append(s)
pos = {i: n for n, i in enumerate(ORDER)}
chapters = [('오프닝', '외국인 13명이 빠졌다', 0, 5), ('두산', '두산 — 외국인 3명 전원 제외', 11, 26), ('KT', 'KT — 홀드왕 스기모토·로건', 27, 36),
            ('NC', 'NC — 테일러·블레인', 37, 46), ('한화', '한화 — 화이트·짐머맨', 47, 54), ('SSG', 'SSG — 타케다·해치', 55, 66), ('LG', 'LG — 카라스코', 67, 71),
            ('키움', '키움 — 유토', 72, 79), ('전원 보류', 'KIA·롯데·삼성은 전원 보류', 80, 86), ('빈자리', '빠진 자리는 누가 채우나', 87, 97), ('보류', '보류선수 명단이란', 6, 10), ('마무리', '누구를 데려오고 싶나', 98, 102)]
chapters = [(k, tt, pos[a_], pos[b_]) for k, tt, a_, b_ in chapters]
# 11/30 20:02 사용자 "흐름이 너무 빨라.. 말 속도는 좋은데 마침표 다음에 텀이 조금만 더 길었으면": 문장이 끝나는 줄 뒤 쉼을 늘린다
import re as _re
CONN = ('는데요', '고요', '데요', '는데', '지만', '고', '며', ',', '고는')
# 11/30 20:12 사용자: 마침표로 끝나는 줄 0.4초, ⏸ 표시한 줄 0.5초
for x in lines:
    if x.get('gapAfter') == 0.4: x['gapAfter'] = 0.5
for x in lines:
    n_ = x['narr'].strip()
    if x.get('gapAfter'): continue
    # 20:52 사용자 '줄 바뀔 때 텀이 왜 이렇게 짧아'(~고요·~는데요 줄 뒤 0.12초) → '요'로 끝나는 줄은 전부 0.4, 이어지는 줄(~고·~며·~지만)도 0.3
    if _re.search(r'(요|죠|다|\?|!)$', n_): x['gapAfter'] = 0.4
    else: x['gapAfter'] = 0.3
vmap = {i: n for n, i in enumerate(ORDER0)}  # 지난 콘티(뺀 줄 포함) 줄 번호 → 음성 재사용
# 21:28 사용자 '세이브랑 홀드를 처음부터 저 크기로 나오게 해': 같은 사람 카드 묶음(chain)에서 칸이 3개가 되는 장면이 있으면 묶음 전체를 처음부터 3칸 크기로
k_ = 0
while k_ < len(scenes):
    if scenes[k_]['type'] == 'sb_card':
        j_ = k_ + 1
        while j_ < len(scenes) and scenes[j_]['type'] == 'sb_card' and scenes[j_].get('cont') and scenes[j_].get('chain') == scenes[k_].get('chain'): j_ += 1
        if any(len(x['tiles']) >= 3 for x in scenes[k_:j_]):
            for x in scenes[k_:j_]: x['tn'] = 3
        k_ = j_
    else: k_ += 1
# 20:49 사용자 '내보냄 데려옴 이런 ai같은 서브자막 쓰지 말라고했지' → 두세 장 카드의 작은 설명 글(sub)·나레이션을 되풀이하는 칸 이름(slot) 빼기
for s in scenes:
    if s['type'] == 'sb_cards':
        s.pop('sub', None)
        if s.get('key') in ('nc2', 'nc3', 'hhn', 'hhn2', 'rekw'):
            for c in s['cards']: c.pop('slot', None)
    if s.get('key') == 'end': s.pop('sub', None)
ep = {'theme': 'mg', 'sb': True, 'date': '2026-11-30', 'gameDate': '2026-11-30', 'series': '야구롱폼', 'focusTeam': '', 'speed': 1.0, 'ttsApi': True, 'ttsVoice': 'A',
      'ttsWhole': False, 'ttsTempo': 1.2, 'ttsTempoSlow': 1.15, 'rev': '1130-bo-v1', 'topic': '2027보류선수명단', 'endcardSec': 14,
      'insertClip': {'file': '구독영상_1123.mp4', 'afterLine': 6, 'vol': 0.9, 'outHold': 0.7, 'outWipe': 0.5},
      'gapScale': 0.5, 'joinPauseMax': 0.06, 'subKeep': ['웨스 벤자민', '로건 앨런', '커티스 테일러', '블레인 크림', '트로이 왓슨', '오웬 화이트', '타케다 쇼타', '토마스 해치', '미치 화이트', '카를로스 카라스코', '가나쿠보 유토', '호세 수아레즈', '이와시타 다이키', '트리스탄 벡', '후쿠타니 고지', '독립리그 MVP', '보류선수 명단', '새 투수', '새 외국인', '정식 계약', '대체 선수', '한 명도', '한 번도', '두 자리를', '평균자책점 2.31', '평균자책점 2.69'], 'pauseMax': 0.45, 'sentPauseMin': 0.4, 'clausePauseMin': 0.3, 'ttsCharsOk': 7000, 'totalSec': 480,
      'chapters': [{'key': k, 'title': t, 'short': k, 'from': a, 'to': b} for k, t, a, b in chapters],
      'lines': lines, 'scenes': scenes,  'thumb': {}, 'mascot': False,
      'source': '대사 = claude/보류선수롱폼-대본v1-1130.md(+확인 수정) · 근거 = claude/보류선수롱폼-근거-1130.md',
      'youtube': {'title': '각 구단 보류명단 떴다 | 외국인 13명 풀렸다',
        'description': "KBO가 11월 30일 2027년 보류선수 명단을 공시했어요. 10개 구단 외국인 중 명단에서 빠진 선수는 13명이에요.\n두산은 외국인 3명을 전부 뺐고, KIA·롯데·삼성은 한 명도 빼지 않았어요. 팀마다 누가 빠지고 누가 남았는지, 빠진 자리는 누구로 채웠는지 정리했어요.\n명단에서 빠진 선수는 이제 KBO 어느 구단과도 계약할 수 있어요.",
        'cta': '빠진 13명 중 응원하는 팀에 데려오고 싶은 선수가 있으면 댓글로 알려주세요.',
        'prev': '10개 구단 역대 최악의 외국인',
        'hashtags': ["#보류선수", "#보류선수명단", "#외국인선수", "#스토브리그", "#KBO", "#프로야구", "#벤자민", "#스기모토", "#카라스코", "#네일", "#올러", "#카스트로", "#시라카와", "#디아즈", "#레이예스"],
        'teams': ['두산 베어스', 'KT 위즈', 'NC 다이노스', '한화 이글스', 'SSG 랜더스', 'LG 트윈스', '키움 히어로즈', 'KIA 타이거즈', '롯데 자이언츠', '삼성 라이온즈'],
        'players': ["타카다", "웨스 벤자민", "잭로그", "세베리노", "호세 수아레즈", "스기모토", "로건 앨런", "대니엘", "힐리어드", "커티스 테일러", "블레인 크림", "클레빈저", "데이비슨", "라일리", "토다", "숄텐스", "트로이 왓슨", "오웬 화이트", "짐머맨", "페라자", "왕옌청", "타케다 쇼타", "토마스 해치", "아빌라", "에레디아", "리차드슨", "이와시타 다이키", "카를로스 카라스코", "톨허스트", "오스틴", "케네디", "트리스탄 벡", "가나쿠보 유토", "알칸타라", "히우라", "후쿠타니 고지", "네일", "올러", "카스트로", "시라카와", "레이예스", "로드리게스", "비슬리", "이이무라", "디아즈", "후라도", "페덱", "사토시"],
        'tags': ["보류선수 명단", "2027 보류선수", "외국인 선수", "스토브리그", "KBO", "프로야구", "타카다", "웨스 벤자민", "잭로그", "세베리노", "호세 수아레즈", "스기모토", "로건 앨런", "대니엘", "힐리어드", "커티스 테일러", "블레인 크림", "클레빈저", "데이비슨", "라일리", "토다", "숄텐스", "트로이 왓슨", "오웬 화이트", "짐머맨", "페라자", "왕옌청", "타케다 쇼타", "토마스 해치", "아빌라", "에레디아", "리차드슨", "이와시타 다이키", "카를로스 카라스코", "톨허스트", "오스틴", "케네디", "트리스탄 벡", "가나쿠보 유토", "알칸타라", "히우라", "후쿠타니 고지", "네일", "올러", "카스트로", "시라카와", "레이예스", "로드리게스", "비슬리", "이이무라", "디아즈", "후라도", "페덱", "사토시"]}}
json.dump(ep, open('2026-11-30_롱폼.json', 'w'), ensure_ascii=False, indent=0)
print('ok', len(lines), len(ep['scenes']))
