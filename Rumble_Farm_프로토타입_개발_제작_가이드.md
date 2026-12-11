# ROOSTER RUMBLE: Rumble Farm 프로토타입 개발·제작 인수인계 가이드

* **문서 버전**: `v1.0.0` (통합 MVP `v2.0.0` · VIP Lounge 3D Prototype 기준)
* **최종 수정일**: 2026-12-11
* **대상 독자**: 클라이언트 엔지니어(Three.js / React / WebGL), 백엔드 엔지니어, 테크니컬 아티스트(TA), QA 파트
* **관련 산출물**:
  * 실행 프로토타입: `Rumble_Farm_프로토타입.html` (`docs/farm/demo/Rumble_Farm_프로토타입.html`)
  * 기획 원천 명세: `Rumble Farm MVP 구성안.md` (`v2.0.0`)
  * 연동 마스터 CSV (6종): `data/03_roosters_base_stats_1st.csv`, `data/04_roosters_derby_stats_2nd.csv`, `data/05_roosters_pit_stats_2nd.csv`, `data/06_egg_gacha_master_list_65.csv`, `data/08_derby_race_style_master.csv`, `data/09_rumble_pit_style_master.csv`

---

## 1. 문서 목적 및 전체 아키텍처 개요

본 문서는 `Rumble_Farm_프로토타입.html`(단일 HTML 296KB, 6,080행)에 구현된 3D 스테이지·UI 디자인 시스템·게임 루프·경제 공식을 상용 **미국 VIP 라운지 서비스** 및 웹/모바일 클라이언트로 이관하기 위한 개발 인수인계 규격서입니다.

### 1.1 프로토타입 구조 vs 상용 권장 아키텍처

```mermaid
flowchart LR
  subgraph Prototype["프로토타입 (단일 HTML)"]
    P1["Embed JSON<br/>30두 / 35알 / 스타일"] --> P2["Client State Engine<br/>로컬 상태·난수·가상 지갑"]
    P2 --> P3["Stage3D (Three.js r160)<br/>GLB + 30 PBR + 실사 병아리 + VFX"]
    P2 --> P4["RUMBLE PIT TV UI<br/>6탭 + 모달 + 모바일 2행 HUD"]
  end

  subgraph Production["상용 권장 아키텍처"]
    C1["Frontend Client<br/>React/TS + Three.js 모듈"] <-->|REST / WSS| S1["VIP Isolated Backend<br/>권위 RNG·트랜잭션 락"]
    S1 <--> DB[("VIP DB<br/>Points / Cashable 원장")]
    C2["CDN Asset Store<br/>GLB / WebP PBR / CSV"] --> C1
  end
```

* **프로토타입**: 외부 서버 없이 시연 가능하도록 CSV 데이터를 인라인 JSON(`MASTER_ROOSTERS_30`, `VIP_EGGS_35`)으로 내장하고 `logApi()`로 가상 서버 로그만 출력.
* **상용 이관 핵심 원칙**:
  1. 모든 **지갑 차감/적립(`Points`/`Cashable`)**, **가차 RNG**, **POT/유전 스탯 롤링**, **병아리 ➔ 성체 해금 검증**은 반드시 백엔드 서버 권위(Server-Authoritative)로 이관.
  2. 클라이언트 3D 엔진(`Stage3D`)은 서버가 내려준 확정 상태 스냅샷(`stage`, `tierCode`, `colorBase`, `colorSub`, `trainJob`, `hatchSlots`)만 시각적으로 재생하는 순수 프레젠테이션 레이어로 분리.

---

## 2. 에셋 파이프라인 및 마스터 CSV 연동

### 2.1 3D 모델 및 PBR 텍스처 경로 해석 규칙

프로토타입은 로컬 루트(`derby-race-demos/assets/`)와 웹보드 배포 경로(`../../race/demo/derby-race-demos/assets/`) 모두에서 동작하도록 `RESOLVED_ASSET_BASE` 동적 해석 로직을 사용합니다.

| 에셋 구분 | 파일명 / 패턴 | 용도 | 비고 |
| :--- | :--- | :--- | :--- |
| **성체 닭 3D 골격/애니메이션** | `chicken-DvSN_enJ.glb` | 목장/훈련/교배/케어 성체 캐릭터 | `SkeletonUtils.clone` 복제 후 개별 `MeshStandardMaterial` 바인딩 (8개 애니메이션 클립 내장) |
| **목장 소품** | `hay-bale-NskzIi2x.glb` | 목장 원형 울타리 내부 건초 더미 | `ranchBaseGroup` 내 배치 |
| **환경 스카이** | `sky-LZWEMdzr.glb` | 3D 배경 스카이돔 | 에그 성소(`tab-gacha`)·부화장(`tab-hatch`) 진입 시 `visible = false` 처리 |
| **30두 PBR 텍스처 세트** | `<slug>_basecolor-*.webp`<br>`<slug>_normal-*.webp`<br>`<slug>_metallic_roughness-*.webp` | 선수 30두 외형 차별화 | `texCache`에 선수 번호별 캐싱 (`this.getPbrMaterial(masterId, colorBase)`) |

### 2.2 연동 마스터 CSV 6종

| CSV 파일명 | 레코드 수 | 핵심 사용처 |
| :--- | :---: | :--- |
| `03_roosters_base_stats_1st.csv` | 30두 | 1차 스탯(`STR/DEX/VIT/MEN/LCK/POT`), `color_base`, `color_sub` (`#RRGGBB`) |
| `04_roosters_derby_stats_2nd.csv` | 30두 | 2차 경주 스탯(`SPD/STA/STM/FOC/TMP/GUT`) 기준 테이블 (`overall` 제거된 6스탯 합계 모델) |
| `05_roosters_pit_stats_2nd.csv` | 30두 | 2차 격투 스탯(`POW/DEF/HP/REC/TEC/GRT`) 기준 테이블 |
| `06_egg_gacha_master_list_65.csv` | 65종 (VIP 35종 유료 필터) | `PAID_T1`(Superior 20종), `PAID_T2`(Rare 10종), `PAID_T3`(Legendary 5종) |
| `08_derby_race_style_master.csv` | 6종 | `style_no` FK 연계 주행 스타일 명칭 및 보정치 |
| `09_rumble_pit_style_master.csv` | 5종 | 격투 스타일 명칭 및 액션 가중치 |

---

## 3. UI 디자인 시스템 (`RUMBLE PIT TV` 통일 규격) & 모바일 반응형

웹 로비·인게임과 동일한 **스포츠 중계형 브로드캐스트 다크 컨셉(`RUMBLE PIT TV`)**을 기준으로 통일되어 있습니다.

### 3.1 디자인 토큰 및 타이포그래피

| 토큰 | 값 | 사용 위치 |
| :--- | :--- | :--- |
| `--bg-canvas` / `--bg-panel` | `#0b0d12` / `#141821` | 전체 배경 캔버스 / 우측 콘솔 카드 (`--bg-panel-2: #1b2130`, `--bg-recessed: #0a0c12`) |
| `--gold` / CTA 그라디언트 | `#f5b82e` / `linear-gradient(180deg, #ffd15c, #f0ad1c)` | 활성 내비게이션 밑줄, 포인트 수치, 주요 액션 CTA 버튼(`.btn-lime`) |
| `--crimson` / `--cobalt` | `#e53935` / `#2979ff` | 교배실 `RED CORNER (SIRE ♂)` vs `BLUE CORNER (DAM ♀)` 스포트라이트 카드 및 링 |
| `--text-main` / `--text-sub` | `#f4f6fa` / `#94a0b8` | 본문 타이틀 / 보조 라벨 (`--text-muted: #5c667d`) |
| `--font-display` | `'Barlow Condensed', 'Pretendard', sans-serif` | 헤더 브랜드, 대문자 탭, 섹션 제목, CTA 버튼 |
| `--font-mono` | `'JetBrains Mono', monospace` | 잔액 수치(`tabular-nums`), POT/피로도 배지, 타이머 |
| `--font-body` | `'Pretendard', sans-serif` | 본문 설명, 셀렉트 박스, 다국어 텍스트 |

### 3.2 데스크톱 / 태블릿 / 모바일 반응형 브레이크포인트

| 뷰포트 | 레이아웃 구조 | 핵심 CSS 규칙 |
| :--- | :--- | :--- |
| **Desktop (`> 1024px`)** | 1행 HUD(`58px`) + 2열 워크스페이스 (`1fr 436px`) | `.top-hud` 단일 행 (`[RR] RUMBLE FARM VIP` · 6개 대문자 탭 · 지갑/환전/설정) |
| **Tablet (`<= 1024px`)** | 2행 HUD + 1열 세로 스택 (`stage-card: 400px`) | `.hud-brand`(order 1) + `.hud-wallet`(order 2) / `.hud-nav` (`flex-basis: 100%`, `order: 3`, 가로 스크롤 허용) |
| **Mobile (`<= 640px`)** | 초경량 2행 HUD + 세로 스택 (`stage-card: 330px`) | `.bal-label` 숨김, `.nav-tab` `0.78rem` · `gap: 2px` · `justify-content: space-between` 적용으로 **390px 뷰포트에서도 `CARE`/`케어` 6개 탭 모두 짤림 없이 1행 배치**, 로스터 카드 이름 `flex-wrap: wrap` 처리 |

### 3.3 다국어 (`en` 기본 / `ko` 전환) 규격
* **기본 언어**: 영문(`state.lang = "en"`, `document.documentElement.lang = "en"`).
* **전환 방식**: `Settings` 모달에서 `setLang('en' | 'ko')` 호출 시 `[data-i18n]` 요소 + `L(enText, koText)` 헬퍼 기반 동적 컴포넌트(`renderAll()`, `showHatchReveal()`, 3D 상단 배너)를 즉시 재렌더링.

---

## 4. 3D 스테이지 엔진 (`Stage3D`) 구현 상세

### 4.1 6개 존 카메라 및 분위기 전환 (`applyZoneAtmosphere`, `setZoneCamera`)

| 탭 ID | 존 이름 | 배경/안개 Hex | 연출 특성 |
| :--- | :--- | :---: | :--- |
| `tab-home` | `RANCH` | `#0c0f16` | 원형 목장 + 울타리 + 건초 + 비슬라이딩 보행 AI (`updateRoosterRoam`), 선택 링 `#f5b82e` |
| `tab-gacha` | `VIP EGG SANCTUARY` | `#0b0e15` | `ranchBaseGroup`/`skyObj` 숨김, 중앙 2단 제단 위 파베르제 알 쇼케이스 + 스포트라이트 |
| `tab-hatch` | `SMART HATCHERY` | `#10141a` | 부화 포드 4베이(잠금/대기/부화 중/완료 상태 링) + 부화 완료 3D 병아리 리빌 포디움 |
| `tab-train` | `TRAINING` | `#0c0f16` | 중앙 훈련 링 + 8종 훈련별 전용 소품(`trainPropGroup`) 및 애니메이션 시퀀스 |
| `tab-breed` | `BREEDING` | `#0c0f16` | `RED` (`-1.3, 0, 0`) / `BLUE` (`+1.3, 0, 0`) 링 위 수컷·암컷 마주보기 연출 |
| `tab-care` | `CARE & MATCH` | `#0c0f16` | 중앙 노천 온천 스파 연못 + 수증기 버블 연출 |

### 4.2 실사 병아리 3D 모델링 규격 (`createRealisticChick` & `getChickDownTextures`)

전용 병아리 GLB 에셋이 제작되기 전/후 모두 동일한 스켈레톤 피벗 규격을 유지하도록 설계되어 있습니다.

1. **절차적 솜털 PBR 텍스처 (`getChickDownTextures(rooster)`)**:
   * `colorBase`/`colorSub` 조합 키로 `this.chickTexCache`에 캐싱.
   * `256×256` 캔버스 2장 생성: `map` (`SRGBColorSpace`, 버프 크림 바탕 + 유전 색 16~28% 블렌딩 + 3,400개 방향성 솜털 스트로크) 및 `bumpMap` (`bumpScale: 0.018`).
   * 재질: `THREE.MeshPhysicalMaterial` (`roughness: 0.94`, `sheen: 0.88`, `sheenRoughness: 0.72`, `sheenColor: #fff7dc`)으로 부드러운 솜털 테두리 광택 구현.
2. **실사 조류 해부학 파트 구성**:
   * **몸통·꽁지·날개**: 볼록 가슴(`chest`) + 경사진 몸통(`torso`) + 엉덩이(`rump`) 조합, 둥글고 보송한 아기 꽁지(`tailGroup`), 덮깃·끝단 2단 밀착 날개(`leftWing`, `rightWing`).
   * **머리·눈·곡선 부리**: 몸통 폭의 ~0.62배 머리(`head`), 솜털 눈테 + 광택 검은 구슬 눈(`clearcoat: 1.0`), 윗부리 2단 곡선(`beakUpperBase` + `beakUpperTip`) + 신생 병아리 난치(`eggTooth`) + 움직이는 아랫부리(`beakBot`).
   * **지행성 다리**: 솜털 허벅지 ➔ 뒤로 꺾인 발목 관절(`upperShin`/`lowerShin`) ➔ 앞발가락 3개 + 미세 발톱(`claw`) + 뒤발가락 1개 (`y = 0` 접지).
3. **반환 인터페이스 (아트 교체 시 필수 호환 규격)**:
   * `{ root, bodyGroup, headGroup, leftWing, rightWing, beakBot, leftLeg, rightLeg }` — 전용 Chick GLB 제작 시 동일한 하위 본/피벗 이름으로 매핑하면 기존 목장 보행·삐약·성장 연출이 코드 수정 없이 작동합니다.

### 4.3 파베르제 알 공예 텍스처 및 VFX / SFX

* **등급별 파베르제 패턴 (`getEggPatternMaterial(tierCode)`)**:
  * `PAID_T1` (Superior): 에메랄드 에나멜 + 심플 골드 띠·도트 기요셰.
  * `PAID_T2` (Rare): 로열 사파이어 블루 에나멜 + 2단 다이아몬드 밴드 + 3D 금테 버클 링(`ornamentT2`).
  * `PAID_T3` (Legendary): 딥 레드-골드 마블 에나멜 + 황실 다이아몬드 격자 + 상단 왕관 피니얼·루비 보석·골드 아크(`ornamentT3`).
* **3D VFX (`Stage3D`)**: 빛기둥(`spawnLightPillar3D`), 확장 충격파 링(`spawnShockwave3D`), 중력 파티클 버스트(`spawnBurst3D`), 카메라 진동(`addCameraShake`).
* **사운드 (`playSfx`)**: WebAudio API 합성 사운드(`click`, `coin`, `fanfare`, `hatch`, `peep`, `warn`) 내장 — 상용 전환 시 `assets/audio/` MP3·WAV 뱅크와 교체 권장.

---

## 5. 핵심 게임 로직 · 상태 머신 · 경제 공식

### 5.1 병아리 ➔ 성체 육성 게이트 (`CHICK` ➔ `ADULT`)

```mermaid
stateDiagram-v2
  [*] --> CHICK: "부화 수령 (claimHatchedEgg / fastHatch)<br/>growthExp = 0%"
  CHICK --> CHICK: "무료 쓰다듬기 (+25%)<br/>무료 이유식 (+35%)"
  CHICK --> ADULT: "growthExp >= 100% 도달 또는<br/>즉시 성장 (-50P)"
  ADULT --> TRAINING: "8종 훈련 / 급속 특훈"
  ADULT --> BREEDING: "교배 300P (생애 5회)"
  ADULT --> REST_SPA: "휴식 / 사료 / 온천 스파 100P"
  ADULT --> DISPATCH: "Derby Race / Rumble Pit 출전"
```

* **엄격한 사전 잠금 규칙**: `r.stage === "CHICK"`인 개체는 **훈련(`tab-train`)**, **교배(`tab-breed`)**, **회복 케어 및 경기 출전(`tab-care`)**, **전투 기술 장착(`toggleSkill`)**이 모두 차단되며, UI 배너에서 목장(`tab-home`) 이동을 유도합니다.

### 5.2 VIP 라운지 단일 포인트 경제 및 표준 단가

* **통화 분리**: `Points` (`1P = $0.01`, 충전/환전/결제 전용, 출금 불가) vs `Cashable` (경기 승리 정산 귀속, 키오스크 출금 또는 **`Cashable ➔ Points` 1:1 단방향 내부 환전**만 허용).
* **VIP 제외 기능**: 모바일 전용 재화(`Gold`/`Gem`/사료 아이템), 광고 시청, 무료 알 출석, 유저 알 거래소, 퀘스트/업적/칭호는 VIP 빌드에 미포함(서버 `403 Forbidden` 차단 대상).

| 기능 | 무료 옵션 (0P) | 유료 옵션 (Points 차감) | 비고 |
| :--- | :--- | :--- | :--- |
| **VIP 알 가차** | - | 1회 `100P` / 10회 `1,000P` | 2단계 확률 (`20:8:2` 티어 ➔ 균등), 10회 Legendary 천장 |
| **알 확정 구매** | - | Superior `100P` / Rare `300P` | 10회 천장 카운트 미포함 |
| **부화장 & 가속** | 10초 알 깨기(`-5~20%`) | 슬롯 확장 `500P` / 즉시 부화 `50P` | 최대 4슬롯 (기본 2슬롯) |
| **병아리 육성** | 쓰다듬기 `+25%` · 이유식 `+35%` | 즉시 성체 성장 `50P` | `100%` 달성 시 성체 전환 |
| **8종 훈련** | 일반 훈련 `0P` (+응원 보너스 `+2`) | 급속 특훈 `50~100P` | 1차 스탯 상승 ➔ 2차 파생 스탯 자동 재계산 |
| **2세대 교배** | - | 교배 실행 `300P` / 쿨다운 해제 `100P` | 성체 남/여 각 생애 최대 5회 제한 |
| **회복 케어** | 닭장 휴식 `0P` · 영양 사료(일 3회) `0P` | 온천 스파 `100P` (피로 0·완치·컨디션 100) | 컨디션 100·피로 0·정상 상태 시 중복 결제 차단 |

### 5.3 핵심 계산 공식

* **2차 파생 스탯 (`calcDerby2nd`, `calcPit2nd`)**:
  * **Derby (6종 합계)**: `SPD = 0.65×DEX + 0.35×STR`, `STA = 0.70×STR + 0.30×VIT`, `STM = 0.75×VIT + 0.25×MEN`, `FOC = 0.60×MEN + 0.40×DEX`, `TMP = 0.70×MEN + 0.30×LCK`, `GUT = 0.50×MEN + 0.30×VIT + 0.20×LCK`
  * **Pit (6종)**: `POW = 0.70×STR + 0.30×DEX`, `DEF = 0.65×VIT + 0.35×STR`, `HP = 300 + 2.4×VIT + 0.8×STR`, `REC = 0.70×VIT + 0.30×MEN`, `TEC = 0.65×DEX + 0.35×LCK`, `GRT = 0.60×MEN + 0.40×LCK`
* **2세대 교배 유전 (`executeBreeding`)**:
  * 기본 스탯: `floor(((Sire + Dam) / 2) × 0.90) + randInt(-1, 5)` (`1~100` 클램프).
  * 잠재력(POT): `min(100, round(max(Sire.POT, Dam.POT) × 1.05))`.
  * 외형 유전 확률: 부계 `40%` / 모계 `40%` / 마스터 풀 변이 `20%`.

---

## 6. 서버 API 계약 및 보안·동시성 인수인계 체크리스트

프로토타입 내 `logApi()`에 정의된 가상 엔드포인트들을 상용 백엔드 REST API로 매핑할 때 아래 검증 규칙을 서버 측에 반드시 구현해야 합니다.

| 프로토타입 API 경로 | 서버 검증 및 동시성 필수 항목 |
| :--- | :--- |
| `POST /api/v1/vip/wallet/exchange` | `Cashable` 잔액 원자적(Atomic) 차감 ➔ `Points` 1:1 적립, 역방향(`Points ➔ Cashable`) 요청 거절(`400`) |
| `POST /api/v1/vip/farm/gacha` | CSPRNG 기반 티어(20:8:2) ➔ 알 균등 추첨, Pity 카운터 서버 DB 갱신, 트랜잭션 락으로 중복 클릭 차단 |
| `POST /api/v1/vip/farm/egg-buy` | `PAID_T1`/`PAID_T2`만 허용 (`PAID_T3` 직접 구매 요청 차단), `Points` 차감 및 Pity 미가산 |
| `POST /api/v1/vip/farm/hatch/start`<br>`.../hatch/instant`<br>`.../hatch/claim` | 베이 소유권/잠금 여부, `remainSec` 서버 시각 기준 검증, 중복 수령 방지(`claimed` 플래그) |
| `POST /api/v1/vip/farm/chick/nurture`<br>`.../chick/grow-instant` | 대상 개체가 `stage === "CHICK"`인지 검증, 이미 `ADULT`인 개체 `50P` 중복 차감 차단(`400`) |
| `POST /api/v1/vip/farm/train` | `stage === "ADULT"` 필수 검증, 이미 훈련 중인 개체 중복 시작 차단, 일일 훈련/급속 차감 정합성 |
| `POST /api/v1/vip/farm/breed`<br>`.../breed/cooldown-skip` | 부/모 모두 `ADULT` 및 성별 일치(`ROOSTER × HEN`), `breedCount < 5` 확인 후 쿨다운 적용 |
| `POST /api/v1/vip/farm/spa` | **상태 만땅 중복 결제 차단**: `fatigue === 0 && !injured && condition >= 100` 시 HTTP `400` 반환 및 결제 거절 (프로토타입에 참조 구현됨) |
| `POST /api/v1/vip/farm/pet`<br>`.../feed-free` | 서버 UTC/라운지 일일 리셋 기준 `PET` 일 3회(개체별), 무료 사료 일 3회(계정별) 상한 검증 |
| `POST /api/v1/vip/{derby\|pit}/settle` | `stage === "ADULT"` 검증, 적중 보상은 반드시 **`Cashable` 지갑**에만 적립 + 피로도 `+25` & 부상(30%) 환류 |

---

## 7. QA 및 상용 이관 검수 기준표

1. **렌더링 및 WebGL 폴백**: 데스크톱(1440×810) 및 WebGL 비활성 환경(`#fallback-stage`) 모두 콘솔 에러 0건으로 2D/3D 상호작용 가능.
2. **모바일 레이아웃 무결성**: 390×844 뷰포트 기준 영문(`en`) 및 한글(`ko`) 전환 시 상단 `.top-hud` 2행 탭바(`Ranch`~`Care`) 짤림 0건 및 가로 스크롤(`scrollWidth <= innerWidth`) 미발생.
3. **병아리 성장 게이트**: `CHICK` 상태 개체가 훈련/교배/케어/출전·전투기술 장착 API/UI에서 모두 차단되고, `100%` 성체 전환 후에만 해금되는지 확인.
4. **경제·중복 결제 방어**: 만땅 스파 결제 거절(400), `Cashable ➔ Points` 단방향 전환 확인, 모바일 전용 재화 UI 미노출 확인.
