# 🏇 ROOSTER RUMBLE: Derby Race 08 - DB · API · 통신 · 예외 명세서

* **현재 문서 버전**: `v2.4.0`
* **최종 개정일**: 2026-12-29
* **문서 정체성**:
  - 적용 대상: Derby Race 5단계 상태 머신, REST API 4종, WebSocket `derby:odds_update`, 논리 DB 스키마(`t_derby_bet_payout`), 멱등성·잠금 제어 및 6대 예외 환불 명세서
  - 기준 정본: 백엔드 · 네트워크 · 보안 · QA 담당자 참조 정본
* **마스터 허브 및 연관 분리 문서**: [Derby Race MVP 구성안.md](Derby%20Race%20MVP%20구성안.md) · [03 베팅·배당·정산](Derby_Race_03_베팅_배당_정산_정의서.md) · [04 순위 산출](Derby_Race_04_순위_산출_정의서.md)
* **연동 마스터 CSV**: [10_exception_messages_master.csv](data/10_exception_messages_master.csv)

---

### ■ 문서 개정 이력 (Revision History)

| 버전 (Version) | 개정일 (Date) | 주요 개정 내역 및 상세 변경 사항 | 관련 절 바로가기 |
| :---: | :---: | :--- | :--- |
| **v2.3.0** | 2026-12-29 | **[MVP 8대 모듈 분리 개편]**<br>기존 `배당률 산출 정의` §7, `베팅 및 배당 정의` §4.2~§4.5, `순위 산출 정의` §2·§10, `Derby Race MVP 구성안` §6.4·§9.1 통합 분리 신설 | • (`versions/legacy_derby_v230/` 보관) |
| **v2.4.0** | 2026-12-29 | **[중거리·장거리 API 필드 및 클라 진행 데이터 분리 반영]**<br>`GET /api/v1/derby/schedule` 응답에 `distance_type` (`MID`/`LONG`), `target_duration_sec` 추가 및 상태 머신 주행 시간(`중거리 1.5~2분 / 장거리 4~5분`) 갱신 | • [[#2.1 REST API 4종 규격\|2.1절 API]] |

---

## 목차
0. [[#0. 핵심 요약 · 주요 용어]]
1. [[#1. 경주 및 정산 5단계 상태 머신 · 재시도 규칙]]
2. [[#2. REST API 4종 및 WebSocket 실시간 동기화]]
   - [[#2.1 REST API 4종 규격]]
   - [[#2.2 WebSocket `derby:odds_update` 페이로드]]
3. [[#3. 논리 DB 스키마 · 정산 멱등성 · 잠금 제어]]
   - [[#3.1 `t_derby_bet_payout` 테이블 스키마]]
   - [[#3.2 정산 중복 지급 방지 및 비관적 잠금(Deadlock 방지)]]
4. [[#4. 예외 처리 · 타임아웃 · 환불 정책 (6종)]]

---

## 0. 핵심 요약 · 주요 용어

1. **5단계 상태 머신**: `BettingOpen` ➔ `BettingClosed`(`30초 전`) ➔ `RaceResultComputed` ➔ `PayoutCommitted` ➔ `ResultPublished`. 예외 발생 시 `RACE CANCELED` 전이·전액 자동 환불.
2. **API 4종 & WS 1종**: 스케줄/배당 조회, 베팅 접수, `Claim` 수령, VIP 내부 환전(`Cashable → Points`), WebSocket `derby:odds_update`(`1초` 스로틀링, `odds_version` 역순 드롭).
3. **단방향 잠금 & 6대 예외**: `User 자산 → Bet 기록` 단방향 비관적 잠금(`2초` 타임아웃 `409 Conflict`), 배팅 `5초` 타임아웃 자동 환불, `NO_WINNER` 원금 `100%` 환불.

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
| `confirmed_odds` | `DECIMAL(6,2)` | `NULL` (마감 전) | 확정 배당률 (`NO_WINNER` 환불 시 `1.00`) |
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

## 4. 예외 처리 · 타임아웃 · 환불 정책 (6종)

| 번호 | 예외 상황 | 서버 감지 기준 | 처리 및 복구 규칙 | 유저 안내 / HTTP 코드 |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **베팅 API 타임아웃** | `POST /api/v1/derby/bet` 처리 `5초` 초과 | 미체결 마권 취소 및 선차감 금액 지갑 자동 환불 | `504` / 타임아웃 환불 안내 |
| **2** | **중복 수령·DB Lock 경합** | `Claim` Row Lock `2초` 경합 또는 중복 요청 | `Processing` 선점 외 후속 요청 롤백 및 중복 입금 방어 | `409 Conflict` (`"동시 정산 요청이 많아 일시 지연되었습니다."`) |
| **3** | **잔액 부족 · 한도 초과** | `balance < amount` 또는 한도/승식 중복 위반 | 차감 없이 요청 거부, 기존 슬롯 상태 보존 | `400 Bad Request` |
| **4** | **마감 이후 지연 베팅** | 서버 시각 `>= BettingClosed` (`30초 전` 이후) | 지연 도착 요청 거절, 풀 합산 제외 | `422 Unprocessable Entity` (`"베팅 마감"`) |
| **5** | **경기 중단 / 장애 취소** | 시뮬레이션·엔진 치명 오류 | `RACE CANCELED` 전환 및 유효 마권 전액 자동 환불(`REFUNDED`) | 공지 모달 + 전액 환불 영수증 |
| **6** | **적중자 0명 (`NO_WINNER`)** | 실제 풀 `P > 0`이나 우승 대상 베팅 합계 `0` | 해당 승식 유효 마권 전액 원금 `100%` 환불(`1.00x`, `REFUNDED`) | `"적중자 없음 — 원금 환불"` 안내 |
