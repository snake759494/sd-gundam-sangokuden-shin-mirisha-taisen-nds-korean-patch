# 직접 빌드하기

## 준비물
- 원본 ROM `SD Gundam Sangoku Den - Brave Battle Warriors - Shin Militia Taisen (Japan).nds` (README의 해시와 일치)
- Python 3.12 이상, `pip install pillow numpy ndspy` (검수용 `py-desmume`)
- 글꼴: `docs/FONT_CREDITS.md` 참고
- 저장소에 없는 것: 일본어 원문(`work/jp/`), 번역 대본(`work/tr/`), 원문과 번역을 잇는 스크립트(`trans.py`, `ov1b.py`, `ov1s.py`)

위 대본이 없으면 저장소만으로 같은 ROM을 만들 수는 없습니다. 도구는 구조를 참고하는 용도입니다.

## 순서
1. `tools/` 를 작업 폴더의 `work/` 로 복사합니다. 스크립트는 작업 폴더 루트에서 실행합니다.
2. `python work/ext.py` 로 원본의 파일을 풉니다.
3. `python work/build.py` 로 한글판 ROM을 만듭니다.
4. `xdelta3 -e -0 -S none -s "SD Gundam Sangoku Den - Brave Battle Warriors - Shin Militia Taisen (Japan).nds" "SD Gundam Sangoku Den - Brave Battle Warriors - Shin Militia Taisen (Korean).nds" SD_Gundam_Sangokuden_Shin_Mirisha_Taisen_NDS_KO_v1.0.xdelta`

## 주요 도구
- `build.py` 전체 빌드, `mess.py`·`dump2.py` 메시지 파일, `nftr.py` 글꼴, `lint.py` 글자 폭 검사
- `gfx.py`·`tex.py`·`bg.py`·`imgs1~9.py` 그림 글자
- `emu.py`·`probe.py`·`go.py` 창 없는 에뮬레이터 조작, `stg2.py`·`evt.py`·`trial.py`·`boss.py` 스테이지·이벤트·결과·최종전 검수
