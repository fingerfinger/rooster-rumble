# 🎬 ROOSTER RUMBLE: 격투 모드(Rumble Pit) 시퀀스 방식 전투 구성 개편 상세 구성안

* **현재 문서 버전**: `v2.1.0`
* **최종 개정일**: 2026-12-17
* **문서 정체성**: 기존 실시간 0.1초 틱 자유 공방 방식에서 탈피하여, 서버가 결정론적으로 조립한 **전투 시퀀스(Sequence) 블록**을 클라이언트가 2인 좌표 페어링·카메라·쉐이크·FX·SFX와 동기화 재생하는 **Rumble Pit 시퀀스 방식 전투 개편 마스터 구성안**
* **기반 문서**: [Rumble Pit MVP 구성안.md](Rumble%20Pit%20MVP%20구성안.md), [Rumble_Pit_전투_시뮬레이션_규칙_정의서.md](Rumble_Pit_전투_시뮬레이션_규칙_정의서.md), [Rumble Pit 전투 장면 인게임 구성안.md](Rumble%20Pit%20전투%20장면%20인게임%20구성안.md), [Rumble Pit 선수 공격 방어 동작 구성안.md](Rumble%20Pit%20선수%20공격%20방어%20동작%20구성안.md), [Rumble_Pit_애니메이션_연출_기획대비_작업현황_비교.md](Rumble_Pit_애니메이션_연출_기획대비_작업현황_비교.md)

---

### ■ 문서 개정 이력 (Revision History)

| 버전 (Version) | 개정일 (Date) | 주요 개정 내역 및 상세 변경 사항 | 관련 절 바로가기 |
| :---: | :---: | :--- | :--- |
| **v2.1.0** | 2026-12-17 | **[최초 수립 · 프로젝트 기준선 v2.1.0 동기화]**<br>1. 실시간 0.1초 틱 자유 공방 방식의 단조로움 및 보유 모션 자산(25종) 괴리 해소를 위한 시퀀스 기반 전투 재구성 아키텍처 정의<br>2. 4막(4-Act) 전투 서사 구조, 6대 경기 아크, 18종 표준 시퀀스 카탈로그(Tier 1 즉시 투입 12종 / Tier 2 확장 6종) 및 4-Beat 내부 규격 수립<br>3. 서버 결정론적 시퀀스 편성 수식 3종, 인플레이 라이브 베팅 보안(JIT 슬라이딩 윈도우), 신규 마스터 CSV 3종 및 45.0초 실전 워크스루 완비 | • [[#1. 개편 배경 및 패러다임 전환 (As-Is vs To-Be)\|1장 개편 배경]]<br>• [[#3. 4막(4-Act) 전투 서사 구조 및 6대 경기 아크(Narrative Arc)\|3장 4막 서사·아크]]<br>• [[#4. 표준 전투 시퀀스 카탈로그 (Master Sequence Library 18종)\|4장 18종 시퀀스 카탈로그]]<br>• [[#6. 서버 결정론적 시퀀스 편성 알고리즘 및 핵심 수식\|6장 편성 알고리즘·수식]]<br>• [[#8. 실전 1라운드(45.0초) 시퀀스 타임라인 풀 워크스루\|8장 45초 워크스루]] |

---

## 목차
1. [[#1. 개편 배경 및 패러다임 전환 (As-Is vs To-Be)]]
   - [[#1.1 현행 실시간 자유 공방 구조의 4대 한계]]
   - [[#1.2 패러다임 전환: 시퀀스 기반 전투 아키텍처 비교]]
2. [[#2. 2-Layer 시퀀스 전투 아키텍처 및 연출 정책 정렬]]
   - [[#2.1 2-Layer 역할 분리 및 하위 호환 보존 원칙]]
   - [[#2.2 경기 포맷 이중 호환 (3라운드 2선승제 vs 라운지 단판 모드)]]
   - [[#2.3 QA 연출 정책 정렬 (Presentation_Profile 및 고정 시간 예산)]]
3. [[#3. 4막(4-Act) 전투 서사 구조 및 6대 경기 아크(Narrative Arc)]]
   - [[#3.1 4막(4-Act) 시간·텐션 배분 구조]]
   - [[#3.2 6대 경기 서사 아크(Narrative Arc) 카탈로그]]
   - [[#3.3 모멘텀 디렉터(Momentum Director) 편성 규칙]]
4. [[#4. 표준 전투 시퀀스 카탈로그 (Master Sequence Library 18종)]]
   - [[#4.1 Tier 1(보유 25종 즉시 투입) vs Tier 2(신규 모션 확장) 이원화 기준]]
   - [[#4.2 6대 카테고리 18종 시퀀스 상세 스펙표]]
5. [[#5. 단일 시퀀스 내부 4-Beat 구조 및 이음새 제거(Seamless Handover) 규격]]
   - [[#5.1 단일 시퀀스 4-Beat 타임라인 해부]]
   - [[#5.2 2인 좌표 페어링(Pair Anchor Sync), 루트 모션 및 원형 벽면 클램핑]]
   - [[#5.3 Proto_Editor 4대 CSV 연동 및 연속 연출 쿨다운 제어]]
6. [[#6. 서버 결정론적 시퀀스 편성 알고리즘 및 핵심 수식]]
   - [[#6.1 4단계 서버 시퀀스 컴파일러 파이프라인]]
   - [[#6.2 시퀀스 편성·텐션·피해 배분 핵심 수식 3종]]
   - [[#6.3 경계값 및 예외 상황 처리 매트릭스]]
7. [[#7. 네트워크 패킷 규격, 인플레이 베팅 보안 및 신규 마스터 CSV 3종]]
   - [[#7.1 WebSocket 시퀀스 전용 패킷 3종 명세]]
   - [[#7.2 인플레이 라이브 베팅 보안 설계 (JIT 슬라이딩 윈도우)]]
   - [[#7.3 신규 마스터 CSV 3종 스키마 정의]]
8. [[#8. 실전 1라운드(45.0초) 시퀀스 타임라인 풀 워크스루]]
   - [[#8.1 매치 프로필 및 아크 선정 (`ARC_COMEBACK`)]]
   - [[#8.2 0.0초 ~ 45.0초 11개 시퀀스 블록 풀 타임라인]]
   - [[#8.3 시간 및 체력(HP) 누적 차감 무결성 검증]]
9. [[#9. 기존 기획서·자산 변경 영향도 및 보유 25종 클립 매핑]]
   - [[#9.1 기존 6종 기획·데이터 자산 영향도 대조표]]
   - [[#9.2 보유 25종 애니메이션 클립의 Tier 1 / Tier 2 시퀀스 매핑]]
10. [[#10. 단계별 개발·아트 추진 로드맵 및 QA 검증 게이트]]
    - [[#10.1 3단계 추진 로드맵 (Phase 1 ~ Phase 3)]]
    - [[#10.2 개발·아트·QA 인수 검증 게이트]]

---

## 1. 개편 배경 및 패러다임 전환 (As-Is vs To-Be)

### 1.1 현행 실시간 자유 공방 구조의 4대 한계

* **단조로운 공방 및 서사 굴곡 부재**: 현행 0.1초 틱 기반 독립 FSM 방식은 공격과 피격이 단편적으로 교차하며 체력만 소모되는 반복 연출에 머무름. 내부 상성·포인트 계산 결과가 카메라와 리액션 모션으로 연결되지 않아 관전자가 역전·긴장감을 체감하기 어려움.
* **기획 사양 대비 3D 애니메이션 자산 괴리**: 기획서상 9대 전투 기술, 6대 이동 스텝, 6대 콤보, 부위별 피격이 정의되었으나, 실제 엔진 보유 자산은 `Rooster_001` 기반 25종 클립(원본 FBX 20종 + 가공본 5종)에 국한되며 `[방1] 깃털 가드`, `스탠딩 그로기`, `벽 충돌` 등 핵심 모션이 미확보 상태임.
* **관전·베팅 게임 본질과의 부조화**: 유저가 닭을 직접 조작하는 대전 격투 게임이 아니라 결과를 예측·베팅하고 경기를 관전하는 스포츠 시뮬레이션임에도, 자유 AI 충돌 구조로 인해 카메라 앵글이 꼬이거나 두 닭이 부자연스럽게 겹치는 어색한 장면이 빈발함.
* **기구축 연출 파이프라인 활용 미흡**: `Proto_Editor` 및 4대 연출 CSV(`cue_table_v6.csv`, `camera_frames_v3.csv`, `shake_presets_v3.csv`, `fx_names_v5.csv`)와 26종 실사 폴리 SFX가 완비되었으나, 자유 공방 중 발동 시점이 불규칙하여 연출 시너지가 분산됨.

---

### 1.2 패러다임 전환: 시퀀스 기반 전투 아키텍처 비교

```mermaid
flowchart LR
    subgraph AsIs ["기존 As-Is: 0.1초 틱 자유 공방"]
        A1["0.1s 틱 AI 개별 판정"] --> A2["단발 모션 독립 재생"]
        A2 --> A3["후발 이벤트별 연출 덧씌우기"]
        A3 --> A4["반복 공방 · 좌표 겹침 · 굴곡 약화"]
    end
    subgraph ToBe ["개편 To-Be: 결정론적 시퀀스 조립"]
        B1["스탯·시드 기반 승패 및 서사 아크 확정"] --> B2["4-Act 표준 시퀀스 체인 조립"]
        B2 --> B3["2인 좌표 페어링 + 4-Beat 타임라인 재생"]
        B3 --> B4["카메라·쉐이크·FX·SFX 정밀 동기화"]
    end
```

| 비교 항목 | 기존 방식 (As-Is: 실시간 0.1초 틱) | 개편 방식 (To-Be: 시퀀스 타임라인 조립) | 기대 효과 및 운영 이점 |
| :--- | :--- | :--- | :--- |
| **연산 최소 단위** | `0.1초` 단위 개별 이동/공격/방어 액션 | `2.5초 ~ 5.4초` 단위 완결형 공방 시퀀스 블록 | 패킷량 축소 및 클라이언트 동기화 안정성 향상 |
| **연출 방식** | 액션 결과에 따른 단발 FX/카메라 사후 트리거 | 4-Beat 타임라인 내 카메라·쉐이크·FX·SFX 통합 안무 | 매 교전마다 방송 중계급 컷신 타격감 구현 |
| **모션 자산 의존도** | 미구현 동작(가드·그로기 등) 발생 시 빈틈 노출 | **Tier 1(보유 25종 조합) 우선 가동 + Tier 2 Drop-in 교체** | 보유 자산만으로 즉시 높은 연출 완성도 달성 |
| **2인 좌표 정합성** | 두 AI 개별 이동으로 거리·각도 오차 및 메쉬 관통 발생 | 시퀀스 진입 시 **Pair Anchor Sync**로 거리·Yaw 고정 | 부리·발톱 타격 지점과 피격 리액션 위치 일치 |
| **경기 서사 제어력** | 난수 누적에 따른 밋밋한 체력 감소 빈발 | **4막(4-Act) + 6대 아크 + 모멘텀 디렉터** 편성 | 경마 추입마형 대역전극·라스트 스탠드 연출 확보 |
| **베팅 및 배당 연동** | 매 틱 불규칙 변동으로 배당 시인성 저하 | 시퀀스 경계마다 단계적 배당 갱신 + 5초 전 베팅 락 | 인플레이 관전 몰입감 및 베팅 타이밍 명확화 |
| **QA 및 정책 통제** | 돌발 연출 중첩으로 멀미·타이머 오차 유발 가능 | **고정 시간 예산(Fixed Budget)** + 프로파일 토글 | 라운드 시간 45.0초 오차 0ms 및 멀미 제어 |
| **신규 연출 확장성** | FSM 상태 전이·충돌 코드 전반 수정 필요 | `sequence_master.csv` · `sequence_beats.csv` 행 추가 | 코드 재빌드 없이 신규 공방 패턴 확장 가능 |

---

## 2. 2-Layer 시퀀스 전투 아키텍처 및 연출 정책 정렬

### 2.1 2-Layer 역할 분리 및 하위 호환 보존 원칙

```mermaid
flowchart TB
    subgraph L1 ["Layer 1: 서버 결정론적 시퀀스 컴파일러 (Authority)"]
        S1["기존 마스터 입력<br>스탯 6종 · 스타일 5종 · 컨디션 5등급 · 9대 기술 슬롯"] --> S2["시드 난수 기반<br>최종 승패 · HP 궤적 · 아크 선정"]
        S2 --> S3["시퀀스 체인 샘플러<br>4-Act · 모멘텀 디렉터 · No-Repeat"]
        S3 --> S4["Beat별 피해량 정규화 및 타임스탬프 서명"]
    end
    subgraph L2 ["Layer 2: 클라이언트 Sequence Runner (Presentation)"]
        C1["WebSocket 패킷 수신<br>Manifest 또는 JIT Step"] --> C2["Pair Anchor Sync<br>중점 앵커 · 대치 거리 · Yaw 보간"]
        C2 --> C3["Unity Timeline 재생<br>2인 애니메이션 + 4대 CSV 큐 + 26종 SFX"]
        C3 --> C4["실시간 HUD 갱신<br>HP바 · 가드바 · 플로팅 데미지 · 라이브 배당"]
    end
    S4 -->|"사전 모드: 일괄 Manifest<br>인플레이 모드: JIT Step"| C1
```

* **기존 경제·육성·밸런스 로직 100% 하위 호환 유지**:
  - 1차 스탯(`STR`, `DEX`, `VIT`, `MEN`, `LCK`, `POT`) 및 2차 격투 변환 스탯(`POW`, `DEF`, `HP`, `TEC`, `GRT`, `REC`), 5대 격투 스타일(`Infighter`, `Outfighter`, `Brawler`, `Technician`, `Balanced`), 당일 컨디션 5등급, 등급별 기술 슬롯(일반 2개 ~ 전설 5개)은 모두 **시퀀스 컴파일러의 승패 및 가중치 입력값**으로 그대로 작동함.
  - 파이트 머니 단일 연속 가중치 함수 및 베팅 정산·수수료 규격은 일체 변경 없이 유지함.
* **데이터 주도형(Data-Driven) 분리**:
  - 서버는 `sequence_master.csv`와 `narrative_arcs.csv`의 메타데이터(길이, 거리 전이, 허용 스타일, 피해 비율)만 참조하여 시퀀스 ID와 피해량을 편성함.
  - 클라이언트는 `sequence_beats.csv` 및 기존 4대 CSV(`cue_table_v6.csv`, `camera_frames_v3.csv`, `shake_presets_v3.csv`, `fx_names_v5.csv`)를 참조하여 실제 3D 모션·카메라·조명·음향을 구동함.

---

### 2.2 경기 포맷 이중 호환 (3라운드 2선승제 vs 라운지 단판 모드)

| 운영 포맷 | 라운드 구성 | 라운드당 시간 예산 | 휴식 / 결과 연출 | 적용 대상 및 시퀀스 편성 특징 |
| :--- | :---: | :---: | :--- | :--- |
| **표준 3라운드 2선승제**<br>(`STANDARD_3R`) | 최대 3R<br>(2선승 확정 시 종료) | `45.0초`<br>(라운드 내 KO 시 즉시 종료) | 라운드 간 휴식 `15.0초` (`SEQ_A03`, `REC` 회복) + 종료 후 6초 하이라이트 | 온라인 정규 매치, 모바일 아레나 모드. 라운드별 서사 아크 차등 배정(1R 탐색·접전 ➔ 2R 반전 ➔ 3R 총력전) |
| **라운지 쾌속 단판 모드**<br>(`BLITZ_1R`) | 단일 1R 승부 | `45.0초` 또는 `60.0초`<br>(매장 사이클 설정 따름) | 라운드 휴식 없음 + `SEQ_F01` 승리·6초 하이라이트 직행 | 오프라인 VIP 라운지 전광판·태블릿 베팅 회전율 최적화용. 단일 라운드 내 4-Act 전 구간 압축 전개 |

---

### 2.3 QA 연출 정책 정렬 (Presentation_Profile 및 고정 시간 예산)

* **기존 QA 규칙과 시네마틱 연출 요구 간 충돌 지점**:
  - 기존 `Rumble_Pit_전투_시뮬레이션_규칙_정의서.md` 8.2절은 히트스톱·슬로우 모션·딥 다이브 줌인을 전면 배제하고 있으나, `cue_table_v6.csv` 및 `내부회의록_261211`은 `0.08~0.12초` 히트스톱, `F_SLAM_CLOSE`, `0.4배속` KO 슬로우 등 강한 타격 임팩트를 요구함.
* **시간 총량 불변 원칙 (Fixed Duration Budget)**:
  - 시퀀스 내 `hitstop_s`(예: `0.08초`) 및 KO 직전 순간 연출은 **시퀀스 총 길이(`duration_ms`) 내부 시간 예산에 포함**하여 소비함.
  - 타격 정지 직후 Beat 3 복귀·회수 구간 프레임 속도를 미세 보정하므로, **시퀀스 종료 시각과 라운드 타이머(`45.0초`), 인플레이 베팅 락(`종료 5.0초 전`) 시점이 단 1ms의 오차도 없이 일치**함.
* **2종 연출 프로파일 (`Presentation_Profile`) 지원**:

| 프로파일 ID | 히트스톱 (`hitstop_s`) | 카메라 줌 범위 | KO 후속 연출 | 적용 권장 환경 |
| :--- | :--- | :--- | :--- | :--- |
| **`STANDARD_BROADCAST`**<br>(기본 방송·라운지형) | `0.06s ~ 0.12s` 허용<br>(시퀀스 내 시간 예산 소화) | `F_CLASH`, `F_COUNTER`, `F_SLAM_CLOSE` 전수 가동 | `0.4x` KO 슬로우(비동기 결과창 영역) + 6초 `F_HIGHLIGHT` | VIP 라운지 전광판, 모바일·웹 표준 관전 |
| **`COMPETITIVE_CLEAN`**<br>(QA 무왜곡 준수형) | `0.00s` (전면 비활성) | `F_TWO_SHOT`, `F_PUNCH_IN` 중심 완만 전환 | 등속(`1.0x`) 즉시 다운 + 결과 직행 | 심사·규제 대응 빌드 또는 무왜곡 옵션 선택 시 |

---

## 3. 4막(4-Act) 전투 서사 구조 및 6대 경기 아크(Narrative Arc)

### 3.1 4막(4-Act) 시간·텐션 배분 구조

```mermaid
flowchart LR
    Act1["Act 1: 오프닝·탐색<br>0% ~ 15% (0~6.5초)<br>텐션 20~35<br>등장 · 거리 재기 · 첫 교전"] --> Act2["Act 2: 주도권 공방·전환<br>15% ~ 60% (6.5~27초)<br>텐션 45~70<br>연타 · 회피 반격 · 벽 압박 · 격돌"]
    Act2 --> Act3["Act 3: 위기·투혼 반전<br>60% ~ 88% (27~39.5초)<br>텐션 75~92<br>가드 파괴 · 1 HP 생존 · 흐름 역전"]
    Act3 --> Act4["Act 4: 결정타·KO·하이라이트<br>88% ~ 100% (39.5~45초)<br>텐션 95~100<br>피니셔 F33/강타 · KO 선언 · 6초 리플레이"]
```

| 막(Act) | 라운드 진행 비율 | 45초 기준 배정 시간 | 목표 텐션 지수 | 핵심 역할 및 허용 시퀀스 카테고리 |
| :---: | :---: | :---: | :---: | :--- |
| **Act 1: 오프닝·탐색** | `0% ~ 15%` | `0.0초 ~ 6.5초` | `20 ~ 35` | 링 입장 대치(`F_INTRO`), 원형 탐색 걸음, 초반 간격 측정 (`Cat A`) |
| **Act 2: 주도권 공방** | `15% ~ 60%` | `6.5초 ~ 27.0초` | `45 ~ 70` | 스타일별 주력 공방, 회피·패링 카운터, 벽면 몰림, 크로스 카운터 (`Cat B, C`) |
| **Act 3: 위기·투혼 반전** | `60% ~ 88%` | `27.0초 ~ 39.5초` | `75 ~ 92` | 대미지 증폭, 가드 브레이크, Last Stand 1 HP 버티기, 투혼 역전 (`Cat B, D, E`) |
| **Act 4: 피니시·결과** | `88% ~ 100%` | `39.5초 ~ 45.0초` | `95 ~ 100` | 결정타(`F33` 슬램/강공) KO 피니시 또는 막판 10초 판정 확정 (`Cat D, E, F`) |

---

### 3.2 6대 경기 서사 아크(Narrative Arc) 카탈로그

서버는 양 선수의 종합 전투 지수 격차($\Delta \text{Power}$), 격투 스타일 상성, 시드 난수를 조합해 라운드당 1개의 서사 아크를 선정함.

| 아크 ID | 아크 명칭 | 발동 적합 조건 | Act 2~3 체력 굴곡 패턴 | 권장 피니시 (`Act 4`) |
| :--- | :--- | :--- | :--- | :--- |
| **`ARC_DOMINANCE`** | **일방 압도전** | 전력 격차 `≥ 25%` 및 인파이터/브롤러 우세 | 승자가 초반부터 우위 점유, 패자 1회 반격 저지 후 압박 지속 | 조기 KO(`30~38초`) 또는 대차 판정승 (`SEQ_B04`/`SEQ_F01`) |
| **`ARC_SEESAW`** | **시소 접전** | 전력 격차 `< 10%` 및 밸런서/테크니션 매치 | 양측 리드가 `2~3회` 이상 교차하며 `HP 15%` 이내 접전 유지 | 막판 10초 클라이맥스 난타전 (`SEQ_E02`) ➔ 판정/박빙 KO |
| **`ARC_COMEBACK`** | **대역전극 (추입형)** | 언더독 승리 시드 또는 아웃파이터/테크니션 역전 | 승자가 Act 2까지 `30%p` 이상 열세로 몰린 뒤 Act 3 투혼 반격 | 극적 역전 KO(`SEQ_D02` 또는 `SEQ_B03`) 및 이변 연출(`FX_Upset_01`) |
| **`ARC_LAST_STAND`** | **1 HP 투지 기적** | `GRT` 스탯 상위 선수의 극적 생존 시드 | 승자 `HP 1` 클램핑 생존(`SFX_PIT_LAST_STAND`) 직후 연속 반격 | `SEQ_E01` 연계 초고화력 역전 피니시 (`SEQ_F01`) |
| **`ARC_BRUTAL_SLAM`** | **특공 잡기 피니시** | 브롤러/인파이터 근접전 및 Tier 2 활성 시 | 잦은 근접 가드 대치 후 가드 브레이크·잡기 공방 집중 | `SEQ_D02`(`F33` 머리 잡아 찍기) 브루탈 KO 플로우 A |
| **`ARC_COUNTER_MASTER`** | **회피·패링 카운터승** | 아웃파이터/테크니션(`TEC` 상위) 승리 시 | 공격자의 공세를 회피(`SEQ_C01`) 및 패링(`SEQ_C04`)으로 2회 이상 역습 | 상대 헛침/캔슬 직후 `1.8배` 확정 카운터 KO (`SEQ_C04`/`SEQ_F01`) |

---

### 3.3 모멘텀 디렉터(Momentum Director) 편성 규칙

* **열세 측 반전(Swing) 의무 삽입**: `ARC_DOMINANCE`를 제외한 모든 아크에서, 일방 피격 `2회` 연속 발생 시 다음 시퀀스에 열세 측의 회피 반격(`SEQ_C01`), 크로스 카운터(`SEQ_C03`), 또는 투혼(`SEQ_E01`) 중 1종 이상을 의무 편성함.
* **반복 금지 창 (`No-Repeat Window = 2`)**: 직전 `2개` 시퀀스와 동일한 `seq_id` 재선택을 금지하여 동일 연출 연속 재생 방지.
* **원형 아레나 구역 순환 규칙**:
  - `SEQ_B04`(광폭 난타 넉백) 등으로 수비자가 `WALL` 구역에 몰린 상태에서는 `CENTER` 복귀 성향 시퀀스(`SEQ_C01` 측면 탈출, `SEQ_C02` 돌파 중앙 탈환, `SEQ_D02` 플로우 C 중앙 재대치) 가중치를 `2.0배` 가산하여 화면 구석 고착을 방지함.
* **종료 5.0초 베팅 락 연동**: 인플레이 모드에서 라운드 종료 `5.0초 전`(40.0초 지점) 경계 이전 시퀀스 완료 시 `pit:sequence_odds_sync`로 `BET_LOCKED` 상태를 전송하고, Act 4 클라이맥스 진입을 시각적으로 알림(`CLOCK_LAST10`, `LT_EdgeDim`).

---

## 4. 표준 전투 시퀀스 카탈로그 (Master Sequence Library 18종)

### 4.1 Tier 1(보유 25종 즉시 투입) vs Tier 2(신규 모션 확장) 이원화 기준

* **Tier 1 (즉시 투입 · 12종)**: 현재 엔진에 존재하는 `Rooster_001` 25종 클립(원본 20 + 가공 5)과 4대 CSV(`cue_table_v6`, `camera_frames_v3`, `shake_presets_v3`, `fx_names_v5`)만으로 **추가 외주 모션 대기 없이 즉시 제작·구동 가능한 시퀀스**.
* **Tier 2 (Drop-in 교체·확장 · 6종)**: 고차장 추가 모션(깃털 가드 `방1`, 맞발톱 패링 `방3`, 스탠딩 그로기, `F33/F34` 전용 2인 페어 모션 4종) 수령 시 기존 Tier 1 대체 슬롯에 **코드 변경 없이 클립 ID만 교체하여 투입하는 시퀀스**.

---

### 4.2 6대 카테고리 18종 시퀀스 상세 스펙표

#### 1) 카테고리 A · B (진입/탐색 3종 + 타격 공방 4종)

| 시퀀스 ID | 시퀀스 명칭 | Tier | 길이 (ms) | 거리 (진입➔종료) | 주체별 사용 클립 (보유/신규) | 연동 큐 / 카메라 / 쉐이크 / FX / SFX |
| :---: | :--- | :---: | :---: | :---: | :--- | :--- |
| **`SEQ_A01`** | **아레나 입장·초기 대치** | **Tier 1** | `3,000` | `LONG ➔ MID` | 양측 `05_Walk_34f` + `01_Idle_60f` | `F01`, `F_INTRO_A/B`➔`F_VS`, `FX_Intro_01`, `CROWD_SWELL` + `SFX_PIT_ROUND_START` |
| **`SEQ_A02`** | **원형 탐색·간격 재조정** | **Tier 1** | `2,500` | `ANY ➔ TARGET` | `05_Walk_34f` / `06_B_Walk_34f` / `07_Run_22f` | `-`, `F_TWO_SHOT`, `-`, `-`, 흙밟기 앰비언스 |
| **`SEQ_A03`** | **라운드 휴식·체력 회복** | **Tier 1** | `15,000` | `CENTER` | 양측 코너 복귀 `01_Idle_60f` | `-`, `F_BOTH_WIDE`, `-`, 회복 UI 펄스, `SFX_PIT_BELL_SINGLE` |
| **`SEQ_B01`** | **전진 부리 속사 연타 (`공1`)** | **Tier 1** | `3,800` | `MID ➔ CLOSE` | 공: `08_Jump_F_atk`+`11_Attack_40f`<br>수: `21_Hit_25f` | `F03`, `F_TWO_SHOT`, `Hit_S`, `FX_Hit_01+FX_Attack_01`, `SFX_PIT_HIT_POKE` |
| **`SEQ_B02`** | **2연타 콤보 돌파 (`공+공`)** | **Tier 1** | `4,000` | `CLOSE ➔ CLOSE` | 공: `11_Attack_x2`<br>수: `21_Hit_25f` ➔ `16_Up_Land_crit` | `F04`/`F05`, `F_PUNCH_IN`, `Hit_Double`, `FX_Hit_01+FX_Crit_01`, `SFX_PIT_HIT_SPUR`+`CRIT` |
| **`SEQ_B03`** | **비상 발톱 도약 급습 (`공3`)** | **Tier 1** | `4,500` | `LONG ➔ MID` | 공: `12_Jump_Attack_crit`<br>수: `16_Up_Land_crit` | `F05`, `F_PUNCH_IN`, `Crit_L`, `FX_Hit_01+FX_Crit_01`, `SFX_PIT_HIT_WING`+`CRIT` |
| **`SEQ_B04`** | **광폭 난타·벽면 몰림 (`공4`)** | **Tier 1** | `5,000` | `CLOSE ➔ WALL` | 공: `11_Attack_x2`+`12_Jump_Attack_crit`<br>수: `15_Down_Land_30f` | `F05`+`Wall`, `F_PUNCH_IN`, `Crit_L`, `FX_Wall_01+FX_Crit_01`, `SFX_PIT_HIT_WING`+`CRIT` |

#### 2) 카테고리 C · D (방어/회피/카운터 4종 + 특수 공방/가드브레이크 3종)

| 시퀀스 ID | 시퀀스 명칭 | Tier | 길이 (ms) | 거리 (진입➔종료) | 주체별 사용 클립 (보유/신규) | 연동 큐 / 카메라 / 쉐이크 / FX / SFX |
| :---: | :--- | :---: | :---: | :---: | :--- | :--- |
| **`SEQ_C01`** | **사이드 홉 회피➔즉시 반격 (`방2+공`)** | **Tier 1** | `4,200` | `CLOSE/WALL ➔ MID` | 공(역습): `09_Jump_L_Mirror_48f`+`08_Jump_F_atk`<br>헛침: `11_Attack_40f` | `F05`, `F_COUNTER`, `Hit_S`, `FX_Miss_01`➔`FX_Crit_01`, `SFX_PIT_DODGE`+`HIT_GEN` |
| **`SEQ_C02`** | **깃털 버티기 가드➔돌파 반격 (`방1+공`)** | **Tier 2**<br>*(Tier 1 대체 가능)* | `4,400` | `CLOSE ➔ CENTER` | `[Tier 2]` 신규 `Guard_Brace`+`Attack`<br>`[Tier 1 대체]` `06_B_Walk_34f`+`08_Jump_F_atk` | `F03`, `F_TWO_SHOT`, `Hit_S`, `FX_Attack_01`, `SFX_PIT_GUARD`+`HIT_GEN` |
| **`SEQ_C03`** | **동시 격돌 크로스 카운터 (`Clash`)** | **Tier 1** | `4,400` | `CLOSE ➔ MID` | 양측 동시 `12_Jump_Attack_crit` ➔ `21_Hit_25f` | `Clash`, `F_CLASH`, `Crit_L`, `FX_Clash_01`, `SFX_PIT_HIT_CRIT`+`CROWD_ROAR` |
| **`SEQ_C04`** | **맞발톱 쳐내기 패링 (`방3` 1.8배 역습)** | **Tier 2** | `4,500` | `CLOSE ➔ MID` | 공(패링): 신규 `Spur_Parry`+`12_Jump_Attack_crit`<br>수: 캔슬 `Standing_Groggy` | `F05`, `F_COUNTER`, `Crit_L`, `FX_Clash_01+FX_Crit_01`, `SFX_PIT_GUARD_GEN`+`CRIT` |
| **`SEQ_D01`** | **가드 브레이크➔스탠딩 그로기** | **Tier 2** | `4,600` | `CLOSE ➔ CLOSE` | 공: `12_Jump_Attack_crit`+`11_Attack_x2`<br>수: 신규 `Guard_Break`+`Groggy` | `GuardBreak`, `F_COUNTER`, `Crit_L`, `FX_GuardBreak_01`, `SFX_PIT_HIT_CRIT` |
| **`SEQ_D02`** | **특공 `F33` 머리 잡아 바닥 찍기 (3대 분기)** | **Tier 1(프로토)**<br>➔ **Tier 2(페어)** | `4,800` | `CLOSE ➔ CENTER` | `[Tier 1]` `12_Jump_Attack_crit`+`13_Down_Land_60f`(좌표동기화) / `15_Down_Land_30f`(플로우C)<br>`[Tier 2]` 2인 페어 잡기·슬램 | `F33`, `F_SLAM_CLOSE`, `KO_Slam`, `FX_Slam_01`, `SFX_Slam`+`CROWD_ROAR` |
| **`SEQ_D03`** | **특방 `F34` 잡힌 머리 풀고 반격** | **Tier 2** | `4,500` | `CLOSE ➔ MID` | `[Tier 2]` 2인 페어 잡기 탈출 + 발톱 역습 | `F34`, `F_COUNTER`, `Hit_Double`, `FX_Clash_01`, `SFX_PIT_DODGE`+`HIT_SPUR` |

#### 3) 카테고리 E · F (위기/투혼 역전 2종 + 피니시/결과 2종)

| 시퀀스 ID | 시퀀스 명칭 | Tier | 길이 (ms) | 거리 (진입➔종료) | 주체별 사용 클립 (보유/신규) | 연동 큐 / 카메라 / 쉐이크 / FX / SFX |
| :---: | :--- | :---: | :---: | :---: | :--- | :--- |
| **`SEQ_E01`** | **라스트 스탠드 1 HP 생존➔투혼 반격** | **Tier 1** | `5,400` | `WALL/CLOSE ➔ MID` | 생존자: `21_Hit_25f`➔`20_Win_B_60f`(배속변조+오라)➔`11_Attack_x2` | `F10`+`LastStand`, `F_LOW_PUSH`, `Rally_Rumble`, `FX_Rally_01`, `SFX_PIT_LAST_STAND`+`CRIT` |
| **`SEQ_E02`** | **막판 10초 클라이맥스 난타전** | **Tier 1** | `5,000` | `CLOSE ➔ CLOSE` | 양측 교차 `11_Attack_x2` + `08_Jump_F_atk` | `F08`+`F11`, `F_TIGHT`, `Climax_Rumble`, `LT_EdgeDim+FX_Crit_01`, `CROWD_ROAR` |
| **`SEQ_F01`** | **브루탈 KO 피니셔·승자 포효·6초 하이라이트** | **Tier 1** | `3,400`<br>*(+결과 15s)* | `ANY ➔ KO` | 패자: `13_Down_Land_60f` (미동 없음)<br>승자: `20_Win_B_60f` | `KO`, `F_PULL_BACK`➔`F_WINNER`➔`F_HIGHLIGHT`, `KO_Slam`, `FX_Ko_01`+`LT_Highlight`, `SFX_PIT_KNOCKDOWN`+`KO_BELL`+`CROWD_ROAR` |
| **`SEQ_F02`** | **판정 종료·판정승 / 무승부 타블라** | **Tier 1** | `3,000`<br>*(+결과 15s)* | `ANY ➔ CENTER` | 승자: `20_Win_B_60f` / 패자: `06_B_Walk_34f` / 무승부: `01_Idle_60f` | `Decision`/`Draw`, `F_WINNER` 또는 `F_BOTH_WIDE`, `Highlight_Pulse`, `FX_Draw_01`, `SFX_PIT_BELL_SINGLE`+`CROWD_ROAR` |

---

## 5. 단일 시퀀스 내부 4-Beat 구조 및 이음새 제거(Seamless Handover) 규격

### 5.1 단일 시퀀스 4-Beat 타임라인 해부

모든 전투 시퀀스(`Cat B ~ E`)는 아래 **4개 표준 박자(4-Beat)** 로 구성되며, 각 Beat의 시간 합계가 시퀀스 총 길이(`duration_ms`)와 일치함.

```mermaid
sequenceDiagram
    autonumber
    participant Runner as Sequence Runner
    participant Anchor as Pair Anchor Sync
    participant Anim as Animator (Red/Blue)
    participant Cue as 4대 CSV 연출·SFX

    Note over Runner,Cue: Beat 1 — 예고 및 진입 앵커 정렬 (0.3s ~ 0.7s)
    Runner->>Anchor: 진입 거리 및 Yaw 대치 각도 보간
    Runner->>Anim: 준비 동작 Crossfade (0.15s~0.20s)
    Runner->>Cue: 예고 카메라 전환 (F_CLASH / F_LOW_PUSH 등)

    Note over Runner,Cue: Beat 2 — 충돌 및 임팩트 (0.2s ~ 0.6s)
    Runner->>Anim: 공격 타격 프레임 도달
    Runner->>Cue: hitstop_s(0.06~0.12s) + Shake + FX + SFX + HP/가드 차감

    Note over Runner,Cue: Beat 3 — 리액션 및 후속 분기 (0.5s ~ 1.2s)
    Runner->>Anim: 피격/그로기/넉다운/카운터 역습 재생
    Runner->>Cue: 플로팅 데미지 + 크리티컬 단발 화면 혈흔(조건부)

    Note over Runner,Cue: Beat 4 — 회수 및 다음 거리 보간 (0.4s ~ 0.8s)
    Runner->>Anchor: 종료 거리(CLOSE/MID/WALL) 정착 및 원형 벽면 클램핑
    Runner->>Cue: 카메라 F_TWO_SHOT 복귀 + 라이브 배당률 갱신
```

---

### 5.2 2인 좌표 페어링(Pair Anchor Sync), 루트 모션 및 원형 벽면 클램핑

* **Pair Anchor Sync (중점·축 정렬 규격)**:
  - 시퀀스 시작 시점($t = 0$)에 두 닭 캐릭터의 현재 월드 좌표 $(P_R, P_B)$의 중점 $M = \frac{P_R + P_B}{2}$를 기준 앵커로 설정하고, 시퀀스 전용 교전 축 벡터 $\vec{u} = \text{Normalize}(P_B - P_R)$를 산출함.
  - Beat 1(`0.3s~0.7s`) 동안 두 닭을 `entry_distance`(예: `CLOSE = 0.95m`, `MID = 1.80m`, `LONG = 3.00m`)로 부드럽게 선형 보간(`Lerp`)하여, Beat 2 충돌 시 부리/발톱이 허공을 가르거나 몸통을 관통하는 현상을 방지함.
* **루트 모션 오차 보정 및 애니메이션 Crossfade**:
  - 보유 25종 클립의 루트 이동량 편차를 흡수하기 위해 시퀀스 재생 중 루트 모션(`Apply Root Motion`)을 끄고, `sequence_beats.csv`에 정의된 키프레임 오프셋 커브로 좌표를 제어함.
  - 시퀀스 경계(Beat 4 끝 ➔ 다음 시퀀스 Beat 1 시작)에서는 `0.15s ~ 0.25s` Animator Crossfade로 자세 전환을 연결함.
* **원형 벽면 아레나 좌표 클램핑**:
  - 경기장 반경은 `4.0m`(직경 `8.0m`)이며, 캐릭터 메쉬 외곽 충돌을 방지하기 위해 유효 이동 반경을 **`3.40m` (`WALL_CLAMP_RADIUS`)** 로 제한함.
  - `SEQ_B04` 등 넉백 시퀀스 종료 위치가 반경 `3.40m`를 초과하면 외곽 벽면 방향으로 좌표를 클램핑하고, 즉시 `FX_Wall_01`(흙먼지/깃털)을 트리거하여 물리적 벽 격돌감을 표현함.

---

### 5.3 Proto_Editor 4대 CSV 연동 및 연속 연출 쿨다운 제어

* **기존 4대 CSV 직접 매핑**:
  - `sequence_beats.csv`의 `cue_id` 필드가 기존 `cue_table_v6.csv`의 행(`F01`~`F34`)을 직접 호출함.
  - 이를 통해 `Proto_Editor`의 4대 탭(CAMERA, SHAKE, CUTS, LIGHT)에서 아트·연출 담당자가 튜닝한 수치(`camera_frames_v3.csv`, `shake_presets_v3.csv`, `fx_names_v5.csv`)가 시퀀스 전투에도 그대로 반영됨.
* **연속 연출 충돌 방지 제어**:
  - `cue_table_v6.csv`의 `cooldown_s`(예: `F05=5초`, `F08=6초`, `F10=3초`), `camera_frames_v3.csv`의 `min_gap_s`(예: `F_LOW_PUSH=3.0초`) 규칙을 준수함.
  - 쿨다운 중 동일 등급 카메라·쉐이크 요청이 재발생하면 카메라 컷을 생략하고 `fallback_shake`(예: `F05`의 `Hit_Double`)로 자동 대체하여 시각 피로를 억제함.

---

## 6. 서버 결정론적 시퀀스 편성 알고리즘 및 핵심 수식

### 6.1 4단계 서버 시퀀스 컴파일러 파이프라인

```mermaid
flowchart LR
    Step1["1단계: 경기 결과·궤적 확정<br>스탯·스타일·시드 기반<br>최종 승자·종료 시간·라운드 스코어 산출"] --> Step2["2단계: 아크 및 목표 궤적 설정<br>6대 아크 중 1종 선정<br>Act별 목표 HP 손실 비율 할당"]
    Step2 --> Step3["3단계: 시퀀스 체인 샘플링<br>W_seq 가중치 + 모멘텀 디렉터<br>No-Repeat(2) 적용해 45초 블록 조립"]
    Step3 --> Step4["4단계: Beat별 피해량 정규화<br>D_beat 정수 배분 및 잔차 흡수<br>합계 오차 0 검증 후 패킷 생성"]
```

* **1단계 (결과 확정)**: 기존 시뮬레이션 스탯·상성·컨디션·시드 난수로 라운드 승자, 종료 방식(KO vs 판정), 목표 종료 시간($T_{\text{end}} \le 45.0\text{s}$)을 먼저 결정함.
* **2단계 (아크 및 HP 궤적 배분)**: 승패 격차·스타일에 따라 6대 아크 중 하나를 선택하고, Act 1~4별 양측 목표 HP 소모량($\Delta \text{HP}_{\text{Red}}, \Delta \text{HP}_{\text{Blue}}$)을 설정함.
* **3단계 (시퀀스 체인 샘플링)**: 현재 진행 비율(`Act`), 텐션 지수($T_{\text{idx}}$), 현재 거리 상태, 직전 2개 이력을 입력으로 후보 시퀀스별 선택 가중치($W_{\text{seq}}$)를 계산하여 블록을 순차 배치함.
* **4단계 (Beat별 피해량 분배 및 합산 검증)**: 각 시퀀스에 할당된 피해량을 내부 타격 Beat 가중치에 따라 정수 분할하고, 마지막 타격 Beat에서 반올림 오차를 보정해 총합 일치성을 검증함.

---

### 6.2 시퀀스 편성·텐션·피해 배분 핵심 수식 3종

#### 1) 시퀀스 선택 가중치 점수 ($W_{\text{seq}}$)

$$W_{\text{seq}} = B_{\text{style}} \times M_{\text{arc}} \times M_{\text{dist}} \times M_{\text{tension}} \times P_{\text{repeat}}$$

* **[한글 개념식]**: 시퀀스 선택 가중치 = 스타일 기본 적합도 × 서사 아크 보정 배율 × 진입 거리 일치 배율 × 텐션 구간 일치 배율 × 반복 감쇄 페널티
* **[연산식 설명]**:
  - $B_{\text{style}}$: 공격 주체 격투 스타일의 해당 시퀀스 기본 가중치(`1.0 ~ 2.0`).
  - $M_{\text{arc}}$: 현재 라운드 서사 아크(`ARC_*`)에서 해당 시퀀스에 부여된 권장 배율(`0.5 ~ 2.2`).
  - $M_{\text{dist}}$: 직전 시퀀스의 종료 거리와 현재 시퀀스의 `entry_distance` 일치 시 `1.5`, 불일치(보간 필요) 시 `0.7`.
  - $M_{\text{tension}}$: 현재 라운드 텐션 지수($T_{\text{idx}}$)가 시퀀스 권장 텐션 구간에 포함 시 `1.4`, 범위 외 `0.4`.
  - $P_{\text{repeat}}$: 직전 2개 시퀀스(`No-Repeat Window=2`)에 포함 시 `0.0`(선택 불가), 최근 4개 내 포함 시 `0.5`, 미포함 시 `1.0`.
* **[계산 예시]**:
  - 인파이터 선수가 `ARC_COMEBACK`의 Act 2(`M_arc = 1.6`)에서 직전 종료 거리가 `CLOSE`로 일치(`M_dist = 1.5`)하고, 텐션 구간이 부합(`M_tension = 1.4`)하며 최근 미사용(`P_repeat = 1.0`), 스타일 적합도 `1.5`인 `SEQ_B04` 후보 점수:
  - $W_{\text{seq}} = 1.5 \times 1.6 \times 1.5 \times 1.4 \times 1.0 = 5.04$

#### 2) 라운드 서사 텐션 지수 ($T_{\text{idx}}$)

$$T_{\text{idx}} = \text{최솟값}\left(100, \;\; 20 + 45 \times \left(\frac{t_{\text{elapsed}}}{T_{\text{round}}}\right) + 25 \times \left(1 - \frac{|\text{HP}_R - \text{HP}_B|}{\max(\text{HP}_{R,0}, \text{HP}_{B,0})}\right) + B_{\text{crisis}}\right)$$

* **[한글 개념식]**: 라운드 서사 텐션 지수 = $\min$(100, 기본값 20 + 시간 경과 기여분(최대 45) + 체력 접전 근접도 기여분(최대 25) + 위기·역전 보너스)
* **[연산식 설명]**:
  - $t_{\text{elapsed}}$: 현재 라운드 경과 시간(초), $T_{\text{round}}$: 라운드 전체 시간 예산(`45.0초`).
  - $\text{HP}_R, \text{HP}_B$: 현재 양측 잔여 HP, $\text{HP}_{R,0}, \text{HP}_{B,0}$: 라운드 시작 시 양측 초기 HP.
  - $B_{\text{crisis}}$: 어느 한쪽의 잔여 HP가 `25%` 이하이거나 막판 10초 진입 시 `+15`, Last Stand 발동 시 `+20` 가산.
* **[계산 예시]**:
  - 라운드 `27.0초` 경과($T_{\text{round}} = 45.0$), 레드 불릿 초기 HP `778` 중 현재 `279`, 블레이징 윙 초기 HP `726` 중 현재 `562`, 레드 불릿 HP가 35.9%(위기 보너스 없음, $B_{\text{crisis}} = 0$)인 시점:
  - 시간 기여분: $45 \times \frac{27.0}{45.0} = 27.0$
  - 접전 기여분: $25 \times \left(1 - \frac{|279 - 562|}{778}\right) = 25 \times \left(1 - \frac{283}{778}\right) \approx 25 \times 0.6362 = 15.91$
  - $T_{\text{idx}} = \min(100, 20 + 27.0 + 15.91 + 0) = 62.91$ (Act 2 후반 ➔ Act 3 전환 구간 진입)

#### 3) 시퀀스 Beat별 타격 피해량 정규화 배분식 ($D_{\text{beat}, k}$)

$$D_{\text{beat}, k} = \begin{cases} \text{반올림}\left(D_{\text{seq}} \times \frac{r_k}{\sum_{j=1}^{m} r_j}\right), & 1 \le k < m \\[8pt] D_{\text{seq}} - \sum_{j=1}^{m-1} D_{\text{beat}, j}, & k = m \end{cases}$$

* **[한글 개념식]**: 일반 타격 Beat 피해량 = 반올림(시퀀스 총 피해량 × 해당 Beat 가중치 ÷ 전체 타격 Beat 가중치 합), 마지막 타격 Beat 피해량 = 시퀀스 총 피해량 − 앞선 타격 Beat들의 배분 피해 합계
* **[연산식 설명]**:
  - $D_{\text{seq}}$: 시퀀스 컴파일러가 해당 시퀀스에 할당한 총 정수 피해량.
  - $m$: 해당 시퀀스 내 실제 타격 판정이 발생하는 Beat 개수($m \ge 1$).
  - $r_k$: $k$번째 타격 Beat의 비중 가중치(예: 2연타 1타 `0.40`, 2타 마무리 `0.60`).
  - 마지막 Beat($k=m$)에서 누적 반올림 잔차를 전량 흡수하여 시퀀스 실제 차감 합계와 목표 $D_{\text{seq}}$ 간 오차 0 유지.
* **[계산 예시]**:
  - `SEQ_B02`(2연타 콤보)에 총 피해량 $D_{\text{seq}} = 278$이 할당되고, Beat 2(1타) 가중치 $r_1 = 0.40$, Beat 3(2타) 가중치 $r_2 = 0.60$인 경우:
  - $D_{\text{beat}, 1} = \text{반올림}\left(278 \times \frac{0.40}{1.00}\right) = \text{반올림}(111.2) = 111$
  - $D_{\text{beat}, 2} = 278 - 111 = 167$
  - 합계 검증: $111 + 167 = 278$ (오차 0)

---

### 6.3 경계값 및 예외 상황 처리 매트릭스

| 경계값 / 예외 상황 | 트리거 조건 | 서버 컴파일러 및 클라이언트 처리 규칙 |
| :--- | :--- | :--- |
| **시간 예산 과부족 보정** | 편성 누적 시간이 `45.0초`와 `±0.5s ~ ±1.5s` 차이 발생 | 인접한 `SEQ_A02`(탐색)의 Beat 1·Beat 4 길이를 `±750ms` 범위 내 동적 신축하여 총합 `45,000ms` 정렬 |
| **조기 KO 발생 절단** | 45초 이전 시퀀스에서 수비자 잔여 `HP = 0` 도달 | 후속 시퀀스 편성 즉시 중단 후 해당 라운드 말미에 `SEQ_F01`(KO 피니시 3.4초)만 직결 |
| **최소 피해량 및 0 이하 클램핑** | 타격 시 피해량 `< 1` 또는 Last Stand 발동 시 HP `≤ 0` | 타격당 최소 피해 `1` 보장; Last Stand 트리거 시 해당 시퀀스 피해량을 `현재 HP - 1`로 상한 클램핑(`HP = 1` 고정) |
| **동시 KO / 무승부 판정** | `SEQ_C03`(크로스 카운터)에서 양측 동시 `HP = 0` 또는 시간 종료 동률 | 기존 MVP 규칙 준수: 잔여 HP 비율 ➔ 총 누적 피해량 ➔ 20ms 이내 동시 KO 시 라운드 무승부(`SEQ_F02` 타블라) 처리 |
| **클라이언트 패킷 지연/누락** | 인플레이 환경에서 다음 `pit:sequence_step` 수신 지연 | 선행 버퍼 1개 소진 후에도 미수신 시 `SEQ_A02` 루프 대기 자세 유지 후 타임스탬프 보간으로 즉시 재동기화 |

---

## 7. 네트워크 패킷 규격, 인플레이 베팅 보안 및 신규 마스터 CSV 3종

### 7.1 WebSocket 시퀀스 전용 패킷 3종 명세

| 패킷 이벤트명 | 송신 모드 및 시점 | 핵심 페이로드 필드 | 목적 |
| :--- | :--- | :--- | :--- |
| **`pit:sequence_manifest`** | **사전 베팅 전용 모드**<br>베팅 마감(`BETS CLOSED`) 직후 1회 | `match_id`, `round`, `arc_id`, `profile`, `total_duration_ms`, `sequences[]` (전체 목록 + Beat 피해량) | 사전 베팅만 허용되는 라운드/매치에서 클라이언트 선로딩 및 타임라인 무지연 재생 |
| **`pit:sequence_step`** | **인플레이 라이브 베팅 활성 시**<br>시퀀스 전환 경계마다 1~2초 선행 | `match_id`, `round`, `seq_index`, `start_ms`, `duration_ms`, `seq_id`, `attacker`, `defender`, `beats[]`, `signature` | **JIT 슬라이딩 윈도우 전송**: 미래 승패 노출을 막고 현재+직후 1개 블록만 안전 전달 |
| **`pit:sequence_odds_sync`** | **인플레이 베팅 활성 시**<br>매 시퀀스 Beat 4 종료 직전 | `match_id`, `round`, `seq_index`, `remaining_ms`, `red_hp`, `blue_hp`, `odds_red`, `odds_blue`, `bet_status` (`OPEN` / `LOCKED`) | 시퀀스 경계 라이브 배당률 동기화 및 종료 5.0초 전 베팅 락(`LOCKED`) 강제 |

#### ■ `pit:sequence_step` JSON 패킷 예시

```json
{
  "event": "pit:sequence_step",
  "data": {
    "match_id": "F-20261217-01",
    "round": 1,
    "seq_index": 9,
    "start_ms": 36800,
    "duration_ms": 4800,
    "seq_id": "SEQ_D02",
    "presentation_profile": "STANDARD_BROADCAST",
    "attacker": "RED",
    "defender": "BLUE",
    "entry_distance": "CLOSE",
    "exit_distance": "KO",
    "wall_zone": "CENTER",
    "beats": [
      { "beat": 1, "offset_ms": 0, "dur_ms": 600, "cue_id": "-", "dmg_target": "NONE", "dmg": 0 },
      { "beat": 2, "offset_ms": 600, "dur_ms": 500, "cue_id": "F33", "dmg_target": "BLUE", "dmg": 127 },
      { "beat": 3, "offset_ms": 1100, "dur_ms": 2200, "cue_id": "F33", "dmg_target": "BLUE", "dmg": 190 },
      { "beat": 4, "offset_ms": 3300, "dur_ms": 1500, "cue_id": "-", "dmg_target": "NONE", "dmg": 0 }
    ],
    "remaining_hps": { "red_hp": 1, "blue_hp": 0 },
    "signature": "hmac_sha256_9f4b2c..."
  }
}
```

---

### 7.2 인플레이 라이브 베팅 보안 설계 (JIT 슬라이딩 윈도우)

* **위협 모델**: 클라이언트에서 미래 라운드 전체 시퀀스(`pit:sequence_manifest`)를 라운드 시작 시 한 번에 수신할 경우, 네트워크 패킷 스니핑 또는 메모리 덤프로 **향후 승패와 KO 시점을 미리 열람한 뒤 인플레이 베팅으로 부당 이득을 취하는 어뷰징**이 발생할 수 있음.
* **이중 전송 보안 정책**:
  - **사전 베팅 전용 매치 (`INPLAY_BETTING = false`)**: 베팅이 이미 `BETS CLOSED` 상태이므로 `pit:sequence_manifest` 일괄 전송 허용.
  - **인플레이 라이브 베팅 활성 매치 (`INPLAY_BETTING = true`)**: 전체 Manifest 송신을 **전면 금지**하고, 서버가 현재 재생 중인 시퀀스(`N`)와 다음 선행 버퍼(`N+1`) **최대 2개 블록만** `pit:sequence_step`으로 순차 푸시함.
  - **베팅 락 검증**: 클라이언트가 인플레이 베팅을 요청할 때 서버는 패킷 서명과 서버 기준 경과 시간(`remaining_ms > 5000`)을 재검증하며, 이미 송출된 `N+1` 블록에 포함된 KO 판정 직전 구간은 자동으로 `LOCKED` 처리함.

---

### 7.3 신규 마스터 CSV 3종 스키마 정의

| 파일명 | 역할 | 핵심 컬럼 스키마 | 비고 |
| :--- | :--- | :--- | :--- |
| **`sequence_master.csv`** | 18종 표준 시퀀스 마스터 정의 | `seq_id,category,title,tier,duration_ms,entry_dist,exit_dist,attacker_clip,defender_clip,primary_cue,tension_min,tension_max,allow_styles,note` | 서버·클라이언트 공용 참조 (18행) |
| **`sequence_beats.csv`** | 시퀀스별 4-Beat 세부 타임라인 | `seq_id,beat_no,beat_role,offset_ms,dur_ms,cue_id,cam_override,shake_override,fx_override,sfx_id,hitstop_ms,dmg_ratio` | 클라이언트 Runner 및 `Proto_Editor` 연동용 |
| **`narrative_arcs.csv`** | 6대 경기 서사 아크 가중치 | `arc_id,arc_name,power_diff_min,power_diff_max,act1_hp_share,act2_hp_share,act3_hp_share,act4_hp_share,min_swing_cnt,preferred_finish_seq,note` | 서버 컴파일러 아크 선정·예산 분배용 (6행) |

---

## 8. 실전 1라운드(45.0초) 시퀀스 타임라인 풀 워크스루

### 8.1 매치 프로필 및 아크 선정 (`ARC_COMEBACK`)

* **매치 식별자**: `F-20261217-01` (표준 1라운드 `45.0초` 시퀀스 워크스루)
* **출전 선수**:
  - **Red Corner**: `11. 레드 불릿 (Red Bullet)` — 전설급 / **인파이터** / 초기 `HP 778`, `POW 64`, `DEF 58`, `TEC 52`, `GRT 45`
  - **Blue Corner**: `1. 블레이징 윙 (Blazing Wing)` — 전설급 / **아웃파이터** / 초기 `HP 726`, `POW 53`, `DEF 63`, `TEC 58`, `GRT 44`
* **선정 서사 아크**: **`ARC_COMEBACK` (추입마형 대역전극)** — 초반 아웃파이터(블레이징 윙)가 거리전과 도약 급습으로 레드 불릿을 `HP 1`까지 몰아붙이나, Act 3 라스트 스탠드 생존 후 Act 4 특공 `F33`으로 KO 역전승 달성.

---

### 8.2 0.0초 ~ 45.0초 11개 시퀀스 블록 풀 타임라인

| 순번 | 구간 (초) | 길이 | Act | 시퀀스 ID | 주요 모션 / 연출 큐 (`cue` / `cam` / `FX` / `SFX`) | Red 피해 | Blue 피해 | Red 잔여 HP | Blue 잔여 HP | 라이브 배당 (Red : Blue) |
| :---: | :---: | :---: | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **1** | `0.0 ~ 3.0` | `3.0s` | Act 1 | **`SEQ_A01`** | 양측 링 입장·대치 / `F01`, `F_INTRO_A/B`➔`F_VS`, `FX_Intro_01`, `SFX_PIT_ROUND_START` | `0` | `0` | **778** | **726** | `1.85` : `2.05` |
| **2** | `3.0 ~ 5.5` | `2.5s` | Act 1 | **`SEQ_A02`** | 원형 탐색 걸음·아웃파이터 거리 확보 / `F_TWO_SHOT`, 간격 `MID ➔ LONG` | `0` | `0` | **778** | **726** | `1.85` : `2.05` |
| **3** | `5.5 ~ 9.3` | `3.8s` | Act 2 | **`SEQ_B01`** | Blue `[공1]` 전진 부리 속사 견제 (`08_Jump_F_atk`) / `F03`, `Hit_S`, `SFX_PIT_HIT_POKE` | **`-42`** | `0` | **736** | **726** | `1.92` : `1.97` |
| **4** | `9.3 ~ 13.8` | `4.5s` | Act 2 | **`SEQ_B03`** | Blue `[공3]` 비상 발톱 급습 (`12_Jump_Attack_crit`) / `F05`, `F_PUNCH_IN`, `Crit_L`, `FX_Crit_01` | **`-128`** | `0` | **608** | **726** | `2.28` : `1.68` |
| **5** | `13.8 ~ 18.0` | `4.2s` | Act 2 | **`SEQ_C01`** | Red 사이드 홉 회피➔역습 (`09_Jump_L_Mirror_48f`+`08_Jump_F_atk`) / `F_COUNTER`, `SFX_PIT_DODGE` | `0` | **`-68`** | **608** | **658** | `2.05` : `1.85` |
| **6** | `18.0 ~ 23.0` | `5.0s` | Act 2 | **`SEQ_B04`** | Blue 광폭 난타·벽면 몰림 (`FX_Wall_01`) / Red 외곽 벽면(`WALL`) 격돌 | **`-215`** | `0` | **393** | **658** | `2.85` : `1.42` |
| **7** | `23.0 ~ 27.4` | `4.4s` | Act 2 | **`SEQ_C03`** | 양측 동시 격돌 크로스 카운터 / `F_CLASH`, `FX_Clash_01`, `Crit_L` | **`-114`** | **`-96`** | **279** | **562** | `3.10` : `1.36` |
| **8** | `27.4 ~ 31.4` | `4.0s` | Act 3 | **`SEQ_B02`** | Blue 2연타 콤보 돌파 (`11_Attack_x2`: Beat2 `-111`, Beat3 `-167`) / Red **HP 1 클램핑 직전** | **`-278`** | `0` | **1** | **562** | `6.80` : `1.12` |
| **9** | `31.4 ~ 36.8` | `5.4s` | Act 3 | **`SEQ_E01`** | Red **라스트 스탠드 1 HP 생존** ➔ 투혼 반격 (`F_LOW_PUSH`, `FX_Rally_01`, `SFX_PIT_LAST_STAND`) | `0` | **`-245`** | **1** | **317** | `2.45` : `1.58` |
| **10** | `36.8 ~ 41.6` | `4.8s` | Act 4 | **`SEQ_D02`** | **베팅 락(40.0s)** 직전 시동 ➔ Red **특공 `F33` 바닥 찍기** (`F_SLAM_CLOSE`, `FX_Slam_01`, `KO_Slam`, Beat2 `-127` + Beat3 `-190`) | `0` | **`-317`** | **1** | **0** | **`LOCKED`** |
| **11** | `41.6 ~ 45.0` | `3.4s` | Act 4 | **`SEQ_F01`** | Blue `13_Down_Land_60f` 바닥 미동 없음 ➔ **`F_PULL_BACK` ➔ `F_WINNER` + `SFX_PIT_KO_BELL` + 6초 하이라이트 진입** | `0` | `0` | **1** | **0** | **Red KO 승 확정** |

---

### 8.3 시간 및 체력(HP) 누적 차감 무결성 검증

* **총 시간 예산 일치 검증**:
  $$3.0 + 2.5 + 3.8 + 4.5 + 4.2 + 5.0 + 4.4 + 4.0 + 5.4 + 4.8 + 3.4 = 45.0\text{초}$$
  - 라운드 표준 시간 `45.0초`와 오차 `0.0초`.
* **양측 누적 피해량 및 잔여 HP 대조**:
  - **Red Bullet**: 초기 `778` − 누적 피격 `(42 + 128 + 215 + 114 + 278) = 777` ➔ 최종 잔여 **`1 HP`** (라스트 스탠드 생존 후 승리).
  - **Blue Blazing Wing**: 초기 `726` − 누적 피격 `(68 + 96 + 245 + 317) = 726` ➔ 최종 잔여 **`0 HP`** (특공 `F33` 피니시 KO).

---

## 9. 기존 기획서·자산 변경 영향도 및 보유 25종 클립 매핑

### 9.1 기존 6종 기획·데이터 자산 영향도 대조표

| 기존 대상 문서 / 자산 | 현행 유지 항목 (재사용) | 시퀀스 방식 개편에 따른 변경 항목 |
| :--- | :--- | :--- |
| **`Rumble Pit MVP 구성안.md`** | 24시간 대진 48회, 매칭 알고리즘, 9대 기술, 스탯/파이트머니/배당 공식, 5초 전 베팅 락 | 3.4절·3.7절을 실시간 0.1초 틱에서 **4-Act 시퀀스 편성 모델**로 갱신; 6.3절 WebSocket 이벤트에 `pit:sequence_*` 추가 |
| **`Rumble_Pit_전투_시뮬레이션_규칙_정의서.md`** | 원형 8m 경기장, 3단계 거리, 5대 스타일 성향, 9대 기술 상성 및 크로스 카운터 판정 규칙 | 8.2절 히트스톱 전면 배제 조항을 **`Presentation_Profile` + 고정 시간 예산 원칙**으로 개정 |
| **`Rumble Pit 전투 장면 인게임 구성안.md`** | HUD 레이아웃, 플로팅 데미지 VFX 7종, 아레나 뷰포트 계층 구조 | 5.1절 `pit:combat_tick` 실시간 수신 구조를 **4-Beat Sequence Runner** 재생 구조로 전환 |
| **`Rumble Pit 선수 공격 방어 동작 구성안.md`** | 비의인화 닭 골격 모션, 6대 이동·공격 4종·방어 3종·F33/F34 상세 동작 규격 | 개별 동작을 **Pair Anchor Sync 좌표 규격 및 4-Beat 클립 오프셋** 단위로 재편 |
| **`Rumble Pit 인게임 사운드 구성안.md`** | `BGM_PIT_FIGHT`, 26종 실사 폴리 SFX, 라운드 아나운서 보이스 3종, -4.5dB 덕킹 | 수정 최소(100% 재사용): 시퀀스 `sequence_beats.csv`의 `sfx_id` 컬럼에 기존 SFX ID 직접 매핑 |
| **`Proto_Editor` 4대 CSV** | `cue_table_v6.csv`, `camera_frames_v3.csv`, `shake_presets_v3.csv`, `fx_names_v5.csv` | 기존 스키마 유지; `sequence_master.csv`, `sequence_beats.csv`, `narrative_arcs.csv` 3종만 신규 추가 |

---

### 9.2 보유 25종 애니메이션 클립의 Tier 1 / Tier 2 시퀀스 매핑

| 구분 | 클립명 (보유 자산 / 신규) | 현재 상태 | 시퀀스 카탈로그 투입 매핑 |
| :--- | :--- | :---: | :--- |
| **보유 원본** | `01_Idle_60f`, `05_Walk_34f`, `06_B_Walk_34f`, `07_Run_22f` | 보유 완료 | `SEQ_A01`, `SEQ_A02`, `SEQ_A03`, `SEQ_C02(Tier 1 대체)`, `SEQ_F02` |
| **보유 원본** | `11_Attack_40f`, `13_Down_Land_60f`, `15_Down_Land_30f`, `20_Win_B_60f`, `21_Hit_25f` | 보유 완료 | `SEQ_B01`, `SEQ_B04`, `SEQ_D02(프로토)`, `SEQ_E01`, `SEQ_F01`, `SEQ_F02` |
| **실무 가공 (5종)** | `08_Jump_F_atk`, `09_Jump_L_Mirror_48f`, `11_Attack_x2`, `12_Jump_Attack_crit`, `16_Up_Land_crit` | 보유 완료 | `SEQ_B01`, `SEQ_B02`, `SEQ_B03`, `SEQ_B04`, `SEQ_C01`, `SEQ_C03`, `SEQ_D02`, `SEQ_E01`, `SEQ_E02` |
| **신규 수령 대기** | `방1 깃털 가드`, `방3 맞발톱 패링`, `스탠딩 그로기`, `F33/F34 2인 페어 모션 4종` | 작업 대기 | 수령 즉시 `SEQ_C02(정식)`, `SEQ_C04`, `SEQ_D01`, `SEQ_D02(페어)`, `SEQ_D03` **Tier 2 Drop-in 교체** |

---

## 10. 단계별 개발·아트 추진 로드맵 및 QA 검증 게이트

### 10.1 3단계 추진 로드맵 (Phase 1 ~ Phase 3)

```mermaid
flowchart TD
    P1["Phase 1: 즉시 프로토타입 (보유 25종 기반)<br>• 닭 리깅 날개 찢김 보수 및 IK 세팅<br>• Tier 1 시퀀스 12종 + Sequence Runner 구현<br>• Proto_Editor 4대 CSV + 26종 SFX 연결"] --> P2["Phase 2: 신규 모션 합류 및 보안 강화<br>• 가드·패링·그로기·F33/F34 페어 4종 수령<br>• Tier 2 시퀀스 6종 Drop-in 교체<br>• 인플레이 JIT 슬라이딩 윈도우 & HMAC 서명 적용"]
    P2 --> P3["Phase 3: 라운지·글로벌 밸런스 튜닝<br>• 표준 3R(45s) & 라운지 단판(45/60s) 동시 검증<br>• 6대 서사 아크 출현 비율 및 배당률 밸런스 조정<br>• 시즌별 신규 스페셜 시퀀스 데이터 확장"]
```

---

### 10.2 개발·아트·QA 인수 검증 게이트

| 검증 영역 | 필수 통과 기준 | 검증 방법 |
| :--- | :--- | :--- |
| **시간 총량 정합성** | 11개 시퀀스 누적 재생 시간과 라운드 타이머(`45.0초`) 오차 `0ms`; 히트스톱 포함 시퀀스 길이 불변 | 클라이언트 타임라인 로거로 `STANDARD_BROADCAST` vs `COMPETITIVE_CLEAN` 종료 시각 비교 |
| **HP 및 배당 정합성** | Beat별 차감 HP 총합과 서버 목표 HP 오차 `0`; 종료 `5.0초 전` `LOCKED` 상태 동기화 | 1,000회 시뮬레이션 배치 스크립트로 시퀀스 합계 HP·배당 락 타임스탬프 전수 검증 |
| **좌표 및 벽면 클램핑** | 두 닭 메쉬 관통 및 아레나 반경(`3.40m`) 이탈 0건; `Pair Anchor Sync` 정렬 후 타격 연결 | Unity 테스트 씬에서 18종 시퀀스 전수 연속 재생 및 경계 좌표 로그 확인 |
| **인플레이 보안 차단** | `INPLAY_BETTING = true` 환경에서 미래 전체 Manifest 패킷 노출 0건 및 락 이후 베팅 거절 | 패킷 캡처로 `pit:sequence_step` 슬라이딩 윈도우(`최대 2개`) 확인 및 경계 API 침투 테스트 |
| **연출 피로도·프레임** | 연속 연출 쿨다운(`cooldown_s`, `min_gap_s`) 준수 및 60 FPS(모바일 30 FPS) 프레임 드랍 `5%` 미만 | 프로파일러 부하 측정 및 `Proto_Editor` 연속 재생 검증 |
