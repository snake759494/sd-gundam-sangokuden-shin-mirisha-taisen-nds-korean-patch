# SD건담 삼국전 Brave Battle Warriors 신 미리샤 대전 (NDS) 비공식 한글패치

NDS 일본판 **SDガンダム三国伝 Brave Battle Warriors 真三璃紗大戦 (B3GJ)** 비공식 한국어 패치입니다. 이 저장소에는 제작 도구와 기술 문서만 있고, 패치 파일(xdelta)은 [Releases](../../releases)에서 받을 수 있습니다. 게임 원본·일본어 원문·번역 대본은 포함하지 않습니다.

![타이틀](docs/images/01_title.png)

## 게임 소개

반다이남코게임스가 2010년 12월 2일 일본에 발매한 닌텐도 DS용 액션 게임입니다. 『삼국지연의』의 영웅을 건담으로 그린 SD건담 삼국전이 원작이며, 애니메이션 줄거리를 따라 유비·조조·손권 세력의 싸움을 체험합니다. 무장 3명이 한 팀이 되어 전투 중에 교대하며 싸우고, 시나리오 모드 말고도 원하는 무장으로 즐기는 프리 미션, 생존전 「항우의 난」, 무장 사전, 미니게임 「나라뺏기 카드대전」이 있습니다.

## 적용 방법
1. 아래 해시와 일치하는 **원본 ROM** `SD Gundam Sangoku Den - Brave Battle Warriors - Shin Militia Taisen (Japan).nds` 를 준비합니다.
   - PowerShell: `Get-FileHash -Algorithm MD5 -LiteralPath '.\SD Gundam Sangoku Den - Brave Battle Warriors - Shin Militia Taisen (Japan).nds'`
2. xdeltaUI 같은 도구로 xdelta를 적용합니다. (Patch = xdelta, Source File = 원본 ROM, Output File = 새 파일명)
   - 명령줄:
     ```
     xdelta3 -d -s "SD Gundam Sangoku Den - Brave Battle Warriors - Shin Militia Taisen (Japan).nds" SD_Gundam_Sangokuden_Shin_Mirisha_Taisen_NDS_KO_v1.2.xdelta "SD Gundam Sangoku Den - Brave Battle Warriors - Shin Militia Taisen (Korean).nds"
     ```
3. 만들어진 ROM을 melonDS·DeSmuME 등 NDS 에뮬레이터에서 실행합니다.

| 항목 | 값 |
| --- | --- |
| 원본 ROM 크기 | 67,108,864 바이트 |
| 원본 ROM MD5 | `b9dfbf929a11443246797af3e3b0d6c5` |
| 원본 ROM SHA-1 | `c2d6616dd46d2bc6ea88258045830127f502c4ad` |
| xdelta 크기 | 2,567,039 바이트 |
| xdelta SHA-256 | `77189f7c1c1b7e14638ac9856ef5ea7fcb28a6fa67b15017d8f324f702355485` |
| 결과 ROM 크기 | 67,108,864 바이트 |
| 결과 ROM MD5 | `4d0876d9a9050d277df6af97fed3dcfb` |
| 결과 ROM SHA-256 | `d745a4377c9ee99270f6c1dafe505919874fbde713fd1048b8554fbed3edc121` |

## 주의
- 원본에서 만든 **상태저장(세이브 스테이트)** 은 불러오지 마세요. 화면이 깨집니다.
- 일본판에서 만든 게임 내 세이브는 호환을 확인하지 않았습니다. 새로 시작하는 것을 권합니다.

- **실기(플래시카트)** : 이 게임은 원본도 로더의 호환 처리(AP 대응)가 필요한 게임입니다. nds-bootstrap(TWiLight Menu++)이나 플래시카트 커널을 최신판으로 올려서 쓰세요. v1.1부터 헤더가 원본과 같아 로더가 원본과 똑같이 알아봅니다.
- 이전 패치본이 아니라 **원본 ROM**에 적용해야 합니다.

## 한글화 내용
- 시나리오·외전의 이벤트 대사, 스테이지 해설, 목적과 전투 중 안내 전체 직접 번역 (외부 기계 번역 미사용)
- 무장·장비·기심·필살기 이름과 설명, 무장 사전
- 메뉴·옵션·도움말·암호·저장 화면, 항우의 난 모드
- 미니게임 「나라뺏기 카드대전」 전체 (게임 방법, 공격기 목록, 대전, 결과)
- 그림 글자: 메뉴 제목, 무장 이름, 지명, 스테이지 제목, 필살기 컷인, 승리·패배 등 (원본 위치와 크기에 맞춤)
- 타이틀 로고 아래 작은 한글 제목 (로고는 그대로)

## 그대로 둔 것
- 타이틀 로고와 이벤트 배경의 로고, 프라모델 상자 사진, 깃발·아이템 그림 속 한자, 저작권 표기
- 스태프롤의 사람 이름 (직책과 회사 이름은 번역)
- 다운로드 플레이로 다른 DS에 보내는 프로그램과 카드대전의 통신 오류 디버그 문장은 일본어로 남아 있습니다
- 음성과 음악

## 검증 범위
에뮬레이터(DeSmuME)에서 시나리오 24장과 외전 11개를 모두 열어 전장 상황·출격 준비·전투 진입·결과 화면을 확인했고, 이벤트 대본 272개를 끝까지 재생했습니다. 최종전 승리 뒤 엔딩과 스태프롤, 항우의 난, 카드대전의 승리·다른 세력 승리·무승부, 장비·기심 목록, 무장 사전, 저장·불러오기, 암호 화면도 확인했습니다. 많은 장면은 치트와 장면 이동으로 불러와 보았으며, 처음부터 엔딩까지 정상적으로 이어서 플레이하지는 않았습니다. v1.2는 NDS 실기에서도 정상 실행을 확인했습니다. 무선 통신 대전은 확인하지 못했습니다. 문제를 발견하면 Issues에 알려 주세요.

## 스크린샷
| | |
| --- | --- |
| ![모드 선택](docs/images/02_mode.png) | ![시나리오 선택](docs/images/03_scenario.png) |
| ![전장 상황](docs/images/04_map.png) | ![이벤트](docs/images/05_event.png) |
| ![멤버 변경](docs/images/06_member.png) | ![능력치 확인](docs/images/07_status.png) |
| ![장비 변경](docs/images/08_equip.png) | ![전투](docs/images/09_battle.png) |
| ![필살기](docs/images/10_special.png) | ![전투 결과](docs/images/11_result.png) |
| ![항우의 난 모드](docs/images/12_kouu.png) | ![무장 사전 모드](docs/images/13_dictionary.png) |
| ![나라뺏기 카드대전](docs/images/14_card.png) | ![카드대전 결과](docs/images/15_card_result.png) |
| ![스태프롤](docs/images/16_staff.png) | |

## 문서
- [CHANGELOG.md](CHANGELOG.md) — 변경 기록
- [docs/TECHNICAL.md](docs/TECHNICAL.md) — 파일 형식과 한글화 방법
- [docs/BUILD.md](docs/BUILD.md) — 직접 빌드하는 방법
- [docs/FONT_CREDITS.md](docs/FONT_CREDITS.md) — 글꼴
- [RIGHTS.md](RIGHTS.md) — 권리 및 외부 자료
