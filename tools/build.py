"""우땅이 평어: tools/plan.json + tools/out/<과목>.json → data/pyeongeo.js
검사: 수준(4단계: 0매우잘함 1잘함 2보통 3노력요함)마다 10개, 명사형 종결(ㅁ 받침+마침표), 길이 30~130, 첫머리 8자 겹침, 전체 중복,
      매우잘함에 '도움을 받아', 보통·노력요함에 '뛰어'.
쓰기: PYTHONUTF8=1 python tools/build.py --write   (과목 몇 개만 검사: python tools/build.py 국어 사회)
"""
import json, os, sys
S = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(S, '..', 'data', 'pyeongeo.js')
plan = json.load(open(os.path.join(S, 'plan.json'), encoding='utf-8'))
order = [k for k in plan.keys() if not k.startswith('_')]
only = [a for a in sys.argv[1:] if not a.startswith('--')]
if only: order = [k for k in order if k in only]
NL = 4
problems, subjects, allsent = [], [], {}

def ends_ok(x):
    if not (x.endswith('.') and len(x) > 1): return False
    c = ord(x[-2])
    return 0xAC00 <= c <= 0xD7A3 and (c - 0xAC00) % 28 in (16, 10)

for subj in order:
    p = os.path.join(S, 'out', subj + '.json')
    if not os.path.exists(p):
        problems.append(f'{subj}: 파일 없음'); continue
    got = json.load(open(p, encoding='utf-8'))
    items = []
    for it in plan[subj]:
        v = got.get(it['code'])
        if not v:
            problems.append(f"{subj} {it['code']}: 없음"); continue
        lv = []
        for L in range(NL):
            arr = [x.strip() for x in v.get(str(L), [])]
            if len(arr) != 10: problems.append(f"{subj} {it['code']} {L}: {len(arr)}개")
            heads = {}
            for x in arr:
                if not ends_ok(x): problems.append(f"{subj} {it['code']} {L} 끝말: {x[-12:]}")
                if not (30 <= len(x) <= 130): problems.append(f"{subj} {it['code']} {L} 길이 {len(x)}: {x[:20]}")
                h = x[:8]
                if h in heads: problems.append(f"{subj} {it['code']} {L} 첫머리 겹침: {h}")
                heads[h] = 1
                if x in allsent: problems.append(f"{subj} {it['code']} {L} 중복: {x[:25]}")
                allsent[x] = 1
                if L == 0 and '도움을 받아' in x: problems.append(f"{subj} {it['code']} 매우잘함에 도움: {x[:25]}")
                if L >= 2 and '뛰어' in x: problems.append(f"{subj} {it['code']} {L} 뛰어남: {x[:25]}")
            lv.append(arr)
        items.append({'code': it['code'], 'area': it['area'], 'std': it['std'], 'c': it['c'], 'v': lv})
    sj = {'name': subj, 'items': items}
    if plan[subj][0]['code'].startswith('창체'): sj['grp'] = '창체'   # 교과처럼 수준별 (원래 판 cc와 달리 활동 고르기 없음)
    subjects.append(sj)
print('문장 수', len(allsent))
print('문제', len(problems)); print('\n'.join(problems[:120]))
if '--write' in sys.argv:
    if problems and '--force' not in sys.argv:
        print('문제가 있어 쓰지 않음 (--force로 강제)'); sys.exit(1)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    data = {'title': '6학년 2학기', 'source': plan.get('_source', ''), 'levels': ['매우잘함', '잘함', '보통', '노력요함'], 'subjects': subjects}
    open(OUT, 'w', encoding='utf-8').write('window.PY_DATA = ' + json.dumps(data, ensure_ascii=False, indent=0) + ';\n')
    print('저장', OUT)
sys.exit(1 if problems else 0)
