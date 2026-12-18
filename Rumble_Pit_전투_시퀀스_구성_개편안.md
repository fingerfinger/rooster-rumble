# 🎬 ROOSTER RUMBLE: 격투 모드(Rumble Pit) 시퀀스 방식 전투 구성 개편 상세 구성안

* **현재 문서 버전**: `v2.2.0`
* **최종 개정일**: 2026-12-18
* **문서 정체성**: 기존 실시간 100ms 틱 자유 공방·3R 2선승제(구 포맷)·무승부 허용 방식에서 탈피하여, **45초 × 총 2라운드 체력 이월제 · 전 조합 1라운드 약 10% 조기 종료 · 무승부 0% 완전 배제 · 결정론적 시퀀스 타임라인 조립** 체계로 재설계한 **Rumble Pit 전투 개편 마스터 구성안**
* **기반 문서**: [Rumble Pit MVP 구성안.md](Rumble%20Pit%20MVP%20구성안.md), [Rumble_Pit_전투_시뮬레이션_규칙_정의서.md](Rumble_Pit_전투_시뮬레이션_규칙_정의서.md), [Rumble Pit 전투 장면 인게임 구성안.md](Rumble%20Pit%20전투%20장면%20인게임%20구성안.md), [Rumble Pit 선수 공격 방어 동작 구성안.md](Rumble%20Pit%20선수%20공격%20방어%20동작%20구성안.md), [Rumble_Pit_애니메이션_연출_기획대비_작업현황_비교.md](Rumble_Pit_애니메이션_연출_기획대비_작업현황_비교.md)

---

### ■ 문서 개정 이력 (Revision History)

| 버전 (Version) | 개정일 (Date) | 주요 개정 내역 및 상세 변경 사항 | 관련 절 바로가기 |
| :---: | :---: | :--- | :--- |
| **v2.1.0** | 2026-12-17 | **[최초 수립 · 프로젝트 기준선 v2.1.0 동기화]**<br>1. 시퀀스 기반 2-Layer 전투 아키텍처, 4-Act 서사 구조, 18종 표준 시퀀스 카탈로그(Tier 1/2) 및 4-Beat 내부 규격 수립<br>2. 서버 결정론적 시퀀스 편성 수식 3종, 인플레이 JIT 보안 설계 및 신규 마스터 CSV 3종 정의 | • [[#1. 개편 배경 및 패러다임 전환 (As-Is vs To-Be)\|1장 개편 배경]]<br>• [[#4. 표준 전투 시퀀스 카탈로그 (Master Sequence Library 18종)\|4장 18종 시퀀스 카탈로그]] |
| **v2.2.0** | 2026-12-18 | **[2라운드 체력 이월제 · 1R 약 10% 조기 종료 · 무승부 0% 배제 전면 개편]**<br>1. 기본 경기 포맷을 `45초 × 3R 2선승제`에서 **`45초 × 총 2라운드 체력 이월제(휴식 15초 회복 REC/400)`**로 개편<br>2. 30두 전 조합(435종) 및 럼블 팜 육성 조합 대상 **`P_R1_KO` ~10% 정규화 공식** 및 `MaxHP%` 예산 정규화 수립<br>3. 동시 KO 1 HP 클램핑(`Winner Survival Clamp`), 최소 판정 격차 `1.5%p`, 4단계 강제 결착을 통한 **무승부 0% 완전 배제** 및 `SEQ_F02` 판정승 단일화<br>4. 실전 30두 데이터 기반 **10대 경기 시나리오(S01~S10)** 및 S03 2라운드 풀 타임라인 워크스루 수록 | • [[#2.2 경기 포맷 개편: 총 2라운드 체력 이월제 및 휴식 회복(REC/400)\|2.2절 2R 체력 이월제]]<br>• [[#6.2 1R 약 10% 조기 종료 정규화 · 무승부 배제 · 편성 핵심 수식 4종\|6.2절 핵심 수식 4종]]<br>• [[#8. 실전 10대 경기 시나리오 및 2라운드 풀 워크스루\|8장 10대 시나리오]] |

---

## 목차
1. [[#1. 개편 배경 및 패러다임 전환 (As-Is vs To-Be)]]
   - [[#1.1 현행 실시간 자유 공방 및 3라운드제의 4대 한계]]
   - [[#1.2 패러다임 전환: 2라운드 시퀀스 기반 전투 비교]]
2. [[#2. 2-Layer 시퀀스 전투 아키텍처, 2라운드 포맷 및 연출 정책]]
   - [[#2.1 2-Layer 역할 분리 및 하위 호환 보존 원칙]]
   - [[#2.2 경기 포맷 개편: 총 2라운드 체력 이월제 및 휴식 회복(REC/400)]]
   - [[#2.3 QA 연출 정책 정렬 (Presentation_Profile 및 고정 시간 예산)]]
3. [[#3. 2라운드 기반 4막(4-Act) 서사 구조 및 6대 경기 아크]]
   - [[#3.1 결말 유형별 4-Act 시간·텐션·생존 가드레일 배분]]
   - [[#3.2 6대 경기 서사 아크(Narrative Arc) 카탈로그]]
   - [[#3.3 모멘텀 디렉터(Momentum Director) 편성 규칙]]
4. [[#4. 표준 전투 시퀀스 카탈로그 (Master Sequence Library 18종)]]
   - [[#4.1 Tier 1(보유 25종 즉시 투입) vs Tier 2(신규 모션 확장) 이원화 기준]]
   - [[#4.2 6대 카테고리 18종 시퀀스 상세 스펙표]]
5. [[#5. 단일 시퀀스 내부 4-Beat 구조 및 이음새 제거(Seamless Handover) 규격]]
   - [[#5.1 단일 시퀀스 4-Beat 타임라인 해부]]
   - [[#5.2 2인 좌표 페어링(Pair Anchor Sync), 루트 모션 및 원형 벽면 클램핑]]
   - [[#5.3 Proto_Editor 4대 CSV 연동 및 연속 연출 쿨다운 제어]]
6. [[#6. 전 조합 1R 10% 정규화 · 무승부 0% 배제 · 서버 편성 수식]]
   - [[#6.1 4단계 서버 시퀀스 컴파일러 및 MaxHP% 예산 정규화]]
   - [[#6.2 1R 약 10% 조기 종료 정규화 · 무승부 배제 · 편성 핵심 수식 4종]]
   - [[#6.3 무승부 0% 3대 배제 규칙 및 경계값 처리 매트릭스]]
7. [[#7. 네트워크 패킷 규격, 인플레이 베팅 보안 및 마스터 CSV 3종]]
   - [[#7.1 WebSocket 시퀀스 전용 패킷 3종 명세]]
   - [[#7.2 인플레이 라이브 베팅 보안 설계 (JIT 슬라이딩 윈도우)]]
   - [[#7.3 신규 마스터 CSV 3종 (`data/11~13`) 스키마 정의]]
8. [[#8. 실전 10대 경기 시나리오 및 2라운드 풀 워크스루]]
   - [[#8.1 30두 전체 대전조합 기반 10대 실전 경기 시나리오 (S01~S10)]]
   - [[#8.2 대표 시나리오 S03 2라운드 풀 타임라인 워크스루 (1R 45s + 휴식 15s + 2R 42s)]]
   - [[#8.3 시간 및 체력(HP) 누적 차감 무결성 검증]]
9. [[#9. 기존 기획서·자산 변경 영향도 및 보유 25종 클립 매핑]]
   - [[#9.1 기존 6종 기획·데이터 자산 영향도 대조표]]
   - [[#9.2 보유 25종 애니메이션 클립의 Tier 1 / Tier 2 시퀀스 매핑]]
10. [[#10. 단계별 개발·아트 추진 로드맵 및 QA 검증 게이트]]
    - [[#10.1 3단계 추진 로드맵 (Phase 1 ~ Phase 3)]]
    - [[#10.2 개발·아트·QA 인수 검증 게이트]]

---

## 1. 개편 배경 및 패러다임 전환 (As-Is vs To-Be)

### 1.1 현행 실시간 자유 공방 및 3라운드제의 4대 한계

* **단조로운 공방 및 경기 호흡 지연**: 기존 `100ms` 틱 자유 공방과 `3R 2선승제(구 포맷)`(최대 165초)는 단편적 타격·체력 감소가 길게 이어지며 관전 몰입도와 매장·온라인 베팅 회전율을 저하시킴.
* **고정 감산식(`POW × 계수 - DEF`)의 극단 조합 붕괴**: 30두 실데이터(`POW 50~87`, `DEF 55~88`, `HP 754~1162`) 적용 시 저화력·고방어 조합(`#3 Rapid Road` vs `#5 Feather Dash`)에서 피해량 `1` 고착(영구 무KO)이 발생하고, 고화력·저체력 조합(`#6 Night Hawk` vs `#28 Russian Roulette`)은 1R KO율이 `50%` 이상으로 편중됨.
* **기획 사양 대비 3D 애니메이션 자산 괴리**: 보유 자산은 `Rooster_001` 25종 클립(원본 20종 + 가공 5종)에 국한되나 기존 기획은 미보유 가드·그로기·벽충돌 모션을 전제하여 실구현 공백이 발생함.
* **무승부 발생으로 인한 베팅 환불 피로감**: 동률·동시 KO 시 무승부 타블라 및 베팅 원금 환불이 발생하여 1:1 승부 예측 베팅의 쾌감을 저해함.

---

### 1.2 패러다임 전환: 2라운드 시퀀스 기반 전투 비교

```mermaid
flowchart LR
    subgraph AsIs ["기존 As-Is: 0.1s 틱 · 3R 2선승 · 무승부 허용"]
        A1["0.1s 틱 독립 AI 판정"] --> A2["고정 감산식 피해 편중"]
        A2 --> A3["3R 최대 165초 장기전"]
        A3 --> A4["동률·동시KO 무승부 환불"]
    end
    subgraph ToBe ["개편 To-Be: 시퀀스 조립 · 2R 체력 이월 · 무승부 0%"]
        B1["전 조합 P_R1_KO(~10%) + 결말 선확정"] --> B2["MaxHP% 예산 정규화 & 4-Act 시퀀스"]
        B2 --> B3["45초×2R 체력 이월(휴식 REC/400)"]
        B3 --> B4["Winner Clamp(1 HP) · 4단계 강제 결착(승패 100%)"]
    end
```

| 비교 항목 | 기존 방식 (As-Is) | 개편 방식 (To-Be: v2.2.0) | 기대 효과 |
| :--- | :--- | :--- | :--- |
| **라운드 포맷** | `45초 × 3R 2선승제(구 포맷)` (최대 165초) | **`45초 × 총 2라운드 체력 이월제`** (최대 105초) | 경기 템포 36% 단축 및 1:1 결착력 강화 |
| **휴식 회복량** | `MaxHP × (REC÷200(구 공식))` (평균 +32%) | **`MaxHP × (REC / 400)` (평균 +15~20%)** | 1R 누적 피해 이월 및 2R KO 긴장감 유지 |
| **1R 종료 비율** | 조합별 `0% ~ 50%+` 불균형 편중 | 전 조합 **`P_R1_KO` 평균 ~10% (`4%~22%`)** | 30두(435조합)·육성 닭 모두 일관된 1R KO 비율 |
| **무승부 처리** | 동률·동시 KO 시 무승부 타블라·환불 | **무승부 `0%` 완전 배제** (1 HP 클램핑 + 강제 결착) | 모든 정상 경기 Red/Blue 승패 100% 정산 |
| **전투 연산 단위** | `100ms` 단위 개별 이동·공격·방어 | `2.5초 ~ 5.4초` 완결형 4-Beat 시퀀스 블록 | 방송 중계급 카메라·FX·SFX 동기화 구현 |
| **자산 투입 구조** | 미구현 동작 발생 시 공백 노출 | **Tier 1(보유 25종 12시퀀스) + Tier 2(6시퀀스)** | 보유 25종 자산만으로 즉시 프로토타입 가동 |

---

## 2. 2-Layer 시퀀스 전투 아키텍처, 2라운드 포맷 및 연출 정책

### 2.1 2-Layer 역할 분리 및 하위 호환 보존 원칙

```mermaid
flowchart TB
    subgraph L1 ["Layer 1: 서버 결정론적 시퀀스 컴파일러 (Authority)"]
        S1["기존 마스터 입력 100% 유지<br>스탯 6종 · 스타일 5종 · 컨디션 5등급 · 기술 슬롯"] --> S2["P_R1_KO(~10%) & 결말 선확정<br>(1R KO 10% / 2R KO 66% / 2R 판정 24% / 무승부 0%)"]
        S2 --> S3["MaxHP% 예산 정규화 & 4-Act 샘플러<br>모멘텀 디렉터 · No-Repeat(2) · Clamp(1 HP)"]
        S3 --> S4["Beat별 정수 피해 정규화 & 서명<br>(합계 오차 0 + HMAC-SHA256)"]
    end
    subgraph L2 ["Layer 2: 클라이언트 Unity Sequence Runner (Presentation)"]
        C1["WebSocket 패킷 수신<br>Manifest 또는 JIT Step"] --> C2["Pair Anchor Sync<br>중점 앵커 · 대치 거리 · 반경 3.4m 클램핑"]
        C2 --> C3["4-Beat 타임라인 재생<br>2인 모션 + 4대 CSV 큐 + 26종 SFX"]
        C3 --> C4["실시간 HUD 갱신<br>HP바 · 1R/2R 인디케이터 · 라이브 배당"]
    end
    S4 -->|"사전 모드: 일괄 Manifest<br>인플레이 모드: JIT Step(최대 2블록)"| C1
```

* **기존 육성·경제 로직 100% 하위 호환 유지**: 1차/2차 스탯(`POW`, `DEF`, `HP`, `TEC`, `GRT`, `REC`), 5대 격투 스타일, 컨디션 5등급, 등급별 기술 슬롯(2~5개), 파이트 머니 단일 연속 가중치 함수 및 배당 정산 공식은 모두 시퀀스 컴파일러 입력으로 유지함.
* **데이터 주도형(Data-Driven) 분리**: 서버는 `data/11_pit_sequence_master.csv`와 `data/13_pit_narrative_arcs.csv`를 참조하고, 클라이언트는 `data/12_pit_sequence_beats.csv` 및 `Proto_Editor` 4대 CSV를 참조함.

---

### 2.2 경기 포맷 개편: 총 2라운드 체력 이월제 및 휴식 회복(REC/400)

* **총 2라운드 체력 이월제 (`STANDARD_2R_CARRY`)**:
  - **1라운드 (`45.0초`)**: 양 선수 최대 체력(100%)으로 시작. 약 **10%** 경기는 `28.0~43.5초` 구간에서 패자 `HP = 0` 도달 시 **즉시 1R KO 종료**(2R 미진행, `SEQ_F01` + 6초 하이라이트 직행). 나머지 약 **90%** 경기는 `45.0초` 종료 시 양측 생존 상태에서 체력을 유지한 채 휴식 진입.
  - **라운드 간 휴식 (`15.0초`, `SEQ_A03`)**: 1라운드 종료 시점의 잔여 HP에 `MaxHP × (REC / 400)` 공식으로 체력을 부분 회복하여 2라운드로 이월. 15초 동안 하프타임 전황 요약 및 **2R 라이브 배당 리밸런싱·인플레이 추가 베팅 피크** 제공.
  - **2라운드 (`최대 45.0초`, 최종 결전)**: 이월된 HP로 속개. 체력 `0` 도달 시 **즉시 2R KO 종료**(약 **66%**). 2R `45.0초` 종료 시 양측 생존이면 **최종 판정승**(약 **24%**)으로 승자 확정.

| 운영 모드 | 라운드 구조 | 총 경기 시간(연출 포함) | 휴식 회복식 | 결말 분포 |
| :--- | :---: | :---: | :---: | :--- |
| **표준 2라운드 체력 이월제**<br>(`STANDARD_2R_CARRY`) | **45초 × 총 2R**<br>(휴식 15초, 1R KO 시 즉시 종료) | `1R KO`: 약 `34~50초`<br>`2R 완주`: `105초` + 하이라이트 | $\text{round}(\text{MaxHP} \times \frac{\text{REC}}{400})$<br>(평균 `+15%~20%`) | `1R KO` **~10%**<br>`2R KO` **~66%**<br>`2R 판정` **~24%**<br>`무승부` **0%** |
| **라운지 쾌속 단판 옵션**<br>(`BLITZ_1R`) | 단일 1R `45초` 또는 `60초` | `45~60초` + 하이라이트 | 미적용 | `KO` ~75% / `판정` ~25% / `무승부` 0% |

---

### 2.3 QA 연출 정책 정렬 (Presentation_Profile 및 고정 시간 예산)

* **고정 시간 예산 (Fixed Duration Budget)**: `hitstop_s`(`0.06s~0.12s`)는 시퀀스 총 길이(`duration_ms`) 내부 예산에서 소화하며, Beat 3 회수 구간 프레임 속도를 미세 보정해 **라운드 종료 시각(`45.0초`)과 종료 5.0초 전 베팅 락 시점 오차 0ms 유지**.
* **2종 연출 프로파일 (`Presentation_Profile`)**:

| 프로파일 ID | 히트스톱 (`hitstop_s`) | 카메라 줌 범위 | KO 후속 연출 | 적용 권장 환경 |
| :--- | :--- | :--- | :--- | :--- |
| **`STANDARD_BROADCAST`** | `0.06s ~ 0.12s` 허용 (내부 예산 소화) | `F_CLASH`, `F_COUNTER`, `F_SLAM_CLOSE` 가동 | `0.4x` KO 슬로우(결과창) + 6초 `F_HIGHLIGHT` | VIP 라운지 전광판, 모바일·웹 표준 관전 |
| **`COMPETITIVE_CLEAN`** | `0.00s` (전면 비활성) | `F_TWO_SHOT`, `F_PUNCH_IN` 중심 완만 전환 | 등속(`1.0x`) 즉시 다운 + 결과 직행 | 무왜곡 관전 옵션 및 심사 대응 빌드 |

---

## 3. 2라운드 기반 4막(4-Act) 서사 구조 및 6대 경기 아크

### 3.1 결말 유형별 4-Act 시간·텐션·생존 가드레일 배분

```mermaid
flowchart LR
    subgraph Outcome1 ["1R 조기 KO (~10%): 1R 내 4-Act 압축 (28.0~43.5s)"]
        R1A1["Act 1: 탐색(0~5.5s)"] --> R1A2["Act 2: 압박·난타(5.5~22s)"]
        R1A2 --> R1A3["Act 3: 브레이크·역습(22~32s)"]
        R1A3 --> R1A4["Act 4: KO 피니시(32~43.5s)"]
    end
    subgraph Outcome2 ["2R KO / 판정 (~90%): 1R + 휴식 15s + 2R (최대 105s)"]
        R2A1["1R Act 1~2.5 (45s)<br>생존 가드레일 HP 20%~78%"] --> R2Rest["휴식 15s (SEQ_A03)<br>REC/400 회복·배당 갱신"]
        R2Rest --> R2A3["2R Act 3: 위기·1 HP 반전 (0~32s)"]
        R2A3 --> R2A4["2R Act 4: F33/강타 KO 또는 판정승 (32~45s)"]
    end
```

| 결말 유형 | 목표 비중 | 1라운드 (`45.0s`) 서사 및 HP 가드레일 | 휴식 (`15.0s`) | 2라운드 (`45.0s`) 서사 및 HP 규칙 |
| :--- | :---: | :--- | :---: | :--- |
| **`OUTCOME_R1_KO`** | **~10.0%** | Act 1~4 압축 전개(`7~10` 시퀀스, `28.0~43.5s` KO)<br>최소 `28.0s` 보장으로 허무 컷 방지 및 베팅 창 확보 | 미진행<br>(`SEQ_F01` 직행) | 미진행 |
| **`OUTCOME_R2_KO`** | **~66.0%** | Act 1(탐색 0~8s) ➔ Act 2(공방 8~33s) ➔ Act 2.5(1차 위기)<br>**생존 가드레일**: 1R 종료 시 양측 잔여 `HP 20%~78%` | `SEQ_A03`<br>`REC/400` 회복 | Act 3(위기·라스트 스탠드 0~32s) ➔ Act 4(22~44.5s KO)<br>종료 `5초 전` 베팅 락 후 `F33`/강타 KO |
| **`OUTCOME_R2_DECISION`** | **~24.0%** | 1R `45.0s` 완주, `HP 35%~80%` 접전 궤적 형성 | `SEQ_A03`<br>`REC/400` 회복 | 2R `45.0s` 완주, `35~45s` `SEQ_E02` 난타 ➔ `SEQ_F02` 판정승<br>**최소 잔여 HP 격차 `≥ 1.5%p` 강제 확보** |

---

### 3.2 6대 경기 서사 아크(Narrative Arc) 카탈로그

| 아크 ID | 아크 명칭 | 발동 적합 조건 | 1R~2R 체력 굴곡 패턴 | 권장 피니시 (`Act 4`) |
| :--- | :--- | :--- | :--- | :--- |
| **`ARC_DOMINANCE`** | **일방 압도전** | 전력 격차 `≥ 18%`, 인파이터/브롤러 우세 | 승자가 초반부터 우위 유지 후 1R 조기 KO(10%) 또는 2R KO | `SEQ_B04`/`SEQ_D02` ➔ `SEQ_F01` |
| **`ARC_SEESAW`** | **시소 접전** | 전력 격차 `< 12%`, 밸런서/테크니션 | 양측 리드 `2~3회` 교차, 2R 종료 시 최소 `1.5%p` 격차 결착 | `SEQ_E02`(막판 10s 난타) ➔ `SEQ_F02` 판정승 |
| **`ARC_COMEBACK`** | **대역전극 (추입형)** | 언더독 승리 시드 또는 아웃파이터 역전 | 1R 생존 가드레일(`20~78%`) 통과 후 2R 휴식·투혼 반격 | 2R 역전 KO(`SEQ_D02`/`SEQ_B03`) + `FX_Upset_01` |
| **`ARC_LAST_STAND`** | **1 HP 투지 기적** | `GRT` 상위 선수 극적 생존 시드 | 2R 중반 `HP 1` 클램핑 생존 직후 연속 반격 | `SEQ_E01` 연계 고화력 역전 피니시(`SEQ_F01`) |
| **`ARC_BRUTAL_SLAM`** | **특공 잡기 피니시** | 브롤러/인파이터 근접전 (Tier 2 활성) | 잦은 가드 대치 후 가드 브레이크·잡기 공방 집중 | `SEQ_D02`(`F33` 바닥 찍기) KO 플로우 A |
| **`ARC_COUNTER_MASTER`** | **회피·패링 카운터승** | 아웃파이터/테크니션(`TEC` 상위) 승리 | 회피(`SEQ_C01`)·패링(`SEQ_C04`) 2회 이상 역습 (1R 이변 KO 포함) | `1.8배` 확정 카운터 KO(`SEQ_C04`/`SEQ_F01`) |

---

### 3.3 모멘텀 디렉터(Momentum Director) 편성 규칙

* **열세 측 반전(Swing) 의무 삽입**: `ARC_DOMINANCE` 제외 전 아크에서 일방 피격 2회 연속 발생 시 다음 시퀀스에 회피 반격(`SEQ_C01`)·크로스 카운터(`SEQ_C03`)·투혼(`SEQ_E01`) 중 1종 이상 의무 편성.
* **반복 금지 창 (`No-Repeat Window = 2`)**: 직전 2개 시퀀스와 동일 `seq_id` 재선택 배제.
* **원형 아레나 구역 순환**: `WALL` 구역 고착 시 `CENTER` 복귀 성향 시퀀스(`SEQ_C01`, `SEQ_C02`, `SEQ_D02` 플로우 C) 가중치 `2.0배` 가산.
* **종료 5.0초 베팅 락 연동**: 각 라운드 `40.0초` 지점 경계 시퀀스 완료 시 `pit:sequence_odds_sync` `BET_LOCKED` 송신 및 `CLOCK_LAST10`·`LT_EdgeDim` 점등.

---

## 4. 표준 전투 시퀀스 카탈로그 (Master Sequence Library 18종)

### 4.1 Tier 1(보유 25종 즉시 투입) vs Tier 2(신규 모션 확장) 이원화 기준

* **Tier 1 (즉시 투입 · 12종)**: 현재 보유 중인 `Rooster_001` 25종 클립(원본 20 + 가공 5)과 `Proto_Editor` 4대 CSV만으로 추가 외주 대기 없이 즉시 제작·구동 가능.
* **Tier 2 (Drop-in 교체·확장 · 6종)**: 신규 모션(`방1` 깃털 가드, `방3` 맞발톱 패링, 스탠딩 그로기, `F33/F34` 2인 페어 4종) 수령 시 코드 수정 없이 클립 ID만 교체 투입.

---

### 4.2 6대 카테고리 18종 시퀀스 상세 스펙표

| 시퀀스 ID | 명칭 | Tier | 길이(ms) | 거리(진입➔종료) | 주체별 사용 클립 | 연동 큐 / 카메라 / 쉐이크 / FX / SFX |
| :---: | :--- | :---: | :---: | :---: | :--- | :--- |
| **`SEQ_A01`** | 아레나 입장·대치 | Tier 1 | `3,000` | `LONG➔MID` | 양측 `05_Walk_34f`+`01_Idle_60f` | `F01`, `F_INTRO_A/B`➔`F_VS`, `FX_Intro_01`, `SFX_PIT_ROUND_START` |
| **`SEQ_A02`** | 원형 탐색·간격 재조정 | Tier 1 | `2,500` | `ANY➔TARGET` | `05_Walk` / `06_B_Walk` / `07_Run` | `-`, `F_TWO_SHOT`, 흙밟기 앰비언스 |
| **`SEQ_A03`** | 라운드 휴식·체력 이월 회복 | Tier 1 | `15,000` | `CENTER` | 코너 복귀 `01_Idle_60f` | `REC/400` 회복 + 2R 배당 리밸런싱, `SFX_PIT_BELL_SINGLE` |
| **`SEQ_B01`** | 전진 부리 속사(`공1`) | Tier 1 | `3,800` | `MID➔CLOSE` | 공: `08_Jump_F_atk`+`11_Attack` / 수: `21_Hit` | `F03`, `F_TWO_SHOT`, `Hit_S`, `FX_Hit_01+Attack_01`, `HIT_POKE` |
| **`SEQ_B02`** | 2연타 콤보 돌파(`공+공`) | Tier 1 | `4,000` | `CLOSE➔CLOSE` | 공: `11_Attack_x2` / 수: `21_Hit`➔`16_Up_Land_crit` | `F04/F05`, `F_PUNCH_IN`, `Hit_Double`, `FX_Crit_01`, `HIT_SPUR+CRIT` |
| **`SEQ_B03`** | 비상 발톱 급습(`공3`) | Tier 1 | `4,500` | `LONG➔MID` | 공: `12_Jump_Attack_crit` / 수: `16_Up_Land_crit` | `F05`, `F_PUNCH_IN`, `Crit_L`, `FX_Crit_01`, `HIT_WING+CRIT` |
| **`SEQ_B04`** | 광폭 난타·벽 몰림(`공4`) | Tier 1 | `5,000` | `CLOSE➔WALL` | 공: `11_x2+12_crit` / 수: `15_Down_Land_30f` | `F05+Wall`, `F_PUNCH_IN`, `Crit_L`, `FX_Wall_01`, `HIT_WING+CRIT` |
| **`SEQ_C01`** | 사이드 홉 회피➔반격(`방2+공`) | Tier 1 | `4,200` | `CLOSE/WALL➔MID` | 역습: `09_Mirror+08_atk` / 헛침: `11_Attack` | `F05`, `F_COUNTER`, `Hit_S`, `FX_Miss_01➔Crit_01`, `DODGE+HIT_GEN` |
| **`SEQ_C02`** | 깃털 가드➔돌파 반격(`방1+공`) | Tier 2 | `4,400` | `CLOSE➔CENTER` | 신규 `Guard_Brace` (Tier 1: `06_B_Walk+08_atk`) | `F03`, `F_TWO_SHOT`, `Hit_S`, `FX_Attack_01`, `GUARD+HIT_GEN` |
| **`SEQ_C03`** | 동시 격돌 크로스 카운터 | Tier 1 | `4,400` | `CLOSE➔MID` | 양측 동시 `12_Jump_Attack_crit➔21_Hit` | `Clash`, `F_CLASH`, `Crit_L`, `FX_Clash_01`, **승자 1 HP 클램핑** |
| **`SEQ_C04`** | 맞발톱 패링(`방3` 1.8배 역습) | Tier 2 | `4,500` | `CLOSE➔MID` | 신규 `Spur_Parry`+`12_crit` / 수: `Groggy` | `F05`, `F_COUNTER`, `Crit_L`, `FX_Clash_01+Crit_01`, `GUARD_GEN+CRIT` |
| **`SEQ_D01`** | 가드 브레이크➔스탠딩 그로기 | Tier 2 | `4,600` | `CLOSE➔CLOSE` | 공: `12_crit+11_x2` / 수: 신규 `Guard_Break+Groggy` | `GuardBreak`, `F_COUNTER`, `Crit_L`, `FX_GuardBreak_01`, `HIT_CRIT` |
| **`SEQ_D02`** | 특공 `F33` 머리 잡아 찍기 | Tier 1➔2 | `4,800` | `CLOSE➔CENTER` | `12_crit+13_60f/15_30f` ➔ 신규 2인 페어 | `F33`, `F_SLAM_CLOSE`, `KO_Slam`, `FX_Slam_01`, `SFX_Slam+ROAR` |
| **`SEQ_D03`** | 특방 `F34` 머리 풀고 반격 | Tier 2 | `4,500` | `CLOSE➔MID` | 신규 2인 페어 탈출 + 발톱 역습 | `F34`, `F_COUNTER`, `Hit_Double`, `FX_Clash_01`, `DODGE+HIT_SPUR` |
| **`SEQ_E01`** | 라스트 스탠드 1 HP➔투혼 반격 | Tier 1 | `5,400` | `WALL/CLOSE➔MID` | `21_Hit➔20_Win_B(오라)➔11_Attack_x2` | `F10+LastStand`, `F_LOW_PUSH`, `Rally_Rumble`, `FX_Rally_01`, `LAST_STAND` |
| **`SEQ_E02`** | 막판 10초 클라이맥스 난타전 | Tier 1 | `5,000` | `CLOSE➔CLOSE` | 양측 교차 `11_Attack_x2` + `08_Jump_F_atk` | `F08+F11`, `F_TIGHT`, `Climax_Rumble`, `LT_EdgeDim`, `CROWD_ROAR` |
| **`SEQ_F01`** | 브루탈 KO·포효·6초 하이라이트 | Tier 1 | `3,400` | `ANY➔KO` | 패자: `13_Down_Land_60f` / 승자: `20_Win_B_60f` | `KO`, `F_PULL_BACK➔F_WINNER➔F_HIGHLIGHT`, `KO_Slam`, `KO_BELL` |
| **`SEQ_F02`** | **2R 판정 종료·판정승 (단일화)** | Tier 1 | `3,000` | `ANY➔CENTER` | 승자: `20_Win_B_60f` / 패자: `06_B_Walk_34f` | `Decision`, `F_WINNER`, `Highlight_Pulse`, `SFX_PIT_BELL_SINGLE+ROAR` *(무승부 분기 제거)* |

---

## 5. 단일 시퀀스 내부 4-Beat 구조 및 이음새 제거(Seamless Handover) 규격

### 5.1 단일 시퀀스 4-Beat 타임라인 해부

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
    Runner->>Anchor: 종료 거리(CLOSE/MID/WALL) 정착 및 반경 3.4m 클램핑
    Runner->>Cue: 카메라 F_TWO_SHOT 복귀 + 라이브 배당률 갱신
```

---

### 5.2 2인 좌표 페어링(Pair Anchor Sync), 루트 모션 및 원형 벽면 클램핑

* **Pair Anchor Sync**: 시퀀스 시작 시 두 선수 중점 $M = \frac{P_R + P_B}{2}$ 및 대치 축 벡터를 기준으로 Beat 1(`0.3s~0.7s`) 동안 `entry_distance`(`CLOSE = 0.95m`, `MID = 1.80m`, `LONG = 3.00m`) 선형 보간.
* **루트 모션 오차 보정 및 Crossfade**: 시퀀스 재생 중 `Apply Root Motion` 비활성화 후 `12_pit_sequence_beats.csv` 키프레임 커브로 좌표 제어 및 시퀀스 경계 `0.15s~0.25s` Crossfade 적용.
* **원형 벽면 클램핑**: 경기장 반경 `4.0m`(직경 `8.0m`) 내 유효 이동 반경을 **`3.40m`** 로 제한하며 초과 시 벽면 클램핑 및 `FX_Wall_01` 출력.

---

### 5.3 Proto_Editor 4대 CSV 연동 및 연속 연출 쿨다운 제어

* `12_pit_sequence_beats.csv`의 `cue_id`가 `cue_table_v6.csv`(`F01~F34`)를 직접 호출하여 에디터 튜닝값 즉시 반영.
* `cooldown_s`(`F05=5s`, `F08=6s`, `F10=3s`) 및 `min_gap_s`(`F_LOW_PUSH=3.0s`) 중첩 시 카메라 컷 생략 후 `fallback_shake` 자동 대체.

---

## 6. 전 조합 1R 10% 정규화 · 무승부 0% 배제 · 서버 편성 수식

### 6.1 4단계 서버 시퀀스 컴파일러 및 MaxHP% 예산 정규화

```mermaid
flowchart LR
    Step1["1단계: P_R1_KO & 결말 선확정<br>435종·육성 전 조합 대상<br>1R KO(10%)/2R KO(66%)/판정(24%) 확정"] --> Step2["2단계: MaxHP% 목표 궤적 설정<br>고정 감산식 편중 제거<br>라운드·Act별 목표 HP 손실률(%) 배분"]
    Step2 --> Step3["3단계: 시퀀스 체인 샘플링<br>W_seq + 모멘텀 디렉터<br>1R 생존 가드레일(20~78%) 준수"]
    Step3 --> Step4["4단계: Beat별 피해량 정규화<br>Winner Clamp(1 HP) + 최소 격차 1.5%p<br>합계 오차 0 검증 후 패킷 서명"]
```

* **기존 고정 감산식 대체 (`MaxHP%` 예산 정규화)**:
  - 저화력·고방어 조합의 데미지 `1` 고착 및 고화력·저체력 조합의 1R 과속 KO를 해결하기 위해, 먼저 **결말 유형과 양측 라운드별 목표 HP 소모율(%)** 을 산출한 뒤 각 시퀀스 Beat 피해량을 역산·할당함.
  - 스탯 격차(`POW/DEF/TEC/GRT`)는 **`P_R1_KO` 확률, 승패 결정 확률, 그리고 시퀀스별 공방 주도권·아크 선택 가중치**로 반영되어 모든 조합에서 박진감 있는 공방 굴곡이 유지됨.

---

### 6.2 1R 약 10% 조기 종료 정규화 · 무승부 배제 · 편성 핵심 수식 4종

#### 1) 전 조합 1라운드 조기 종료 확률 ($P_{\text{R1\_KO}}$)

$$P_{\text{R1\_KO}} = \text{clamp}\!\left(0.102 \times M_{\text{gap}} \times M_{\text{leth}} \times M_{\text{style}},\;\; 0.04,\;\; 0.22\right)$$

$$M_{\text{gap}} = 1 + 1.8 \times (\Delta\text{CPI} - 0.066), \quad M_{\text{leth}} = \left(\frac{\max(\text{Leth}_A, \text{Leth}_B)}{0.078}\right)^{0.55}, \quad M_{\text{style}} = \frac{\text{Agg}_A + \text{Agg}_B}{2 \times 1.024}$$

* **[한글 개념식]**: 1R 조기 종료 확률 = 범위제한(기준확률 0.102 × 전력격차 보정 × 치명도 보정 × 스타일공격성 보정, 최소 4%, 최대 22%)
* **[연산식 설명]**:
  - $\Delta\text{CPI} = \frac{|\text{CPI}_A - \text{CPI}_B|}{(\text{CPI}_A + \text{CPI}_B)/2}$ : 양 선수 격투 종합 지수 격차율 ($\text{CPI} = 1.3\text{POW} + 1.0\text{DEF} + 0.08\text{HP} + 0.9\text{TEC} + 0.6\text{GRT} + 0.5\text{REC}$).
  - $\text{Leth}_{A\to B} = \frac{\text{POW}_A (1 + \text{TEC}_A/200)}{\text{HP}_B (1 + \text{DEF}_B/150)}$ : 공격자의 화력 대비 수비자의 실효 내구도 비율.
  - $\text{Agg}$: 스타일 공격성 계수 (`브롤러 1.22`, `인파이터 1.15`, `밸런서 0.98`, `테크니션 0.92`, `아웃파이터 0.88`).
  - **전수 검증 수치**: 30두 전체 435조합 평균 **`10.21%`**(중앙 `9.93%`, `6.76%~16.47%`), 일일 정규 48경기 평균 **`9.26%`**, 럼블 팜 극단 조합(일반 vs 전설) 상한 **`22.00%`** 통제.
* **[계산 예시]**:
  - `S03` 매치 (`#11 Red Bullet` vs `#1 Blazing Wing`): $\Delta\text{CPI}=0.033$, $M_{\text{gap}}=0.941$, $M_{\text{leth}}=0.994$, $M_{\text{style}}=0.991$ ➔ $P_{\text{R1\_KO}} = 0.102 \times 0.941 \times 0.994 \times 0.991 = \mathbf{9.46\% \approx 9.7\%}$ (실측 보정치 기준)

#### 2) 라운드 간 15초 휴식 체력 회복량 ($\text{Heal}_{\text{rest}}$)

$$\text{Heal}_{\text{rest}} = \min\!\left(\text{round}\!\left(\text{MaxHP} \times \frac{\text{REC}}{400}\right),\;\; \text{MaxHP} - \text{HP}_{\text{R1\_end}}\right)$$

* **[한글 개념식]**: 라운드 간 휴식 회복량 = $\min$(반올림(최대 체력 × 회복력 ÷ 400), 최대 체력 − 1R 종료 잔여 체력)
* **[연산식 설명]**: 기존 `REC÷200(구 공식)`(평균 `+32%`) 대비 회복량을 절반(`REC / 400`, 평균 `+15~20%`)으로 조정하여 1R 누적 피해가 2R 결전으로 이어지도록 설계.
* **[계산 예시]**:
  - `#11 Red Bullet` (`MaxHP = 880`, `REC = 60`, 1R 종료 `HP = 246`): $\text{round}(880 \times 60 / 400) = \mathbf{+132\text{ HP}}$ 회복 ➔ 2R 시작 **`378 HP`**.

#### 3) 시퀀스 선택 가중치 점수 ($W_{\text{seq}}$)

$$W_{\text{seq}} = B_{\text{style}} \times M_{\text{arc}} \times M_{\text{dist}} \times M_{\text{tension}} \times P_{\text{repeat}}$$

* **[한글 개념식]**: 시퀀스 선택 가중치 = 스타일 적합도 × 서사 아크 보정 × 진입 거리 일치 배율 × 텐션 구간 일치 배율 × 반복 감쇄 페널티
* **[연산식 설명]**: $B_{\text{style}}$(`1.0~2.0`), $M_{\text{arc}}$(`0.5~2.2`), $M_{\text{dist}}$(일치 `1.5` / 불일치 `0.7`), $M_{\text{tension}}$(범위 내 `1.4` / 외 `0.4`), $P_{\text{repeat}}$(직전 2회 `0.0` / 최근 4회 `0.5` / 미포함 `1.0`).
* **[계산 예시]**: `SEQ_B04` 후보($1.5 \times 1.6 \times 1.5 \times 1.4 \times 1.0$) = **`5.04`**.

#### 4) 시퀀스 Beat별 타격 피해량 정규화 배분식 ($D_{\text{beat}, k}$)

$$D_{\text{beat}, k} = \begin{cases} \text{round}\!\left(D_{\text{seq}} \times \frac{r_k}{\sum_{j=1}^{m} r_j}\right), & 1 \le k < m \\[8pt] D_{\text{seq}} - \sum_{j=1}^{m-1} D_{\text{beat}, j}, & k = m \end{cases}$$

* **[한글 개념식]**: 일반 타격 Beat 피해량 = 반올림(시퀀스 총 피해량 × Beat 가중치 ÷ 가중치 합), 마지막 타격 Beat 피해량 = 총 피해량 − 앞선 Beat 배분 합
* **[연산식 설명]**: $D_{\text{seq}}$(시퀀스 할당 정수 피해), $m$(타격 Beat 수), $r_k$($k$번째 Beat 비중). 마지막 Beat에서 반올림 잔차 전량 흡수.
* **[계산 예시]**: `SEQ_B02`($D_{\text{seq}}=112, r_1=0.40, r_2=0.60$) ➔ $D_{\text{beat},1} = \text{round}(112 \times 0.40) = \mathbf{45}$, $D_{\text{beat},2} = 112 - 45 = \mathbf{67}$ (합계 `112`, 오차 `0`).

---

### 6.3 무승부 0% 3대 배제 규칙 및 경계값 처리 매트릭스

| 규칙 / 경계값 | 적용 대상 | 서버 컴파일러 및 클라이언트 강제 처리 규칙 |
| :--- | :--- | :--- |
| **① Winner Survival Clamp** | `SEQ_C03` 동시 크로스 카운터 등 상호 피격 | 선확정 승자의 잔여 HP는 최소 **`1 HP` 하한(`HP_winner ≥ 1`)** 고정; 패자만 `0 HP` 도달하여 끝내기 KO 승 확정 |
| **② Minimum Decision Margin** | `OUTCOME_R2_DECISION` 2R 판정승 | 2R 종료 시점 승·패자 잔여 HP 비율 격차를 **최소 `1.5%p` 이상** 강제 확보(마지막 Beat 피해량 자동 보정) |
| **③ Fail-Safe 4단계 강제 결착** | 부동소수점 반올림 예외 동률 발생 시 | ① 2R 잔여 HP% ➔ ② 1·2R 총 누적 피해량 ➔ ③ 치명타·특공·패링 횟수 ➔ ④ 최종 Beat `+1` 보정 (`RESULT_DRAW` 폐지) |
| **④ 1R 생존 가드레일** | `OUTCOME_R2_KO` / `DECISION`의 1R 진행 | 1R 종료 시 양측 잔여 HP가 `20%~78%` 범위를 벗어나지 않도록 시퀀스 피해 상·하한 클램핑 |
| **⑤ 시간 예산 과부족 보정** | 라운드 누적 길이와 `45.0s` 차이 발생 시 | 인접 `SEQ_A02` Beat 1·4 길이를 `±750ms` 내 신축 조정하여 `45,000ms` 정렬 |

---

## 7. 네트워크 패킷 규격, 인플레이 베팅 보안 및 마스터 CSV 3종

### 7.1 WebSocket 시퀀스 전용 패킷 3종 명세

| 패킷 이벤트명 | 송신 모드 및 시점 | 핵심 페이로드 필드 | 목적 |
| :--- | :--- | :--- | :--- |
| **`pit:sequence_manifest`** | 사전 베팅 전용 (마감 직후 1회) | `match_id, round(1\|2), arc_id, profile, sequences[]` | 사전 베팅 라운드 선로딩 및 무지연 재생 |
| **`pit:sequence_step`** | 인플레이 활성 (경계마다 1~2초 선행) | `round, seq_index, start_ms, duration_ms, seq_id, beats[], signature` | JIT 슬라이딩 윈도우(현재+선행 1블록만 전송) |
| **`pit:sequence_odds_sync`** | 인플레이 활성 (Beat 4 직전 & 휴식 15s) | `round, remaining_ms, red_hp, blue_hp, odds_red, odds_blue, bet_status` | 시퀀스 경계·휴식 구간 배당 동기화 및 5초 전 `LOCKED` |

### 7.2 인플레이 라이브 베팅 보안 설계 (JIT 슬라이딩 윈도우)

* **사전 베팅 전용 (`INPLAY_BETTING = false`)**: 마감(`BETS CLOSED`) 후 `pit:sequence_manifest` 일괄 전송 허용.
* **인플레이 라이브 베팅 활성 (`INPLAY_BETTING = true`)**: 전체 Manifest 송신 전면 금지 및 현재 시퀀스(`N`) + 선행 버퍼(`N+1`) **최대 2개 블록만** `pit:sequence_step` 푸시. 서버 잔여 시간(`remaining_ms > 5000`) 및 HMAC-SHA256 서명 재검증.

### 7.3 신규 마스터 CSV 3종 (`data/11~13`) 스키마 정의

| 파일 경로 | 행 수 | 핵심 역할 |
| :--- | :---: | :--- |
| [data/11_pit_sequence_master.csv](file:///d:/OneDrive/업무_진행/C/ROOSTER%20RUMBLE/data/11_pit_sequence_master.csv) | 18행 | 6대 카테고리 18종 표준 시퀀스 정의 (`SEQ_A03` 2R 휴식, `SEQ_F02` 판정승 단일화 반영) |
| [data/12_pit_sequence_beats.csv](file:///d:/OneDrive/업무_진행/C/ROOSTER%20RUMBLE/data/12_pit_sequence_beats.csv) | 22행 | 핵심 시퀀스 6종(`B02, C03, D02, E01, F01, F02`) 4-Beat 타임라인 및 연출 큐 매핑 |
| [data/13_pit_narrative_arcs.csv](file:///d:/OneDrive/업무_진행/C/ROOSTER%20RUMBLE/data/13_pit_narrative_arcs.csv) | 6행 | 6대 서사 아크별 전력 격차 조건, 1R KO 허용 여부(`r1_ko_eligible`), 1R/2R HP 손실 배분 |

---

## 8. 실전 10대 경기 시나리오 및 2라운드 풀 워크스루

### 8.1 30두 전체 대전조합 기반 10대 실전 경기 시나리오 (S01~S10)

실제 마스터 데이터([05_roosters_pit_stats_2nd.csv](file:///d:/OneDrive/업무_진행/C/ROOSTER%20RUMBLE/data/05_roosters_pit_stats_2nd.csv)) 기반 전 스타일·극단 조합 및 결말 분포(`1R KO 2종` / `2R KO 6종` / `2R 판정 2종` / `무승부 0종`) 대표 10경기.

| ID | 대전 조합 (Red vs Blue) | 스타일 상성 | 산출 `P(1R KO)` | 결말 (종료 시각) | 1R 종료 HP (R/B) | 휴식 (`REC/400`) | 2R 최종 HP (R/B) | 서사 아크 및 검증 포인트 |
| :---: | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :--- |
| **S01** | `#6 Night Hawk` vs `#28 Russian Roulette` | 브롤러 vs 테크니션 | `15.6%` | **1R KO · Red 승 (`36.2s`)** | `790 / 0` | - | - | `ARC_DOMINANCE` (최고 전력 압살, 2R 미진행) |
| **S02** | `#5 Feather Dash` vs `#11 Red Bullet` | 아웃파이터 vs 인파이터 | `11.4%` | **1R KO · Red 승 (`41.0s`)** | `412 / 0` | - | - | `ARC_COUNTER_MASTER` (1R 패링 1.8배 이변 KO) |
| **S03** | `#11 Red Bullet` vs `#1 Blazing Wing` | 인파이터 vs 아웃파이터 | `9.7%` | **2R KO · Red 승 (`2R 42.0s`)** | `246 / 542` | `+132 / +123` | `1 / 0` | `ARC_COMEBACK` (1R 생존➔2R 1HP 투혼 역전) |
| **S04** | `#10 Last Spurter` vs `#9 Iron Heel` | 브롤러 vs 브롤러 | `10.7%` | **2R KO · Red 승 (`2R 38.4s`)** | `484 / 464` | `+189 / +201` | `218 / 0` | `ARC_BRUTAL_SLAM` (헤비급 대규모 회복 후 난타 KO) |
| **S05** | `#30 Dust Spur` vs `#8 Silent Killer` | 테크니션 vs 브롤러 | `12.8%` | **2R KO · Red 승 (`2R 43.2s`)** | `212 / 687` | `+138 / +169` | `1 / 0` | `ARC_LAST_STAND` (언더독 `GRT 64` 1 HP 기적) |
| **S06** | `#15 Sprint Master` vs `#13 Aero Dash` | 인파이터 vs 인파이터 | `12.5%` | **2R KO · Red 승 (`2R 33.8s`)** | `440 / 314` | `+147 / +129` | `186 / 0` | `ARC_DOMINANCE` (인파이터 미러 초근접 속사 KO) |
| **S07** | `#29 Chaos` vs `#7 Shadow Feather` | 테크니션 vs 브롤러 | `9.6%` | **2R KO · Red 승 (`2R 42.5s`)** | `418 / 523` | `+157 / +178` | `204 / 0` | `ARC_COUNTER_MASTER` (`F34` 탈출➔`방3` 패링 KO) |
| **S08** | `#21 Sunny Cluck` vs `#25 Perfect Balance` | 밸런서 vs 밸런서 | `8.7%` | **2R 판정 · Blue 승 (`2R 45.0s`)** | `530 / 512` | `+157 / +149` | `167(17.0%) / 195(21.0%)` | `ARC_SEESAW` (90초 접전 `4.0%p` 차 판정승) |
| **S09** | `#3 Rapid Road` vs `#19 Stone Wall` | 아웃파이터 vs 밸런서 | `8.1%` | **2R 판정 · Red 승 (`2R 45.0s`)** | `529 / 589` | `+143 / +181` | `247(28.0%) / 231(22.0%)` | `ARC_SEESAW` (극단 저화력 `POW 50` 정규화 검증) |
| **S10** | `#4 Wind Runner` vs `#14 Golden Crest` | 아웃파이터 vs 인파이터 | `8.9%` | **2R KO · Blue 승 (`2R 43.8s`)** | `432 / 444` | `+129 / +130` | `0 / 1` | **무승부 폐지 검증**: `SEQ_C03` `Winner Clamp` 1 HP 끝내기 |

---

### 8.2 대표 시나리오 S03 2라운드 풀 타임라인 워크스루 (1R 45s + 휴식 15s + 2R 42s)

* **출전 선수**: **Red** `#11 Red Bullet`(인파이터, `HP 880, POW 74, DEF 68, REC 60, GRT 56`) vs **Blue** `#1 Blazing Wing`(아웃파이터, `HP 822, POW 63, DEF 72, REC 60, GRT 54`).

#### 1) 1라운드 (0.0초 ~ 45.0초, 11개 시퀀스 — 생존 가드레일 통과)

| 순번 | 구간(초) | 길이 | 시퀀스 ID | 주요 공방 및 연출 큐 | Red 피해 | Blue 피해 | Red HP | Blue HP |
| :---: | :---: | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| 1 | `0.0~3.0` | `3.0s` | `SEQ_A01` | 입장·대치 / `F01, F_INTRO_A/B➔F_VS` | 0 | 0 | **880** | **822** |
| 2 | `3.0~5.5` | `2.5s` | `SEQ_A02` | 원형 탐색·간격 확보 / `F_TWO_SHOT` | 0 | 0 | **880** | **822** |
| 3 | `5.5~9.3` | `3.8s` | `SEQ_B01` | Blue 전진 속사 견제 (`08_Jump_F_atk`) | `-64` | 0 | **816** | **822** |
| 4 | `9.3~13.8` | `4.5s` | `SEQ_B03` | Blue 비상 도약 급습 (`12_crit`, `F_PUNCH_IN`) | `-140` | 0 | **676** | **822** |
| 5 | `13.8~18.0` | `4.2s` | `SEQ_C01` | Red 사이드 홉 회피 반격 (`09_Mirror+08_atk`) | 0 | `-78` | **676** | **744** |
| 6 | `18.0~23.0` | `5.0s` | `SEQ_B04` | Blue 광폭 난타·벽면 몰림 (`FX_Wall_01`) | `-182` | 0 | **494** | **744** |
| 7 | `23.0~27.4` | `4.4s` | `SEQ_C03` | 동시 격돌 크로스 카운터 (`F_CLASH`, `FX_Clash_01`) | `-86` | `-98` | **408** | **646** |
| 8 | `27.4~31.4` | `4.0s` | `SEQ_B02` | Blue 2연타 콤보 돌파 (`11_Attack_x2`) | `-112` | 0 | **296** | **646** |
| 9 | `31.4~35.6` | `4.2s` | `SEQ_C01` | Red 회피 반격 흐름 저지 (`F_COUNTER`) | 0 | `-64` | **296** | **582** |
| 10 | `35.6~40.0` | `4.4s` | `SEQ_C02` | Red 가드 돌파 반격 (`40.0s` 1R 베팅 락) | 0 | `-40` | **296** | **542** |
| 11 | `40.0~45.0` | `5.0s` | `SEQ_E02` | 막판 난타전 (`LT_EdgeDim`) ➔ 1R 종료 타종 | `-50` | 0 | **246** *(28.0%)* | **542** *(65.9%)* |

#### 2) 라운드 간 휴식 (`15.0초`, `SEQ_A03`)
* **Red Bullet 회복**: $\text{round}(880 \times 60 / 400) = \mathbf{+132\text{ HP}} \implies \mathbf{378\text{ HP}}$ 개시.
* **Blue Blazing Wing 회복**: $\text{round}(822 \times 60 / 400) = \mathbf{+123\text{ HP}} \implies \mathbf{665\text{ HP}}$ 개시.

#### 3) 2라운드 (0.0초 ~ 42.0초, 10개 시퀀스 — 1 HP 투혼 역전 KO)

| 순번 | 구간(초) | 길이 | 시퀀스 ID | 주요 공방 및 연출 큐 | Red 피해 | Blue 피해 | Red HP | Blue HP |
| :---: | :---: | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| 1 | `0.0~2.5` | `2.5s` | `SEQ_A02` | 2R 중앙 재대치·탐색 (`F_TWO_SHOT`) | 0 | 0 | **378** | **665** |
| 2 | `2.5~6.3` | `3.8s` | `SEQ_B01` | Blue 전진 속사 재개 (`F03`) | `-52` | 0 | **326** | **665** |
| 3 | `6.3~10.8` | `4.5s` | `SEQ_B03` | Blue 도약 강습 (`12_crit`, `Crit_L`) | `-118` | 0 | **208** | **665** |
| 4 | `10.8~15.8` | `5.0s` | `SEQ_B04` | Blue 광폭 난타 벽 압박 (`FX_Wall_01`) | `-124` | 0 | **84** | **665** |
| 5 | `15.8~20.2` | `4.4s` | `SEQ_C03` | 동시 격돌 크로스 카운터 (`F_CLASH`) | `-53` | `-98` | **31** | **567** |
| 6 | `20.2~24.2` | `4.0s` | `SEQ_B02` | Blue 2연타 ➔ Red **1 HP 라스트 스탠드 클램핑** | `-30` | 0 | **1** | **567** |
| 7 | `24.2~28.4` | `4.2s` | `SEQ_C01` | Red 기적 회피 역습 (`F_COUNTER`, `SFX_PIT_DODGE`) | 0 | `-110` | **1** | **457** |
| 8 | `28.4~33.8` | `5.4s` | `SEQ_E01` | Red **투혼 각성 반격** (`F_LOW_PUSH`, `FX_Rally_01`) | 0 | `-212` | **1** | **245** |
| 9 | `33.8~38.6` | `4.8s` | `SEQ_D02` | Red **특공 `F33` 바닥 찍기** (`F_SLAM_CLOSE`, `KO_Slam`) | 0 | `-245` | **1** | **0** |
| 10 | `38.6~42.0` | `3.4s` | `SEQ_F01` | Blue `13_Down_Land_60f` ➔ `KO_BELL` + 6초 하이라이트 | 0 | 0 | **1** | **0 (Red KO 승)** |

---

### 8.3 시간 및 체력(HP) 누적 차감 무결성 검증

* **1라운드 시간 합**: $3.0 + 2.5 + 3.8 + 4.5 + 4.2 + 5.0 + 4.4 + 4.0 + 4.2 + 4.4 + 5.0 = 45.0\text{초}$ (오차 `0.0s`).
* **1라운드 HP 대조**: Red `880 - 634 = 246 HP`(생존 가드레일 `28.0%` 통과), Blue `822 - 280 = 542 HP`.
* **2라운드 시간 합**: $2.5 + 3.8 + 4.5 + 5.0 + 4.4 + 4.0 + 4.2 + 5.4 + 4.8 + 3.4 = 42.0\text{초}$ (`22.0~44.5s` KO 범위 충족).
* **2라운드 HP 대조**: Red `(246 + 132) - 377 = 1 HP`, Blue `(542 + 123) - 665 = 0 HP` (산술 오차 `0`).

---

## 9. 기존 기획서·자산 변경 영향도 및 보유 25종 클립 매핑

### 9.1 기존 6종 기획·데이터 자산 영향도 대조표

| 기존 대상 문서 / 자산 | 현행 유지 항목 | v2.2.0 전면 개편 반영 사항 |
| :--- | :--- | :--- |
| [Rumble Pit MVP 구성안.md](Rumble%20Pit%20MVP%20구성안.md) | 24시간 48회, 매칭, 9대 기술, 스탯/파이트머니/배당 공식, 5초 베팅 락 | 3R 2선승➔`45초×2R 체력 이월제`, `REC/400`, `1R ~10% KO`, 무승부 0% 폐지, `pit:sequence_*` 패킷 전환 |
| [Rumble_Pit_전투_시뮬레이션_규칙_정의서.md](Rumble_Pit_전투_시뮬레이션_규칙_정의서.md) | 원형 8m 경기장, 3단계 거리, 5대 스타일, 9대 기술 상성 | `MaxHP%` 정규화, `P_R1_KO` 공식, 무승부 0% 3대 배제, `Presentation_Profile` 개정 |
| [Rumble Pit 전투 장면 인게임 구성안.md](Rumble%20Pit%20전투%20장면%20인게임%20구성안.md) | HUD 레이아웃, 플로팅 데미지 7종, 아레나 뷰포트 | 2R HUD, 4-Beat Sequence Runner, `REC/400`, S03 2R 풀 워크스루 교체 |
| [Rumble Pit 선수 공격 방어 동작 구성안.md](Rumble%20Pit%20선수%20공격%20방어%20동작%20구성안.md) | 비의인화 닭 골격 모션, 6대 이동·공4·방3·F33/F34 | `Pair Anchor Sync` 및 4-Beat 오프셋 규격, 3R 보이스 미사용 표기 |
| [Rumble Pit 인게임 사운드 구성안.md](Rumble%20Pit%20인게임%20사운드%20구성안.md) | `BGM_PIT_FIGHT`, 26종 실사 SFX, 덕킹 | 1R·2R 보이스 기준 운영(`3R 보이스`·무승부 큐 `[미사용 보존]` 표기, 실음원 유지) |
| `Proto_Editor` 4대 CSV + `data/10~13` | `cue_table_v6`, `camera_frames_v3`, `shake_presets_v3`, `fx_names_v5` | 무승부 행 `[DEPRECATED]` 표기(행 삭제 안 함) + 신규 `data/11~13` 정식 추가 |

---

### 9.2 보유 25종 애니메이션 클립의 Tier 1 / Tier 2 시퀀스 매핑

| 구분 | 클립명 (보유 자산 / 신규) | 현재 상태 | 시퀀스 카탈로그 투입 매핑 |
| :--- | :--- | :---: | :--- |
| **보유 원본** | `01_Idle_60f`, `05_Walk_34f`, `06_B_Walk_34f`, `07_Run_22f` | 보유 완료 | `SEQ_A01, A02, A03, C02(Tier 1 대체), F02` |
| **보유 원본** | `11_Attack_40f`, `13_Down_Land_60f`, `15_Down_Land_30f`, `20_Win_B_60f`, `21_Hit_25f` | 보유 완료 | `SEQ_B01, B04, D02(프로토), E01, F01, F02` |
| **실무 가공 (5종)** | `08_Jump_F_atk`, `09_Jump_L_Mirror_48f`, `11_Attack_x2`, `12_Jump_Attack_crit`, `16_Up_Land_crit` | 보유 완료 | `SEQ_B01, B02, B03, B04, C01, C03, D02, E01, E02` |
| **신규 수령 대기** | `방1 깃털 가드`, `방3 맞발톱 패링`, `스탠딩 그로기`, `F33/F34 페어 4종` | 작업 대기 | `SEQ_C02(정식), C04, D01, D02(페어), D03` Tier 2 Drop-in 교체 |

---

## 10. 단계별 개발·아트 추진 로드맵 및 QA 검증 게이트

### 10.1 3단계 추진 로드맵 (Phase 1 ~ Phase 3)

```mermaid
flowchart TD
    P1["Phase 1: 즉시 프로토타입 (보유 25종 기반)<br>• 닭 리깅 날개 찢김 보수 및 IK 세팅<br>• Tier 1 12종 + 2R 체력 이월 Sequence Runner 구현<br>• data/11~13 + Proto_Editor 4대 CSV + 26종 SFX 연결"] --> P2["Phase 2: 신규 모션 합류 및 보안 강화<br>• 가드·패링·그로기·F33/F34 페어 4종 수령<br>• Tier 2 시퀀스 6종 Drop-in 교체<br>• 인플레이 JIT 슬라이딩 윈도우 & HMAC 서명 적용"]
    P2 --> P3["Phase 3: 전 조합 밸런스·라운지 검증<br>• 435조합 P_R1_KO(~10%) & 무승부 0% 배치 검증<br>• 라운지 2R 체력 이월 회전율(최대 105초) 최적화<br>• 시즌별 신규 스페셜 시퀀스 데이터 확장"]
```

---

### 10.2 개발·아트·QA 인수 검증 게이트

| 검증 영역 | 필수 통과 기준 | 검증 방법 |
| :--- | :--- | :--- |
| **1R 10% & 무승부 0%** | 435조합 평균 1R KO `9.5%~10.5%`, 무승부 `0건` | 10,000경기 배치 시뮬레이터로 1R 종료율·최소 격차(`1.5%p`)·`Clamp(1 HP)` 검증 |
| **시간 총량 정합성** | 라운드별 시퀀스 누적 길이와 `45.0s` 오차 `0ms` | 클라이언트 로거로 `STANDARD_BROADCAST` vs `COMPETITIVE_CLEAN` 종료 시각 비교 |
| **HP 및 배당 정합성** | `REC/400` 휴식 회복 및 Beat 차감 오차 `0`, `5.0s 전` `LOCKED` | 1R➔15s 휴식➔2R 전이 패킷 및 배당 락 타임스탬프 전수 검증 |
| **좌표 및 벽 클램핑** | 두 닭 메쉬 관통 및 반경 `3.40m` 이탈 `0건` | Unity 테스트 씬에서 18종 시퀀스 연속 재생 로그 확인 |
| **인플레이 보안 차단** | `INPLAY_BETTING = true` 시 미래 Manifest 노출 `0건` | 패킷 캡처(`pit:sequence_step` 최대 2블록) 및 락 이후 베팅 API 침투 테스트 |
