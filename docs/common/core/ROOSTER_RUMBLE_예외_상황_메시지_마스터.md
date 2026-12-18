# ROOSTER RUMBLE 예외 상황 다국어 메시지 마스터 (v2.2.0)

> **문서 용도**: 공통(계정·네트워크·포인트) 및 3개 게임 모드(Derby Race · Rumble Pit · Rumble Farm) 클라이언트/서버 예외 상황 표준 출력 문구 단일 기준서 (`en` 기본 / `ko` 대응)
> **마스터 CSV 연동**: [10_exception_messages_master.csv](data/10_exception_messages_master.csv) (UTF-8, 총 35건)

---

## 1. 규약 및 네이밍 원칙

- **메시지 Key 명명 규칙**: `{LEVEL}_{MODE}_{REASON}` 대문자 스네이크 케이스 적용
  - `LEVEL`: 차단·오류·경고(`ERR_`), 상태 고지·안내(`INFO_`)
  - `MODE`: 공통(`COMMON_`), 경주(`RACE_`), 격투(`PIT_`), 농장(`FARM_`)
- **표기 언어 및 철자 기준**: 글로벌/VIP 라운지 서비스 기본 언어 **미국식 영어(`en`, 예: `Canceled`)** 통일, 옵션/i18n 전환 시 **한국어(`ko`)** 매핑
- **플레이스홀더 규약**: 동적 시간 변수 `{time}` 단일 포맷 사용 (예: `20분 뒤`, `00:20`, `12m 30s`)
- **UI 노출 유형 분류**:
  - `Modal` / `WarningModal` / `FullScreen`: 사용자 확인 또는 화면 이동이 필요한 차단형 예외
  - `Toast` / `RedToast` / `InlineTooltip`: 즉시 상태 인지용 비차단 알림
  - `Banner/Badge` / `EmptyState` / `ResultBanner`: 라이브 화면·리스트 상태 고정 표기

---

## 2. 영역별 현황 요약

| 구분 (`mode`) | 대상 영역 | 메시지 건수 | 대표 예외 |
|---|---|---:|---|
| `COMMON` | 계정 · 세션 · 네트워크 · 포인트 · 정산 | 10건 | 중복 로그인(P14), 409 정산 충돌, 포인트 부족(P9) |
| `RACE` | Derby Race (경주) | 8건 | `RACE CANCELED`(P15), 30초 전 마감(P5), 자정 공백(P1) |
| `PIT` | Rumble Pit (격투) | 8건 | `MATCH CANCELED`, 5초 전 락, 통신 타임아웃 환불 |
| `FARM` | Rumble Farm (농장) | 9건 | 병아리 성장 제한, 부화 슬롯 부족, 생애 교배 5회 소진 |
| **합계** | **전 모드 통합** | **35건** | **단일 i18n 키 체계 완성** |

---

## 3. 공통 (COMMON — 10건)

| Key ID | 분류 | UI 유형 | 발동 조건 | 영문 Title / Message | 한글 Title / Message | 후속 처리 |
|---|---|---|---|---|---|---|
| `ERR_COMMON_DUP_LOGIN` | 계정/세션 | `Modal` | 동일 계정 타 기기 로그인으로 기존 세션 강제 종료 시 | **Session Ended**<br>Your account was logged in from another device. If this wasn't you, please change your password immediately. | **접속이 종료되었습니다**<br>다른 기기에서 로그인되어 현재 접속이 종료되었습니다. 본인이 아니라면 비밀번호를 즉시 변경해 주세요. | 확인 클릭 시 로그인 화면 또는 포털로 이동 (planner-questions P14) |
| `ERR_COMMON_ACCOUNT_BANNED` | 계정/세션 | `FullScreen/Modal` | 운영 정책 위반 또는 관리자 제재로 계정 차단 시 | **Access Restricted**<br>Your account has been restricted. Please contact support for assistance. | **접속이 제한되었습니다**<br>계정 이용이 제한된 상태입니다. 고객센터에 문의해 주세요. | 게임 진입 차단 및 고객센터 안내 (planner-questions P14) |
| `ERR_COMMON_AUTH_PENDING` | 계정/세션 | `FullScreen/Modal` | 신규/전환 계정 서버 인증 승인 대기 상태 시 | **Verification Pending**<br>Your account is awaiting verification. Please try again shortly. | **계정 인증 대기 중**<br>계정 확인이 진행 중입니다. 잠시 후 다시 시도해 주세요. | 재시도 버튼 또는 포털 복귀 제공 (planner-questions P14) |
| `ERR_COMMON_SESSION_EXPIRED` | 계정/세션 | `Modal` | 인증 토큰(JWT/Session) 유효 시간 만료 시 | **Session Expired**<br>Please log in again to continue. | **세션이 만료되었습니다**<br>계속하려면 다시 로그인해 주세요. | 로그인 화면 리다이렉트 (공통 보안 규약) |
| `ERR_COMMON_NETWORK_TIMEOUT` | 네트워크 | `Modal/Toast` | 웹소켓/API 응답 5초 이상 무응답 또는 오프라인 감지 시 | **Connection Unstable**<br>Network connection lost. Please check your connection and try again. | **네트워크 불안정**<br>네트워크 연결이 불안정합니다. 연결 상태를 확인 후 다시 시도해 주세요. | UI 락 해제 후 재연결 시도 또는 로비 복귀 (Derby Race MVP §9.3 / Rumble Pit MVP §7.3) |
| `ERR_COMMON_SETTLE_CONFLICT` | 정산/통신 | `Modal` | DB 잠금 대기 2초 초과 및 409 Conflict 반환 시 | **Request Delayed**<br>Settlement is currently in progress. Please try again in a moment. | **요청 처리 지연**<br>동시 정산 요청으로 처리가 지연되었습니다. 잠시 후 다시 시도해 주세요. | 트랜잭션 롤백 완료 안내 및 재시도 유도 (Derby Race MVP §6.4 / Rumble Pit MVP §7.3) |
| `ERR_COMMON_MAINTENANCE` | 서버 | `FullScreen/Modal` | 정기 점검 또는 긴급 서버 점검(503) 상태 시 | **Server Maintenance**<br>Service is temporarily unavailable. Please try again later. | **서버 점검 중**<br>일시적으로 서비스를 이용할 수 없습니다. 잠시 후 다시 시도해 주세요. | 서비스 진입 차단 및 점검 공지 표시 (통합 MVP 운영 규약) |
| `ERR_COMMON_INSUFFICIENT_POINTS` | 포인트 | `Modal` | 보유 게임 Points < 베팅/훈련/가차 필요 금액 시 | **Insufficient Points**<br>Not enough Points. Convert Cashable to Points to continue. | **포인트가 부족합니다**<br>게임 포인트가 부족합니다. 상금 포인트를 전환한 뒤 이용해 주세요. | 상단 HUD Cashable->Points 내부 환전 모달 연결 (planner-questions P9 / 통합 MVP) |
| `ERR_COMMON_CONVERT_INVALID` | 포인트 | `Toast` | Cashable->Points 전환 시 최소 단위 미달 또는 한도 초과 시 | **Invalid Conversion Amount**<br>Please enter an amount within the allowed limit. | **전환 금액 오류**<br>허용된 최소 단위 및 한도 내에서 입력해 주세요. | 입력창 포커스 유지 및 허용 범위 표시 (planner-questions P9) |
| `ERR_COMMON_DUP_REQUEST` | UI/통신 | `Toast/Spinner` | 이전 API 처리 중 동일 버튼 중복 클릭/연타 시 | **Processing Request**<br>Your previous request is still being processed. | **요청 처리 중**<br>이전 요청을 처리 중입니다. 잠시만 기다려 주세요. | 중복 전송 차단 및 버튼 비활성화 유지 (Rumble Pit MVP §7.3) |

---

## 4. Derby Race (RACE — 8건)

| Key ID | 분류 | UI 유형 | 발동 조건 | 영문 Title / Message | 한글 Title / Message | 후속 처리 |
|---|---|---|---|---|---|---|
| `ERR_RACE_CANCELED` | 경기상태 | `Banner/Badge` | 출전표 오류(동일 닭 중복 등)로 경주 무효 처리 시 | **RACE CANCELED**<br>This race has been canceled. | **경기 취소**<br>이 경기는 취소되어 진행되지 않습니다. | 베팅 패널 차단 및 다음 예정 경기로 안내 (planner-questions P15) |
| `ERR_RACE_BET_CLOSED` | 베팅 | `Toast/Lock` | 경주 시작 30초 전 베팅 마감 구간 진입 시 | **Betting Closed**<br>Betting is closed. The race is about to start. | **베팅 마감**<br>베팅이 마감되었습니다. 곧 경기가 시작됩니다. | 베팅 패널 잠금 및 준비 연출 화면 진입 (planner-questions P5) |
| `ERR_RACE_BET_NOT_OPEN` | 베팅 | `Toast` | 로비 허용 범위(가까운 3경기) 외 미오픈 경기 선택 시 | **Betting Not Open Yet**<br>Betting for this race is not open yet. | **베팅 오픈 전**<br>아직 베팅이 열리지 않은 경기입니다. | 출전표 열람만 허용, 베팅 버튼 비활성화 (planner-questions P4) |
| `ERR_RACE_BET_LIMIT` | 베팅 | `InlineTooltip` | 단승/복승 베팅 입력 금액이 최소/최대 한도 벗어날 시 | **Invalid Bet Amount**<br>Bet amount must be within the min/max limit. | **베팅 금액 한도 오류**<br>최소·최대 베팅 한도 내에서 입력해 주세요. | 입력창 테두리 적색 강조 및 Confirm 차단 (planner-questions P7) |
| `INFO_RACE_ODDS_CHANGED` | 배당 | `Notice/Toast` | 실시간 배당률 갱신 또는 베팅 전 배당 변동 고지 시 | **Odds Updated**<br>Odds may change until betting closes. | **배당률 변동 안내**<br>베팅 마감 전까지 배당률이 변동될 수 있습니다. | 배당 보드 갱신 쿨타임/배지 표시 (planner-questions P8) |
| `INFO_RACE_NO_UPCOMING` | 스케줄 | `EmptyState` | 23:40 마지막 경기 종료 후 익일 스케줄 대기 공백 구간 시 | **No Upcoming Races**<br>Today's races have ended. Next race starts at {time}. | **예정된 경기가 없습니다**<br>오늘 경기가 종료되었습니다. 다음 경기는 {time}에 시작됩니다. | 다음 경기 시작 시각({time}) 표기 (planner-questions P1) |
| `INFO_RACE_ALREADY_FINISHED` | 복귀/상태 | `Toast` | 앱 백그라운드 복귀 시 경주가 이미 종료된 경우 | **Race Finished**<br>This race has already ended. Showing results. | **경기 종료**<br>경기가 이미 종료되어 결과 화면으로 이동합니다. | 주행 연출 스킵 후 결과 정산 화면 강제 전환 (Derby Race MVP §9.3) |
| `ERR_RACE_ALREADY_CLAIMED` | 정산 | `Toast` | 이미 수령 완료된 경기 당첨금 중복 수령 요청 시 | **Already Claimed**<br>This payout has already been claimed. | **이미 수령 완료**<br>이미 수령이 완료된 당첨금입니다. | 수령 상태 UI 동기화 갱신 (planner-questions P11) |

---

## 5. Rumble Pit (PIT — 8건)

| Key ID | 분류 | UI 유형 | 발동 조건 | 영문 Title / Message | 한글 Title / Message | 후속 처리 |
|---|---|---|---|---|---|---|
| `ERR_PIT_CANCELED` | 경기상태 | `Banner/Badge` | 매치업/대진 데이터 오류로 격투 경기 취소 처리 시 | **MATCH CANCELED**<br>This match has been canceled. | **경기 취소**<br>이 경기는 취소되어 진행되지 않습니다. | 베팅 차단 및 기 베팅금 환불 처리 (planner-questions P15 확장) |
| `ERR_PIT_PRE_BET_CLOSED` | 베팅 | `Toast/Lock` | 1라운드 시작 10초 전 프리매치 사전 베팅 마감 시 | **Pre-Match Betting Closed**<br>Pre-match betting is closed. Live betting opens next round. | **사전 베팅 마감**<br>사전 베팅이 마감되었습니다. 다음 라운드 라이브 베팅을 이용해 주세요. | 사전 베팅 패널 잠금 및 라운드 전환 대기 (Rumble Pit MVP §6.1) |
| `ERR_PIT_LIVE_BET_LOCKED` | 베팅 | `RedToast/Lock` | 라운드 종료 5초 전 라이브 베팅 잠금(is_locked==true) 시 | **Live Betting Locked**<br>Betting is locked for the final 5 seconds of the round. | **라이브 베팅 마감**<br>라운드 종료 5초 전으로 베팅이 잠겼습니다. | 베팅 패널 잠금 및 금액 미차감 유지 (Rumble Pit MVP §7.3) |
| `ERR_PIT_ROUND_DUP_BET` | 베팅 | `Toast` | 동일 라운드 내 이미 베팅 완료 상태에서 재베팅 시도 시 | **Bet Limit Reached**<br>You can only place one bet per round. | **라운드 중복 베팅 불가**<br>라운드당 1회만 베팅할 수 있습니다. | 해당 라운드 추가 베팅 버튼 비활성화 (Rumble Pit MVP §6.3) |
| `ERR_PIT_BET_TIMEOUT_REFUND` | 통신/환불 | `WarningModal` | 인플레이 베팅 트랜잭션 5초 타임아웃 또는 마감 후 도착 시 | **Bet Canceled & Refunded**<br>Connection timed out. Your bet was canceled and refunded. | **베팅 취소 및 환불**<br>통신 지연으로 베팅이 취소되었으며 금액이 자동 환불되었습니다. | 포인트 자동 환불 반영 및 잔액 HUD 갱신 (Rumble Pit MVP §6.1 / §7.3) |
| `ERR_PIT_ROOSTER_INJURED` | 출전제약 | `WarningModal` | 부상 상태(is_injured==true) 닭 아레나 출전 시도 시 | **Rooster Injured**<br>Injured roosters cannot enter. Heal at the Spa first. | **부상 선수 출전 불가**<br>부상 중인 선수는 출전할 수 없습니다. 스파 치료를 먼저 진행해 주세요. | 럼블팜 스파 케어 화면 이동 유도 버튼 제공 (Rumble Pit MVP §7.3) |
| `ERR_PIT_ENTRY_COOLDOWN` | 출전제약 | `Toast` | 직전 경기 참전 후 30분(1경기) 연속 참전 쿨다운 중 시도 시 | **Cooldown Active**<br>This rooster is resting. Available again in {time}. | **출전 대기 중**<br>연속 참전 제한으로 휴식 중입니다. ({time} 후 출전 가능) | 남은 대기 시간({time}) 카운트다운 표시 (Rumble Pit MVP §2.2) |
| `INFO_PIT_MATCH_DRAW` *(DEPRECATED: v2.2.0 무승부 폐지)* | 결과 | `ResultBanner` | 시간 종료 후 무승부 예외 판정 규칙 충족 시 | **MATCH DRAW**<br>Time expired. Result decided by draw rules. | **무승부**<br>경기 시간이 종료되어 무승부 규칙에 따라 판정되었습니다. | 무승부 정산 결과 및 배당 반환 내역 표시 (Rumble Pit MVP §3.3) |

---

## 6. Rumble Farm (FARM — 9건)

| Key ID | 분류 | UI 유형 | 발동 조건 | 영문 Title / Message | 한글 Title / Message | 후속 처리 |
|---|---|---|---|---|---|---|
| `ERR_FARM_CHICK_LOCKED` | 육성제약 | `Toast/Lock` | 미성체 병아리(stage==chick)로 경기·훈련·교배·케어 시도 시 | **Chick Still Growing**<br>Raise this chick to an adult before racing, training, breeding, or care. | **병아리 성장 필요**<br>성체로 성장하기 전에는 경기·훈련·교배·케어를 이용할 수 없습니다. | 성장 버튼(Grow to Adult) 하이라이트 유도 (Rumble Farm VIP 프로토타입) |
| `ERR_FARM_INCUBATOR_FULL` | 부화 | `Modal` | 부화 슬롯 전부 점유 상태에서 신규 알 가차/부화 등록 시도 시 | **Incubator Full**<br>All slots are full. Hatch an egg or expand slots first. | **부화 슬롯 부족**<br>인큐베이터 슬롯이 가득 찼습니다. 부화를 완료하거나 슬롯을 확장해 주세요. | 부화장 탭 이동 또는 슬롯 해금 안내 (Rumble Farm MVP §9.2) |
| `ERR_FARM_ROOSTER_INJURED` | 부상제약 | `WarningModal` | 부상 상태 닭으로 훈련 또는 경기 출전 시도 시 | **Rooster Injured**<br>Cannot proceed while injured. Visit the Spa to recover. | **부상 상태 진행 불가**<br>부상 상태에서는 진행할 수 없습니다. 스파에서 먼저 회복해 주세요. | 케어(Care) 스파 치료 바로가기 제공 (Rumble Farm MVP §9.2) |
| `ERR_FARM_FATIGUE_MAX` | 피로도 | `Toast` | 피로도 100% 도달 상태에서 훈련 또는 교배 실행 시도 시 | **Too Fatigued**<br>Fatigue is maxed out. Let your rooster rest or recover first. | **피로도 한계**<br>피로도가 가득 찼습니다. 휴식 또는 회복 후 다시 시도해 주세요. | 사료/스파/자연휴식 회복 탭 안내 (Rumble Farm MVP §6) |
| `ERR_FARM_BREED_LIMIT` | 교배제약 | `WarningModal` | 생애 교배 횟수 5회 소진 개체로 교배 시도 시 | **Breeding Limit Reached**<br>This rooster has reached its lifetime limit of 5 breedings. | **교배 한도 소진**<br>생애 교배 한도(5회)를 모두 소진한 은퇴 종계입니다. (경기 출전 가능) | 은퇴 종계 배지 표시 및 다른 개체 선택 유도 (Rumble Farm MVP §9.2) |
| `ERR_FARM_BREED_INVALID_PAIR` | 교배제약 | `Toast` | 교배 시 동일 개체 중복 선택 또는 부모 2마리 미지정 시 | **Invalid Breeding Pair**<br>Please select two different adult roosters. | **교배 대상 오류**<br>서로 다른 성체 닭 2마리를 선택해 주세요. | 다른 성체 닭 선택 유도 (Rumble Farm VIP 프로토타입) |
| `ERR_FARM_FREE_FEED_LIMIT` | 케어 | `Toast` | VIP 일일 무료 사료 급여 횟수(일 3회) 모두 소진 시 | **Daily Limit Reached**<br>Today's free feedings are used up. Resets tomorrow. | **일일 무료 횟수 소진**<br>오늘의 무료 사료 급여 횟수를 모두 사용했습니다. | 유료 스파 또는 자연 휴식 대체 안내 (Rumble Farm MVP §6.2) |
| `ERR_FARM_ALREADY_BUSY` | 작업중복 | `Toast` | 훈련·부화 등 타 활동 진행 중 중복 명령 입력 시 | **Already In Progress**<br>This rooster is already busy with another activity. | **진행 중인 작업 있음**<br>이미 다른 훈련 또는 작업이 진행 중입니다. | 진행 완료 대기 또는 완료 카드 포커스 (Rumble Farm VIP 프로토타입) |
| `INFO_FARM_OFFLINE_SYNCED` | 동기화 | `Toast` | 네트워크 단절 중 완료된 로컬 타이머 건 서버 재접속 멱등 동기화 시 | **Progress Synced**<br>Completed training and hatching results have been synced. | **진행 내역 동기화 완료**<br>연결이 끊긴 사이 완료된 훈련·부화 결과를 반영했습니다. | 성장/훈련 결과 UI 즉시 최신화 (Rumble Farm MVP §9.2) |

---

## 7. 개발 파트 연동 가이드

- **CSV 직접 임포트**: `data/10_exception_messages_master.csv` 파일의 `id`, `title_en`, `message_en`, `title_ko`, `message_ko` 열을 클라이언트 i18n JSON 번들 또는 서버 에러 코드 매핑 테이블로 자동 변환
- **HTML 뷰어 내보내기**: 웹보드 주요 이슈(필독)에 등록된 [ROOSTER_RUMBLE_예외_상황_메시지_마스터.html](ROOSTER_RUMBLE_예외_상황_메시지_마스터.html)에서 `JSON 내보내기` 또는 `CSV 내보내기` 원클릭 추출 지원
- **플레이스홀더 치환 예시**: `template.replace('{time}', formattedTime)`

---

## 문서 개정 이력 (Revision History)

| 버전 (Version) | 개정일 (Date) | 주요 변경 내용 | 비고 |
|---|---|---|---|
| **v2.0.0** | 2026-12-15 | 공통(P14·P9·409) 및 3개 모드(Derby Race P1·P4·P5·P7·P8·P15 / Rumble Pit / Rumble Farm) 예외 메시지 35종 마스터 최초 제정 및 CSV(`10_exception_messages_master.csv`) 연동 | 최초 통합 마스터 |
