# 🏇 ROOSTER RUMBLE: Derby Race 06 - 연출 · 사운드 · 에셋 구성안

* **현재 문서 버전**: `v2.5.0`
* **최종 개정일**: 2026-12-29
* **문서 정체성**:
  - 적용 대상: Derby Race 3D 모델·애니메이션·VFX 최적화 제약, 4대 연출 CSV 파이프라인, 4대 오디오 레이어·동적 덕킹·BGM/SFX/영문 보이스 27종·에셋 리스트 정본
  - 기준 정본: 테크니컬 아트 · 애니메이터 · VFX · 사운드 · 클라이언트 담당자 참조 정본
* **마스터 허브 및 연관 분리 문서**: [Derby Race MVP 구성안.md](Derby%20Race%20MVP%20구성안.md) · [05 인게임 주행](Derby_Race_05_인게임_주행_구성안.md) · [07 선수 스탯·스타일](Derby_Race_07_선수_스탯_스타일_정의서.md)
* **연동 도구 및 시트**: [Derby_Race_사운드보드.html](Derby_Race_사운드보드.html) · [Derby_Race_보이스_261022_청음보드.html](Derby_Race_보이스_261022_청음보드.html) · [cue_table_v6.csv](cue_table_v6.csv) · [camera_frames_v3.csv](camera_frames_v3.csv) · [fx_names_v5.csv](fx_names_v5.csv)

---

### ■ 문서 개정 이력 (Revision History)

| 버전 (Version) | 개정일 (Date) | 주요 개정 내역 및 상세 변경 사항 | 관련 절 바로가기 |
| :---: | :---: | :--- | :--- |
| **v2.3.0** | 2026-12-29 | **[MVP 8대 모듈 분리 개편]**<br>기존 `Derby Race MVP 구성안` §7~§8, `인게임 사운드 구성안`(상세/MVP), `통합 MVP 구성안` §3.6 에셋·모션·CSV 규격을 통합 분리 신설 | • (`versions/legacy_derby_v230/` 보관) |
| **v2.4.0** | 2026-12-29 | **[시골 오솔길 트랙 · 충돌 연출 에셋 갱신]**<br>직선 트랙(`bg_race_track.fbx`)을 구불구불 시골 오솔길 곡선 트랙으로 전환, 침범/충돌 깃털 비산 VFX 및 `SFX_DERBY_BUMP` 에셋 목록 추가 | • [[#4. 필수 리소스 에셋 총괄 리스트\|4장 에셋]] |
| **v2.5.0** | 2026-12-29 | **[중·장거리 진행률 오디오 윈도우 재편 · 보이스 쿨다운 · 큐 R43~R46 연동]**<br>1. §3.3 `W-1~W-5` 윈도우를 구 `26초` 고정에서 **진행률(`0~100%`) 및 중거리(`90~120초`)/장거리(`240~300초`) 매핑**으로 전면 재편<br>2. 장거리 보이스 피로 방지 쿨다운·중간 이슈 5종 오디오 트리거 매핑표·`sfx_derby_bump` 정식 등록(총 `44종`)<br>3. §2 `camera_frames_v3.csv` 피니시 정측면(`R_FINISH_APPROACH`, `R_FINISH_ORTHO_SIDE`) 및 `cue_table_v6.csv` **`R01~R46`** 반영 | • [[#2. 데이터 주도형 4대 연출 CSV 파이프라인\|2장 CSV]]<br>• [[#3.3 주행 5대 오디오 윈도우 및 영문 보이스 27종\|3.3절 윈도우·쿨다운]] |

---

## 목차
0. [[#0. 핵심 요약 · 주요 용어 · 오디오 흐름 예시]]
   - [[#0.1 핵심 요약]]
   - [[#0.2 주요 용어 정의]]
   - [[#0.3 단일 경주 오디오 재생·덕킹 흐름 예시 (4단계)]]
1. [[#1. 3D 모델링 · 모션 · VFX 최적화 규격]]
   - [[#1.1 단일 리그 · 등급별 파츠 · 블렌드 트리]]
   - [[#1.2 경주 모션 10종 및 VFX 파티클 규격]]
2. [[#2. 데이터 주도형 4대 연출 CSV 파이프라인]]
3. [[#3. 사운드 아키텍처 및 에셋 명세 (BGM·SFX·보이스 27종)]]
   - [[#3.1 4대 오디오 채널 레이어 및 동적 덕킹]]
   - [[#3.2 BGM · SFX · UI 사운드 명세]]
   - [[#3.3 주행 5대 오디오 윈도우 및 영문 보이스 27종]]
   - [[#3.4 사운드 마스터 리스트(43종) 및 풀 레이스 샘플 3종]]
4. [[#4. 필수 리소스 에셋 총괄 리스트]]

---

## 0. 핵심 요약 · 주요 용어 · 오디오 흐름 예시

### 0.1 핵심 요약

1. **경량 3D 단일 리그 규격**: 수탉 메쉬 `Max 3,000 Tris` · `30 Bones` 이하 · 텍스처 `1024×1024`, RGB 채널 분리 마스킹(`Draw Call 1개`), 단일 기본 리그 + 3단계 등급별 외형 파츠 + 바리에이션 텍스처 `300종`(예정).
2. **4대 연출 CSV 파이프라인**: `camera_frames_v3.csv`(피니시 정측면 프리셋 2종 추가) · `shake_presets_v3.csv` · `cue_table_v6.csv`(`R01~R46`) · `fx_names_v5.csv` 기반 데이터 주도 제어 및 `edited/` 격리 배포.
3. **4대 오디오 레이어 · 44종 마스터 에셋**: `BGM 3종+합본 1종`(중·장거리 심리스 루프), `주행/UI SFX 13종(17파일, sfx_derby_bump 포함)`, 순수 영문 아나운서 보이스 `27종`(진행률 기반 5대 윈도우 + 쿨다운). 보이스 출력 시 BGM `-5.7~-6.5dB` · SFX `-3.0~-4.0dB` 자동 덕킹.

### 0.2 주요 용어 정의

| 용어 | 정의 | 상세 위치 |
| :--- | :--- | :---: |
| **단일 기본 리그 (`Rig`)** | 모델별 리깅 분리 결함 방지용 공용 골격 및 애니메이션 체계 | [[#1.1 단일 리그 · 등급별 파츠 · 블렌드 트리\|1.1절]] |
| **동적 덕킹 (`Dynamic Ducking`)** | 아나운서 보이스 출력 시 BGM/SFX 볼륨을 일시 감쇄해 가청도 확보 | [[#3.1 4대 오디오 채널 레이어 및 동적 덕킹\|3.1절]] |
| **`cooldown_s` / `min_gap_s`** | 연속 연출 이벤트 과다 발생·멀미 방지용 안전 제어 파라미터 | [[#2. 데이터 주도형 4대 연출 CSV 파이프라인\|2장]] |
| **오디오 윈도우 (`W-1 ~ W-5`)** | 진행률(`0~100%`) 기반 출발·초반·중반 이슈·스퍼트·골인 5구간별 아나운서 보이스 편성 타임라인 (`MID` / `LONG` 자동 매핑) | [[#3.3 주행 5대 오디오 윈도우 및 영문 보이스 27종\|3.3절]] |

### 0.3 단일 경주 오디오 재생·덕킹 흐름 예시 (4단계)

1. **1단계 (`W-1` 출발, `0~5%`)**: `"Ready..."` ➔ 3초 카운트 비프 ➔ `GO` 비프·신호총 발포, 질주 BGM 심리스 루프 시작, 관중 함성 서지(`0.68`)
2. **2단계 (`W-2~W-3` 초~중반, `5~75%`)**: 이슈 반응형 트리거(`SFX_DERBY_BUMP`, `vo_us_over_*`)·보이스 출력 시 선행 어택 `40ms`로 BGM `0.52배`·SFX `0.75배` 덕킹, 종료 후 `120ms` 릴리즈 복귀 (쿨다운 준수)
3. **3단계 (`W-4` 스퍼트, `75~95%`)**: 관중 크레센도(`0.80`) + 수탉 풀 포효(`sfx_race_cluck_3`) + 스퍼트 보이스
4. **4단계 (`W-5` 골인, `95~100%+7초`)**: 결승 약 `5초 전` 질주 BGM `0.4초` 페이드아웃 ➔ `SFX_LineCross`·`SFX_Shutter`·관중 대환호(`0.82`) + 우승 콜 + 결과 팡파레(`bgm_result_theme.mp3`, `5.75초` 전곡 완주)

---

## 1. 3D 모델링 · 모션 · VFX 최적화 규격

### 1.1 단일 리그 · 등급별 파츠 · 블렌드 트리

| 에셋 분류 | 최적화 제약 사항 | 렌더링 및 연출 지침 |
| :--- | :--- | :--- |
| **3D 메쉬 (폴리곤)** | 캐릭터 `1종`당 최대 `3,000 Tris` | 관절 뼈대(`Bones`) `30개` 이하 (WebGL 최적화) |
| **텍스처 및 질감** | 최대 해상도 `1024×1024` | `Mobile/Unlit` 또는 아케이드 카툰 셰이더(`Toon Shader`) |
| **단일 리그·파츠** | 공용 기본 리그 + 공용 골격 애니 | 3단계 등급별 볏·날개깃·며느리발톱 파츠 결합, 바리에이션 맵핑 `300종`(예정) |
| **애니메이션 전환** | `0(Idle)`, `0~10(Walk)`, `10~20(Run)`, `20초과(Sprint)` | 블렌드 타임: `Walk↔Run` `0.2초`, `Run↔Sprint` `0.1초` |
| **질감 매핑 통합** | RGB 색상 채널 분리 동적 매핑 | 화면 드로우콜(`Draw Call`) `1개` 압축 |

### 1.2 경주 모션 10종 및 VFX 파티클 규격

* **경주 모션 10종**:
  - **출발 게이트 대기 (3종)**: `발구르기(Foot Stomp)`, `날개털기(Wing Shake)`, `좌우 고개짓(Head Twitch)` 무작위 재생.
  - **질주 및 스퍼트 (4종)**: 기본 질주(`Run Loop`, `07_Run_22f`) 속도·보폭 **`+30%` 상향**, 라스트 스퍼트 `Spurt Wing Boost`, 레인 침범/몸싸움 `Bump & Jostle`, 출발 실수 `Flinch`.
  - **결승선 통과 후 (3종)**: 감속 런(`Run-down`), 1위 단상 도약·날개 펼침 우승 세리머니, 2~6위 완주 숨고르기.
* **VFX 파티클 최적화**:
  - **흙먼지 입자**: 주행 속도 `10m/s` 초과 시 발동, 초당 `15개`, 유지시간 `0.5초`, 크기/투명도 감소.
  - **폭죽 세레머니**: 단승/복승 적중 시 양측 `3회`, `1회 30개`, 중력 `1.0`, 유지시간 `1.5초` (복승식은 1·2위 색상 교차 매핑).
  - **가속 스피드 라인**: 고속 주행/스퍼트 시 화면 측면 스피드 라인 및 부스터 황금 오라.

---

## 2. 데이터 주도형 4대 연출 CSV 파이프라인

* **`Proto_Editor` GUI**: 실시간 경기 재생 상태에서 카메라·쉐이크·컷·라이트 튜닝 후 `edited/` 폴더 격리 저장 ➔ 무결성 검증 뒤 배포.
* **연출 안전 파라미터**: `cooldown_s`(쿨다운), `min_gap_s`(최소 간격), `fallback_shake`(예비 흔들림).

| CSV 파일 | 제어 항목 | 비고 |
| :--- | :--- | :--- |
| [camera_frames_v3.csv](camera_frames_v3.csv) | 카메라 타겟, 거리, 높이, FOV, Pitch, Damping, 복귀 시간 | 중계 3종 + 피니시 정측면(`R_FINISH_APPROACH`, `R_FINISH_ORTHO_SIDE`) 프리셋 연동 |
| `shake_presets_v3.csv` | 화면 흔들림 강도, 속도, 틸트, 감쇠 곡선 | 공용 흔들림 프리셋 |
| [cue_table_v6.csv](cue_table_v6.csv) | 사건별 카메라·쉐이크·SFX 통합 허브 | 경주 큐 **`R01 ~ R46`** (격투 `F01 ~ F32`) |
| [fx_names_v5.csv](fx_names_v5.csv) | 화면 딤(Dim), 레터박스, 조명/배경 전환 | 환경 연출 제어 |

---

## 3. 사운드 아키텍처 및 에셋 명세 (BGM·SFX·보이스 27종)

### 3.1 4대 오디오 채널 레이어 및 동적 덕킹

```mermaid
flowchart TD
    L4["Layer 4: UI & System SFX (0dB)"] --> Mixer["Master Audio Mixer"]
    L3["Layer 3: 장내 아나운서 보이스 27종 (-1~0dB)"] --> Mixer
    L2["Layer 2: 주행 SFX (-6~-12dB)"] --> Mixer
    L1["Layer 1: BGM 3종 + 합본 1종 (-4~-6dB)"] --> Mixer
    L0["Layer 0: 관중 앰비언스 (-3~-8dB)"] --> Mixer
    Mixer --> Out["Final Stereo Output"]
```

| 제어 항목 | 규격 | 비고 |
| :--- | :--- | :--- |
| **우선순위 체계** | `P0`(골인/판독/우승) > `P1`(스퍼트/추입/역전) > `P2`(출발/늦출발) > `P3`(초반 선두) | Priority Queue |
| **BGM 덕킹** | 보이스 출력 시 `-5.7dB ~ -6.5dB` (`0.52배`) 감쇄 | 비트감 유지 |
| **SFX 덕킹** | 보이스 출력 시 `-3.0dB ~ -4.0dB` (`0.75배`) 감쇄 | 주행 SFX 가청도 균형 |
| **어택 / 릴리즈** | 선행 어택 `40ms`, 릴리즈 `120ms` | Moving Average 스무딩 |
| **오디오 권한 / UI 덕킹** | 로비 최초 터치 시 `AudioContext.resume()` / 팝업·오류·결승 시 `0.5초간 -10dB` | 브라우저 자동재생 대응 |
| **관중 볼륨 엔벨로프** | 출발 서지(`W-1`, `0.68`) ➔ 중반 기본(`W-2~W-3`, `0.48`, 충돌·추월 이슈 시 일시 `+0.12` 피크) ➔ 스퍼트 크레센도(`W-4 75~95%`, `0.80`) ➔ 골인(`W-5 95~100%`, `0.82`) | `sfx_crowd_cheer.mp3` |

### 3.2 BGM · SFX · UI 사운드 명세

* **BGM 규격** (`Stereo, 44.1kHz, 192kbps MP3`):

| 에셋 ID | 파일명 | 콘셉트 / 형식 | 재생 제어 |
| :--- | :--- | :--- | :--- |
| `bgm_lobby` | `bgm_lobby_theme.mp3` | `110BPM` 챔버 오케스트라 (`Loop`) | 로비 진입 `500ms` 페이드인 |
| `bgm_race` | `bgm_ingame_race.mp3` | `150BPM` 브라스/오케스트라 질주 (`Seamless Loop`) | 총성 시작, 중거리(`1.5~2분`)·장거리(`4~5분`) 심리스 루프, 보이스 `-5.7dB`, `W-5` 진입(결승 약 `5초 전`) 시 `0.4s` 페이드아웃 |
| `bgm_result` | `bgm_result_theme.mp3` | 승리 축하 팡파레 `5.75s` (`One-shot`) | 중간 페이드아웃 없이 전곡 완주 |
| `bgm_race_crowd` | `bgm_ingame_race_with_crowd.mp3` | 질주 + 관중 합본 샘플 `30.04s` (`Loop/Sample`) | 단일 트랙 샘플용 |

* **주행·UI SFX 규격**:

| 에셋 ID | 파일명 | 특성 / 발동 조건 |
| :--- | :--- | :--- |
| `sfx_ready` | `sfx_race_ready.mp3` | `"Ready..."` 단독 음성 (`0.40s`), 출발 정렬 진입 |
| `sfx_countdown_beep` | `sfx_race_countdown_beep.mp3` | `1046Hz` C6 전자 벨 (`0.25s`), `3·2·1` 카운트다운 |
| `sfx_go_beep` | `sfx_race_go_beep.mp3` | `2093Hz` C7 전자 벨 (`0.48s`), 출발 신호 |
| `sfx_startgun` | `sfx_race_startgun.mp3` | 스타트건 단발 총성 (`0.48s`, MVP 번들 내 합본 버전 `1.31s` 병행) |
| `sfx_gallop_1~3` | `sfx_race_gallop_[1~3].mp3` | 수탉 발굽/지면 마찰 `3종` (`1200Hz` LPF, 패닝 `-0.35~+0.40`) |
| `sfx_cluck_1~3` | `sfx_race_cluck_[1~3].mp3` | 기합/포효 `3종` (단발 `0.39s` / 연타 `0.60s` / 풀 포효 `1.78s`) |
| `sfx_derby_bump` | `sfx_derby_bump.mp3` (`SFX_DERBY_BUMP`) | 선수 간 몸싸움·충돌 타격음 (동일 선수 `4.0초` 쿨다운, `R44` 연동) |
| `sfx_crowd` | `sfx_crowd_cheer.mp3` | 야외 관중 함성 앰비언스 |
| `sfx_heartbeat` | `sfx_race_heartbeat.mp3` | 심장 박동음 (옵션 에셋) |
| `sfx_ui_click` / `confirm` / `error` | `sfx_ui_[click/confirm/error].mp3` | 버튼 터치 / 베팅 확정 / 에러·경고(`2회` 단속) |
| `sfx_countup_loop` / `end` | `sfx_ui_countup_[loop/end].mp3` | 정산 카운트업 상승 루프 / 종료 피니시(`Coin_Tick_End`) |

### 3.3 주행 5대 오디오 윈도우 및 영문 보이스 27종

* **진행률 기반 5대 오디오 윈도우 매핑 (`MID 90~120초` / `LONG 240~300초` 공통 적용)**:

| 윈도우 | 진행률 구간 | 중거리 (`MID`, 기준 `105초`) | 장거리 (`LONG`, 기준 `270초`) | 주요 트리거 · 보이스 / SFX | 우선순위 |
| :---: | :---: | :---: | :---: | :--- | :---: |
| **`W-1 출발`** | `0% ~ 5%` | `0 ~ 5초` | `0 ~ 13초` | 카운트다운·출발 신호총·`vo_us_start_01~03` / `vo_us_flinch_01~02` | `P2` |
| **`W-2 초반 선두`** | `5% ~ 25%` | `5 ~ 26초` | `13 ~ 68초` | 초반 선두 확정 콜 `vo_us_early_01~03` | `P3` |
| **`W-3 중반 경합·돌발 이슈`** | `25% ~ 75%` | `26 ~ 79초` | `68 ~ 203초` | 이슈 반응형 트리거(`vo_us_over_01~03`, `vo_us_side_01`, `SFX_DERBY_BUMP`, `SFX_Stumble`) | `P1` |
| **`W-4 라스트 스퍼트`** | `75% ~ 95%` | `79 ~ 100초` | `203 ~ 256초` | 관중 크레센도·`vo_us_stretch_01~03`, `vo_us_stretch_chui` | `P1` |
| **`W-5 결승·판독·우승`** | `95% ~ 100% + 종료 7초` | `100초 ~ 종료 후 7초` | `256초 ~ 종료 후 7초` | 질주 BGM 페이드아웃·`SFX_LineCross`·`SFX_Shutter`·`vo_us_win_01~03` / `vo_us_photo_01~02`·결과 팡파레 | `P0` |

* **장기 주행(`4~5분`) 보이스 피로 방지 쿨다운 규칙**:
  - **최소 발화 간격**: `MID` 최소 **`8~12초`**, `LONG` 최소 **`15~20초`** (`P0` 골인·포토 피니시 예외).
  - **연속 중복 금지**: 직전 `3회` 재생된 보이스 클립 재선택 배제(라운드 로빈 풀 적용).
  - **무음 공백 보호**: `W-3` 중반에서 `MID 25초` / `LONG 40초` 이상 보이스 미발화 시 선두 호명(`vo_rooster_num_01~06` + `vo_us_early_03` / `race.order_call`) `1회` 보완.
* **중간 돌발 이슈 5종 ↔ 오디오 트리거 매핑**:

| 이슈 유형 코드 | 큐 ID | SFX | 조건부 보이스 | 최소 쿨다운 |
| :--- | :---: | :--- | :--- | :---: |
| **`LANE_INTRUSION`** | `R43` | `SFX_Gallop` | - (관중 피크 `+0.06` 옵션) | `3.0초` |
| **`RUNNER_COLLISION`** | `R44` | `SFX_DERBY_BUMP` + `CROWD_OH` | `vo_us_side_01` (쿨다운 허용 시) | 동일 선수 `4.0초` |
| **`PATH_BLOCK`** | `R45` | - | - (밀집 경합 시 `vo_us_side_01`) | `3.0초` |
| **`STUMBLE_RECOVER`** | `R17` | `SFX_Stumble` | `vo_us_flinch_01~02` (`W-1~W-3`) | 동일 선수 `4.0초` |
| **`OVERTAKE_SURGE`** | `R15` | `SFX_Spurt` | `vo_us_over_01~03` (선두권 변동 시) | `3.0초` |

* **저장 경로**: `assets/audio/race/voice/` (`44.1kHz, 192kbps MP3`, 순수 보이스).

| 분류 (수량) | 에셋 ID | 영문 대사 (대표 길이) | 우선순위 |
| :--- | :--- | :--- | :---: |
| **선수 번호 호명 (6종)** | `vo_rooster_num_01~06` | `"Number 1!"` ~ `"Number 6!"` (`1.03s`) | 조합용 |
| **W-1 출발/늦출발 (5종)** | `vo_us_start_01~03` | `"And away they go!"` (`1.03s`), `"And they're off in Rooster Rumble!"` (`1.24s`), `"Off the mark and away they sprint!"` (`1.25s`) | `P2` |
| | `vo_us_flinch_01~02` | `"Bad break! Stumbled off the line!"` (`1.87s`), `"Awkward start, losing ground early!"` (`1.41s`) | `P2` |
| **W-2 초반 선두 (3종)** | `vo_us_early_01~03` | `"Showing early speed to take the lead!"` (`1.29s`), `"Grabs the lead early on!"` (`1.12s`), `"Setting the pace out front!"` (`1.15s`) | `P3` |
| **W-3 중반 역전/접전 (4종)** | `vo_us_over_01~03` | `"Takes over the lead!"` (`1.03s`), `"Makes a powerful surge!"` (`1.15s`), `"Surging to the front!"` (`1.04s`) | `P1` |
| | `vo_us_side_01` | `"Head-to-head in a battle!"` (`1.08s`) | `P1` |
| **W-4 라스트 스퍼트 (4종)** | `vo_us_stretch_01~03` | `"Down the stretch they come!"` (`1.06s`), `"Leading them to the wire!"` (`1.06s`), `"They're sprinting for the wire!"` (`1.12s`) | `P1` |
| | `vo_us_stretch_chui` | `"Charging hard from behind!"` (`1.12s`) | `P1` |
| **W-5 골인/판독 (5종)** | `vo_us_win_01~03` | `"Wins it wire-to-wire!"` (`1.04s`), `"It is all victory at the wire!"` (`1.21s`), `"Takes the victory in Rooster Rumble!"` (`1.29s`) | `P0` |
| | `vo_us_photo_01~02` | `"Too close to call! They cross the line together!"` (`1.91s`), `"Nose to nose at the wire! Who took it?!"` (`1.74s`) | `P0` |

### 3.4 사운드 마스터 리스트(44종) 및 풀 레이스 샘플 3종

* **에셋 총수**: BGM `4종` + SFX `13종(17파일: Ready, 카운트비프, GO비프, 스타트건, 관중, 발굽3, 기합3, 심박, 충돌 sfx_derby_bump, UI 5)` + Voice `27종` = 총 **`44종`** (`assets/audio/race/{bgm,sfx,voice,demo}/`).
* **레거시 `26초` 쇼트 데모 3종** (`32.55초`, 결과 팡파레 `5.75초` 완주 — 음색·덕킹 검수 참고용):

| 트랙 구분 | 파일 경로 | 주요 시나리오 | 우승 |
| :--- | :--- | :--- | :---: |
| **샘플 1** | `assets/audio/race/demo/demo_race_simulation_26s.mp3` | 3번 선두 ➔ 5번 외곽 급상승 ➔ 5번 우승 | `5번` |
| **샘플 2** | `assets/audio/race/demo/demo_race_simulation_sample_2.mp3` | 1번 도주 ➔ 3번 압박 ➔ 4번 폭풍 추입 역전승 | `4번` |
| **샘플 3** | `assets/audio/race/demo/demo_race_simulation_sample_3.mp3` | 6번 늦출발 ➔ 2번 단독 선두 ➔ 6번 대역전승 | `6번` |

---

## 4. 필수 리소스 에셋 총괄 리스트

| 분류 | 대표 파일명 정의 | 규격 및 수량 |
| :--- | :--- | :--- |
| **3D 캐릭터/배경** | `ch_rooster_base.fbx`, `tex_rooster_albedo.png`, `tex_rooster_mask.png`, `anim_rooster_{idle,walk,run,sprint,flinch,bump}.anim`, `bg_country_trail_track.fbx` *(구 직선 `bg_race_track.fbx` 대체)*, `bg_start_gate.fbx`, `anim_gate_open.anim`, `bg_finish_line.fbx`, `anim_finish_break.anim`, `bg_stadium_props.fbx`, `tex_skybox_day.png` | `Max 3,000 Tris`, `30 Bones`, `1024px`, 1식 |
| **UI / 2D 그래픽** | `ui_badge_{live,upcoming,result,max_payout,mid,long}.png`, `ui_icon_{coin,chip}.png`, `ui_btn_{normal,hover,active,disabled}.png`, `ui_minimap_track.png`, `ui_minimap_marker_[1~6].png`, `ui_ingame_nametag.png`, `ui_result_{bg_fx,receipt}.png`, `ui_anim_{rotate,loading}.gif` | 각 `1종` (미니맵 마커 `6종`) |
| **VFX / 파티클** | `vfx_tex_{dust,confetti,feather}.png`, `vfx_sys_{dust_trail,gate_burst,confetti_burst,bump_feather}.prefab`, `vfx_post_vignette.mat` | 흙먼지 `15/s`, 폭죽 `30개/회`, 충돌 깃털 비산 1식 |
| **오디오 (참조)** | §3.2 ~ §3.4 명세 `assets/audio/race/` (`sfx_derby_bump` 포함) | 총 `44종` (`MP3`) + 레거시 쇼트 데모 `3종` |
