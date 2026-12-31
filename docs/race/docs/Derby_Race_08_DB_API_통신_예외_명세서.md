# 🏇 ROOSTER RUMBLE: Derby Race 08 - DB · API · 통신 · 예외 명세서

* **현재 문서 버전**: `v2.5.1`
* **최종 개정일**: 2026-12-31
* **문서 정체성**:
  - 적용 대상: Derby Race 5단계 상태 머신, REST API 4종, WebSocket `derby:odds_update`·`derby:race_start`, 클라이언트 진행 데이터 생성 계약 페이로드, 논리 DB 스키마(`t_derby_bet_payout`), 멱등성·잠금 제어, 6대 예외 환불 및 멀티 단말 시드 재현 QA 체크리스트 명세서
  - 기준 정본: 백엔드 · 네트워크 · 보안 · QA 담당자 참조 정본
* **마스터 허브 및 연관 분리 문서**: [Derby Race MVP 구성안.md](Derby%20Race%20MVP%20구성안.md) · [03 베팅·배당·정산](Derby_Race_03_베팅_배당_정산_정의서.md) · [04 순위 산출](Derby_Race_04_순위_산출_정의서.md)
* **연동 마스터 CSV**: [10_exception_messages_master.csv](data/10_exception_messages_master.csv)

---

### ■ 문서 개정 이력 (Revision History)

| 버전 (Version) | 개정일 (Date) | 주요 개정 내역 및 상세 변경 사항 | 관련 절 바로가기 |
| :---: | :---: | :--- | :--- |
| **v2.3.0** | 2026-12-29 | **[MVP 8대 모듈 분리 개편]**<br>기존 `배당률 산출 정의` §7, `베팅 및 배당 정의` §4.2~§4.5, `순위 산출 정의` §2·§10, `Derby Race MVP 구성안` §6.4·§9.1 통합 분리 신설 | • (`versions/legacy_derby_v230/` 보관) |
| **v2.4.0** | 2026-12-29 | **[중거리·장거리 API 필드 및 클라 진행 데이터 분리 반영]**<br>`GET /api/v1/derby/schedule` 응답에 `distance_type` (`MID`/`LONG`), `target_duration_sec` 추가 및 상태 머신 주행 시간(`중거리 1.5~2분 / 장거리 4~5분`) 갱신 | • [[#2.1 REST API 4종 규격\|2.1절 API]] |
| **v2.5.0** | 2026-12-29 | **[클라이언트 진행 데이터 생성 계약 페이로드 및 QA 체크리스트 신설]**<br>1. §2.3 서버 ➔ 클라이언트 최소 확정 페이로드(`derby:race_start` / `GET /api/v1/derby/races/{race_id}/result`) 및 결정론적 생성 3대 규칙 신설<br>2. §5 멀티 단말 시드 재현·도착 시각 일치·오디오·예외 내성 `QA-01~08` 체크리스트 신설 | • [[#2.3 서버 → 클라이언트 경주 결과·진행 계약 페이로드\|2.3절 계약]]<br>• [[#5. 클라이언트 진행 데이터 · 멀티 단말 시드 재현 QA 체크리스트\|5장 QA]] |
| **v2.5.1** | 2026-12-31 | **[1인 단독 베팅 승리 적중 예외 반영]**<br>`t_derby_bet_payout.confirmed_odds` 규격, `§4` 예외 매트릭스(7종 확장) 및 `QA-07`에 고유 유저 `1명` 단독 베팅 승리 적중 시 수수료 `0%` · `1.00x` 원금 배당 예외 추가 | • [[#4. 예외 처리 · 타임아웃 · 환불 정책 (7종)\|4장 예외·환불]]<br>• [[#5. 클라이언트 진행 데이터 · 멀티 단말 시드 재현 QA 체크리스트\|5장 QA]] |

---

## 목차
0. [[#0. 핵심 요약 · 주요 용어]]
1. [[#1. 경주 및 정산 5단계 상태 머신 · 재시도 규칙]]
2. [[#2. REST API 4종 및 WebSocket 실시간 동기화]]
   - [[#2.1 REST API 4종 규격]]
   - [[#2.2 WebSocket `derby:odds_update` 페이로드]]
   - [[#2.3 서버 → 클라이언트 경주 결과·진행 계약 페이로드]]
3. [[#3. 논리 DB 스키마 · 정산 멱등성 · 잠금 제어]]
   - [[#3.1 `t_derby_bet_payout` 테이블 스키마]]
   - [[#3.2 정산 중복 지급 방지 및 비관적 잠금(Deadlock 방지)]]
4. [[#4. 예외 처리 · 타임아웃 · 환불 정책 (7종)]]
5. [[#5. 클라이언트 진행 데이터 · 멀티 단말 시드 재현 QA 체크리스트]]

---

## 0. 핵심 요약 · 주요 용어

1. **5단계 상태 머신**: `BettingOpen` ➔ `BettingClosed`(`30초 전`) ➔ `RaceResultComputed` ➔ `PayoutCommitted` ➔ `ResultPublished`. 예외 발생 시 `RACE CANCELED` 전이·전액 자동 환불.
2. **API 4종 & WS 2종**: 스케줄/배당 조회, 베팅 접수, `Claim` 수령, VIP 내부 환전(`Cashable → Points`), WebSocket `derby:odds_update`(`1초` 스로틀링, `odds_version` 역순 드롭) 및 `derby:race_start`(클라 진행 데이터 최소 계약).
3. **단방향 잠금 · 7대 예외 · QA 8종**: `User 자산 → Bet 기록` 단방향 비관적 잠금(`2초` 타임아웃 `409 Conflict`), 배팅 `5초` 타임아웃 자동 환불, `NO_WINNER` 원금 `100%` 환불, **1인 단독 베팅 승리 적중 예외(수수료 `0%` · `1.00x` 원금 배당)**, 멀티 단말 시드 재현 `QA-01~08` 기준 운영.

| 용어 | 정의 |
| :--- | :--- |
| **`idempotency_key`** | 중복 수령·재시도 시 이중 지급 방지용 고유 키 (`payout:{raceId}:{userId}:{betSlipId}`) |
| **`is_reference`** | `true`: 해당 승식 풀 `P=0` 표시 전용 초기 참고 배당(`0.98~1.24x`) / `false`: 실풀 기반 순수 파리뮤추얼 |
| **`is_final`** | `true`: `BettingClosed` 시점 동결 확정 배당(UI 배당 변경 잠금) |

---

## 1. 경주 및 정산 5단계 상태 머신 · 재시도 규칙

```mermaid
flowchart LR
    S1["1. BettingOpen<br>초기 참고(P=0) / 실시간 배당 갱신"] -->|"시작 30초 전"| S2["2. BettingClosed<br>신규 베팅 차단 · is_final=true 동결"]
    S2 -->|"주행 완료<br>(MID 1.5~2분 / LONG 4~5분)"| S3["3. RaceResultComputed<br>1~6위 확정 · NO_WINNER 판정"]
    S3 -->|"정산 적재"| S4["4. PayoutCommitted<br>t_derby_bet_payout · 멱등키 고정"]
    S4 -->|"공개 완료"| S5["5. ResultPublished<br>Result 탭 노출 · Claim 수령"]
    S1 -.->|"장애/중단"| C["RACE CANCELED<br>유효 마권 전액 자동 환불"]
    S2 -.->|"장애/중단"| C
```

| 상태 | 의미 | 서버 처리 및 재시도 멱등성 규칙 |
| :--- | :--- | :--- |
| **`BettingOpen`** | 배팅 접수 중 | 참가자·배당 정보 표시, 실시간 베팅 허용 |
| **`BettingClosed`** | 배팅 마감 | 시작 `30초 전` 베팅 차단, 참가자/라인/시드·배당 동결 |
| **`RaceResultComputed`** | 결과 계산 완료 | 경주 시간·순위 저장. 재시도 시 재연산 없이 정산만 재시도 |
| **`PayoutCommitted`** | 정산 완료 | 지급/환불 결과 저장(`PENDING`/`COMMITTED`/`FAILED_RETRYABLE`/`FAILED_LOCKED`). 재시도 시 공개만 재시도 |
| **`ResultPublished`** | 공개 완료 | 결과창·히스토리 조회 응답만 반환 |

---

## 2. REST API 4종 및 WebSocket 실시간 동기화

### 2.1 REST API 4종 규격

| 기능 | Method & Endpoint | 주요 요청(Request) 파라미터 | 주요 응답(Response) 필드 |
| :--- | :--- | :--- | :--- |
| **경주 스케줄·배당 조회** | `GET /api/v1/derby/schedule` | `date` (`YYYY-MM-DD`) | `races[]` (`race_id`, `start_time`, **`distance_type`** (`"MID"\|"LONG"`), **`target_duration_sec`**, `status`, `is_reference`, `chickens[]`, `odds_win[6]`, `odds_quinella[15]`, `pool_win`, `pool_quinella`) |
| **경주 베팅 접수** | `POST /api/v1/derby/bet` | `race_id`, `bet_type` (`WIN`\|`QUINELLA`), `targets[]`, `amount`, `currency_type` (VIP: `Points`) | `payout_tx_id`, `preview_odds`, `remaining_credit` |
| **경주 배당금 수령 (`Claim`)** | `POST /api/v1/derby/claim` | `payout_tx_ids[]` (단건 / `Claim All`) | `total_payout_amount`, `claimed_ids[]`, `updated_credit_balance` |
| **VIP 내부 환전** | `POST /api/v1/vip/wallet/exchange` | `amount_points`, `direction: "CASHABLE_TO_POINTS"` | `Cashable` `1:1` 차감 ➔ `Points` 즉시 가산 (역환전 거부) |

### 2.2 WebSocket `derby:odds_update` 페이로드

* **발송 규칙**: 베팅 접수 시 **최소 `1초` 스로틀링** 브로드캐스트 + `BettingClosed` 시 `is_final: true` 최종 `1회` 확정 발송.
* **역순 패킷 드롭**: 클라이언트는 `incoming.odds_version <= current.odds_version` 패킷 즉시 폐기 (`is_final == true` 수신 후 UI 배당 변경 잠금).

| 필드명 | 자료형 | 설명 |
| :--- | :--- | :--- |
| `race_id` | `string` | 경기 고유 ID (예: `"R-20261229-01"`) |
| `odds_version` | `integer` | 단조 증가 버전 번호 |
| `is_reference` | `boolean` | `true`: 풀 `P=0` 표시 전용 초기 배당(`0.98~1.24x`) / `false`: 실풀 기반 순수 파리뮤추얼 |
| `is_final` | `boolean` | `false`: 마감 전 실시간 변동 / `true`: 마감(`BettingClosed`) 확정 |
| `pool_win` / `pool_quinella` | `number` | 단승식 / 복승식 실제 누적 베팅 풀 합계 |
| `odds_win` | `(number \| null)[6]` | 1~6번 단승 배당률 (`P>0` 중 무베팅 `null` ➔ UI `"-"`) |
| `odds_quinella` | `Record<string, number \| null>` | `"1-2" ~ "5-6"` 15조합 복승 배당률 (`P>0` 중 무베팅 `null` ➔ UI `"-"`) |

### 2.3 서버 → 클라이언트 경주 결과·진행 계약 페이로드

* **전달 채널**: 경기 출발 시 WebSocket `derby:race_start` 브로드캐스트 + 중도 진입·재접속 조회용 `GET /api/v1/derby/races/{race_id}/result` 동일 JSON 스키마 사용.

| 필드명 | 자료형 | 설명 |
| :--- | :--- | :--- |
| `race_id` | `string` | 경기 고유 ID (예: `"R-20261229-01"`) |
| `distance_type` | `"MID" \| "LONG"` | 중거리(`1.5~2분`) / 장거리(`4~5분`) 거리 타입 |
| `target_duration_sec` | `number` | 목표 기준 경주 시간(`MID: 105`, `LONG: 270`) |
| `race_seed` | `string` | 서버 확정 결정론적 시드값 (클라 진행 데이터 재생성 시드) |
| `race_start_at_utc` | `string` | UTC ISO-8601 출발 기준 시각 |
| `race_start_epoch_ms` | `integer` | 출발 기준 Epoch 밀리초(`elapsed_ms` 산출용) |
| `weather_type` | `"CLEAR" \| "RAIN" \| "WIND" \| "HEAT"` | 환경 변수 타입 (VFX 및 물리 보정 기준) |
| `finish_meta` | `object` | `{ gap_12_ms: integer, is_photo_finish: boolean }` (`gap_12_ms ≤ 150` 시 `true`) |
| `results` | `array[6]` | `{ chicken_id, gate_no, rank, finish_time_ms, style_id, condition }` 6두 확정 결과 |

* **JSON 페이로드 예시**:

```json
{
  "race_id": "R-20261229-01",
  "distance_type": "MID",
  "target_duration_sec": 105,
  "race_seed": "seed-r-20261229-01-9f3a",
  "race_start_at_utc": "2026-12-29T00:00:00.000Z",
  "race_start_epoch_ms": 1798502400000,
  "weather_type": "RAIN",
  "finish_meta": {
    "gap_12_ms": 82,
    "is_photo_finish": true
  },
  "results": [
    { "chicken_id": "CHK-01", "gate_no": 1, "rank": 1, "finish_time_ms": 101240, "style_id": 1, "condition": "UP" },
    { "chicken_id": "CHK-05", "gate_no": 5, "rank": 2, "finish_time_ms": 101322, "style_id": 2, "condition": "NORMAL" }
  ]
}
```

* **클라이언트 결정론적 진행 생성 계약 (3대 규칙)**:
  1. **시드 PRNG 고정**: `sim_seed = SHA256(race_seed + ":client_sim")` 기반 플랫폼 독립 정수 PRNG(Mulberry32 / Xorshift32) 사용. VIP 전광판·태블릿·모바일 간 동일한 충돌·추월 장면 재현.
  2. **사전 시뮬레이션(Pre-bake) 및 도착 시각 잠금**: 고정 틱(`20ms`, `50Hz`)으로 오솔길 궤적·이슈 이벤트를 사전 계산한 뒤 잔여 구간 속도를 정규화해 결승선 통과 시각이 `finish_time_ms`와 `±0ms`(렌더 허용 `1프레임 16.7ms`) 일치하도록 고정.
  3. **중도 진입·백그라운드 복귀 스냅**: `elapsed_ms = server_now_ms - race_start_epoch_ms`로 Pre-bake 틱 배열에서 즉시 `O(1)` 위치 조회 (`elapsed_ms >= max(finish_time_ms)` 시 주행 생략 후 결과창 직행).

---

## 3. 논리 DB 스키마 · 정산 멱등성 · 잠금 제어

### 3.1 `t_derby_bet_payout` 테이블 스키마

| 컬럼명 | 자료형 | 제약 / 기본값 | 설명 |
| :--- | :--- | :--- | :--- |
| `payout_tx_id` | `VARCHAR(64)` | `PK` | 마권 및 정산 원장 고유 ID (`betSlipId` 겸용) |
| `race_id` | `VARCHAR(32)` | `INDEX` | 대상 경기 ID (`R-YYYYMMDD-NN`) |
| `user_id` | `BIGINT` | `INDEX` | 유저 ID (`(race_id, user_id, bet_type)` 복합 유니크로 승식별 1건 제한) |
| `bet_type` | `ENUM` | `'WIN' \| 'QUINELLA'` | 승식 구분 |
| `target_key` | `VARCHAR(16)` | `NOT NULL` | 단승 `"1"~"6"`, 복승 오름차순 `"1-2"~"5-6"` |
| `bet_amount` | `BIGINT / DECIMAL` | `NOT NULL` | 투입 베팅 금액 (VIP: `Points`) |
| `confirmed_odds` | `DECIMAL(6,2)` | `NULL` (마감 전) | 확정 배당률 (`NO_WINNER` 환불 및 1인 단독 적중 예외 시 `1.00`, 1인 단독 적중 시 수수료 `0%`) |
| `payout_amount` | `BIGINT / DECIMAL` | `DEFAULT 0` | `MaxPayout` 및 `Floor_1` 적용 후 최종 지급 가능액 |
| `claim_status` | `ENUM` | `'PENDING'\|'LOST'\|'UNCLAIMED'\|'PROCESSING'\|'CLAIMED'\|'EXPIRED'\|'REFUNDED'` | 수명주기 상태 |
| `idempotency_key` | `VARCHAR(128)` | `UNIQUE` | `payout:{raceId}:{userId}:{betSlipId}` |
| `expired_at` | `TIMESTAMP` | `NULL` | 경기 종료 + `30일` 자동 소멸 시각 |

### 3.2 정산 중복 지급 방지 및 비관적 잠금(Deadlock 방지)

* **정산 결과 해시 보존**: 정산 ID 중복 저장 불가, 지급 장부 중복 저장 불가, 확정 이후 결과 해시 변경 불가.
* **트랜잭션 격리**: `Read Committed` 수준 이상 유지, 배타적 쓰기 잠금(`Row Lock`) 선점.
* **잠금 순서 강제 (`Deadlock` 방지)**: **`User 자산 테이블 ➔ Bet 기록 테이블`** 단방향 순서 고정.
* **잠금 대기 타임아웃**: **`2초` 초과 시 자동 롤백 및 HTTP `409 Conflict`** 반환.
* **논리 시퀀스**: ① 독립 세션 개시 ➔ ② 유저 자산 잠금 ➔ ③ 베팅 정보 잠금 및 `CLAIMED` 여부 2차 검증 ➔ ④ 잔액 증액·상태 갱신 ➔ ⑤ 커밋.

---

## 4. 예외 처리 · 타임아웃 · 환불 정책 (7종)

| 번호 | 예외 상황 | 서버 감지 기준 | 처리 및 복구 규칙 | 유저 안내 / HTTP 코드 |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **베팅 API 타임아웃** | `POST /api/v1/derby/bet` 처리 `5초` 초과 | 미체결 마권 취소 및 선차감 금액 지갑 자동 환불 | `504` / 타임아웃 환불 안내 |
| **2** | **중복 수령·DB Lock 경합** | `Claim` Row Lock `2초` 경합 또는 중복 요청 | `Processing` 선점 외 후속 요청 롤백 및 중복 입금 방어 | `409 Conflict` (`"동시 정산 요청이 많아 일시 지연되었습니다."`) |
| **3** | **잔액 부족 · 한도 초과** | `balance < amount` 또는 한도/승식 중복 위반 | 차감 없이 요청 거부, 기존 슬롯 상태 보존 | `400 Bad Request` |
| **4** | **마감 이후 지연 베팅** | 서버 시각 `>= BettingClosed` (`30초 전` 이후) | 지연 도착 요청 거절, 풀 합산 제외 | `422 Unprocessable Entity` (`"베팅 마감"`) |
| **5** | **경기 중단 / 장애 취소** | 시뮬레이션·엔진 치명 오류 | `RACE CANCELED` 전환 및 유효 마권 전액 자동 환불(`REFUNDED`) | 공지 모달 + 전액 환불 영수증 |
| **6** | **적중자 0명 (`NO_WINNER`)** | 실제 풀 `P > 0`이나 우승 대상 베팅 합계 `0` | 해당 승식 유효 마권 전액 원금 `100%` 환불(`1.00x`, `REFUNDED`) | `"적중자 없음 — 원금 환불"` 안내 |
| **7** | **1인 단독 베팅 승리 적중 예외** | 해당 경기(또는 승식 풀) `COUNT(DISTINCT user_id) == 1` 상태에서 승리 적중 | 수수료(`10%`) 미차감, `confirmed_odds = 1.00`, 베팅 원금 `100%` 지급(`UNCLAIMED`, 하우스 손익 `0`) | `"단독 베팅 적중 — 수수료 0% 원금 배당(1.00x)"` |

---

## 5. 클라이언트 진행 데이터 · 멀티 단말 시드 재현 QA 체크리스트

| ID | 검증 영역 | 검증 절차 및 합격 기준 |
| :---: | :--- | :--- |
| **`QA-01`** | **도착 시각 절대값 일치** | `MID`/`LONG` 각 10경기 샘플 대상 `|클라 결승선 통과 시각 - finish_time_ms| ≤ 16.7ms`(1프레임 이내) 확인 |
| **`QA-02`** | **멀티 단말 시드 동기화** | 동일 `race_seed` 주입 시 VIP 전광판·태블릿·모바일 3단말의 5종 이슈 발생 시각 및 대상 선수 100% 일치 확인 |
| **`QA-03`** | **백그라운드 복귀 / 중도 진입 스냅** | 주행 중 앱 전환·재진입 시 `elapsed_ms` 기준 위치 오차 `≤ 100ms`, 종료 경기 진입 시 즉시 결과창 전환 확인 |
| **`QA-04`** | **피니시 카메라 · 리플레이 분기** | `gap_12_ms ≤ 150ms` 시 `R_FINISH_ORTHO_SIDE` + 포토 피니시 PIP + `0.25x 1.2s`, 초과 시 `0.5x 1.0s` 및 `[Skip]` 정상 동작 확인 |
| **`QA-05`** | **중·장거리 오디오 윈도우 · 쿨다운** | 보이스 최소 발화 간격(`MID 8~12s` / `LONG 15~20s`), 직전 `3회` 클립 미중복, `bgm_ingame_race.mp3` 심리스 루프·`W-5` 페이드아웃 확인 |
| **`QA-06`** | **돌발 이슈 쿨다운 준수** | 동일 선수 연속 충돌 `≥ 4.0s`, 전체 주요 이슈 `≥ 3.0s` 간격 유지 및 `SFX_DERBY_BUMP` 중첩 왜곡 없음 확인 |
| **`QA-07`** | **정산 · 예외 내성** | `NO_WINNER` 100% 원금 환불(`REFUNDED`), **1인 단독 베팅 적중 시 수수료 `0%` · `1.00x` 원금 배당(`UNCLAIMED`)**, `Claim` 경합 시 `409 Conflict` 중복 지급 방지, `BettingClosed` 이후 `422` 거절 확인 |
| **`QA-08`** | **WebGL · 모바일 성능 제약** | `Max 3,000 Tris`, `30 Bones`, `file://` 로컬 실행 호환 및 6두 혼전 중 `60fps` 유지 확인 |
