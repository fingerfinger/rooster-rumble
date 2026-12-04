# 🐓 ROOSTER RUMBLE: 통합 MVP 마스터 데이터 테이블 명세서

* **현재 문서 버전**: `v1.0.0`
* **마지막 개정일**: 2026-12-04
* **문서 정체성**: 통합 MVP 경주 72회·격투 48회 일일 스케줄, 30두 선수(1차·2차 스탯) 및 알 가차 65종 마스터 데이터 명세서 *(시스템 직결 영문 전용 CSV 6종 단일 진실 원천 동기화본)*

### ■ 문서 개정 이력 (Revision History)

| 버전 (Version) | 개정일 (Date) | 주요 개정 내역 및 변경 사항 |
| :---: | :---: | :--- |
| **v0.0.1** | 2026-08-11 | 3개 모드 전용 30두 선수 마스터 데이터 세트 구성 |
| **v0.1.0** | 2026-08-11 | 경주 72회 타임 스케줄(1) 및 격투 48회 대진표(2) 마스터 데이터 신규 구축 |
| **v0.2.0** | 2026-08-13 | 3.3 격투 스탯 9개 열 어긋남 교정, 알 가차 65종 마스터 데이터 신규 수록 및 헤더 병기 |
| **v0.5.4** | 2026-08-27 | 기획서 v0.5.4 산출 공식 및 주행 스타일 Bias 반영, 3.2 경주 2차 스탯 재연산 |
| **v1.0.0** | 2026-12-04 | **[시스템 직결 영문 CSV 6종 동기화 및 다운로드 연결]** 1) `data/01~06.csv` 전 파일 한글 완전 제거 및 영문 `snake_case` 정규 스키마 변환, 2) 경주 72경기 로스터(`01 CSV`) 36건 불일치·3.2 중복 깨진 표 삭제·4.1 알 65종 VIP 단일 포인트(`Points`) 및 개별 유효 확률(%) 정합화, 3) 통합 다운로드 테이블 및 섹션별 원클릭 CSV 다운로드 링크 추가 |

---

## 📦 시스템 적용용 영문 전용 마스터 CSV 6종 다운로드

> **시스템 적용 가이드**: 아래 CSV 6종은 서버/클라이언트 DB 임포트용으로 **한글 0자·UTF-8(No BOM)·영문 `snake_case` 헤더 및 코드값**으로만 구성했습니다. 기획 수치(`30두 스탯`, `72/48경기`, `65종 알`)는 기존 확정 마스터 데이터와 100% 동일합니다.

| No | 파일명 | 대상 섹션 | 레코드 수 | 핵심 영문 스키마 (`Header`) | CSV 다운로드 |
| :-: | :--- | :---: | :-: | :--- | :---: |
| 01 | `01_derby_race_daily_schedule_72.csv` | [1. 경주 72회](#1-경주-모드-하루치72회-경주-24시간-전체-타임-스케줄-명세표) | 72행 | `match_id, start_time, league, runner_nos, runner_ids, stat_diff, ovr_min, ovr_max, note` | <a href="data/01_derby_race_daily_schedule_72.csv" download="01_derby_race_daily_schedule_72.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 01 CSV 다운로드</a> |
| 02 | `02_rumble_pit_daily_matches_48.csv` | [2. 격투 48회](#2-격투-모드-하루치48회-격투-24시간-전체-대진표-명세표) | 48행 | `match_id, start_time, corner_a_no..style, corner_b_no..style, stat_diff, corner_a_total, corner_b_total, note` | <a href="data/02_rumble_pit_daily_matches_48.csv" download="02_rumble_pit_daily_matches_48.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 02 CSV 다운로드</a> |
| 03 | `03_roosters_base_stats_1st.csv` | [3.1 기본 1차 스탯](#31-육성-모드-선수-기본-능력치-1차-스탯-데이터-세트) | 30행 | `rooster_no, rooster_id, rooster_name, race_style, fight_style, str, dex, vit, men, lck, pot, base_stat_total` | <a href="data/03_roosters_base_stats_1st.csv" download="03_roosters_base_stats_1st.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 03 CSV 다운로드</a> |
| 04 | `04_roosters_derby_stats_2nd.csv` | [3.2 경주 2차 스탯](#32-경주-모드-선수-경주-능력치-derby-race-스탯-데이터-세트) | 30행 | `rooster_no, rooster_id, rooster_name, race_style, overall, speed, start, stamina, focus, temper, guts` | <a href="data/04_roosters_derby_stats_2nd.csv" download="04_roosters_derby_stats_2nd.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 04 CSV 다운로드</a> |
| 05 | `05_roosters_pit_stats_2nd.csv` | [3.3 격투 2차 스탯](#33-격투-모드-선수-격투-능력치-rumble-pit-스탯-데이터-세트) | 30행 | `rooster_no, rooster_id, rooster_name, fight_style, pow, def, max_hp, rec, tec, grt` | <a href="data/05_roosters_pit_stats_2nd.csv" download="05_roosters_pit_stats_2nd.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 05 CSV 다운로드</a> |
| 06 | `06_egg_gacha_master_list_65.csv` | [4.1 알 가차 65종](#41-알-뽑기-65종-전체-마스터-데이터-세트) | 65행 | `egg_id, egg_name, tier, tier_code, mobile_price_gem, mobile_price_gold, vip_available, vip_gacha_points, vip_direct_points, pot_min, pot_max, hatch_sec, tier_weight_pct, effective_prob_pct, pool_type, note` | <a href="data/06_egg_gacha_master_list_65.csv" download="06_egg_gacha_master_list_65.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 06 CSV 다운로드</a> |

### ■ 시스템 영문 코드 매핑 기준표 (System Enum Reference)

| 분류 | 한글 표기 | 시스템 CSV 영문 코드 (`Enum`) |
| :---: | :--- | :--- |
| `race_style` | 도주 / 선행 / 선입 / 추입 / 자재 / 변칙 | `FrontRunner` / `Stalker` / `MidPack` / `Closer` / `Versatile` / `Wildcard` |
| `fight_style` | 아웃파이터 / 브롤러 / 인파이터 / 밸런서 / 테크니션 | `Outfighter` / `Brawler` / `Infighter` / `Balanced` / `Technician` |
| `league` | 루키 / 브론즈 / 실버 / 골드 / 다이아몬드 / 챔피언십 | `Rookie` / `Bronze` / `Silver` / `Gold` / `Diamond` / `Championship` |
| `tier_code` | 무료 일반 / 유료 1단계 / 유료 2단계 / 유료 3단계 | `NAT` (`FREE_3_STAMPS`) / `PAID_T1` / `PAID_T2` / `PAID_T3` (`PAID_GACHA_10PITY`) |

---

## 목차
1. [[#1. [경주 모드] 하루치(72회) 경주 24시간 전체 타임 스케줄 명세표]]
2. [[#2. [격투 모드] 하루치(48회) 격투 24시간 전체 대진표 명세표]]
3. [[#3. [선수 마스터 데이터] 3개 모드 전용 30두 선수 데이터 세트]]
   - [[#3.1 [육성 모드] 선수 기본 능력치 (1차 스탯) 데이터 세트]]
   - [[#3.2 [경주 모드] 선수 경주 능력치 (Derby Race 스탯) 데이터 세트]]
   - [[#3.3 [격투 모드] 선수 격투 능력치 (Rumble Pit 스탯) 데이터 세트]]
4. [[#4. [알 가차 모드] 획득 가능 알 65종 마스터 데이터 명세표]]

---

## 1. [경주 모드] 하루치(72회) 경주 24시간 전체 타임 스케줄 명세표

> 📥 **CSV 다운로드 (영문 전용 · 72행)**: <a href="data/01_derby_race_daily_schedule_72.csv" download="01_derby_race_daily_schedule_72.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 01_derby_race_daily_schedule_72.csv 다운로드</a>

| 경기 번호 (`match_id`) | 시작 시간 (`start_time`) | 리그 등급 (`league`) | 출전 번호 (`runner_nos`) | 출전 선수 Slug ID (`runner_ids`) | 스탯 차이 (`stat_diff`, `ovr_min~ovr_max`) | 비고 (`note`) |
| :---: | :---: | :---: | :--- | :--- | :---: | :--- |
| `R-20260905-01` | 00:00 | `Rookie` | 1, 6, 11, 16, 21, 26 | `blazing-wing, night-hawk, red-bullet, iron-cluck, sunny-cluck, mad-rooster` | 20 (325~345) | Daily opening race |
| `R-20260905-02` | 00:20 | `Bronze` | 3, 8, 13, 18, 24, 28 | `rapid-road, silent-killer, aero-dash, endurance, stability, russian-roulette` | 39 (307~346) | Regular 20-min live race |
| `R-20260905-03` | 00:40 | `Silver` | 3, 8, 13, 18, 23, 28 | `rapid-road, silent-killer, aero-dash, endurance, blue-ribbon, russian-roulette` | 39 (307~346) | Regular 20-min live race |
| `R-20260905-04` | 01:00 | `Gold` | 5, 10, 15, 20, 26, 30 | `feather-dash, last-spurter, sprint-master, marathoner, mad-rooster, dust-spur` | 29 (320~349) | Regular 20-min live race |
| `R-20260905-05` | 01:20 | `Diamond` | 5, 10, 15, 20, 25, 30 | `feather-dash, last-spurter, sprint-master, marathoner, perfect-balance, dust-spur` | 29 (320~349) | Regular 20-min live race |
| `R-20260905-06` | 01:40 | `Championship` | 2, 7, 12, 17, 23, 27 | `thunder-strike, shadow-feather, speedy-phoenix, goliath, blue-ribbon, wild-card` | 36 (313~349) | Regular 20-min live race |
| `R-20260905-07` | 02:00 | `Rookie` | 2, 7, 12, 17, 22, 27 | `thunder-strike, shadow-feather, speedy-phoenix, goliath, even-keel, wild-card` | 36 (313~349) | Regular 20-min live race |
| `R-20260905-08` | 02:20 | `Bronze` | 4, 9, 14, 19, 25, 29 | `wind-runner, iron-heel, golden-crest, stone-wall, perfect-balance, chaos` | 30 (315~345) | Regular 20-min live race |
| `R-20260905-09` | 02:40 | `Silver` | 4, 9, 14, 19, 24, 29 | `wind-runner, iron-heel, golden-crest, stone-wall, stability, chaos` | 30 (315~345) | Regular 20-min live race |
| `R-20260905-10` | 03:00 | `Gold` | 1, 6, 11, 16, 22, 26 | `blazing-wing, night-hawk, red-bullet, iron-cluck, even-keel, mad-rooster` | 20 (325~345) | Regular 20-min live race |
| `R-20260905-11` | 03:20 | `Diamond` | 1, 6, 11, 16, 21, 26 | `blazing-wing, night-hawk, red-bullet, iron-cluck, sunny-cluck, mad-rooster` | 20 (325~345) | Regular 20-min live race |
| `R-20260905-12` | 03:40 | `Championship` | 3, 8, 13, 18, 24, 28 | `rapid-road, silent-killer, aero-dash, endurance, stability, russian-roulette` | 39 (307~346) | Regular 20-min live race |
| `R-20260905-13` | 04:00 | `Rookie` | 3, 8, 13, 18, 23, 28 | `rapid-road, silent-killer, aero-dash, endurance, blue-ribbon, russian-roulette` | 39 (307~346) | Regular 20-min live race |
| `R-20260905-14` | 04:20 | `Bronze` | 5, 10, 15, 20, 26, 30 | `feather-dash, last-spurter, sprint-master, marathoner, mad-rooster, dust-spur` | 29 (320~349) | Regular 20-min live race |
| `R-20260905-15` | 04:40 | `Silver` | 5, 10, 15, 20, 25, 30 | `feather-dash, last-spurter, sprint-master, marathoner, perfect-balance, dust-spur` | 29 (320~349) | Regular 20-min live race |
| `R-20260905-16` | 05:00 | `Gold` | 2, 7, 12, 17, 23, 27 | `thunder-strike, shadow-feather, speedy-phoenix, goliath, blue-ribbon, wild-card` | 36 (313~349) | Regular 20-min live race |
| `R-20260905-17` | 05:20 | `Diamond` | 2, 7, 12, 17, 22, 27 | `thunder-strike, shadow-feather, speedy-phoenix, goliath, even-keel, wild-card` | 36 (313~349) | Regular 20-min live race |
| `R-20260905-18` | 05:40 | `Championship` | 4, 9, 14, 19, 25, 29 | `wind-runner, iron-heel, golden-crest, stone-wall, perfect-balance, chaos` | 30 (315~345) | Regular 20-min live race |
| `R-20260905-19` | 06:00 | `Rookie` | 4, 9, 14, 19, 24, 29 | `wind-runner, iron-heel, golden-crest, stone-wall, stability, chaos` | 30 (315~345) | Regular 20-min live race |
| `R-20260905-20` | 06:20 | `Bronze` | 1, 6, 11, 16, 22, 26 | `blazing-wing, night-hawk, red-bullet, iron-cluck, even-keel, mad-rooster` | 20 (325~345) | Regular 20-min live race |
| `R-20260905-21` | 06:40 | `Silver` | 1, 6, 11, 16, 21, 26 | `blazing-wing, night-hawk, red-bullet, iron-cluck, sunny-cluck, mad-rooster` | 20 (325~345) | Regular 20-min live race |
| `R-20260905-22` | 07:00 | `Gold` | 3, 8, 13, 18, 24, 28 | `rapid-road, silent-killer, aero-dash, endurance, stability, russian-roulette` | 39 (307~346) | Regular 20-min live race |
| `R-20260905-23` | 07:20 | `Diamond` | 3, 8, 13, 18, 23, 28 | `rapid-road, silent-killer, aero-dash, endurance, blue-ribbon, russian-roulette` | 39 (307~346) | Regular 20-min live race |
| `R-20260905-24` | 07:40 | `Championship` | 5, 10, 15, 20, 26, 30 | `feather-dash, last-spurter, sprint-master, marathoner, mad-rooster, dust-spur` | 29 (320~349) | Regular 20-min live race |
| `R-20260905-25` | 08:00 | `Rookie` | 5, 10, 15, 20, 25, 30 | `feather-dash, last-spurter, sprint-master, marathoner, perfect-balance, dust-spur` | 29 (320~349) | Regular 20-min live race |
| `R-20260905-26` | 08:20 | `Bronze` | 2, 7, 12, 17, 23, 27 | `thunder-strike, shadow-feather, speedy-phoenix, goliath, blue-ribbon, wild-card` | 36 (313~349) | Regular 20-min live race |
| `R-20260905-27` | 08:40 | `Silver` | 2, 7, 12, 17, 22, 27 | `thunder-strike, shadow-feather, speedy-phoenix, goliath, even-keel, wild-card` | 36 (313~349) | Regular 20-min live race |
| `R-20260905-28` | 09:00 | `Gold` | 4, 9, 14, 19, 25, 29 | `wind-runner, iron-heel, golden-crest, stone-wall, perfect-balance, chaos` | 30 (315~345) | Regular 20-min live race |
| `R-20260905-29` | 09:20 | `Diamond` | 4, 9, 14, 19, 24, 29 | `wind-runner, iron-heel, golden-crest, stone-wall, stability, chaos` | 30 (315~345) | Regular 20-min live race |
| `R-20260905-30` | 09:40 | `Championship` | 1, 6, 11, 16, 22, 26 | `blazing-wing, night-hawk, red-bullet, iron-cluck, even-keel, mad-rooster` | 20 (325~345) | Regular 20-min live race |
| `R-20260905-31` | 10:00 | `Rookie` | 1, 6, 11, 16, 21, 26 | `blazing-wing, night-hawk, red-bullet, iron-cluck, sunny-cluck, mad-rooster` | 20 (325~345) | Regular 20-min live race |
| `R-20260905-32` | 10:20 | `Bronze` | 3, 8, 13, 18, 24, 28 | `rapid-road, silent-killer, aero-dash, endurance, stability, russian-roulette` | 39 (307~346) | Regular 20-min live race |
| `R-20260905-33` | 10:40 | `Silver` | 3, 8, 13, 18, 23, 28 | `rapid-road, silent-killer, aero-dash, endurance, blue-ribbon, russian-roulette` | 39 (307~346) | Regular 20-min live race |
| `R-20260905-34` | 11:00 | `Gold` | 5, 10, 15, 20, 26, 30 | `feather-dash, last-spurter, sprint-master, marathoner, mad-rooster, dust-spur` | 29 (320~349) | Regular 20-min live race |
| `R-20260905-35` | 11:20 | `Diamond` | 5, 10, 15, 20, 25, 30 | `feather-dash, last-spurter, sprint-master, marathoner, perfect-balance, dust-spur` | 29 (320~349) | Regular 20-min live race |
| `R-20260905-36` | 11:40 | `Championship` | 2, 7, 12, 17, 23, 27 | `thunder-strike, shadow-feather, speedy-phoenix, goliath, blue-ribbon, wild-card` | 36 (313~349) | Regular 20-min live race |
| `R-20260905-37` | 12:00 | `Rookie` | 2, 7, 12, 17, 22, 27 | `thunder-strike, shadow-feather, speedy-phoenix, goliath, even-keel, wild-card` | 36 (313~349) | Regular 20-min live race |
| `R-20260905-38` | 12:20 | `Bronze` | 4, 9, 14, 19, 25, 29 | `wind-runner, iron-heel, golden-crest, stone-wall, perfect-balance, chaos` | 30 (315~345) | Regular 20-min live race |
| `R-20260905-39` | 12:40 | `Silver` | 4, 9, 14, 19, 24, 29 | `wind-runner, iron-heel, golden-crest, stone-wall, stability, chaos` | 30 (315~345) | Regular 20-min live race |
| `R-20260905-40` | 13:00 | `Gold` | 1, 6, 11, 16, 22, 26 | `blazing-wing, night-hawk, red-bullet, iron-cluck, even-keel, mad-rooster` | 20 (325~345) | Regular 20-min live race |
| `R-20260905-41` | 13:20 | `Diamond` | 1, 6, 11, 16, 21, 26 | `blazing-wing, night-hawk, red-bullet, iron-cluck, sunny-cluck, mad-rooster` | 20 (325~345) | Regular 20-min live race |
| `R-20260905-42` | 13:40 | `Championship` | 3, 8, 13, 18, 24, 28 | `rapid-road, silent-killer, aero-dash, endurance, stability, russian-roulette` | 39 (307~346) | Regular 20-min live race |
| `R-20260905-43` | 14:00 | `Rookie` | 3, 8, 13, 18, 23, 28 | `rapid-road, silent-killer, aero-dash, endurance, blue-ribbon, russian-roulette` | 39 (307~346) | Regular 20-min live race |
| `R-20260905-44` | 14:20 | `Bronze` | 5, 10, 15, 20, 26, 30 | `feather-dash, last-spurter, sprint-master, marathoner, mad-rooster, dust-spur` | 29 (320~349) | Regular 20-min live race |
| `R-20260905-45` | 14:40 | `Silver` | 5, 10, 15, 20, 25, 30 | `feather-dash, last-spurter, sprint-master, marathoner, perfect-balance, dust-spur` | 29 (320~349) | Regular 20-min live race |
| `R-20260905-46` | 15:00 | `Gold` | 2, 7, 12, 17, 23, 27 | `thunder-strike, shadow-feather, speedy-phoenix, goliath, blue-ribbon, wild-card` | 36 (313~349) | Regular 20-min live race |
| `R-20260905-47` | 15:20 | `Diamond` | 2, 7, 12, 17, 22, 27 | `thunder-strike, shadow-feather, speedy-phoenix, goliath, even-keel, wild-card` | 36 (313~349) | Regular 20-min live race |
| `R-20260905-48` | 15:40 | `Championship` | 4, 9, 14, 19, 25, 29 | `wind-runner, iron-heel, golden-crest, stone-wall, perfect-balance, chaos` | 30 (315~345) | Regular 20-min live race |
| `R-20260905-49` | 16:00 | `Rookie` | 4, 9, 14, 19, 24, 29 | `wind-runner, iron-heel, golden-crest, stone-wall, stability, chaos` | 30 (315~345) | Regular 20-min live race |
| `R-20260905-50` | 16:20 | `Bronze` | 1, 6, 11, 16, 22, 26 | `blazing-wing, night-hawk, red-bullet, iron-cluck, even-keel, mad-rooster` | 20 (325~345) | Regular 20-min live race |
| `R-20260905-51` | 16:40 | `Silver` | 1, 6, 11, 16, 21, 26 | `blazing-wing, night-hawk, red-bullet, iron-cluck, sunny-cluck, mad-rooster` | 20 (325~345) | Regular 20-min live race |
| `R-20260905-52` | 17:00 | `Gold` | 3, 8, 13, 18, 24, 28 | `rapid-road, silent-killer, aero-dash, endurance, stability, russian-roulette` | 39 (307~346) | Regular 20-min live race |
| `R-20260905-53` | 17:20 | `Diamond` | 3, 8, 13, 18, 23, 28 | `rapid-road, silent-killer, aero-dash, endurance, blue-ribbon, russian-roulette` | 39 (307~346) | Regular 20-min live race |
| `R-20260905-54` | 17:40 | `Championship` | 5, 10, 15, 20, 26, 30 | `feather-dash, last-spurter, sprint-master, marathoner, mad-rooster, dust-spur` | 29 (320~349) | Regular 20-min live race |
| `R-20260905-55` | 18:00 | `Rookie` | 5, 10, 15, 20, 25, 30 | `feather-dash, last-spurter, sprint-master, marathoner, perfect-balance, dust-spur` | 29 (320~349) | Regular 20-min live race |
| `R-20260905-56` | 18:20 | `Bronze` | 2, 7, 12, 17, 23, 27 | `thunder-strike, shadow-feather, speedy-phoenix, goliath, blue-ribbon, wild-card` | 36 (313~349) | Regular 20-min live race |
| `R-20260905-57` | 18:40 | `Silver` | 2, 7, 12, 17, 22, 27 | `thunder-strike, shadow-feather, speedy-phoenix, goliath, even-keel, wild-card` | 36 (313~349) | Regular 20-min live race |
| `R-20260905-58` | 19:00 | `Gold` | 4, 9, 14, 19, 25, 29 | `wind-runner, iron-heel, golden-crest, stone-wall, perfect-balance, chaos` | 30 (315~345) | Regular 20-min live race |
| `R-20260905-59` | 19:20 | `Diamond` | 4, 9, 14, 19, 24, 29 | `wind-runner, iron-heel, golden-crest, stone-wall, stability, chaos` | 30 (315~345) | Regular 20-min live race |
| `R-20260905-60` | 19:40 | `Championship` | 1, 6, 11, 16, 22, 26 | `blazing-wing, night-hawk, red-bullet, iron-cluck, even-keel, mad-rooster` | 20 (325~345) | Regular 20-min live race |
| `R-20260905-61` | 20:00 | `Rookie` | 1, 6, 11, 16, 21, 26 | `blazing-wing, night-hawk, red-bullet, iron-cluck, sunny-cluck, mad-rooster` | 20 (325~345) | Regular 20-min live race |
| `R-20260905-62` | 20:20 | `Bronze` | 3, 8, 13, 18, 24, 28 | `rapid-road, silent-killer, aero-dash, endurance, stability, russian-roulette` | 39 (307~346) | Regular 20-min live race |
| `R-20260905-63` | 20:40 | `Silver` | 3, 8, 13, 18, 23, 28 | `rapid-road, silent-killer, aero-dash, endurance, blue-ribbon, russian-roulette` | 39 (307~346) | Regular 20-min live race |
| `R-20260905-64` | 21:00 | `Gold` | 5, 10, 15, 20, 26, 30 | `feather-dash, last-spurter, sprint-master, marathoner, mad-rooster, dust-spur` | 29 (320~349) | Regular 20-min live race |
| `R-20260905-65` | 21:20 | `Diamond` | 5, 10, 15, 20, 25, 30 | `feather-dash, last-spurter, sprint-master, marathoner, perfect-balance, dust-spur` | 29 (320~349) | Regular 20-min live race |
| `R-20260905-66` | 21:40 | `Championship` | 2, 7, 12, 17, 23, 27 | `thunder-strike, shadow-feather, speedy-phoenix, goliath, blue-ribbon, wild-card` | 36 (313~349) | Regular 20-min live race |
| `R-20260905-67` | 22:00 | `Rookie` | 2, 7, 12, 17, 22, 27 | `thunder-strike, shadow-feather, speedy-phoenix, goliath, even-keel, wild-card` | 36 (313~349) | Regular 20-min live race |
| `R-20260905-68` | 22:20 | `Bronze` | 4, 9, 14, 19, 25, 29 | `wind-runner, iron-heel, golden-crest, stone-wall, perfect-balance, chaos` | 30 (315~345) | Regular 20-min live race |
| `R-20260905-69` | 22:40 | `Silver` | 4, 9, 14, 19, 24, 29 | `wind-runner, iron-heel, golden-crest, stone-wall, stability, chaos` | 30 (315~345) | Regular 20-min live race |
| `R-20260905-70` | 23:00 | `Gold` | 1, 6, 11, 16, 22, 26 | `blazing-wing, night-hawk, red-bullet, iron-cluck, even-keel, mad-rooster` | 20 (325~345) | Regular 20-min live race |
| `R-20260905-71` | 23:20 | `Diamond` | 1, 6, 11, 16, 21, 26 | `blazing-wing, night-hawk, red-bullet, iron-cluck, sunny-cluck, mad-rooster` | 20 (325~345) | Regular 20-min live race |
| `R-20260905-72` | 23:40 | `Championship` | 3, 8, 13, 18, 24, 28 | `rapid-road, silent-killer, aero-dash, endurance, stability, russian-roulette` | 39 (307~346) | Daily final race |

---

## 2. [격투 모드] 하루치(48회) 격투 24시간 전체 대진표 명세표

> 📥 **CSV 다운로드 (영문 전용 · 48행)**: <a href="data/02_rumble_pit_daily_matches_48.csv" download="02_rumble_pit_daily_matches_48.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 02_rumble_pit_daily_matches_48.csv 다운로드</a>

| 경기 번호 (`match_id`) | 시작 시간 (`start_time`) | 대진 조합 (`Corner A vs Corner B`) | 영문 Slug ID (`corner_a_id vs corner_b_id`) | 격투 스타일 (`style`) | 스탯 합계 차이 (`stat_diff`) | 비고 (`note`) |
| :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| `F-20260905-01` | 00:00 | 1 Blazing Wing vs 11 Red Bullet | `blazing-wing` vs `red-bullet` | `Outfighter` vs `Infighter` | 8 (424 vs 432) | Daily opening fight |
| `F-20260905-02` | 00:30 | 2 Thunder Strike vs 12 Speedy Phoenix | `thunder-strike` vs `speedy-phoenix` | `Outfighter` vs `Infighter` | 6 (424 vs 430) | Regular 30-min live fight |
| `F-20260905-03` | 01:00 | 3 Rapid Road vs 13 Aero Dash | `rapid-road` vs `aero-dash` | `Outfighter` vs `Infighter` | 7 (435 vs 442) | Regular 30-min live fight |
| `F-20260905-04` | 01:30 | 4 Wind Runner vs 14 Golden Crest | `wind-runner` vs `golden-crest` | `Outfighter` vs `Infighter` | 5 (428 vs 433) | Regular 30-min live fight |
| `F-20260905-05` | 02:00 | 5 Feather Dash vs 15 Sprint Master | `feather-dash` vs `sprint-master` | `Outfighter` vs `Infighter` | 6 (431 vs 437) | Regular 30-min live fight |
| `F-20260905-06` | 02:30 | 6 Night Hawk vs 16 Iron Cluck | `night-hawk` vs `iron-cluck` | `Brawler` vs `Balanced` | 23 (455 vs 432) | Regular 30-min live fight |
| `F-20260905-07` | 03:00 | 7 Shadow Feather vs 17 Goliath | `shadow-feather` vs `goliath` | `Brawler` vs `Balanced` | 15 (444 vs 429) | Regular 30-min live fight |
| `F-20260905-08` | 03:30 | 8 Silent Killer vs 18 Endurance | `silent-killer` vs `endurance` | `Brawler` vs `Balanced` | 10 (441 vs 431) | Regular 30-min live fight |
| `F-20260905-09` | 04:00 | 9 Iron Heel vs 19 Stone Wall | `iron-heel` vs `stone-wall` | `Brawler` vs `Balanced` | 20 (450 vs 430) | Regular 30-min live fight |
| `F-20260905-10` | 04:30 | 10 Last Spurter vs 20 Marathoner | `last-spurter` vs `marathoner` | `Brawler` vs `Balanced` | 16 (448 vs 432) | Regular 30-min live fight |
| `F-20260905-11` | 05:00 | 11 Red Bullet vs 21 Sunny Cluck | `red-bullet` vs `sunny-cluck` | `Infighter` vs `Balanced` | 5 (432 vs 427) | Regular 30-min live fight |
| `F-20260905-12` | 05:30 | 12 Speedy Phoenix vs 22 Even Keel | `speedy-phoenix` vs `even-keel` | `Infighter` vs `Balanced` | 5 (430 vs 425) | Regular 30-min live fight |
| `F-20260905-13` | 06:00 | 13 Aero Dash vs 23 Blue Ribbon | `aero-dash` vs `blue-ribbon` | `Infighter` vs `Balanced` | 16 (442 vs 426) | Regular 30-min live fight |
| `F-20260905-14` | 06:30 | 14 Golden Crest vs 24 Stability | `golden-crest` vs `stability` | `Infighter` vs `Balanced` | 5 (433 vs 428) | Regular 30-min live fight |
| `F-20260905-15` | 07:00 | 15 Sprint Master vs 25 Perfect Balance | `sprint-master` vs `perfect-balance` | `Infighter` vs `Balanced` | 7 (437 vs 430) | Regular 30-min live fight |
| `F-20260905-16` | 07:30 | 1 Blazing Wing vs 11 Red Bullet | `blazing-wing` vs `red-bullet` | `Outfighter` vs `Infighter` | 8 (424 vs 432) | Regular 30-min live fight |
| `F-20260905-17` | 08:00 | 2 Thunder Strike vs 12 Speedy Phoenix | `thunder-strike` vs `speedy-phoenix` | `Outfighter` vs `Infighter` | 6 (424 vs 430) | Regular 30-min live fight |
| `F-20260905-18` | 08:30 | 3 Rapid Road vs 13 Aero Dash | `rapid-road` vs `aero-dash` | `Outfighter` vs `Infighter` | 7 (435 vs 442) | Regular 30-min live fight |
| `F-20260905-19` | 09:00 | 4 Wind Runner vs 14 Golden Crest | `wind-runner` vs `golden-crest` | `Outfighter` vs `Infighter` | 5 (428 vs 433) | Regular 30-min live fight |
| `F-20260905-20` | 09:30 | 5 Feather Dash vs 15 Sprint Master | `feather-dash` vs `sprint-master` | `Outfighter` vs `Infighter` | 6 (431 vs 437) | Regular 30-min live fight |
| `F-20260905-21` | 10:00 | 6 Night Hawk vs 16 Iron Cluck | `night-hawk` vs `iron-cluck` | `Brawler` vs `Balanced` | 23 (455 vs 432) | Regular 30-min live fight |
| `F-20260905-22` | 10:30 | 7 Shadow Feather vs 17 Goliath | `shadow-feather` vs `goliath` | `Brawler` vs `Balanced` | 15 (444 vs 429) | Regular 30-min live fight |
| `F-20260905-23` | 11:00 | 8 Silent Killer vs 18 Endurance | `silent-killer` vs `endurance` | `Brawler` vs `Balanced` | 10 (441 vs 431) | Regular 30-min live fight |
| `F-20260905-24` | 11:30 | 9 Iron Heel vs 19 Stone Wall | `iron-heel` vs `stone-wall` | `Brawler` vs `Balanced` | 20 (450 vs 430) | Regular 30-min live fight |
| `F-20260905-25` | 12:00 | 10 Last Spurter vs 20 Marathoner | `last-spurter` vs `marathoner` | `Brawler` vs `Balanced` | 16 (448 vs 432) | Regular 30-min live fight |
| `F-20260905-26` | 12:30 | 11 Red Bullet vs 21 Sunny Cluck | `red-bullet` vs `sunny-cluck` | `Infighter` vs `Balanced` | 5 (432 vs 427) | Regular 30-min live fight |
| `F-20260905-27` | 13:00 | 12 Speedy Phoenix vs 22 Even Keel | `speedy-phoenix` vs `even-keel` | `Infighter` vs `Balanced` | 5 (430 vs 425) | Regular 30-min live fight |
| `F-20260905-28` | 13:30 | 13 Aero Dash vs 23 Blue Ribbon | `aero-dash` vs `blue-ribbon` | `Infighter` vs `Balanced` | 16 (442 vs 426) | Regular 30-min live fight |
| `F-20260905-29` | 14:00 | 14 Golden Crest vs 24 Stability | `golden-crest` vs `stability` | `Infighter` vs `Balanced` | 5 (433 vs 428) | Regular 30-min live fight |
| `F-20260905-30` | 14:30 | 15 Sprint Master vs 25 Perfect Balance | `sprint-master` vs `perfect-balance` | `Infighter` vs `Balanced` | 7 (437 vs 430) | Regular 30-min live fight |
| `F-20260905-31` | 15:00 | 1 Blazing Wing vs 11 Red Bullet | `blazing-wing` vs `red-bullet` | `Outfighter` vs `Infighter` | 8 (424 vs 432) | Regular 30-min live fight |
| `F-20260905-32` | 15:30 | 2 Thunder Strike vs 12 Speedy Phoenix | `thunder-strike` vs `speedy-phoenix` | `Outfighter` vs `Infighter` | 6 (424 vs 430) | Regular 30-min live fight |
| `F-20260905-33` | 16:00 | 3 Rapid Road vs 13 Aero Dash | `rapid-road` vs `aero-dash` | `Outfighter` vs `Infighter` | 7 (435 vs 442) | Regular 30-min live fight |
| `F-20260905-34` | 16:30 | 4 Wind Runner vs 14 Golden Crest | `wind-runner` vs `golden-crest` | `Outfighter` vs `Infighter` | 5 (428 vs 433) | Regular 30-min live fight |
| `F-20260905-35` | 17:00 | 5 Feather Dash vs 15 Sprint Master | `feather-dash` vs `sprint-master` | `Outfighter` vs `Infighter` | 6 (431 vs 437) | Regular 30-min live fight |
| `F-20260905-36` | 17:30 | 6 Night Hawk vs 16 Iron Cluck | `night-hawk` vs `iron-cluck` | `Brawler` vs `Balanced` | 23 (455 vs 432) | Regular 30-min live fight |
| `F-20260905-37` | 18:00 | 7 Shadow Feather vs 17 Goliath | `shadow-feather` vs `goliath` | `Brawler` vs `Balanced` | 15 (444 vs 429) | Regular 30-min live fight |
| `F-20260905-38` | 18:30 | 8 Silent Killer vs 18 Endurance | `silent-killer` vs `endurance` | `Brawler` vs `Balanced` | 10 (441 vs 431) | Regular 30-min live fight |
| `F-20260905-39` | 19:00 | 9 Iron Heel vs 19 Stone Wall | `iron-heel` vs `stone-wall` | `Brawler` vs `Balanced` | 20 (450 vs 430) | Regular 30-min live fight |
| `F-20260905-40` | 19:30 | 10 Last Spurter vs 20 Marathoner | `last-spurter` vs `marathoner` | `Brawler` vs `Balanced` | 16 (448 vs 432) | Regular 30-min live fight |
| `F-20260905-41` | 20:00 | 11 Red Bullet vs 21 Sunny Cluck | `red-bullet` vs `sunny-cluck` | `Infighter` vs `Balanced` | 5 (432 vs 427) | Regular 30-min live fight |
| `F-20260905-42` | 20:30 | 12 Speedy Phoenix vs 22 Even Keel | `speedy-phoenix` vs `even-keel` | `Infighter` vs `Balanced` | 5 (430 vs 425) | Regular 30-min live fight |
| `F-20260905-43` | 21:00 | 13 Aero Dash vs 23 Blue Ribbon | `aero-dash` vs `blue-ribbon` | `Infighter` vs `Balanced` | 16 (442 vs 426) | Regular 30-min live fight |
| `F-20260905-44` | 21:30 | 14 Golden Crest vs 24 Stability | `golden-crest` vs `stability` | `Infighter` vs `Balanced` | 5 (433 vs 428) | Regular 30-min live fight |
| `F-20260905-45` | 22:00 | 15 Sprint Master vs 25 Perfect Balance | `sprint-master` vs `perfect-balance` | `Infighter` vs `Balanced` | 7 (437 vs 430) | Regular 30-min live fight |
| `F-20260905-46` | 22:30 | 1 Blazing Wing vs 11 Red Bullet | `blazing-wing` vs `red-bullet` | `Outfighter` vs `Infighter` | 8 (424 vs 432) | Regular 30-min live fight |
| `F-20260905-47` | 23:00 | 2 Thunder Strike vs 12 Speedy Phoenix | `thunder-strike` vs `speedy-phoenix` | `Outfighter` vs `Infighter` | 6 (424 vs 430) | Regular 30-min live fight |
| `F-20260905-48` | 23:30 | 3 Rapid Road vs 13 Aero Dash | `rapid-road` vs `aero-dash` | `Outfighter` vs `Infighter` | 7 (435 vs 442) | Daily final fight |

---

## 3. [선수 마스터 데이터] 3개 모드 전용 30두 선수 데이터 세트

### 3.1 [육성 모드] 선수 기본 능력치 (1차 스탯) 데이터 세트

> 📥 **CSV 다운로드 (영문 전용 · 30행)**: <a href="data/03_roosters_base_stats_1st.csv" download="03_roosters_base_stats_1st.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 03_roosters_base_stats_1st.csv 다운로드</a>

| No (`rooster_no`) | Slug ID (`rooster_id`) | 영문 선수명 (`rooster_name`) | 경주 스타일 (`race_style`) | 격투 스타일 (`fight_style`) | `STR` | `DEX` | `VIT` | `MEN` | `LCK` | `POT` | 1차 합계 (`base_stat_total`) |
| :-: | :--- | :--- | :---: | :---: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | `blazing-wing` | Blazing Wing | 도주 (FrontRunner) | 아웃파이터 (Outfighter) | 56 | 77 | 54 | 43 | 68 | 37 | 335 |
| 2 | `thunder-strike` | Thunder Strike | 도주 (FrontRunner) | 아웃파이터 (Outfighter) | 55 | 83 | 47 | 45 | 75 | 30 | 335 |
| 3 | `rapid-road` | Rapid Road | 도주 (FrontRunner) | 아웃파이터 (Outfighter) | 35 | 68 | 63 | 42 | 83 | 44 | 335 |
| 4 | `wind-runner` | Wind Runner | 도주 (FrontRunner) | 아웃파이터 (Outfighter) | 62 | 80 | 53 | 48 | 43 | 30 | 316 |
| 5 | `feather-dash` | Feather Dash | 도주 (FrontRunner) | 아웃파이터 (Outfighter) | 75 | 91 | 44 | 47 | 29 | 30 | 316 |
| 6 | `night-hawk` | Night Hawk | 추입 (Closer) | 브롤러 (Brawler) | 84 | 52 | 81 | 70 | 0 | 30 | 317 |
| 7 | `shadow-feather` | Shadow Feather | 추입 (Closer) | 브롤러 (Brawler) | 71 | 41 | 74 | 50 | 58 | 30 | 324 |
| 8 | `silent-killer` | Silent Killer | 추입 (Closer) | 브롤러 (Brawler) | 80 | 37 | 66 | 58 | 48 | 30 | 319 |
| 9 | `iron-heel` | Iron Heel | 추입 (Closer) | 브롤러 (Brawler) | 64 | 55 | 80 | 50 | 36 | 30 | 315 |
| 10 | `last-spurter` | Last Spurter | 추입 (Closer) | 브롤러 (Brawler) | 79 | 52 | 72 | 63 | 19 | 30 | 315 |
| 11 | `red-bullet` | Red Bullet | 선행 (Stalker) | 인파이터 (Infighter) | 64 | 73 | 59 | 46 | 48 | 30 | 320 |
| 12 | `speedy-phoenix` | Speedy Phoenix | 선행 (Stalker) | 인파이터 (Infighter) | 59 | 75 | 54 | 51 | 46 | 30 | 315 |
| 13 | `aero-dash` | Aero Dash | 선행 (Stalker) | 인파이터 (Infighter) | 74 | 65 | 56 | 48 | 63 | 30 | 336 |
| 14 | `golden-crest` | Golden Crest | 선행 (Stalker) | 인파이터 (Infighter) | 52 | 82 | 57 | 48 | 48 | 30 | 317 |
| 15 | `sprint-master` | Sprint Master | 선행 (Stalker) | 인파이터 (Infighter) | 67 | 83 | 60 | 52 | 23 | 30 | 315 |
| 16 | `iron-cluck` | Iron Cluck | 자재 (Versatile) | 밸런서 (Balanced) | 61 | 63 | 71 | 50 | 43 | 30 | 318 |
| 17 | `goliath` | Goliath | 자재 (Versatile) | 밸런서 (Balanced) | 56 | 54 | 72 | 46 | 58 | 30 | 316 |
| 18 | `endurance` | Endurance | 자재 (Versatile) | 밸런서 (Balanced) | 64 | 67 | 65 | 52 | 37 | 30 | 315 |
| 19 | `stone-wall` | Stone Wall | 자재 (Versatile) | 밸런서 (Balanced) | 56 | 52 | 77 | 44 | 57 | 30 | 316 |
| 20 | `marathoner` | Marathoner | 자재 (Versatile) | 밸런서 (Balanced) | 61 | 66 | 66 | 51 | 41 | 30 | 315 |
| 21 | `sunny-cluck` | Sunny Cluck | 선입 (MidPack) | 밸런서 (Balanced) | 74 | 74 | 67 | 47 | 23 | 30 | 315 |
| 22 | `even-keel` | Even Keel | 선입 (MidPack) | 밸런서 (Balanced) | 65 | 74 | 66 | 47 | 34 | 30 | 316 |
| 23 | `blue-ribbon` | Blue Ribbon | 선입 (MidPack) | 밸런서 (Balanced) | 72 | 70 | 63 | 52 | 29 | 30 | 316 |
| 24 | `stability` | Stability | 선입 (MidPack) | 밸런서 (Balanced) | 64 | 72 | 72 | 49 | 28 | 30 | 315 |
| 25 | `perfect-balance` | Perfect Balance | 선입 (MidPack) | 밸런서 (Balanced) | 67 | 75 | 63 | 52 | 29 | 30 | 316 |
| 26 | `mad-rooster` | Mad Rooster | 변칙 (Wildcard) | 테크니션 (Technician) | 71 | 57 | 49 | 59 | 63 | 30 | 329 |
| 27 | `wild-card` | Wild Card | 변칙 (Wildcard) | 테크니션 (Technician) | 40 | 61 | 64 | 51 | 78 | 30 | 324 |
| 28 | `russian-roulette` | Russian Roulette | 변칙 (Wildcard) | 테크니션 (Technician) | 82 | 49 | 41 | 54 | 77 | 32 | 335 |
| 29 | `chaos` | Chaos | 변칙 (Wildcard) | 테크니션 (Technician) | 38 | 69 | 68 | 42 | 89 | 30 | 336 |
| 30 | `dust-spur` | Dust Spur | 변칙 (Wildcard) | 테크니션 (Technician) | 34 | 57 | 59 | 55 | 87 | 46 | 338 |

---

### 3.2 [경주 모드] 선수 경주 능력치 (Derby Race 스탯) 데이터 세트

> 📥 **CSV 다운로드 (영문 전용 · 30행)**: <a href="data/04_roosters_derby_stats_2nd.csv" download="04_roosters_derby_stats_2nd.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 04_roosters_derby_stats_2nd.csv 다운로드</a>

| No (`rooster_no`) | Slug ID (`rooster_id`) | 영문 선수명 (`rooster_name`) | 경주 스타일 (`race_style`) | 종합 (`overall`) | 속도 (`speed`) | 출발 (`start`) | 지구력 (`stamina`) | 집중력 (`focus`) | 기질 (`temper`) | 근성 (`guts`) |
| :-: | :--- | :--- | :---: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | `blazing-wing` | Blazing Wing | 도주 (FrontRunner) | 345 | 66 | 79 | 44 | 52 | 59 | 45 |
| 2 | `thunder-strike` | Thunder Strike | 도주 (FrontRunner) | 349 | 67 | 84 | 39 | 53 | 63 | 43 |
| 3 | `rapid-road` | Rapid Road | 도주 (FrontRunner) | 346 | 56 | 77 | 51 | 50 | 63 | 49 |
| 4 | `wind-runner` | Wind Runner | 도주 (FrontRunner) | 333 | 68 | 76 | 43 | 54 | 46 | 46 |
| 5 | `feather-dash` | Feather Dash | 도주 (FrontRunner) | 335 | 77 | 80 | 38 | 57 | 40 | 43 |
| 6 | `night-hawk` | Night Hawk | 추입 (Closer) | 325 | 57 | 34 | 73 | 57 | 31 | 73 |
| 7 | `shadow-feather` | Shadow Feather | 추입 (Closer) | 313 | 48 | 38 | 64 | 43 | 59 | 61 |
| 8 | `silent-killer` | Silent Killer | 추입 (Closer) | 307 | 48 | 33 | 61 | 46 | 56 | 63 |
| 9 | `iron-heel` | Iron Heel | 추입 (Closer) | 320 | 53 | 44 | 68 | 48 | 44 | 63 |
| 10 | `last-spurter` | Last Spurter | 추입 (Closer) | 320 | 56 | 38 | 66 | 53 | 40 | 67 |
| 11 | `red-bullet` | Red Bullet | 선행 (Stalker) | 338 | 64 | 69 | 51 | 51 | 51 | 52 |
| 12 | `speedy-phoenix` | Speedy Phoenix | 선행 (Stalker) | 339 | 63 | 70 | 49 | 54 | 50 | 53 |
| 13 | `aero-dash` | Aero Dash | 선행 (Stalker) | 342 | 63 | 66 | 49 | 50 | 62 | 52 |
| 14 | `golden-crest` | Golden Crest | 선행 (Stalker) | 346 | 65 | 75 | 50 | 55 | 49 | 52 |
| 15 | `sprint-master` | Sprint Master | 선행 (Stalker) | 343 | 70 | 71 | 52 | 57 | 38 | 55 |
| 16 | `iron-cluck` | Iron Cluck | 자재 (Versatile) | 333 | 58 | 56 | 65 | 54 | 48 | 52 |
| 17 | `goliath` | Goliath | 자재 (Versatile) | 323 | 52 | 52 | 64 | 49 | 55 | 51 |
| 18 | `endurance` | Endurance | 자재 (Versatile) | 332 | 61 | 57 | 61 | 56 | 45 | 52 |
| 19 | `stone-wall` | Stone Wall | 자재 (Versatile) | 322 | 51 | 51 | 67 | 48 | 54 | 51 |
| 20 | `marathoner` | Marathoner | 자재 (Versatile) | 331 | 59 | 57 | 62 | 55 | 47 | 51 |
| 21 | `sunny-cluck` | Sunny Cluck | 선입 (MidPack) | 330 | 69 | 63 | 56 | 54 | 38 | 50 |
| 22 | `even-keel` | Even Keel | 선입 (MidPack) | 333 | 66 | 66 | 55 | 54 | 43 | 49 |
| 23 | `blue-ribbon` | Blue Ribbon | 선입 (MidPack) | 331 | 67 | 62 | 54 | 55 | 42 | 51 |
| 24 | `stability` | Stability | 선입 (MidPack) | 332 | 65 | 63 | 59 | 54 | 39 | 52 |
| 25 | `perfect-balance` | Perfect Balance | 선입 (MidPack) | 335 | 68 | 65 | 54 | 56 | 41 | 51 |
| 26 | `mad-rooster` | Mad Rooster | 변칙 (Wildcard) | 336 | 58 | 59 | 47 | 53 | 72 | 47 |
| 27 | `wild-card` | Wild Card | 변칙 (Wildcard) | 340 | 50 | 64 | 55 | 50 | 73 | 48 |
| 28 | `russian-roulette` | Russian Roulette | 변칙 (Wildcard) | 327 | 57 | 56 | 42 | 48 | 81 | 43 |
| 29 | `chaos` | Chaos | 변칙 (Wildcard) | 350 | 54 | 72 | 55 | 48 | 77 | 44 |
| 30 | `dust-spur` | Dust Spur | 변칙 (Wildcard) | 354 | 50 | 65 | 56 | 54 | 78 | 51 |

---

### 3.3 [격투 모드] 선수 격투 능력치 (Rumble Pit 스탯) 데이터 세트

> 📥 **CSV 다운로드 (영문 전용 · 30행)**: <a href="data/05_roosters_pit_stats_2nd.csv" download="05_roosters_pit_stats_2nd.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 05_roosters_pit_stats_2nd.csv 다운로드</a>

| No (`rooster_no`) | Slug ID (`rooster_id`) | 영문 선수명 (`rooster_name`) | 격투 스타일 (`fight_style`) | 공격력 (`pow`) | 방어력 (`def`) | 최대체력 (`max_hp`) | 회복력 (`rec`) | 기술력 (`tec`) | 근성 (`grt`) |
| :-: | :--- | :--- | :---: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | `blazing-wing` | Blazing Wing | 아웃파이터 (Outfighter) | 53 | 63 | 726 | 50 | 58 | 44 |
| 2 | `thunder-strike` | Thunder Strike | 아웃파이터 (Outfighter) | 53 | 64 | 640 | 46 | 59 | 42 |
| 3 | `rapid-road` | Rapid Road | 아웃파이터 (Outfighter) | 40 | 53 | 788 | 56 | 56 | 47 |
| 4 | `wind-runner` | Wind Runner | 아웃파이터 (Outfighter) | 56 | 65 | 714 | 50 | 58 | 45 |
| 5 | `feather-dash` | Feather Dash | 아웃파이터 (Outfighter) | 66 | 74 | 650 | 45 | 63 | 43 |
| 6 | `night-hawk` | Night Hawk | 브롤러 (Brawler) | 75 | 62 | 1038 | 68 | 48 | 64 |
| 7 | `shadow-feather` | Shadow Feather | 브롤러 (Brawler) | 65 | 53 | 942 | 58 | 37 | 51 |
| 8 | `silent-killer` | Silent Killer | 브롤러 (Brawler) | 69 | 53 | 880 | 56 | 38 | 54 |
| 9 | `iron-heel` | Iron Heel | 브롤러 (Brawler) | 63 | 58 | 988 | 61 | 43 | 52 |
| 10 | `last-spurter` | Last Spurter | 브롤러 (Brawler) | 72 | 61 | 938 | 61 | 46 | 58 |
| 11 | `red-bullet` | Red Bullet | 인파이터 (Infighter) | 64 | 58 | 778 | 49 | 52 | 45 |
| 12 | `speedy-phoenix` | Speedy Phoenix | 인파이터 (Infighter) | 61 | 57 | 718 | 48 | 54 | 47 |
| 13 | `aero-dash` | Aero Dash | 인파이터 (Infighter) | 68 | 57 | 768 | 48 | 49 | 46 |
| 14 | `golden-crest` | Golden Crest | 인파이터 (Infighter) | 59 | 59 | 734 | 49 | 56 | 46 |
| 15 | `sprint-master` | Sprint Master | 인파이터 (Infighter) | 68 | 64 | 794 | 52 | 58 | 49 |
| 16 | `iron-cluck` | Iron Cluck | 밸런서 (Balanced) | 55 | 56 | 892 | 56 | 49 | 50 |
| 17 | `goliath` | Goliath | 밸런서 (Balanced) | 50 | 50 | 892 | 56 | 44 | 48 |
| 18 | `endurance` | Endurance | 밸런서 (Balanced) | 58 | 59 | 838 | 54 | 51 | 50 |
| 19 | `stone-wall` | Stone Wall | 밸런서 (Balanced) | 50 | 49 | 942 | 58 | 43 | 48 |
| 20 | `marathoner` | Marathoner | 밸런서 (Balanced) | 56 | 57 | 842 | 54 | 51 | 50 |
| 21 | `sunny-cluck` | Sunny Cluck | 밸런서 (Balanced) | 65 | 65 | 878 | 54 | 53 | 48 |
| 22 | `even-keel` | Even Keel | 밸런서 (Balanced) | 60 | 62 | 850 | 53 | 53 | 47 |
| 23 | `blue-ribbon` | Blue Ribbon | 밸런서 (Balanced) | 63 | 63 | 834 | 53 | 53 | 50 |
| 24 | `stability` | Stability | 밸런서 (Balanced) | 59 | 61 | 908 | 57 | 52 | 50 |
| 25 | `perfect-balance` | Perfect Balance | 밸런서 (Balanced) | 61 | 64 | 824 | 53 | 55 | 50 |
| 26 | `mad-rooster` | Mad Rooster | 테크니션 (Technician) | 60 | 53 | 692 | 48 | 58 | 51 |
| 27 | `wild-card` | Wild Card | 테크니션 (Technician) | 42 | 45 | 780 | 53 | 57 | 49 |
| 28 | `russian-roulette` | Russian Roulette | 테크니션 (Technician) | 65 | 52 | 638 | 43 | 53 | 47 |
| 29 | `chaos` | Chaos | 테크니션 (Technician) | 43 | 49 | 816 | 53 | 57 | 45 |
| 30 | `dust-spur` | Dust Spur | 테크니션 (Technician) | 41 | 45 | 750 | 55 | 61 | 54 |

---

<a id="egg-gacha-master"></a>
## 4. [알 가차 모드] 획득 가능 알 65종 마스터 데이터 명세표

### 4.1 알 뽑기 65종 전체 마스터 데이터 세트

> 📥 **CSV 다운로드 (영문 전용 · 65행)**: <a href="data/06_egg_gacha_master_list_65.csv" download="06_egg_gacha_master_list_65.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 06_egg_gacha_master_list_65.csv 다운로드</a>

* **기획 수량 규칙**: 무료 알 30종(`NAT`, 통합 3스템프) + 유료 알 35종(`PAID_T1` 20종 / `PAID_T2` 10종 / `PAID_T3` 5종) 총 65종 마스터 구축
* **VIP 라운지 단일 포인트 단가**: 무료 알(`NAT`) 미지원 (`vip_available=false`), 유료 가차 일괄 `100 Points` ($1.00, 10연 1,000P 천장 `PAID_T3` 1개 확정), 직구 `PAID_T1=100P` / `PAID_T2=300P` / `PAID_T3` 가차·천장 전용
* **유효 확률 합계 검증**: 무료풀 `2.333% × 30 = 69.990%`, 유료풀 `T1(3.333%×20) + T2(2.667%×10) + T3(1.333%×5) = 99.995%`

| 알 ID (`egg_id`) | 영문 알 이름 (`egg_name`) | 등급 (`tier_code`) | 모바일 가격 (`gem / gold`) | VIP 라운지 (`gacha / direct P`) | 잠재력 (`pot_min~max`) | 부화초 (`hatch_sec`) | 등급 가중치 (`tier_weight_pct`) | 개별 유효 확률 (`effective_prob_pct`) | 비고 (`note`) |
| :-: | :--- | :-: | :---: | :---: | :-: | :-: | :-: | :-: | :--- |
| `EGG-NAT-001` | Countryside Native Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-002` | Blue-Shelled Heritage Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-003` | Silkie Black-Bone Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-004` | Korean Native Farm Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-005` | Herbal Breed Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-006` | Open Meadow Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-007` | Foothill Pasture Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-008` | Riverside Nest Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-009` | Homestead Barn Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-010` | Feed Trough Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-011` | Red Clay Soil Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-012` | Straw Haystack Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-013` | Morning Sunlight Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-014` | Valley Breeze Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-015` | Dawn Dewdrop Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-016` | Stone Wall Coop Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-017` | Clear Brook Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-018` | Autumn Harvest Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-019` | Barley Field Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-020` | Golden Rice Ear Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-021` | Daybreak Roost Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-022` | Sunset Ridge Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-023` | Drifting Cloud Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-024` | Maple Leaf Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-025` | Pinecone Grove Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-026` | Green Pasture Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-027` | Oak Acorn Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-028` | Spring Water Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-029` | Rolling Hill Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-NAT-030` | Wide Plain Egg | `NAT` | Free (3 Stamps) | VIP Excluded | 30~45 | 600 | 70.0% | 2.333% | Standard physical chick hatch |
| `EGG-PAID1-001` | Steel Feather Egg | `PAID_T1` | 30 Gem / 3,000 G | 100P Gacha / 100P Direct | 46~60 | 3600 | 20.0% | 3.333% | Superior fighting chick hatch |
| `EGG-PAID1-002` | Wind Kick Egg | `PAID_T1` | 30 Gem / 3,000 G | 100P Gacha / 100P Direct | 46~60 | 3600 | 20.0% | 3.333% | Superior fighting chick hatch |
| `EGG-PAID1-003` | Crimson Comb Egg | `PAID_T1` | 30 Gem / 3,000 G | 100P Gacha / 100P Direct | 46~60 | 3600 | 20.0% | 3.333% | Superior fighting chick hatch |
| `EGG-PAID1-004` | Fighting Flame Egg | `PAID_T1` | 30 Gem / 3,000 G | 100P Gacha / 100P Direct | 46~60 | 3600 | 20.0% | 3.333% | Superior fighting chick hatch |
| `EGG-PAID1-005` | Beast Talon Egg | `PAID_T1` | 30 Gem / 3,000 G | 100P Gacha / 100P Direct | 46~60 | 3600 | 20.0% | 3.333% | Superior fighting chick hatch |
| `EGG-PAID1-006` | Moonlight Runner Egg | `PAID_T1` | 30 Gem / 3,000 G | 100P Gacha / 100P Direct | 46~60 | 3600 | 20.0% | 3.333% | Superior fighting chick hatch |
| `EGG-PAID1-007` | Solar Clockwork Egg | `PAID_T1` | 30 Gem / 3,000 G | 100P Gacha / 100P Direct | 46~60 | 3600 | 20.0% | 3.333% | Superior fighting chick hatch |
| `EGG-PAID1-008` | Granite Chest Egg | `PAID_T1` | 30 Gem / 3,000 G | 100P Gacha / 100P Direct | 46~60 | 3600 | 20.0% | 3.333% | Superior fighting chick hatch |
| `EGG-PAID1-009` | Lightning Gaze Egg | `PAID_T1` | 30 Gem / 3,000 G | 100P Gacha / 100P Direct | 46~60 | 3600 | 20.0% | 3.333% | Superior fighting chick hatch |
| `EGG-PAID1-010` | Storm Beak Egg | `PAID_T1` | 30 Gem / 3,000 G | 100P Gacha / 100P Direct | 46~60 | 3600 | 20.0% | 3.333% | Superior fighting chick hatch |
| `EGG-PAID1-011` | Gale Wing Egg | `PAID_T1` | 30 Gem / 3,000 G | 100P Gacha / 100P Direct | 46~60 | 3600 | 20.0% | 3.333% | Superior fighting chick hatch |
| `EGG-PAID1-012` | Valiant Rooster Egg | `PAID_T1` | 30 Gem / 3,000 G | 100P Gacha / 100P Direct | 46~60 | 3600 | 20.0% | 3.333% | Superior fighting chick hatch |
| `EGG-PAID1-013` | Rapid Sprint Egg | `PAID_T1` | 30 Gem / 3,000 G | 100P Gacha / 100P Direct | 46~60 | 3600 | 20.0% | 3.333% | Superior fighting chick hatch |
| `EGG-PAID1-014` | Jet-Black Shadow Egg | `PAID_T1` | 30 Gem / 3,000 G | 100P Gacha / 100P Direct | 46~60 | 3600 | 20.0% | 3.333% | Superior fighting chick hatch |
| `EGG-PAID1-015` | Golden Plumage Egg | `PAID_T1` | 30 Gem / 3,000 G | 100P Gacha / 100P Direct | 46~60 | 3600 | 20.0% | 3.333% | Superior fighting chick hatch |
| `EGG-PAID1-016` | Silver Spur Egg | `PAID_T1` | 30 Gem / 3,000 G | 100P Gacha / 100P Direct | 46~60 | 3600 | 20.0% | 3.333% | Superior fighting chick hatch |
| `EGG-PAID1-017` | Fierce Infight Egg | `PAID_T1` | 30 Gem / 3,000 G | 100P Gacha / 100P Direct | 46~60 | 3600 | 20.0% | 3.333% | Superior fighting chick hatch |
| `EGG-PAID1-018` | Agile Outfight Egg | `PAID_T1` | 30 Gem / 3,000 G | 100P Gacha / 100P Direct | 46~60 | 3600 | 20.0% | 3.333% | Superior fighting chick hatch |
| `EGG-PAID1-019` | Mighty Brawler Egg | `PAID_T1` | 30 Gem / 3,000 G | 100P Gacha / 100P Direct | 46~60 | 3600 | 20.0% | 3.333% | Superior fighting chick hatch |
| `EGG-PAID1-020` | Precision Tech Egg | `PAID_T1` | 30 Gem / 3,000 G | 100P Gacha / 100P Direct | 46~60 | 3600 | 20.0% | 3.333% | Superior fighting chick hatch |
| `EGG-PAID2-001` | Volcanic Flame Warrior Egg | `PAID_T2` | 100 Gem / 10,000 G | 100P Gacha / 300P Direct | 61~80 | 14400 | 8.0% | 2.667% | Rare bloodline passive chick hatch |
| `EGG-PAID2-002` | Polar Ice Guardian Egg | `PAID_T2` | 100 Gem / 10,000 G | 100P Gacha / 300P Direct | 61~80 | 14400 | 8.0% | 2.667% | Rare bloodline passive chick hatch |
| `EGG-PAID2-003` | Gale Dash Master Egg | `PAID_T2` | 100 Gem / 10,000 G | 100P Gacha / 300P Direct | 61~80 | 14400 | 8.0% | 2.667% | Rare bloodline passive chick hatch |
| `EGG-PAID2-004` | Iron Wall Defender Egg | `PAID_T2` | 100 Gem / 10,000 G | 100P Gacha / 300P Direct | 61~80 | 14400 | 8.0% | 2.667% | Rare bloodline passive chick hatch |
| `EGG-PAID2-005` | Critical Hunter Egg | `PAID_T2` | 100 Gem / 10,000 G | 100P Gacha / 300P Direct | 61~80 | 14400 | 8.0% | 2.667% | Rare bloodline passive chick hatch |
| `EGG-PAID2-006` | Hyper Balancer Egg | `PAID_T2` | 100 Gem / 10,000 G | 100P Gacha / 300P Direct | 61~80 | 14400 | 8.0% | 2.667% | Rare bloodline passive chick hatch |
| `EGG-PAID2-007` | Shadow Ninja Egg | `PAID_T2` | 100 Gem / 10,000 G | 100P Gacha / 300P Direct | 61~80 | 14400 | 8.0% | 2.667% | Rare bloodline passive chick hatch |
| `EGG-PAID2-008` | King Crest Crown Egg | `PAID_T2` | 100 Gem / 10,000 G | 100P Gacha / 300P Direct | 61~80 | 14400 | 8.0% | 2.667% | Rare bloodline passive chick hatch |
| `EGG-PAID2-009` | Speed Phoenix Firebird Egg | `PAID_T2` | 100 Gem / 10,000 G | 100P Gacha / 300P Direct | 61~80 | 14400 | 8.0% | 2.667% | Rare bloodline passive chick hatch |
| `EGG-PAID2-010` | Titan Goliath Egg | `PAID_T2` | 100 Gem / 10,000 G | 100P Gacha / 300P Direct | 61~80 | 14400 | 8.0% | 2.667% | Rare bloodline passive chick hatch |
| `EGG-PAID3-001` | Dragon Cluck Mythic Egg | `PAID_T3` | 300 Gem (Pity) | 100P Gacha (10-Pity) | 81~100 | 43200 | 2.0% | 1.333% | Legendary hidden mutation chick guaranteed |
| `EGG-PAID3-002` | Divine Phoenix Heir Egg | `PAID_T3` | 300 Gem (Pity) | 100P Gacha (10-Pity) | 81~100 | 43200 | 2.0% | 1.333% | Legendary hidden mutation chick guaranteed |
| `EGG-PAID3-003` | Celestial Champion Throne Egg | `PAID_T3` | 300 Gem (Pity) | 100P Gacha (10-Pity) | 81~100 | 43200 | 2.0% | 1.333% | Legendary hidden mutation chick guaranteed |
| `EGG-PAID3-004` | Dark Overlord Rooster Egg | `PAID_T3` | 300 Gem (Pity) | 100P Gacha (10-Pity) | 81~100 | 43200 | 2.0% | 1.333% | Legendary hidden mutation chick guaranteed |
| `EGG-PAID3-005` | Zeus Thunderbolt Egg | `PAID_T3` | 300 Gem (Pity) | 100P Gacha (10-Pity) | 81~100 | 43200 | 2.0% | 1.333% | Legendary hidden mutation chick guaranteed |
