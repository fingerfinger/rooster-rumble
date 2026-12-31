# 🥊 ROOSTER RUMBLE: Rumble Pit 08 - DB · API · 통신 · 예외 명세서

* **현재 문서 버전**: `v2.3.1`
* **최종 개정일**: 2026-12-31
* **문서 정체성**:
  - 적용 대상: Rumble Pit(격투 모드) DB 5대 엔티티 · REST API 6종 · WebSocket 시퀀스/베팅 4종 · JIT 보안 · CSV 스키마 · 6대 예외 처리 명세서
  - 기준 정본: 백엔드 서버 · 네트워크 클라이언트 · 보안 · QA 실무 담당자 참조 정본
* **마스터 허브 및 연관 분리 문서**: [Rumble Pit MVP 구성안.md](Rumble%20Pit%20MVP%20구성안.md) · [01 UI/UX 구성](Rumble_Pit_01_UI_UX_구성안.md) · [02 대진표 생성](Rumble_Pit_02_대진표_생성_정의서.md) · [03 베팅/배당/정산](Rumble_Pit_03_베팅_배당_정산_정의서.md) · [04 승패 판정](Rumble_Pit_04_승패_판정_정의서.md) · [05 전투 진행](Rumble_Pit_05_전투_진행_구성안.md) · [06 연출/사운드](Rumble_Pit_06_연출_사운드_구성안.md) · [07 선수 스탯/육성](Rumble_Pit_07_선수_스탯_스타일_육성_정의서.md)

---

### ■ 문서 개정 이력 (Revision History)

| 버전 (Version) | 개정일 (Date) | 주요 개정 내역 및 상세 변경 사항 | 관련 절 바로가기 |
| :---: | :---: | :--- | :--- |
| **v2.3.0** | 2026-12-22 | **[MVP 8대 모듈 분리 개편 · 단일 기준선 v2.3.0 통합]**<br>1. `Rumble Pit MVP 구성안` 6.1~6.3·7.3절 + `웹 로비` 8장 + `시퀀스 개편안` 7장 통합 신설<br>2. `t_pit_bet_payout.round_num` 범위 정비 (`0: 사전, 1~3` ➔ **`0: 사전, 1~2: 인플레이`**)<br>3. 인플레이 JIT 슬라이딩 윈도우 보안 · `data/02,03,05,09,11~13` 및 `Proto_Editor` 4대 CSV 연동 · `ERR_PIT_CANCELED` 예외 규격 단일화 | • [[#0. 핵심 요약 · 주요 용어 · 패킷 흐름 예시\|0장 핵심 요약]]<br>• [[#1. DB 3대 환경 분리 및 핵심 엔티티 스키마\|1장 DB 스키마]]<br>• [[#3. WebSocket 양방향 이벤트 및 인플레이 JIT 보안\|3장 WS·보안]]<br>• [[#5. 6대 오류 · 예외 처리 매트릭스\|5장 예외 처리]] |
| **v2.3.1** | 2026-12-31 | **[1인 단독 베팅 승리 적중 예외 반영]**<br>`t_pit_bet_payout`의 `odds`·`payout_amount` 설명 및 `§5` 예외 매트릭스에 고유 유저 `1명` 단독 베팅 승리 적중 시 수수료 `0%` · `1.00배` 원금 배당 예외 추가 | • [[#1.2 핵심 3대 테이블 논리 스키마 상세\|1.2절 테이블 스키마]]<br>• [[#5. 6대 오류 · 예외 처리 매트릭스\|5장 예외 처리]] |

---

## 목차
0. [[#0. 핵심 요약 · 주요 용어 · 패킷 흐름 예시]]
   - [[#0.1 핵심 요약]]
   - [[#0.2 주요 용어 정의]]
   - [[#0.3 단일 매치 서버-클라 패킷 흐름 예시 (4단계)]]
1. [[#1. DB 3대 환경 분리 및 핵심 엔티티 스키마]]
   - [[#1.1 데이터베이스 분리 구성표 (5대 엔티티)]]
   - [[#1.2 핵심 3대 테이블 논리 스키마 상세]]
2. [[#2. 핵심 REST API 엔드포인트 명세 (6종)]]
3. [[#3. WebSocket 양방향 이벤트 및 인플레이 JIT 보안]]
   - [[#3.1 시퀀스 · 베팅 이벤트 4종 명세]]
   - [[#3.2 인플레이 라이브 베팅 보안 (JIT 슬라이딩 윈도우)]]
4. [[#4. 마스터 CSV 및 Proto_Editor 연동 규격]]
   - [[#4.1 Rumble Pit 마스터 CSV 7종 스키마]]
   - [[#4.2 Proto_Editor 4대 CSV · 레거시 무승부 코드 처리]]
5. [[#5. 6대 오류 · 예외 처리 매트릭스]]

---

## 0. 핵심 요약 · 주요 용어 · 패킷 흐름 예시

### 0.1 핵심 요약

1. **DB 3중 분리 · 멱등 정산**: `Mobile App DB` · `Online Web DB` · `VIP Lounge Local DB` 완전 분리. `t_pit_bet_payout` PK(`payout:{matchId}:{round}:{userId}`)로 중복 지급 방지.
2. **시퀀스 패킷 4종 · 인플레이 JIT 보안**: 사전 베팅 전용(`INPLAY_BETTING=false`)은 `pit:sequence_manifest` 1회 일괄 전송. 인플레이 활성 시 `pit:sequence_step`으로 **현재+선행 최대 2블록만** 푸시하고 `remaining_ms > 5000` 및 HMAC-SHA256 서명 재검증.
3. **6대 예외 + `ERR_PIT_CANCELED` · 1인 단독 적중 예외**: 통신 단절(3초/5초 반환)·마감 초과(`423 Locked`)·동시 정산(`409 Conflict`)·파산 감지·부상 참전 차단·서버 장애(`ERR_PIT_CANCELED` 원금 `100%` 환불)·**1인 단독 베팅 승리 적중 예외(`1.00배`, 수수료 `0%`)** 표준 규격화.

### 0.2 주요 용어 정의

| 용어 | 정의 | 상세 위치 |
| :--- | :--- | :---: |
| **`JIT 슬라이딩 윈도우`** | 인플레이 베팅 중 미래 결과 사전 노출 차단용 현재 블록+다음 1블록 분할 전송 방식 | [[#3.2 인플레이 라이브 베팅 보안 (JIT 슬라이딩 윈도우)\|3.2절]] |
| **`HMAC-SHA256 서명`** | 서버가 보낸 시퀀스 패킷을 클라이언트에서 위조·변조하지 못하게 붙이는 디지털 봉인 | [[#3.2 인플레이 라이브 베팅 보안 (JIT 슬라이딩 윈도우)\|3.2절]] |
| **정산 멱등성 키 (`payout_tx_id`)** | 같은 베팅 정산 요청이 2번 와도 1번만 지급되도록 DB 기본키로 잠그는 고유 번호 | [[#1.2 핵심 3대 테이블 논리 스키마 상세\|1.2절]] |
| **`HTTP 423 Locked`** | 라운드 종료 `5.0초 전` 마감 락 이후 도착한 베팅 요청 거절 시 반환하는 HTTP 상태 코드 | [[#5. 6대 오류 · 예외 처리 매트릭스\|5장]] |
| **`HTTP 409 Conflict`** | 동시 정산 DB 잠금 충돌(`2초 초과`) 시 롤백 후 재시도를 안내하는 상태 코드 | [[#5. 6대 오류 · 예외 처리 매트릭스\|5장]] |
| **`[DEPRECATED]` 비삭제 표기** | 구 무승부 행을 CSV에서 지우지 않고 폐기 표시만 남겨 기존 인덱스 호환성을 유지하는 규칙 | [[#4.2 Proto_Editor 4대 CSV · 레거시 무승부 코드 처리\|4.2절]] |

### 0.3 단일 매치 서버-클라 패킷 흐름 예시 (4단계)

1. **1단계 (대진·사전 베팅)**: `GET /api/v1/pit/matches` 조회 ➔ 유저 `POST /api/v1/pit/bet` (`round_num=0`, 사전 베팅) 체결
2. **2단계 (경기 시작·시퀀스 수신)**: 사전 전용이면 `pit:sequence_manifest` 1회 수신, 인플레이 활성 시 `pit:sequence_step`으로 2블록씩 JIT 수신
3. **3단계 (실시간 배당·락)**: 매 시퀀스 `Beat 4` 직전 및 `15s 휴식` 중 `pit:sequence_odds_sync` 갱신 ➔ 종료 `5.0s 전` `bet_status=LOCKED`
4. **4단계 (종료·수령)**: `POST /api/v1/pit/claim`으로 배당금 수령, `POST /api/v1/pit/settle-fight-money`로 출전 보상·피로도(`+25`) 반영

---

## 1. DB 3대 환경 분리 및 핵심 엔티티 스키마

### 1.1 데이터베이스 분리 구성표 (5대 엔티티)

* **환경 분리**: `Mobile App DB` · `Online Web DB` · `VIP Lounge Local DB`(온·오프라인 독립 분리).

| 서비스 구분 | 테이블 명칭 | 주요 담당 데이터 영역 |
| :--- | :--- | :--- |
| **온라인 전용** | `t_user_online` | 온라인 유저 계정 및 베팅 `Credit` 잔액 관리 |
| **온라인 전용** | `t_rooster_online` | 온라인 출전 선수 마스터 및 2차 격투 스탯 관리 |
| **온라인 전용** | `t_pit_bet_payout` | 격투 사전/라이브 베팅 접수 및 정산 기록 (멱등성 키) |
| **온라인 전용** | `t_spa_premium_log` | 프리미엄 스파 피로 회복 및 부상 치료 로그 |
| **모바일 전용** | `t_rooster_farm` | 모바일 농장 소유 닭의 피로도·부상·격투 스타일 관리 |

### 1.2 핵심 3대 테이블 논리 스키마 상세

#### (1) `t_pit_bet_payout` (격투 사전/라이브 베팅 및 정산 기록)

| 필드명 | 논리 데이터 타입 | 필수 여부 | 설명 및 비즈니스 제약 규칙 |
| :--- | :--- | :--- | :--- |
| `payout_tx_id` | `문자열 (트랜잭션 키)` | `기본키 (PK)` | 정산 멱등성 키 (`payout:{matchId}:{round}:{userId}`) |
| `match_id` | `문자열 (최대 30자)` | `필수` | 격투 경기 식별 번호 (예: `F-20260905-01`) |
| `round_num` | `소형 정수` | `필수 (기본값 0)` | 베팅 라운드 (`0`: 프리매치 사전, **`1~2`: 인플레이 라이브**) |
| `user_id` | `UUID (문자열)` | `NOT NULL, FK` | 베팅 유저 ID (`t_user_online`) |
| `bet_mode` | `코드값` | `필수` | `PRE_MATCH` / `IN_PLAY` |
| `bet_amount` | `대형 정수` | `필수` | 베팅 금액 (`10 ~ 10,000 Credit`) |
| `target_chicken_id` | `UUID (문자열)` | `필수` | 승리 예측 선수 ID |
| `odds` | `실수` | `필수` | 베팅 체결 당시 확정 배당률 (1인 단독 베팅 승리 적중 예외 시 `1.00` 확정) |
| `payout_amount` | `대형 정수` | `필수 (기본값 0)` | 실수령 정산금 (`8%` 수수료 차감분, 1인 단독 베팅 승리 적중 시 수수료 `0%` · 원금 `100%` 지급, 미적중 시 `0`) |
| `status` | `코드값` | `필수 ('UNCLAIMED')` | `UNCLAIMED` / `PROCESSING` / `CLAIMED` / `EXPIRED` |
| `created_at` | `타임스탬프` | `필수` | 베팅 확정 일시 |
| `claimed_at` | `타임스탬프` | `선택 (Nullable)` | 배당금 수령 완료 일시 |

#### (2) `t_rooster_online` (온라인 출전 선수 마스터)

| 필드명 | 논리 데이터 타입 | 필수 여부 | 설명 및 비즈니스 제약 규칙 |
| :--- | :--- | :--- | :--- |
| `online_rooster_id` | `UUID (문자열)` | `기본키 (PK)` | 온라인 선수 고유 식별자 (UUID v4) |
| `rooster_code` | `문자열` | `NOT NULL, UNIQUE` | 마스터 선수 코드 (예: `RST-001`) |
| `name` | `문자열 (최대 30자)` | `필수` | 선수명 |
| `fight_style` | `문자열` | `필수` | `Infighter` / `Outfighter` / `Brawler` / `Technician` / `Balanced` |
| `pow` / `def` / `rec` / `tec` / `grt` | `정수 (10~100)` | `필수` | 2차 격투 스탯 5종 |
| `hp` | `정수 (100~1200)` | `필수` | 최대 체력 |
| `match_score` | `정수` | `필수` | 대진 매칭 지수 ([02 대진표 생성](Rumble_Pit_02_대진표_생성_정의서.md) 2.1절) |
| `created_at` | `타임스탬프` | `필수` | 등록 일시 |

#### (3) `t_spa_premium_log` (프리미엄 스파 유료 케어 로그)

| 필드명 | 논리 데이터 타입 | 필수 여부 | 설명 및 비즈니스 제약 규칙 |
| :--- | :--- | :--- | :--- |
| `log_id` | `UUID (문자열)` | `기본키 (PK)` | 스파 이용 고유 식별자 |
| `user_id` / `rooster_id` | `UUID (문자열)` | `필수` | 이용 유저 ID · 입욕 선수 ID |
| `cost_type` | `코드값` | `필수` | `GEM` / `GOLD` (VIP: `POINTS`) |
| `cost_amount` | `정수` | `필수` | `50 Gem` / `5,000 Gold` (VIP: `100P`) |
| `applied_at` | `타임스탬프` | `필수` | 입욕 일시 (피로도 `0` · 부상 완치) |
| `expires_at` | `타임스탬프` | `필수` | 최상 컨디션 만료 시점 (입욕 후 `24시간`) |

---

## 2. 핵심 REST API 엔드포인트 명세 (6종)

| No | 기능 구분 | HTTP 메서드 · URI | 요청 본문 (Payload) 주요 필드 | 응답 데이터 (Response) 주요 필드 |
| :---: | :--- | :--- | :--- | :--- |
| **1** | 격투 대진표/라이브 조회 | `GET /api/v1/pit/matches` | `date` (`YYYY-MM-DD`) | `matches[]` (`match_id`, `red_corner`, `blue_corner`, `live_odds`) |
| **2** | 사전/라이브 베팅 접수 | `POST /api/v1/pit/bet` | `match_id`, `round_num`, `target_chicken_id`, `amount` | `payout_tx_id`, `confirmed_odds`, `remaining_credit` |
| **3** | 배당금 수령 (Claim) | `POST /api/v1/pit/claim` | `payout_tx_ids[]` (단건/일괄) | `total_payout_amount`, `updated_credit_balance` |
| **4** | 출전 파이트 머니 정산 | `POST /api/v1/pit/settle-fight-money` | `match_id`, `rooster_id` | `fight_money_earned`, `new_fatigue`, `is_injured` |
| **5** | 프리미엄 스파 입욕 | `POST /api/v1/farm/spa/enter` | `rooster_id`, `currency_type` | `result_state` (`'IDLE'`), `fatigue` (`0`), `is_injured` (`false`) |
| **6** | 격투 전적 히스토리 조회 | `GET /api/v1/pit/history` | `page`, `size` | `history[]` (`match_id`, `winner_id`, `my_bet`, `result_payout`) |

---

## 3. WebSocket 양방향 이벤트 및 인플레이 JIT 보안

### 3.1 시퀀스 · 베팅 이벤트 4종 명세

| 이벤트명 | 방향 | 송신 조건 / 보안 규격 | 핵심 페이로드 필드 |
| :--- | :---: | :--- | :--- |
| **`pit:sequence_manifest`** | Server ➔ Client | 사전 베팅 전용 (`INPLAY_BETTING=false`) 마감 직후 1회 | `match_id, round(1\|2), arc_id, profile, sequences[]` |
| **`pit:sequence_step`** | Server ➔ Client | 인플레이 활성 시 JIT 슬라이딩 윈도우 (현재+선행 최대 2블록) | `round, seq_index, start_ms, duration_ms, seq_id, beats[], signature` |
| **`pit:sequence_odds_sync`** | Server ➔ Client | 매 시퀀스 `Beat 4` 직전 및 `15s 휴식` 중 | `round, remaining_ms, red_hp, blue_hp, odds_red, odds_blue, bet_status` |
| **`pit:live_bet_place`** | Client ➔ Server | 인플레이 베팅 요청 (`remaining_ms > 5000` 서버 검증) | `match_id, round, target_corner, bet_amount` |

### 3.2 인플레이 라이브 베팅 보안 (JIT 슬라이딩 윈도우)

* **사전 베팅 전용 (`INPLAY_BETTING = false`)**: 마감(`BETS CLOSED`) 직후 `pit:sequence_manifest` 일괄 전송 허용(무지연 재생).
* **인플레이 활성 (`INPLAY_BETTING = true`)**:
  - 전체 Manifest 송신 전면 금지.
  - 현재 재생 시퀀스(`N`) + 선행 버퍼(`N+1`) **최대 `2개` 블록만** `pit:sequence_step`으로 푸시.
  - 모든 베팅 수신 시 서버 잔여 시간(`remaining_ms > 5000`) 및 **HMAC-SHA256 서명** 재검증.

---

## 4. 마스터 CSV 및 Proto_Editor 연동 규격

### 4.1 Rumble Pit 마스터 CSV 7종 스키마

| 파일 경로 | 행 수 | 핵심 역할 |
| :--- | :---: | :--- |
| [data/02_rumble_pit_daily_matches_48.csv](data/02_rumble_pit_daily_matches_48.csv) | `48행` | 24시간 일일 1v1 정기 대진 스케줄 |
| [data/03_roosters_base_stats_1st.csv](data/03_roosters_base_stats_1st.csv) | `30행` | 30두 선수 1차 기본 피지컬 스탯 |
| [data/05_roosters_pit_stats_2nd.csv](data/05_roosters_pit_stats_2nd.csv) | `30행` | 30두 선수 2차 격투 파생 스탯 |
| [data/09_rumble_pit_style_master.csv](data/09_rumble_pit_style_master.csv) | `5행` | 5대 격투 스타일 마스터 (`style_no 1~5`) |
| [data/11_pit_sequence_master.csv](data/11_pit_sequence_master.csv) | `18행` | 6대 카테고리 18종 표준 시퀀스 (`SEQ_A03` 2R 휴식, `SEQ_F02` 판정승 단일화) |
| [data/12_pit_sequence_beats.csv](data/12_pit_sequence_beats.csv) | `22행` | 핵심 시퀀스 6종(`B02, C03, D02, E01, F01, F02`) 4-Beat 타임라인·연출 큐 매핑 |
| [data/13_pit_narrative_arcs.csv](data/13_pit_narrative_arcs.csv) | `6행` | 6대 서사 아크 비중·`r1_ko_eligible`·1R/2R HP 배분 |

### 4.2 Proto_Editor 4대 CSV · 레거시 무승부 코드 처리

* **연동 파일**: `cue_table_v6.csv`, `camera_frames_v3.csv`, `shake_presets_v3.csv`, `fx_names_v5.csv`, `data/10_exception_messages_master.csv`.
* **비삭제 폐기 표기**: 구 무승부 행은 삭제하지 않고 **`[DEPRECATED: v2.2.0 무승부 폐지]`** 표기 유지.
* **코드 분리**: 정상 동률(`RESULT_DRAW` 폐지) vs 서버 장애·데이터 손상(`ERR_PIT_CANCELED`, `Track 3` 예외 로그 적재).

---

## 5. 6대 오류 · 예외 처리 매트릭스

| 발생 예외 상황 | 감지 조건 | 서버 · 클라이언트 처리 및 UI 인터랙션 |
| :---: | :--- | :--- |
| **1. 파산 상태 감지** | 보유 잔액 `< 최소 베팅액(100 Credit)` | 상단 HUD 적색 배지 점등, 베팅 버튼 비활성화, 무료 충전소(농장 일일 미션) 유도 모달 |
| **2. 실시간 통신 단절** | WebSocket / API `3.0초` 무응답 | 중앙 반투명 딤드 + `'서버 재연결 중...'` 토스트, `5.0초` 초과 시 대기 베팅금 자동 반환 |
| **3. 마감 `5.0초 전` 초과 접수** | `is_locked == true` (`remaining_ms <= 5000`) | HTTP **`423 Locked`** 반환, 베팅 패널 잠금·토스트 출력 및 금액 미차감 |
| **4. 동시 정산 DB 충돌** | DB 잠금 대기 `2.0초` 초과 | HTTP **`409 Conflict`** 반환, 트랜잭션 롤백 후 재시도 안내 팝업 |
| **5. 잔액 부족 · 한도 초과** | 베팅금 `> 잔액` 또는 단일 한도 초과 | 입력창 적색 테두리, 인라인 에러 툴팁, `Confirm Bet` 비활성화 |
| **6. 중복 클릭 · 부상 참전 시도** | 이전 요청 처리 중 재요청 / `is_injured == true` | 첫 클릭 즉시 버튼 `Disabled`+스피너(중복 방어) / 부상 시 참전 차단·스파 치료 모달 |
| **시스템 예외 무효 (`Track 3`)** | 매치 데이터 손상 · 서버 장애 (`ERR_PIT_CANCELED`) | 경기 무효 선언, 베팅 원금 **`100%` 자동 환불** 및 운영 경보 발송 |
| **1인 단독 베팅 승리 적중 예외** | 경기 전체(사전+인플레이) `COUNT(DISTINCT user_id) == 1` 적중 (`2R` 최종 락/조기 KO 직후 확정) | 수수료(`8%`) 미차감, `odds = 1.00`, 적중 슬립 원금 **`100%`** 지급(`UNCLAIMED`), 미적중 슬립 `LOST`(`0`) |
