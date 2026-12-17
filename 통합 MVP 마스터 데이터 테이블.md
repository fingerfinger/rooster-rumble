# 🐓 ROOSTER RUMBLE: 통합 MVP 마스터 데이터 테이블 명세서

* **현재 문서 버전**: `v2.1.0`
* **마지막 개정일**: 2026-12-17
* **문서 정체성**: 통합 MVP 경주 72회·격투 48회 일일 스케줄, 30두 선수 및 모드별 스타일 마스터(`08` 경주 3열 · `09` 격투 3열 · `07` 기획 참조), 알 가차 65종 마스터 데이터 명세서 *(시스템 직결 영문 소문자 CSV 9종 단일 진실 원천 동기화본 · 각 모드 선수 테이블 내 `color_base`/`color_sub` 포함)*

### ■ 문서 개정 이력 (Revision History)

| 버전 (Version) | 개정일 (Date) | 주요 개정 내역 및 변경 사항 |
| :---: | :---: | :--- |
| **v0.0.1** | 2026-08-11 | 3개 모드 전용 30두 선수 마스터 데이터 세트 구성 |
| **v0.1.0** | 2026-08-11 | 경주 72회 타임 스케줄(1) 및 격투 48회 대진표(2) 마스터 데이터 신규 구축 |
| **v0.2.0** | 2026-08-13 | 3.3 격투 스탯 9개 열 어긋남 교정, 알 가차 65종 마스터 데이터 신규 수록 및 헤더 병기 |
| **v0.5.4** | 2026-08-27 | 기획서 v0.5.4 산출 공식 및 주행 스타일 Bias 반영, 3.2 경주 2차 스탯 재연산 |
| **v1.0.0** | 2026-12-04 | 시스템 직결 영문 전용 CSV 전환 및 통합/섹션별 CSV 다운로드 링크 연결 |
| **v1.1.0** | 2026-12-04 | 전 CSV 필드명 전체 소문자 통일, 정수 스타일 번호 도입, `03` POT/LCK 튜닝 및 `01`/`02` 30두 균등 스케줄 반영 |
| **v1.2.0** | 2026-12-04 | 모드별 스타일 마스터 분리 및 각 모드 섹션별 다운로드 배치 |
| **v1.3.0** | 2026-12-04 | 기획 참조용 `07_style_master.csv` 복원, 모드별 시스템 스타일 `08`/`09` 3열(`style_no, style_id, style_name`) 정제 및 `*_style_no` 외래키 통일 |
| **v1.3.1** | 2026-12-04 | **[섹션 구조 재배치]** 스타일 마스터를 일일 스케줄(§1·§2)에서 분리하여 `3. [선수 마스터 데이터]` 하위에 모드별 데이터 묶음으로 통합 배치 (`§3.2` 경주 08+04 / `§3.3` 격투 09+05 / `§3.4` 기획참조 07) |
| **v1.3.2** | 2026-12-04 | **[경주 2차 스탯 CSV `overall` 컬럼 제거]** `04_roosters_derby_stats_2nd.csv`에서 `overall` 컬럼을 제거(11열 ➔ 10열)하고 상단 스키마 요약표 및 §3.2.2 경주 능력치 표 동기화 |
| **v1.3.3** | 2026-12-04 | **[경주 스케줄 CSV `ovr_min`/`ovr_max` ➔ `stat_sum_min`/`stat_sum_max` 통일]** `04` CSV `overall` 제거에 맞춰 `01_derby_race_daily_schedule_72.csv` 컬럼명 및 §1 스키마 표기 현행화 |
| **v1.4.0** | 2026-12-04 | **[선수 30두 컬러 팔레트 CSV 추가]** 첨부 컬러 마스터를 영문 체계 파일명 `10_roosters_color_palette.csv`로 편입하고 상단 CSV 10종 요약표 및 §3.5 컬러 팔레트 섹션 신설 |
| **v1.4.1** | 2026-12-04 | **[선수 컬러 2필드 통합]** 별도 파일(`10_roosters_color_palette.csv`) 및 §3.5 분리를 철회(9종 CSV 체계 복원)하고, `03`·`04`·`05` 각 모드 선수 테이블에 `color_base`, `color_sub` 2개 필드 직접 추가 |
| **v2.0.0** | 2026-12-04 | **[v2.0.0 전 문서 단일 기준선 통합]** 9종 영문 소문자 마스터 CSV(`03`·`04`·`05` `color_base`/`color_sub` 통합, `08`/`09` 스타일 `style_no` FK, `POT 74~99` 튜닝 완료본) 기준선을 `v2.0.0`으로 통합 확정 |
| **v2.0.1** | 2026-12-15 | **[선수 30두 자연 깃털 색상 개선안 반영]** 원색·형광·극대비 컬러(`03`·`04`·`05`)를 5대 자연 깃털 팔레트(`ROOSTER_RUMBLE_선수_색상_개선안`)로 일괄 교체 및 §3.1·§3.2.2·§3.3.2 스와치 동기화 |
| **v2.1.0** | 2026-12-17 | **[v2.1.0 전 문서 단일 기준선 통합]** 더비 레이스 단승/복승 순수 파리뮤추얼 배당 공식·`[한글 개념식]`·`[연산식 설명]` 및 스킬 표준 반영에 따른 전 공개 문서 기준선 `v2.1.0` 일괄 동기화 |

---

## 📦 시스템 적용용 영문 소문자 마스터 CSV 9종 다운로드

> **시스템 적용 가이드**: 9종 CSV 모두 **한글 0자 · 전체 소문자 필드명(`^[a-z0-9_]+$`) · UTF-8(No BOM)** 규격입니다. `08`(경주)·`09`(격투)는 시스템 임포트용 핵심 3열(`style_no, style_id, style_name`)만 포함하며, 가중치/Bias 세부 수치는 기획 참조용 `07_style_master.csv`에 보존되어 있습니다.

| No | 파일명 | 용도 · 대상 섹션 | 레코드 수 | 핵심 소문자 스키마 (`Header`) | CSV 다운로드 |
| :-: | :--- | :---: | :-: | :--- | :---: |
| 01 | `01_derby_race_daily_schedule_72.csv` | 경주 스케줄 ([§1](#1-경주-모드-하루치72회-경주-24시간-전체-타임-스케줄-명세표)) | 72행 | `match_id, start_time, league, runner_nos, runner_ids, runner_style_nos, stat_diff, stat_sum_min, stat_sum_max, note` | <a href="data/01_derby_race_daily_schedule_72.csv" download="01_derby_race_daily_schedule_72.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 01 CSV 다운로드</a> |
| 02 | `02_rumble_pit_daily_matches_48.csv` | 격투 대진표 ([§2](#2-격투-모드-하루치48회-격투-24시간-전체-대진표-명세표)) | 48행 | `match_id, start_time, corner_a_no..style_no, corner_b_no..style_no, stat_diff, corner_a_total, corner_b_total, note` | <a href="data/02_rumble_pit_daily_matches_48.csv" download="02_rumble_pit_daily_matches_48.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 02 CSV 다운로드</a> |
| 03 | `03_roosters_base_stats_1st.csv` | 육성 1차 스탯 ([§3.1](#31-육성-모드-선수-기본-능력치-1차-스탯-데이터-세트)) | 30행 | `rooster_no, rooster_id, rooster_name, race_style_no, fight_style_no, str, dex, vit, men, lck, pot, base_stat_total, color_base, color_sub` | <a href="data/03_roosters_base_stats_1st.csv" download="03_roosters_base_stats_1st.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 03 CSV 다운로드</a> |
| 08 | `08_derby_race_style_master.csv` | 경주 스타일 3열 ([§3.2.1](#321-경주-주행-스타일-마스터-6종-·-3열)) | 6행 | `style_no, style_id, style_name` | <a href="data/08_derby_race_style_master.csv" download="08_derby_race_style_master.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 08 경주스타일 다운로드</a> |
| 04 | `04_roosters_derby_stats_2nd.csv` | 경주 2차 스탯 ([§3.2.2](#322-선수-경주-능력치-derby-race-2차-스탯-30두)) | 30행 | `rooster_no, rooster_id, rooster_name, race_style_no, speed, start, stamina, focus, temper, guts, color_base, color_sub` | <a href="data/04_roosters_derby_stats_2nd.csv" download="04_roosters_derby_stats_2nd.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 04 CSV 다운로드</a> |
| 09 | `09_rumble_pit_style_master.csv` | 격투 스타일 3열 ([§3.3.1](#331-격투-스타일-마스터-5종-·-3열)) | 5행 | `style_no, style_id, style_name` | <a href="data/09_rumble_pit_style_master.csv" download="09_rumble_pit_style_master.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 09 격투스타일 다운로드</a> |
| 05 | `05_roosters_pit_stats_2nd.csv` | 격투 2차 스탯 ([§3.3.2](#332-선수-격투-능력치-rumble-pit-2차-스탯-30두)) | 30행 | `rooster_no, rooster_id, rooster_name, fight_style_no, pow, def, max_hp, rec, tec, grt, color_base, color_sub` | <a href="data/05_roosters_pit_stats_2nd.csv" download="05_roosters_pit_stats_2nd.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 05 CSV 다운로드</a> |
| 07 | `07_style_master.csv` | 기획 참조 통합 ([§3.4](#34-기획-참조용-통합-스타일-마스터-가중치·bias-전체)) | 11행 | `mode, style_no, style_id, style_name, primary_stat_1/2, bias_1..6, weight_rule, noise_max_sec, note` | <a href="data/07_style_master.csv" download="07_style_master.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 07 기획참조 다운로드</a> |
| 06 | `06_egg_gacha_master_list_65.csv` | 농장 알 가차 ([§4.1](#41-알-뽑기-65종-전체-마스터-데이터-세트)) | 65행 | `egg_id, egg_name, tier, tier_code, mobile_price_gem..effective_prob_pct, pool_type, note` | <a href="data/06_egg_gacha_master_list_65.csv" download="06_egg_gacha_master_list_65.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 06 CSV 다운로드</a> |

---

## 목차
1. [[#1. [경주 모드] 하루치(72회) 경주 24시간 전체 타임 스케줄 명세표]]
2. [[#2. [격투 모드] 하루치(48회) 격투 24시간 전체 대진표 명세표]]
3. [[#3. [선수 마스터 데이터] 3개 모드 전용 30두 선수 데이터 세트]]
   - [[#3.1 [육성 모드] 선수 기본 능력치 (1차 스탯) 데이터 세트]]
   - [[#3.2 [경주 모드] 경주 스타일 마스터 (6종) 및 선수 경주 능력치 (Derby Race)]]
     - [[#3.2.1 경주 주행 스타일 마스터 (6종 · 3열)]]
     - [[#3.2.2 선수 경주 능력치 (Derby Race 2차 스탯 30두)]]
   - [[#3.3 [격투 모드] 격투 스타일 마스터 (5종) 및 선수 격투 능력치 (Rumble Pit)]]
     - [[#3.3.1 격투 스타일 마스터 (5종 · 3열)]]
     - [[#3.3.2 선수 격투 능력치 (Rumble Pit 2차 스탯 30두)]]
   - [[#3.4 [기획 참조용] 통합 스타일 마스터 (가중치·Bias 전체)]]
4. [[#4. [알 가차 모드] 획득 가능 알 65종 마스터 데이터 명세표]]

---

## 1. [경주 모드] 하루치(72회) 경주 24시간 전체 타임 스케줄 명세표

> 📥 **경주 스케줄 CSV 다운로드 (72행 · 30두 각 14~15회 균등 출전)**: <a href="data/01_derby_race_daily_schedule_72.csv" download="01_derby_race_daily_schedule_72.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 01_derby_race_daily_schedule_72.csv 다운로드</a>

| `match_id` | `start_time` | `league` | `runner_nos` | `runner_ids` | `runner_style_nos` | `stat_diff` (`stat_sum_min~stat_sum_max`) | `note` |
| :---: | :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| `R-20260905-01` | 00:00 | `Rookie` | 4, 8, 11, 19, 24, 26 | `wind-runner, silent-killer, red-bullet, stone-wall, stability, mad-rooster` | `1,2,3,4,5,6` | 25 (360~385) | Daily opening race |
| `R-20260905-02` | 00:20 | `Bronze` | 3, 7, 13, 19, 21, 26 | `rapid-road, shadow-feather, aero-dash, stone-wall, sunny-cluck, mad-rooster` | `1,2,3,4,5,6` | 26 (362~388) | Regular 20-min live race |
| `R-20260905-03` | 00:40 | `Silver` | 1, 9, 13, 20, 23, 27 | `blazing-wing, iron-heel, aero-dash, marathoner, blue-ribbon, wild-card` | `1,2,3,4,5,6` | 19 (372~391) | Regular 20-min live race |
| `R-20260905-04` | 01:00 | `Gold` | 5, 9, 15, 18, 22, 30 | `feather-dash, iron-heel, sprint-master, endurance, even-keel, dust-spur` | `1,2,3,4,5,6` | 26 (372~398) | Regular 20-min live race |
| `R-20260905-05` | 01:20 | `Diamond` | 2, 6, 14, 16, 25, 29 | `thunder-strike, night-hawk, golden-crest, iron-cluck, perfect-balance, chaos` | `1,2,3,4,5,6` | 34 (377~411) | Regular 20-min live race |
| `R-20260905-06` | 01:40 | `Championship` | 4, 8, 11, 17, 22, 26 | `wind-runner, silent-killer, red-bullet, goliath, even-keel, mad-rooster` | `1,2,3,4,5,6` | 25 (360~385) | Regular 20-min live race |
| `R-20260905-07` | 02:00 | `Rookie` | 3, 7, 12, 19, 22, 26 | `rapid-road, shadow-feather, speedy-phoenix, stone-wall, even-keel, mad-rooster` | `1,2,3,4,5,6` | 26 (362~388) | Regular 20-min live race |
| `R-20260905-08` | 02:20 | `Bronze` | 1, 10, 13, 18, 24, 27 | `blazing-wing, last-spurter, aero-dash, endurance, stability, wild-card` | `1,2,3,4,5,6` | 19 (372~391) | Regular 20-min live race |
| `R-20260905-09` | 02:40 | `Silver` | 5, 9, 15, 18, 22, 30 | `feather-dash, iron-heel, sprint-master, endurance, even-keel, dust-spur` | `1,2,3,4,5,6` | 26 (372~398) | Regular 20-min live race |
| `R-20260905-10` | 03:00 | `Gold` | 2, 6, 14, 16, 21, 29 | `thunder-strike, night-hawk, golden-crest, iron-cluck, sunny-cluck, chaos` | `1,2,3,4,5,6` | 34 (377~411) | Regular 20-min live race |
| `R-20260905-11` | 03:20 | `Diamond` | 4, 8, 11, 19, 22, 28 | `wind-runner, silent-killer, red-bullet, stone-wall, even-keel, russian-roulette` | `1,2,3,4,5,6` | 25 (360~385) | Regular 20-min live race |
| `R-20260905-12` | 03:40 | `Championship` | 3, 7, 13, 17, 21, 26 | `rapid-road, shadow-feather, aero-dash, goliath, sunny-cluck, mad-rooster` | `1,2,3,4,5,6` | 26 (362~388) | Regular 20-min live race |
| `R-20260905-13` | 04:00 | `Rookie` | 1, 9, 12, 20, 24, 27 | `blazing-wing, iron-heel, speedy-phoenix, marathoner, stability, wild-card` | `1,2,3,4,5,6` | 19 (372~391) | Regular 20-min live race |
| `R-20260905-14` | 04:20 | `Bronze` | 5, 10, 15, 18, 24, 30 | `feather-dash, last-spurter, sprint-master, endurance, stability, dust-spur` | `1,2,3,4,5,6` | 26 (372~398) | Regular 20-min live race |
| `R-20260905-15` | 04:40 | `Silver` | 2, 6, 14, 16, 24, 29 | `thunder-strike, night-hawk, golden-crest, iron-cluck, stability, chaos` | `1,2,3,4,5,6` | 34 (377~411) | Regular 20-min live race |
| `R-20260905-16` | 05:00 | `Gold` | 4, 8, 11, 17, 24, 28 | `wind-runner, silent-killer, red-bullet, goliath, stability, russian-roulette` | `1,2,3,4,5,6` | 25 (360~385) | Regular 20-min live race |
| `R-20260905-17` | 05:20 | `Diamond` | 3, 7, 13, 17, 24, 26 | `rapid-road, shadow-feather, aero-dash, goliath, stability, mad-rooster` | `1,2,3,4,5,6` | 26 (362~388) | Regular 20-min live race |
| `R-20260905-18` | 05:40 | `Championship` | 1, 10, 13, 20, 23, 27 | `blazing-wing, last-spurter, aero-dash, marathoner, blue-ribbon, wild-card` | `1,2,3,4,5,6` | 19 (372~391) | Regular 20-min live race |
| `R-20260905-19` | 06:00 | `Rookie` | 5, 9, 15, 18, 21, 30 | `feather-dash, iron-heel, sprint-master, endurance, sunny-cluck, dust-spur` | `1,2,3,4,5,6` | 26 (372~398) | Regular 20-min live race |
| `R-20260905-20` | 06:20 | `Bronze` | 2, 6, 14, 16, 22, 29 | `thunder-strike, night-hawk, golden-crest, iron-cluck, even-keel, chaos` | `1,2,3,4,5,6` | 34 (377~411) | Regular 20-min live race |
| `R-20260905-21` | 06:40 | `Silver` | 4, 8, 11, 17, 24, 26 | `wind-runner, silent-killer, red-bullet, goliath, stability, mad-rooster` | `1,2,3,4,5,6` | 25 (360~385) | Regular 20-min live race |
| `R-20260905-22` | 07:00 | `Gold` | 3, 7, 12, 19, 24, 26 | `rapid-road, shadow-feather, speedy-phoenix, stone-wall, stability, mad-rooster` | `1,2,3,4,5,6` | 26 (362~388) | Regular 20-min live race |
| `R-20260905-23` | 07:20 | `Diamond` | 1, 9, 12, 20, 24, 27 | `blazing-wing, iron-heel, speedy-phoenix, marathoner, stability, wild-card` | `1,2,3,4,5,6` | 19 (372~391) | Regular 20-min live race |
| `R-20260905-24` | 07:40 | `Championship` | 5, 10, 15, 18, 25, 30 | `feather-dash, last-spurter, sprint-master, endurance, perfect-balance, dust-spur` | `1,2,3,4,5,6` | 26 (372~398) | Regular 20-min live race |
| `R-20260905-25` | 08:00 | `Rookie` | 2, 6, 14, 16, 22, 29 | `thunder-strike, night-hawk, golden-crest, iron-cluck, even-keel, chaos` | `1,2,3,4,5,6` | 34 (377~411) | Regular 20-min live race |
| `R-20260905-26` | 08:20 | `Bronze` | 4, 8, 11, 19, 23, 26 | `wind-runner, silent-killer, red-bullet, stone-wall, blue-ribbon, mad-rooster` | `1,2,3,4,5,6` | 25 (360~385) | Regular 20-min live race |
| `R-20260905-27` | 08:40 | `Silver` | 3, 7, 13, 19, 22, 26 | `rapid-road, shadow-feather, aero-dash, stone-wall, even-keel, mad-rooster` | `1,2,3,4,5,6` | 26 (362~388) | Regular 20-min live race |
| `R-20260905-28` | 09:00 | `Gold` | 1, 10, 13, 20, 25, 27 | `blazing-wing, last-spurter, aero-dash, marathoner, perfect-balance, wild-card` | `1,2,3,4,5,6` | 19 (372~391) | Regular 20-min live race |
| `R-20260905-29` | 09:20 | `Diamond` | 5, 10, 15, 20, 25, 30 | `feather-dash, last-spurter, sprint-master, marathoner, perfect-balance, dust-spur` | `1,2,3,4,5,6` | 26 (372~398) | Regular 20-min live race |
| `R-20260905-30` | 09:40 | `Championship` | 2, 6, 14, 16, 22, 29 | `thunder-strike, night-hawk, golden-crest, iron-cluck, even-keel, chaos` | `1,2,3,4,5,6` | 34 (377~411) | Regular 20-min live race |
| `R-20260905-31` | 10:00 | `Rookie` | 4, 8, 11, 17, 23, 26 | `wind-runner, silent-killer, red-bullet, goliath, blue-ribbon, mad-rooster` | `1,2,3,4,5,6` | 25 (360~385) | Regular 20-min live race |
| `R-20260905-32` | 10:20 | `Bronze` | 3, 7, 12, 19, 23, 28 | `rapid-road, shadow-feather, speedy-phoenix, stone-wall, blue-ribbon, russian-roulette` | `1,2,3,4,5,6` | 26 (362~388) | Regular 20-min live race |
| `R-20260905-33` | 10:40 | `Silver` | 1, 9, 12, 20, 25, 27 | `blazing-wing, iron-heel, speedy-phoenix, marathoner, perfect-balance, wild-card` | `1,2,3,4,5,6` | 19 (372~391) | Regular 20-min live race |
| `R-20260905-34` | 11:00 | `Gold` | 5, 10, 15, 18, 25, 30 | `feather-dash, last-spurter, sprint-master, endurance, perfect-balance, dust-spur` | `1,2,3,4,5,6` | 26 (372~398) | Regular 20-min live race |
| `R-20260905-35` | 11:20 | `Diamond` | 2, 6, 14, 16, 24, 29 | `thunder-strike, night-hawk, golden-crest, iron-cluck, stability, chaos` | `1,2,3,4,5,6` | 34 (377~411) | Regular 20-min live race |
| `R-20260905-36` | 11:40 | `Championship` | 4, 8, 11, 19, 23, 28 | `wind-runner, silent-killer, red-bullet, stone-wall, blue-ribbon, russian-roulette` | `1,2,3,4,5,6` | 25 (360~385) | Regular 20-min live race |
| `R-20260905-37` | 12:00 | `Rookie` | 3, 7, 13, 19, 23, 28 | `rapid-road, shadow-feather, aero-dash, stone-wall, blue-ribbon, russian-roulette` | `1,2,3,4,5,6` | 26 (362~388) | Regular 20-min live race |
| `R-20260905-38` | 12:20 | `Bronze` | 1, 10, 13, 20, 25, 27 | `blazing-wing, last-spurter, aero-dash, marathoner, perfect-balance, wild-card` | `1,2,3,4,5,6` | 19 (372~391) | Regular 20-min live race |
| `R-20260905-39` | 12:40 | `Silver` | 5, 9, 15, 18, 25, 30 | `feather-dash, iron-heel, sprint-master, endurance, perfect-balance, dust-spur` | `1,2,3,4,5,6` | 26 (372~398) | Regular 20-min live race |
| `R-20260905-40` | 13:00 | `Gold` | 2, 6, 14, 16, 21, 29 | `thunder-strike, night-hawk, golden-crest, iron-cluck, sunny-cluck, chaos` | `1,2,3,4,5,6` | 34 (377~411) | Regular 20-min live race |
| `R-20260905-41` | 13:20 | `Diamond` | 4, 8, 11, 17, 21, 28 | `wind-runner, silent-killer, red-bullet, goliath, sunny-cluck, russian-roulette` | `1,2,3,4,5,6` | 25 (360~385) | Regular 20-min live race |
| `R-20260905-42` | 13:40 | `Championship` | 3, 7, 12, 19, 22, 28 | `rapid-road, shadow-feather, speedy-phoenix, stone-wall, even-keel, russian-roulette` | `1,2,3,4,5,6` | 26 (362~388) | Regular 20-min live race |
| `R-20260905-43` | 14:00 | `Rookie` | 1, 10, 13, 20, 22, 27 | `blazing-wing, last-spurter, aero-dash, marathoner, even-keel, wild-card` | `1,2,3,4,5,6` | 19 (372~391) | Regular 20-min live race |
| `R-20260905-44` | 14:20 | `Bronze` | 5, 9, 15, 18, 23, 30 | `feather-dash, iron-heel, sprint-master, endurance, blue-ribbon, dust-spur` | `1,2,3,4,5,6` | 26 (372~398) | Regular 20-min live race |
| `R-20260905-45` | 14:40 | `Silver` | 2, 6, 14, 16, 21, 29 | `thunder-strike, night-hawk, golden-crest, iron-cluck, sunny-cluck, chaos` | `1,2,3,4,5,6` | 34 (377~411) | Regular 20-min live race |
| `R-20260905-46` | 15:00 | `Gold` | 4, 8, 11, 19, 25, 28 | `wind-runner, silent-killer, red-bullet, stone-wall, perfect-balance, russian-roulette` | `1,2,3,4,5,6` | 25 (360~385) | Regular 20-min live race |
| `R-20260905-47` | 15:20 | `Diamond` | 3, 7, 12, 17, 21, 26 | `rapid-road, shadow-feather, speedy-phoenix, goliath, sunny-cluck, mad-rooster` | `1,2,3,4,5,6` | 26 (362~388) | Regular 20-min live race |
| `R-20260905-48` | 15:40 | `Championship` | 1, 10, 12, 20, 23, 27 | `blazing-wing, last-spurter, speedy-phoenix, marathoner, blue-ribbon, wild-card` | `1,2,3,4,5,6` | 19 (372~391) | Regular 20-min live race |
| `R-20260905-49` | 16:00 | `Rookie` | 5, 10, 15, 18, 25, 30 | `feather-dash, last-spurter, sprint-master, endurance, perfect-balance, dust-spur` | `1,2,3,4,5,6` | 26 (372~398) | Regular 20-min live race |
| `R-20260905-50` | 16:20 | `Bronze` | 2, 6, 14, 16, 21, 29 | `thunder-strike, night-hawk, golden-crest, iron-cluck, sunny-cluck, chaos` | `1,2,3,4,5,6` | 34 (377~411) | Regular 20-min live race |
| `R-20260905-51` | 16:40 | `Silver` | 4, 8, 11, 17, 25, 28 | `wind-runner, silent-killer, red-bullet, goliath, perfect-balance, russian-roulette` | `1,2,3,4,5,6` | 25 (360~385) | Regular 20-min live race |
| `R-20260905-52` | 17:00 | `Gold` | 3, 7, 12, 17, 21, 28 | `rapid-road, shadow-feather, speedy-phoenix, goliath, sunny-cluck, russian-roulette` | `1,2,3,4,5,6` | 26 (362~388) | Regular 20-min live race |
| `R-20260905-53` | 17:20 | `Diamond` | 1, 10, 12, 20, 23, 27 | `blazing-wing, last-spurter, speedy-phoenix, marathoner, blue-ribbon, wild-card` | `1,2,3,4,5,6` | 19 (372~391) | Regular 20-min live race |
| `R-20260905-54` | 17:40 | `Championship` | 5, 9, 15, 20, 24, 30 | `feather-dash, iron-heel, sprint-master, marathoner, stability, dust-spur` | `1,2,3,4,5,6` | 26 (372~398) | Regular 20-min live race |
| `R-20260905-55` | 18:00 | `Rookie` | 2, 6, 14, 16, 25, 29 | `thunder-strike, night-hawk, golden-crest, iron-cluck, perfect-balance, chaos` | `1,2,3,4,5,6` | 34 (377~411) | Regular 20-min live race |
| `R-20260905-56` | 18:20 | `Bronze` | 4, 8, 11, 17, 23, 28 | `wind-runner, silent-killer, red-bullet, goliath, blue-ribbon, russian-roulette` | `1,2,3,4,5,6` | 25 (360~385) | Regular 20-min live race |
| `R-20260905-57` | 18:40 | `Silver` | 3, 7, 13, 19, 22, 26 | `rapid-road, shadow-feather, aero-dash, stone-wall, even-keel, mad-rooster` | `1,2,3,4,5,6` | 26 (362~388) | Regular 20-min live race |
| `R-20260905-58` | 19:00 | `Gold` | 1, 9, 12, 20, 23, 27 | `blazing-wing, iron-heel, speedy-phoenix, marathoner, blue-ribbon, wild-card` | `1,2,3,4,5,6` | 19 (372~391) | Regular 20-min live race |
| `R-20260905-59` | 19:20 | `Diamond` | 5, 10, 15, 18, 21, 30 | `feather-dash, last-spurter, sprint-master, endurance, sunny-cluck, dust-spur` | `1,2,3,4,5,6` | 26 (372~398) | Regular 20-min live race |
| `R-20260905-60` | 19:40 | `Championship` | 2, 6, 14, 16, 21, 29 | `thunder-strike, night-hawk, golden-crest, iron-cluck, sunny-cluck, chaos` | `1,2,3,4,5,6` | 34 (377~411) | Regular 20-min live race |
| `R-20260905-61` | 20:00 | `Rookie` | 4, 8, 11, 17, 23, 28 | `wind-runner, silent-killer, red-bullet, goliath, blue-ribbon, russian-roulette` | `1,2,3,4,5,6` | 25 (360~385) | Regular 20-min live race |
| `R-20260905-62` | 20:20 | `Bronze` | 3, 7, 13, 17, 24, 28 | `rapid-road, shadow-feather, aero-dash, goliath, stability, russian-roulette` | `1,2,3,4,5,6` | 26 (362~388) | Regular 20-min live race |
| `R-20260905-63` | 20:40 | `Silver` | 1, 9, 12, 18, 21, 27 | `blazing-wing, iron-heel, speedy-phoenix, endurance, sunny-cluck, wild-card` | `1,2,3,4,5,6` | 19 (372~391) | Regular 20-min live race |
| `R-20260905-64` | 21:00 | `Gold` | 5, 9, 15, 20, 22, 30 | `feather-dash, iron-heel, sprint-master, marathoner, even-keel, dust-spur` | `1,2,3,4,5,6` | 26 (372~398) | Regular 20-min live race |
| `R-20260905-65` | 21:20 | `Diamond` | 2, 6, 14, 16, 21, 29 | `thunder-strike, night-hawk, golden-crest, iron-cluck, sunny-cluck, chaos` | `1,2,3,4,5,6` | 34 (377~411) | Regular 20-min live race |
| `R-20260905-66` | 21:40 | `Championship` | 4, 8, 11, 19, 25, 28 | `wind-runner, silent-killer, red-bullet, stone-wall, perfect-balance, russian-roulette` | `1,2,3,4,5,6` | 25 (360~385) | Regular 20-min live race |
| `R-20260905-67` | 22:00 | `Rookie` | 3, 7, 12, 17, 23, 26 | `rapid-road, shadow-feather, speedy-phoenix, goliath, blue-ribbon, mad-rooster` | `1,2,3,4,5,6` | 26 (362~388) | Regular 20-min live race |
| `R-20260905-68` | 22:20 | `Bronze` | 1, 10, 13, 18, 21, 27 | `blazing-wing, last-spurter, aero-dash, endurance, sunny-cluck, wild-card` | `1,2,3,4,5,6` | 19 (372~391) | Regular 20-min live race |
| `R-20260905-69` | 22:40 | `Silver` | 5, 9, 15, 18, 25, 30 | `feather-dash, iron-heel, sprint-master, endurance, perfect-balance, dust-spur` | `1,2,3,4,5,6` | 26 (372~398) | Regular 20-min live race |
| `R-20260905-70` | 23:00 | `Gold` | 2, 6, 14, 16, 24, 29 | `thunder-strike, night-hawk, golden-crest, iron-cluck, stability, chaos` | `1,2,3,4,5,6` | 34 (377~411) | Regular 20-min live race |
| `R-20260905-71` | 23:20 | `Diamond` | 4, 8, 11, 17, 22, 28 | `wind-runner, silent-killer, red-bullet, goliath, even-keel, russian-roulette` | `1,2,3,4,5,6` | 25 (360~385) | Regular 20-min live race |
| `R-20260905-72` | 23:40 | `Championship` | 3, 7, 12, 19, 23, 26 | `rapid-road, shadow-feather, speedy-phoenix, stone-wall, blue-ribbon, mad-rooster` | `1,2,3,4,5,6` | 26 (362~388) | Daily final race |

---

## 2. [격투 모드] 하루치(48회) 격투 24시간 전체 대진표 명세표

> 📥 **격투 대진표 CSV 다운로드 (48행 · 테크니션 5두 포함 30두 각 3~4회 균등 출전)**: <a href="data/02_rumble_pit_daily_matches_48.csv" download="02_rumble_pit_daily_matches_48.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 02_rumble_pit_daily_matches_48.csv 다운로드</a>

| `match_id` | `start_time` | `Corner A vs B` | `corner_a/b_style_no` | `stat_diff` | `note` |
| :---: | :---: | :--- | :---: | :---: | :--- |
| `F-20260905-01` | 00:00 | 20 Marathoner vs 11 Red Bullet | `4`(밸런서) vs `3`(인파이터) | 3 (410 vs 413) | Daily opening fight |
| `F-20260905-02` | 00:30 | 14 Golden Crest vs 16 Iron Cluck | `3`(인파이터) vs `4`(밸런서) | 0 (420 vs 420) | Regular 30-min live fight |
| `F-20260905-03` | 01:00 | 22 Even Keel vs 4 Wind Runner | `4`(밸런서) vs `1`(아웃파이터) | 6 (428 vs 422) | Regular 30-min live fight |
| `F-20260905-04` | 01:30 | 10 Last Spurter vs 21 Sunny Cluck | `2`(브롤러) vs `4`(밸런서) | 25 (465 vs 440) | Regular 30-min live fight |
| `F-20260905-05` | 02:00 | 27 Wild Card vs 1 Blazing Wing | `5`(테크니션) vs `1`(아웃파이터) | 4 (399 vs 403) | Regular 30-min live fight |
| `F-20260905-06` | 02:30 | 16 Iron Cluck vs 29 Chaos | `4`(밸런서) vs `5`(테크니션) | 6 (420 vs 414) | Regular 30-min live fight |
| `F-20260905-07` | 03:00 | 30 Dust Spur vs 3 Rapid Road | `5`(테크니션) vs `1`(아웃파이터) | 3 (395 vs 392) | Regular 30-min live fight |
| `F-20260905-08` | 03:30 | 8 Silent Killer vs 23 Blue Ribbon | `2`(브롤러) vs `4`(밸런서) | 5 (435 vs 430) | Regular 30-min live fight |
| `F-20260905-09` | 04:00 | 1 Blazing Wing vs 30 Dust Spur | `1`(아웃파이터) vs `5`(테크니션) | 8 (403 vs 395) | Regular 30-min live fight |
| `F-20260905-10` | 04:30 | 28 Russian Roulette vs 3 Rapid Road | `5`(테크니션) vs `1`(아웃파이터) | 9 (401 vs 392) | Regular 30-min live fight |
| `F-20260905-11` | 05:00 | 1 Blazing Wing vs 26 Mad Rooster | `1`(아웃파이터) vs `5`(테크니션) | 0 (403 vs 403) | Regular 30-min live fight |
| `F-20260905-12` | 05:30 | 23 Blue Ribbon vs 7 Shadow Feather | `4`(밸런서) vs `2`(브롤러) | 6 (430 vs 424) | Regular 30-min live fight |
| `F-20260905-13` | 06:00 | 23 Blue Ribbon vs 5 Feather Dash | `4`(밸런서) vs `1`(아웃파이터) | 15 (430 vs 445) | Regular 30-min live fight |
| `F-20260905-14` | 06:30 | 25 Perfect Balance vs 5 Feather Dash | `4`(밸런서) vs `1`(아웃파이터) | 11 (434 vs 445) | Regular 30-min live fight |
| `F-20260905-15` | 07:00 | 11 Red Bullet vs 29 Chaos | `3`(인파이터) vs `5`(테크니션) | 1 (413 vs 414) | Regular 30-min live fight |
| `F-20260905-16` | 07:30 | 9 Iron Heel vs 25 Perfect Balance | `2`(브롤러) vs `4`(밸런서) | 17 (451 vs 434) | Regular 30-min live fight |
| `F-20260905-17` | 08:00 | 22 Even Keel vs 8 Silent Killer | `4`(밸런서) vs `2`(브롤러) | 7 (428 vs 435) | Regular 30-min live fight |
| `F-20260905-18` | 08:30 | 17 Goliath vs 27 Wild Card | `4`(밸런서) vs `5`(테크니션) | 3 (402 vs 399) | Regular 30-min live fight |
| `F-20260905-19` | 09:00 | 20 Marathoner vs 12 Speedy Phoenix | `4`(밸런서) vs `3`(인파이터) | 1 (410 vs 409) | Regular 30-min live fight |
| `F-20260905-20` | 09:30 | 24 Stability vs 9 Iron Heel | `4`(밸런서) vs `2`(브롤러) | 16 (435 vs 451) | Regular 30-min live fight |
| `F-20260905-21` | 10:00 | 21 Sunny Cluck vs 6 Night Hawk | `4`(밸런서) vs `2`(브롤러) | 61 (440 vs 501) | Regular 30-min live fight |
| `F-20260905-22` | 10:30 | 8 Silent Killer vs 25 Perfect Balance | `2`(브롤러) vs `4`(밸런서) | 1 (435 vs 434) | Regular 30-min live fight |
| `F-20260905-23` | 11:00 | 16 Iron Cluck vs 4 Wind Runner | `4`(밸런서) vs `1`(아웃파이터) | 2 (420 vs 422) | Regular 30-min live fight |
| `F-20260905-24` | 11:30 | 7 Shadow Feather vs 22 Even Keel | `2`(브롤러) vs `4`(밸런서) | 4 (424 vs 428) | Regular 30-min live fight |
| `F-20260905-25` | 12:00 | 17 Goliath vs 28 Russian Roulette | `4`(밸런서) vs `5`(테크니션) | 1 (402 vs 401) | Regular 30-min live fight |
| `F-20260905-26` | 12:30 | 13 Aero Dash vs 2 Thunder Strike | `3`(인파이터) vs `1`(아웃파이터) | 6 (413 vs 407) | Regular 30-min live fight |
| `F-20260905-27` | 13:00 | 13 Aero Dash vs 18 Endurance | `3`(인파이터) vs `4`(밸런서) | 1 (413 vs 414) | Regular 30-min live fight |
| `F-20260905-28` | 13:30 | 6 Night Hawk vs 15 Sprint Master | `2`(브롤러) vs `3`(인파이터) | 53 (501 vs 448) | Regular 30-min live fight |
| `F-20260905-29` | 14:00 | 10 Last Spurter vs 24 Stability | `2`(브롤러) vs `4`(밸런서) | 30 (465 vs 435) | Regular 30-min live fight |
| `F-20260905-30` | 14:30 | 15 Sprint Master vs 21 Sunny Cluck | `3`(인파이터) vs `4`(밸런서) | 8 (448 vs 440) | Regular 30-min live fight |
| `F-20260905-31` | 15:00 | 15 Sprint Master vs 10 Last Spurter | `3`(인파이터) vs `2`(브롤러) | 17 (448 vs 465) | Regular 30-min live fight |
| `F-20260905-32` | 15:30 | 11 Red Bullet vs 18 Endurance | `3`(인파이터) vs `4`(밸런서) | 1 (413 vs 414) | Regular 30-min live fight |
| `F-20260905-33` | 16:00 | 29 Chaos vs 19 Stone Wall | `5`(테크니션) vs `4`(밸런서) | 0 (414 vs 414) | Regular 30-min live fight |
| `F-20260905-34` | 16:30 | 26 Mad Rooster vs 20 Marathoner | `5`(테크니션) vs `4`(밸런서) | 7 (403 vs 410) | Regular 30-min live fight |
| `F-20260905-35` | 17:00 | 24 Stability vs 6 Night Hawk | `4`(밸런서) vs `2`(브롤러) | 66 (435 vs 501) | Regular 30-min live fight |
| `F-20260905-36` | 17:30 | 7 Shadow Feather vs 16 Iron Cluck | `2`(브롤러) vs `4`(밸런서) | 4 (424 vs 420) | Regular 30-min live fight |
| `F-20260905-37` | 18:00 | 26 Mad Rooster vs 2 Thunder Strike | `5`(테크니션) vs `1`(아웃파이터) | 4 (403 vs 407) | Regular 30-min live fight |
| `F-20260905-38` | 18:30 | 19 Stone Wall vs 11 Red Bullet | `4`(밸런서) vs `3`(인파이터) | 1 (414 vs 413) | Regular 30-min live fight |
| `F-20260905-39` | 19:00 | 14 Golden Crest vs 4 Wind Runner | `3`(인파이터) vs `1`(아웃파이터) | 2 (420 vs 422) | Regular 30-min live fight |
| `F-20260905-40` | 19:30 | 12 Speedy Phoenix vs 2 Thunder Strike | `3`(인파이터) vs `1`(아웃파이터) | 2 (409 vs 407) | Regular 30-min live fight |
| `F-20260905-41` | 20:00 | 14 Golden Crest vs 18 Endurance | `3`(인파이터) vs `4`(밸런서) | 6 (420 vs 414) | Regular 30-min live fight |
| `F-20260905-42` | 20:30 | 13 Aero Dash vs 19 Stone Wall | `3`(인파이터) vs `4`(밸런서) | 1 (413 vs 414) | Regular 30-min live fight |
| `F-20260905-43` | 21:00 | 6 Night Hawk vs 5 Feather Dash | `2`(브롤러) vs `1`(아웃파이터) | 56 (501 vs 445) | Regular 30-min live fight |
| `F-20260905-44` | 21:30 | 12 Speedy Phoenix vs 26 Mad Rooster | `3`(인파이터) vs `5`(테크니션) | 6 (409 vs 403) | Regular 30-min live fight |
| `F-20260905-45` | 22:00 | 9 Iron Heel vs 21 Sunny Cluck | `2`(브롤러) vs `4`(밸런서) | 11 (451 vs 440) | Regular 30-min live fight |
| `F-20260905-46` | 22:30 | 27 Wild Card vs 3 Rapid Road | `5`(테크니션) vs `1`(아웃파이터) | 7 (399 vs 392) | Regular 30-min live fight |
| `F-20260905-47` | 23:00 | 30 Dust Spur vs 17 Goliath | `5`(테크니션) vs `4`(밸런서) | 7 (395 vs 402) | Regular 30-min live fight |
| `F-20260905-48` | 23:30 | 28 Russian Roulette vs 1 Blazing Wing | `5`(테크니션) vs `1`(아웃파이터) | 2 (401 vs 403) | Daily final fight |

---

## 3. [선수 마스터 데이터] 3개 모드 전용 30두 선수 데이터 세트

### 3.1 [육성 모드] 선수 기본 능력치 (1차 스탯) 데이터 세트

> 📥 **CSV 다운로드 (30행 · `race_style_no` / `fight_style_no` 연결)**: <a href="data/03_roosters_base_stats_1st.csv" download="03_roosters_base_stats_1st.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 03_roosters_base_stats_1st.csv 다운로드</a>

| `rooster_no` | `rooster_id` | `rooster_name` | `race_style_no` | `fight_style_no` | `str` | `dex` | `vit` | `men` | `lck` | `pot` | `base_stat_total` | `color_base` | `color_sub` |
| :-: | :--- | :--- | :---: | :---: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :---: | :---: |
| 1 | `blazing-wing` | Blazing Wing | 1 (도주) | 1 (아웃파이터) | 56 | 77 | 54 | 43 | 68 | 85 | 383 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#232024;"></span>`#232024` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#B83A2D;"></span>`#B83A2D` |
| 2 | `thunder-strike` | Thunder Strike | 1 (도주) | 1 (아웃파이터) | 55 | 83 | 47 | 45 | 75 | 91 | 396 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#D49B2A;"></span>`#D49B2A` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#7A2824;"></span>`#7A2824` |
| 3 | `rapid-road` | Rapid Road | 1 (도주) | 1 (아웃파이터) | 35 | 68 | 63 | 42 | 83 | 91 | 382 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#C86A2B;"></span>`#C86A2B` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#EBD29B;"></span>`#EBD29B` |
| 4 | `wind-runner` | Wind Runner | 1 (도주) | 1 (아웃파이터) | 62 | 80 | 53 | 48 | 43 | 88 | 374 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#5F7D95;"></span>`#5F7D95` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#D9E2EA;"></span>`#D9E2EA` |
| 5 | `feather-dash` | Feather Dash | 1 (도주) | 1 (아웃파이터) | 75 | 91 | 44 | 47 | 29 | 99 | 385 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#ECE6DA;"></span>`#ECE6DA` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#A8BDB5;"></span>`#A8BDB5` |
| 6 | `night-hawk` | Night Hawk | 2 (추입) | 2 (브롤러) | 84 | 52 | 81 | 70 | 12 | 92 | 391 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#1F242D;"></span>`#1F242D` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#4E3D6B;"></span>`#4E3D6B` |
| 7 | `shadow-feather` | Shadow Feather | 2 (추입) | 2 (브롤러) | 71 | 41 | 74 | 50 | 58 | 82 | 376 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#3D3A3C;"></span>`#3D3A3C` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#B85A2A;"></span>`#B85A2A` |
| 8 | `silent-killer` | Silent Killer | 2 (추입) | 2 (브롤러) | 80 | 37 | 66 | 58 | 48 | 88 | 377 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#3A2433;"></span>`#3A2433` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#1E2024;"></span>`#1E2024` |
| 9 | `iron-heel` | Iron Heel | 2 (추입) | 2 (브롤러) | 64 | 55 | 80 | 50 | 36 | 88 | 373 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#6E7480;"></span>`#6E7480` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#A6845E;"></span>`#A6845E` |
| 10 | `last-spurter` | Last Spurter | 2 (추입) | 2 (브롤러) | 79 | 52 | 72 | 63 | 19 | 87 | 372 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#7D2622;"></span>`#7D2622` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#381E1C;"></span>`#381E1C` |
| 11 | `red-bullet` | Red Bullet | 3 (선행) | 3 (인파이터) | 64 | 73 | 59 | 46 | 48 | 81 | 371 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#A83B32;"></span>`#A83B32` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#DED7CC;"></span>`#DED7CC` |
| 12 | `speedy-phoenix` | Speedy Phoenix | 3 (선행) | 3 (인파이터) | 59 | 75 | 54 | 51 | 46 | 83 | 368 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#BA4F2D;"></span>`#BA4F2D` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#D9A74A;"></span>`#D9A74A` |
| 13 | `aero-dash` | Aero Dash | 3 (선행) | 3 (인파이터) | 74 | 65 | 56 | 48 | 63 | 82 | 388 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#7A94A8;"></span>`#7A94A8` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#F0EBE1;"></span>`#F0EBE1` |
| 14 | `golden-crest` | Golden Crest | 3 (선행) | 3 (인파이터) | 52 | 82 | 57 | 48 | 48 | 90 | 377 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#C99A3B;"></span>`#C99A3B` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#8F2D26;"></span>`#8F2D26` |
| 15 | `sprint-master` | Sprint Master | 3 (선행) | 3 (인파이터) | 67 | 83 | 60 | 52 | 23 | 91 | 376 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#27574B;"></span>`#27574B` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#E5DFD2;"></span>`#E5DFD2` |
| 16 | `iron-cluck` | Iron Cluck | 4 (자재) | 4 (밸런서) | 61 | 63 | 71 | 50 | 43 | 79 | 367 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#9FA6AD;"></span>`#9FA6AD` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#354352;"></span>`#354352` |
| 17 | `goliath` | Goliath | 4 (자재) | 4 (밸런서) | 56 | 54 | 72 | 46 | 58 | 80 | 366 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#6E3F24;"></span>`#6E3F24` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#C48F56;"></span>`#C48F56` |
| 18 | `endurance` | Endurance | 4 (자재) | 4 (밸런서) | 64 | 67 | 65 | 52 | 37 | 75 | 360 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#2E5242;"></span>`#2E5242` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#C9A44C;"></span>`#C9A44C` |
| 19 | `stone-wall` | Stone Wall | 4 (자재) | 4 (밸런서) | 56 | 52 | 77 | 44 | 57 | 85 | 371 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#444B54;"></span>`#444B54` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#9A9E9F;"></span>`#9A9E9F` |
| 20 | `marathoner` | Marathoner | 4 (자재) | 4 (밸런서) | 61 | 66 | 66 | 51 | 41 | 74 | 359 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#2C4363;"></span>`#2C4363` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#222730;"></span>`#222730` |
| 21 | `sunny-cluck` | Sunny Cluck | 5 (선입) | 4 (밸런서) | 74 | 74 | 67 | 47 | 23 | 82 | 367 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#D8A47F;"></span>`#D8A47F` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#F3E7CE;"></span>`#F3E7CE` |
| 22 | `even-keel` | Even Keel | 5 (선입) | 4 (밸런서) | 65 | 74 | 66 | 47 | 34 | 82 | 368 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#5B7366;"></span>`#5B7366` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#E6E2D8;"></span>`#E6E2D8` |
| 23 | `blue-ribbon` | Blue Ribbon | 5 (선입) | 4 (밸런서) | 72 | 70 | 63 | 52 | 29 | 80 | 366 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#2E4A6F;"></span>`#2E4A6F` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#D6AD4E;"></span>`#D6AD4E` |
| 24 | `stability` | Stability | 5 (선입) | 4 (밸런서) | 64 | 72 | 72 | 49 | 28 | 80 | 365 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#6A745C;"></span>`#6A745C` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#D9D2C5;"></span>`#D9D2C5` |
| 25 | `perfect-balance` | Perfect Balance | 5 (선입) | 4 (밸런서) | 67 | 75 | 63 | 52 | 29 | 83 | 369 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#285C60;"></span>`#285C60` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#C4634C;"></span>`#C4634C` |
| 26 | `mad-rooster` | Mad Rooster | 6 (변칙) | 5 (테크니션) | 71 | 57 | 49 | 59 | 63 | 79 | 378 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#8E2944;"></span>`#8E2944` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#242226;"></span>`#242226` |
| 27 | `wild-card` | Wild Card | 6 (변칙) | 5 (테크니션) | 40 | 61 | 64 | 51 | 78 | 86 | 380 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#5C3B66;"></span>`#5C3B66` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#B89B42;"></span>`#B89B42` |
| 28 | `russian-roulette` | Russian Roulette | 6 (변칙) | 5 (테크니션) | 82 | 49 | 41 | 54 | 77 | 90 | 393 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#6B1D2A;"></span>`#6B1D2A` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#3B4D61;"></span>`#3B4D61` |
| 29 | `chaos` | Chaos | 6 (변칙) | 5 (테크니션) | 38 | 69 | 68 | 42 | 89 | 97 | 403 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#3D2952;"></span>`#3D2952` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#A86B8C;"></span>`#A86B8C` |
| 30 | `dust-spur` | Dust Spur | 6 (변칙) | 5 (테크니션) | 34 | 57 | 59 | 55 | 87 | 95 | 387 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#B88A3E;"></span>`#B88A3E` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#8C4E27;"></span>`#8C4E27` |

---

### 3.2 [경주 모드] 경주 스타일 마스터 (6종) 및 선수 경주 능력치 (Derby Race)

#### 3.2.1 경주 주행 스타일 마스터 (6종 · 3열)

> 📥 **경주 스타일 마스터 CSV 다운로드 (시스템용 3열 · 6행)**: <a href="data/08_derby_race_style_master.csv" download="08_derby_race_style_master.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 08 경주 스타일 CSV 다운로드</a>

| `style_no` | `style_id` | `style_name` | 한글명 |
| :-: | :---: | :--- | :---: |
| **1** | `runner` | Front Runner | 도주 |
| **2** | `closer` | Late Closer | 추입 |
| **3** | `leader` | Stalker Leader | 선행 |
| **4** | `versatile` | Versatile Pacer | 자재 |
| **5** | `pace_setter` | Mid-Pack Setter | 선입 |
| **6** | `trickster` | Wildcard Trickster | 변칙 |

#### 3.2.2 선수 경주 능력치 (Derby Race 2차 스탯 30두)

> 📥 **경주 선수 능력치 CSV 다운로드 (30행 · `race_style_no` 연결)**: <a href="data/04_roosters_derby_stats_2nd.csv" download="04_roosters_derby_stats_2nd.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 04 경주 능력치 CSV 다운로드</a>

| `rooster_no` | `rooster_id` | `rooster_name` | `race_style_no` | `speed` | `start` | `stamina` | `focus` | `temper` | `guts` | `color_base` | `color_sub` |
| :-: | :--- | :--- | :---: | :-: | :-: | :-: | :-: | :-: | :-: | :---: | :---: |
| 1 | `blazing-wing` | Blazing Wing | 1 (도주) | 75 | 84 | 54 | 62 | 59 | 55 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#232024;"></span>`#232024` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#B83A2D;"></span>`#B83A2D` |
| 2 | `thunder-strike` | Thunder Strike | 1 (도주) | 79 | 90 | 51 | 66 | 63 | 55 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#D49B2A;"></span>`#D49B2A` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#7A2824;"></span>`#7A2824` |
| 3 | `rapid-road` | Rapid Road | 1 (도주) | 66 | 81 | 60 | 60 | 63 | 58 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#C86A2B;"></span>`#C86A2B` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#EBD29B;"></span>`#EBD29B` |
| 4 | `wind-runner` | Wind Runner | 1 (도주) | 79 | 81 | 55 | 66 | 46 | 58 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#5F7D95;"></span>`#5F7D95` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#D9E2EA;"></span>`#D9E2EA` |
| 5 | `feather-dash` | Feather Dash | 1 (도주) | 91 | 87 | 52 | 71 | 40 | 57 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#ECE6DA;"></span>`#ECE6DA` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#A8BDB5;"></span>`#A8BDB5` |
| 6 | `night-hawk` | Night Hawk | 2 (추입) | 70 | 43 | 85 | 69 | 38 | 86 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#1F242D;"></span>`#1F242D` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#4E3D6B;"></span>`#4E3D6B` |
| 7 | `shadow-feather` | Shadow Feather | 2 (추입) | 58 | 44 | 75 | 54 | 59 | 72 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#3D3A3C;"></span>`#3D3A3C` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#B85A2A;"></span>`#B85A2A` |
| 8 | `silent-killer` | Silent Killer | 2 (추입) | 60 | 39 | 73 | 58 | 56 | 74 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#3A2433;"></span>`#3A2433` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#1E2024;"></span>`#1E2024` |
| 9 | `iron-heel` | Iron Heel | 2 (추입) | 64 | 50 | 80 | 59 | 44 | 75 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#6E7480;"></span>`#6E7480` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#A6845E;"></span>`#A6845E` |
| 10 | `last-spurter` | Last Spurter | 2 (추입) | 67 | 44 | 77 | 65 | 40 | 79 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#7D2622;"></span>`#7D2622` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#381E1C;"></span>`#381E1C` |
| 11 | `red-bullet` | Red Bullet | 3 (선행) | 74 | 74 | 61 | 61 | 51 | 62 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#A83B32;"></span>`#A83B32` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#DED7CC;"></span>`#DED7CC` |
| 12 | `speedy-phoenix` | Speedy Phoenix | 3 (선행) | 74 | 75 | 59 | 65 | 50 | 63 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#BA4F2D;"></span>`#BA4F2D` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#D9A74A;"></span>`#D9A74A` |
| 13 | `aero-dash` | Aero Dash | 3 (선행) | 73 | 71 | 60 | 60 | 62 | 62 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#7A94A8;"></span>`#7A94A8` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#F0EBE1;"></span>`#F0EBE1` |
| 14 | `golden-crest` | Golden Crest | 3 (선행) | 77 | 81 | 62 | 67 | 49 | 64 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#C99A3B;"></span>`#C99A3B` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#8F2D26;"></span>`#8F2D26` |
| 15 | `sprint-master` | Sprint Master | 3 (선행) | 82 | 77 | 65 | 69 | 38 | 67 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#27574B;"></span>`#27574B` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#E5DFD2;"></span>`#E5DFD2` |
| 16 | `iron-cluck` | Iron Cluck | 4 (자재) | 68 | 61 | 74 | 64 | 48 | 62 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#9FA6AD;"></span>`#9FA6AD` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#354352;"></span>`#354352` |
| 17 | `goliath` | Goliath | 4 (자재) | 62 | 57 | 74 | 59 | 55 | 61 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#6E3F24;"></span>`#6E3F24` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#C48F56;"></span>`#C48F56` |
| 18 | `endurance` | Endurance | 4 (자재) | 70 | 62 | 70 | 65 | 45 | 61 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#2E5242;"></span>`#2E5242` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#C9A44C;"></span>`#C9A44C` |
| 19 | `stone-wall` | Stone Wall | 4 (자재) | 62 | 56 | 78 | 59 | 54 | 62 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#444B54;"></span>`#444B54` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#9A9E9F;"></span>`#9A9E9F` |
| 20 | `marathoner` | Marathoner | 4 (자재) | 68 | 62 | 71 | 64 | 47 | 60 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#2C4363;"></span>`#2C4363` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#222730;"></span>`#222730` |
| 21 | `sunny-cluck` | Sunny Cluck | 5 (선입) | 80 | 69 | 66 | 64 | 38 | 60 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#D8A47F;"></span>`#D8A47F` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#F3E7CE;"></span>`#F3E7CE` |
| 22 | `even-keel` | Even Keel | 5 (선입) | 77 | 71 | 65 | 64 | 43 | 60 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#5B7366;"></span>`#5B7366` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#E6E2D8;"></span>`#E6E2D8` |
| 23 | `blue-ribbon` | Blue Ribbon | 5 (선입) | 77 | 67 | 64 | 65 | 42 | 61 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#2E4A6F;"></span>`#2E4A6F` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#D6AD4E;"></span>`#D6AD4E` |
| 24 | `stability` | Stability | 5 (선입) | 75 | 68 | 69 | 64 | 39 | 62 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#6A745C;"></span>`#6A745C` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#D9D2C5;"></span>`#D9D2C5` |
| 25 | `perfect-balance` | Perfect Balance | 5 (선입) | 78 | 71 | 65 | 67 | 41 | 62 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#285C60;"></span>`#285C60` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#C4634C;"></span>`#C4634C` |
| 26 | `mad-rooster` | Mad Rooster | 6 (변칙) | 68 | 63 | 57 | 62 | 72 | 57 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#8E2944;"></span>`#8E2944` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#242226;"></span>`#242226` |
| 27 | `wild-card` | Wild Card | 6 (변칙) | 62 | 70 | 66 | 61 | 73 | 59 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#5C3B66;"></span>`#5C3B66` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#B89B42;"></span>`#B89B42` |
| 28 | `russian-roulette` | Russian Roulette | 6 (변칙) | 69 | 62 | 53 | 60 | 81 | 54 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#6B1D2A;"></span>`#6B1D2A` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#3B4D61;"></span>`#3B4D61` |
| 29 | `chaos` | Chaos | 6 (변칙) | 67 | 79 | 69 | 61 | 77 | 58 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#3D2952;"></span>`#3D2952` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#A86B8C;"></span>`#A86B8C` |
| 30 | `dust-spur` | Dust Spur | 6 (변칙) | 60 | 70 | 65 | 64 | 78 | 61 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#B88A3E;"></span>`#B88A3E` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#8C4E27;"></span>`#8C4E27` |

---

### 3.3 [격투 모드] 격투 스타일 마스터 (5종) 및 선수 격투 능력치 (Rumble Pit)

#### 3.3.1 격투 스타일 마스터 (5종 · 3열)

> 📥 **격투 스타일 마스터 CSV 다운로드 (시스템용 3열 · 5행)**: <a href="data/09_rumble_pit_style_master.csv" download="09_rumble_pit_style_master.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 09 격투 스타일 CSV 다운로드</a>

| `style_no` | `style_id` | `style_name` | 한글명 |
| :-: | :---: | :--- | :---: |
| **1** | `outfighter` | Outfighter | 아웃파이터 |
| **2** | `brawler` | Brawler | 브롤러 |
| **3** | `infighter` | Infighter | 인파이터 |
| **4** | `balanced` | Balanced | 밸런서 |
| **5** | `technician` | Technician | 테크니션 |

#### 3.3.2 선수 격투 능력치 (Rumble Pit 2차 스탯 30두)

> 📥 **격투 선수 능력치 CSV 다운로드 (30행 · `fight_style_no` 연결)**: <a href="data/05_roosters_pit_stats_2nd.csv" download="05_roosters_pit_stats_2nd.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 05 격투 능력치 CSV 다운로드</a>

| `rooster_no` | `rooster_id` | `rooster_name` | `fight_style_no` | `pow` | `def` | `max_hp` | `rec` | `tec` | `grt` | `color_base` | `color_sub` |
| :-: | :--- | :--- | :---: | :-: | :-: | :-: | :-: | :-: | :-: | :---: | :---: |
| 1 | `blazing-wing` | Blazing Wing | 1 (아웃파이터) | 63 | 72 | 822 | 60 | 72 | 54 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#232024;"></span>`#232024` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#B83A2D;"></span>`#B83A2D` |
| 2 | `thunder-strike` | Thunder Strike | 1 (아웃파이터) | 65 | 76 | 762 | 58 | 77 | 55 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#D49B2A;"></span>`#D49B2A` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#7A2824;"></span>`#7A2824` |
| 3 | `rapid-road` | Rapid Road | 1 (아웃파이터) | 50 | 63 | 882 | 65 | 70 | 56 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#C86A2B;"></span>`#C86A2B` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#EBD29B;"></span>`#EBD29B` |
| 4 | `wind-runner` | Wind Runner | 1 (아웃파이터) | 68 | 76 | 830 | 62 | 76 | 57 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#5F7D95;"></span>`#5F7D95` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#D9E2EA;"></span>`#D9E2EA` |
| 5 | `feather-dash` | Feather Dash | 1 (아웃파이터) | 80 | 88 | 788 | 59 | 83 | 57 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#ECE6DA;"></span>`#ECE6DA` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#A8BDB5;"></span>`#A8BDB5` |
| 6 | `night-hawk` | Night Hawk | 2 (브롤러) | 87 | 75 | 1162 | 80 | 66 | 77 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#1F242D;"></span>`#1F242D` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#4E3D6B;"></span>`#4E3D6B` |
| 7 | `shadow-feather` | Shadow Feather | 2 (브롤러) | 75 | 63 | 1046 | 68 | 53 | 61 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#3D3A3C;"></span>`#3D3A3C` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#B85A2A;"></span>`#B85A2A` |
| 8 | `silent-killer` | Silent Killer | 2 (브롤러) | 81 | 65 | 996 | 68 | 56 | 66 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#3A2433;"></span>`#3A2433` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#1E2024;"></span>`#1E2024` |
| 9 | `iron-heel` | Iron Heel | 2 (브롤러) | 75 | 69 | 1104 | 73 | 60 | 64 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#6E7480;"></span>`#6E7480` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#A6845E;"></span>`#A6845E` |
| 10 | `last-spurter` | Last Spurter | 2 (브롤러) | 83 | 72 | 1052 | 72 | 63 | 70 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#7D2622;"></span>`#7D2622` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#381E1C;"></span>`#381E1C` |
| 11 | `red-bullet` | Red Bullet | 3 (인파이터) | 74 | 68 | 880 | 60 | 67 | 56 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#A83B32;"></span>`#A83B32` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#DED7CC;"></span>`#DED7CC` |
| 12 | `speedy-phoenix` | Speedy Phoenix | 3 (인파이터) | 72 | 68 | 824 | 59 | 70 | 58 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#BA4F2D;"></span>`#BA4F2D` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#D9A74A;"></span>`#D9A74A` |
| 13 | `aero-dash` | Aero Dash | 3 (인파이터) | 79 | 67 | 872 | 59 | 65 | 56 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#7A94A8;"></span>`#7A94A8` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#F0EBE1;"></span>`#F0EBE1` |
| 14 | `golden-crest` | Golden Crest | 3 (인파이터) | 71 | 71 | 854 | 61 | 74 | 58 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#C99A3B;"></span>`#C99A3B` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#8F2D26;"></span>`#8F2D26` |
| 15 | `sprint-master` | Sprint Master | 3 (인파이터) | 80 | 76 | 916 | 64 | 76 | 61 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#27574B;"></span>`#27574B` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#E5DFD2;"></span>`#E5DFD2` |
| 16 | `iron-cluck` | Iron Cluck | 4 (밸런서) | 65 | 66 | 990 | 66 | 64 | 60 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#9FA6AD;"></span>`#9FA6AD` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#354352;"></span>`#354352` |
| 17 | `goliath` | Goliath | 4 (밸런서) | 60 | 60 | 992 | 66 | 59 | 58 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#6E3F24;"></span>`#6E3F24` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#C48F56;"></span>`#C48F56` |
| 18 | `endurance` | Endurance | 4 (밸런서) | 67 | 68 | 928 | 63 | 65 | 59 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#2E5242;"></span>`#2E5242` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#C9A44C;"></span>`#C9A44C` |
| 19 | `stone-wall` | Stone Wall | 4 (밸런서) | 61 | 60 | 1052 | 69 | 60 | 59 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#444B54;"></span>`#444B54` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#9A9E9F;"></span>`#9A9E9F` |
| 20 | `marathoner` | Marathoner | 4 (밸런서) | 65 | 66 | 930 | 63 | 64 | 59 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#2C4363;"></span>`#2C4363` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#222730;"></span>`#222730` |
| 21 | `sunny-cluck` | Sunny Cluck | 4 (밸런서) | 76 | 76 | 982 | 64 | 68 | 58 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#D8A47F;"></span>`#D8A47F` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#F3E7CE;"></span>`#F3E7CE` |
| 22 | `even-keel` | Even Keel | 4 (밸런서) | 70 | 73 | 954 | 64 | 68 | 58 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#5B7366;"></span>`#5B7366` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#E6E2D8;"></span>`#E6E2D8` |
| 23 | `blue-ribbon` | Blue Ribbon | 4 (밸런서) | 73 | 73 | 934 | 63 | 68 | 60 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#2E4A6F;"></span>`#2E4A6F` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#D6AD4E;"></span>`#D6AD4E` |
| 24 | `stability` | Stability | 4 (밸런서) | 69 | 71 | 1008 | 67 | 68 | 60 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#6A745C;"></span>`#6A745C` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#D9D2C5;"></span>`#D9D2C5` |
| 25 | `perfect-balance` | Perfect Balance | 4 (밸런서) | 72 | 74 | 930 | 64 | 71 | 60 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#285C60;"></span>`#285C60` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#C4634C;"></span>`#C4634C` |
| 26 | `mad-rooster` | Mad Rooster | 5 (테크니션) | 70 | 63 | 790 | 58 | 72 | 61 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#8E2944;"></span>`#8E2944` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#242226;"></span>`#242226` |
| 27 | `wild-card` | Wild Card | 5 (테크니션) | 53 | 57 | 892 | 65 | 74 | 61 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#5C3B66;"></span>`#5C3B66` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#B89B42;"></span>`#B89B42` |
| 28 | `russian-roulette` | Russian Roulette | 5 (테크니션) | 77 | 64 | 754 | 55 | 71 | 59 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#6B1D2A;"></span>`#6B1D2A` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#3B4D61;"></span>`#3B4D61` |
| 29 | `chaos` | Chaos | 5 (테크니션) | 56 | 62 | 950 | 66 | 77 | 58 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#3D2952;"></span>`#3D2952` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#A86B8C;"></span>`#A86B8C` |
| 30 | `dust-spur` | Dust Spur | 5 (테크니션) | 51 | 55 | 848 | 65 | 76 | 64 | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#B88A3E;"></span>`#B88A3E` | <span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid rgba(128,128,128,0.5);vertical-align:middle;margin-right:6px;background:#8C4E27;"></span>`#8C4E27` |

---

### 3.4 [기획 참조용] 통합 스타일 마스터 (가중치·Bias 전체)

> 📥 **기획 참조용 통합 스타일 CSV 다운로드 (11행 · 가중치/Bias 포함)**: <a href="data/07_style_master.csv" download="07_style_master.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 07 기획참조 통합 CSV 다운로드</a>

| `mode` | `style_no` | `style_id` | `style_name` | `primary_stat_1/2` | `bias_1..6` | `weight_rule` | `noise_max_sec` |
| :---: | :-: | :---: | :--- | :---: | :---: | :--- | :-: |
| `derby_race` | 1 | `runner` | Front Runner | `start`, `speed` | `3, 8, -4, 0, -2, 0` | `start:0.40;speed:0.40;stamina:0.20` | 1.20 |
| `derby_race` | 2 | `closer` | Late Closer | `guts`, `stamina` | `0, -5, 4, 0, 0, 8` | `guts:0.40;stamina:0.40;speed:0.20` | 1.20 |
| `derby_race` | 3 | `leader` | Stalker Leader | `start`, `guts` | `2, 5, 0, 0, 0, 5` | `start:0.35;guts:0.35;speed:0.30` | 1.20 |
| `derby_race` | 4 | `versatile` | Versatile Pacer | `stamina`, `focus` | `2, 0, 6, 4, 0, 0` | `stamina:0.50;focus:0.30;speed:0.20` | 1.20 |
| `derby_race` | 5 | `pace_setter` | Mid-Pack Setter | `speed`, `focus` | `4, 4, 0, 2, 0, 0` | `speed:0.30;focus:0.30;stamina:0.20;guts:0.20` | 1.20 |
| `derby_race` | 6 | `trickster` | Wildcard Trickster | `temper`, `speed` | `2, 3, 0, 0, 8, -3` | `temper:0.50;speed:0.30;start:0.20` | 1.50 |
| `rumble_pit` | 1 | `outfighter` | Outfighter | `tec`, `rec` | `-3, 0, 0, 3, 3, 0` | `range:mid_long;evade_focus` | 0.00 |
| `rumble_pit` | 2 | `brawler` | Brawler | `pow`, `def` | `8, 5, 0, 0, -3, 0` | `range:close;heavy_strike` | 0.00 |
| `rumble_pit` | 3 | `infighter` | Infighter | `pow`, `tec` | `5, -4, 0, 0, 0, 0` | `range:close;rush_combo` | 0.00 |
| `rumble_pit` | 4 | `balanced` | Balanced | `pow`, `def` | `0, 0, 0, 0, 0, 0` | `range:all;hybrid_guard` | 0.00 |
| `rumble_pit` | 5 | `technician` | Technician | `tec`, `grt` | `0, -3, 0, 0, 8, 0` | `range:mid;counter_parry` | 0.00 |

---

<a id="egg-gacha-master"></a>
## 4. [알 가차 모드] 획득 가능 알 65종 마스터 데이터 명세표

### 4.1 알 뽑기 65종 전체 마스터 데이터 세트

> 📥 **CSV 다운로드 (65행)**: <a href="data/06_egg_gacha_master_list_65.csv" download="06_egg_gacha_master_list_65.csv" style="display:inline-block;padding:4px 10px;border-radius:6px;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:0.85em;">⬇️ 06_egg_gacha_master_list_65.csv 다운로드</a>

* **기획 수량 규칙**: 무료 알 30종(`NAT`, 통합 3스템프) + 유료 알 35종(`PAID_T1` 20종 / `PAID_T2` 10종 / `PAID_T3` 5종) 총 65종 마스터 구축
* **VIP 라운지 단일 포인트 단가**: 무료 알(`NAT`) 미지원 (`vip_available=false`), 유료 가차 일괄 `100 Points` ($1.00, 10연 1,000P 천장 `PAID_T3` 1개 확정), 직구 `PAID_T1=100P` / `PAID_T2=300P` / `PAID_T3` 가차·천장 전용
* **유효 확률 합계 검증**: 무료풀 `2.333% × 30 = 69.990%`, 유료풀 `T1(3.333%×20) + T2(2.667%×10) + T3(1.333%×5) = 99.995%`

| `egg_id` | `egg_name` | `tier_code` | 모바일 가격 (`gem / gold`) | VIP 라운지 (`gacha / direct P`) | `pot_min~max` | `hatch_sec` | `tier_weight_pct` | `effective_prob_pct` | `note` |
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
