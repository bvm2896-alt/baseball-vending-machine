# 12/6 롱폼 「원태인 195억 잔류 vs 구자욱 308억 이적」 콘티 생성기 (11/30 보류 롱폼 gen.py 틀 · 스포츠 중계 템플릿 sb_*)
import json, re, sys
SRC = '/home/claude/wg/script_v5.txt'
R = [('수십억', '수@억'), ('백십삼억', '113억'), ('백이십억', '120억'), ('두 부문 일 위', '두 부문 1위'), ('이십오억', '25억'), ('이십억', '20억'), ('삼십칠억 칠천오백만 원', '37억 7500만 원'), ('이십일만 명', '21만 명'), ('십칠만 명대', '17만 명대'), ('삼만 명', '3만 명'), ('오번 유니폼', '5번 유니폼'), ('다섯 번째', '5번째'), ('오백사십이 개', '542개'), ('십이월 일일', '12월 1일'), ('십이월 사일', '12월 4일'), ('에스엔에스', 'SNS'), ('일, 이번', '1·2번'), ('십이월 삼일', '12월 3일'), ('십이월 이일', '12월 2일'), ('십이월 오일', '12월 5일'), ('십일월 이십육일', '11월 26일'), ('십일월 이십사일', '11월 24일'),
     ('육일에', '6일에'), ('이천삼십사년', '2034년'), ('이천삼십년', '2030년'), ('이천이십팔년', '2028년'), ('이천이십칠년', '2027년'), ('이천이십육년', '2026년'), ('이천이십년', '2020년'),
     ('최대 백구십오억', '최대 195억'), ('백구십오억', '195억'), ('삼백팔억', '308억'), ('삼백칠억', '307억'), ('이백칠십구억', '279억'), ('백팔십억', '180억'), ('백칠십억', '170억'), ('백이십억', '120억'),
     ('사십팔억 칠천오백만 원', '48억 7500만 원'), ('삼십팔억 오천만 원', '38억 5000만 원'), ('삼십오억 원', '35억 원'), ('사십오억 원', '45억 원'),
     ('이십구억', '29억'), ('삼십억', '30억'), ('십오억', '15억'), ('백억', '100억'), ('십억', '10억'), ('일억', '1억'),
     ('십일 년', '11년'), ('팔 년', '8년'), ('사 년', '4년'), ('삼 년', '3년'), ('일 년', '1년'), ('삼 주', '3주'),
     ('삼할 칠푼 일리', '3할 7푼 1리'), ('사할 오푼 팔리', '4할 5푼 8리'), ('이백 퍼센트', '200%'), ('삼백 퍼센트', '300%'), ('삼할 칠푼 오리', '3할 7푼 5리'), ('이할 삼푼 구리', '2할 3푼 9리'), ('이할 삼리', '2할 3리'),
     ('이관왕', '2관왕'), ('엠브이피', 'MVP'), ('칠승 구패', '7승 9패'), ('오차전', '5차전'), ('열세 경기', '13경기'), ('칠승', '7승'), ('이쩜구오', '2.95'),
     ('마흔한 살', '41살'), ('서른 살', '30살'), ('여섯 살', '6살'), ('스무 명', '20명'), ('열여섯 명', '16명'), ('여섯 명', '6명'), ('다섯 명', '5명'),
     ('일흔여덟 개', '78개'), ('일번, 이번', '1·2번'), ('열 팀', '10팀'), ('아홉 번째', '9번째'), ('다섯 팀', '5팀'),
     ('에프에이', 'FA'), ('에이등급', 'A등급'), ('케이비오', 'KBO'), ('에스에스지', 'SSG'), ('엔씨', 'NC'), ('케이티', 'KT'), ('엘지', 'LG'), ('기아', 'KIA'), ('하놔', '한화'),
     ('마래따시피', '말했다시피'), ('수@억', '수십억')]
def conv(s):
    for a_, b_ in R: s = s.replace(a_, b_)
    return s
def sub(n):   # 11/30 mksub 와 같은 규칙: '/+' 로 이어진 조각은 한 자막 덩어리(28자 넘으면 나눔), 6자 못 되는 덩어리는 다음에 붙임
    segs = [s.strip() for s in n.split('/')]
    items = []
    for k, s in enumerate(segs):
        j = s.startswith('+'); s = s.lstrip('+').strip(); items.append([j and k > 0, conv(s).rstrip(',')])
    groups = []
    for k, (j, s) in enumerate(items):
        if j and groups: groups[-1].append(k)
        else: groups.append([k])
    txt = lambda g: ' '.join(items[k][1] for k in g)
    out = []
    for g in groups:
        cur = []
        for k in g:
            if cur and len(txt(cur + [k])) > 28: out.append(cur); cur = [k]
            else: cur.append(k)
        out.append(cur)
    res = []; k = 0
    while k < len(out):
        g = out[k]
        if len(txt(g)) < 6 and k + 1 < len(out) and len(txt(g + out[k + 1])) <= 28: out[k + 1] = g + out[k + 1]
        else: res.append(g)
        k += 1
    piece = [None] * len(items)
    for g in res:
        for k in g: piece[k] = txt(g)
    return '|'.join(piece)
def narr(l): return re.sub(r'\s*/\+\s*', ' / +', l).strip()

L = []
for l in open(SRC, encoding='utf-8'):
    l = l.rstrip('\n')
    m = re.match(r'^(\d+)\.\s(.*)$', l)
    if not m: continue
    t = m.group(2); gap = None
    g = re.search(r'⏸([\d.]+)', t)
    if g: gap = float(g.group(1)); t = t[:g.start()].strip()
    d = {'narr': narr(t), 'sub': sub(t)}
    if gap: d['gapAfter'] = gap
    L.append(d)
assert len(L) == 66, len(L)
PCS = [[p.strip().lstrip('+').strip() for p in d['narr'].split(' / ')] for d in L]
def A(i, kw):
    for k, p in enumerate(PCS[i]):
        if kw in p: return k
    raise SystemExit(f'줄 {i + 1}: "{kw}" 조각 없음 — {PCS[i]}')

