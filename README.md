# 우땅이를 위한 평어 도우미 (6학년 2학기)

한 선생님(우땅이)을 위해 만든 성적 평어 페이지. 성취기준별로 매우잘함·잘함·보통·노력요함을 누르면 교과·창체 평어가 나온다.
https://skyang9838-hue.github.io/wootang-pyeongeo/

원래 평어 도우미 `pyeongeo-helper`를 바탕으로 만들었고, 아래가 다르다.
- 학년·반·담임/전담 고르기 없음. 6학년 2학기 한 학급, 학생 수만 정함(기본 4명). 저장이 있으면 시작 화면 없이 바로 표.
- 성취수준 4단계(버튼 `매우·잘함·보통·노력`). 원본은 그 학교 「2026학년도 2학기 6학년 학습으로의 평가 계획(수정)」.
- 창체(자율·자치=추석한마당, 동아리=영화 동아리, 진로=현장체험학습)도 교과처럼 수준별 평어. 학생마다 1문장.
- 저장 이름 `wootang-v1` (같은 github.io 주소라 원래 판 `pyeongeo-`와 겹치지 않게).
- 나이스 엑셀 평가결과는 `매우잘함~노력요함`(띄어 써도), `A~D`, `1~4`를 읽는다. ◎○△는 안 읽음.
- 엑셀로 받기 없음.

## 데이터
- `tools/plan.json`(평가계획에서 뽑음) + `tools/out/<과목>.json`(성취기준 × 4단계 × 10문장, 모두 1,320문장)
- `PYTHONUTF8=1 python tools/build.py --write` → 검사(10개씩·ㅁ 받침 명사형 종결·길이·첫머리 겹침·중복·수준별 금지어) 통과해야 `data/pyeongeo.js`를 쓴다. 바꾸면 index.html의 `data/pyeongeo.js?v=` 숫자를 올린다.
- 문장 검토 내역: `tools/review/*.md` (12/3, 평가계획에 없는 내용·수준 어긋남 고침)

## 나이스 확장
- `extension/` = 원래 판 0.2.0과 같은 코드, 이름(우땅이 평어 → 나이스)과 붙는 주소만 다름. zip은 `PYTHONUTF8=1 python tools/pack_ext.py` → `wootang-neis.zip`, 설치 안내 `neis.html`(캡처는 원래 판 이름 그대로).
- 시험: `python -m http.server 8766` 후 `extension/test/mock-neis.html`.
