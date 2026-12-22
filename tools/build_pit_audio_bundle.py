#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ROOSTER RUMBLE: Rumble Pit v2.3.0 전체 음원 ZIP 번들 생성기
- 원본 MP3 파일은 읽기 전용으로만 접근 (수정·재인코딩·덮어쓰기 금지)
- zipfile.ZIP_STORED 사용 (MP3 무손실·고속 패키징)
- 번들 내 AUDIO_MANIFEST_v2.3.0.csv (UTF-8 with BOM, Excel 호환) 포함
"""

import csv
import io
import sys
import zipfile
from pathlib import Path

if sys.platform.startswith("win"):
    try:
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8")
    except Exception:
        pass

ROOT_DIR = Path(__file__).resolve().parent.parent
BUNDLE_NAME = "Rumble_Pit_Audio_All_v2.3.0"
ZIP_PATH = ROOT_DIR / "assets" / "audio" / "pit" / f"{BUNDLE_NAME}.zip"

# (zip_subfolder, src_rel_path, audio_id, category, source_type, seq_ids, cue_ids, status, usage_note)
AUDIO_ENTRIES = [
    # 1. BGM (1)
    ("bgm", "assets/audio/pit/bgm/bgm_pit_fight.mp3", "BGM_PIT_FIGHT", "bgm", "PIT_DEDICATED",
     "SEQ_B01~SEQ_E02", "F01~F34", "ACTIVE", "150 BPM 배틀 오케스트라 (EQ 카빙 1.5~4.2kHz -3.2dB)"),

    # 2. Dedicated SFX (28 MP3 = 26종)
    ("sfx", "assets/audio/pit/sfx/sfx_pit_hit_poke.mp3", "SFX_PIT_HIT_POKE", "attack", "PIT_DEDICATED",
     "SEQ_B01;SEQ_B02", "F03;F04", "ACTIVE", "[공1] 전진 부리 속사 3연타 (190Hz HPF)"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_hit_spur.mp3", "SFX_PIT_HIT_SPUR", "attack", "PIT_DEDICATED",
     "SEQ_B02;SEQ_C04;SEQ_E01", "F03;F04;F27", "ACTIVE", "[공2] 낮은 발톱 할퀴기 (슬라이스+킥)"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_hit_wing.mp3", "SFX_PIT_HIT_WING", "attack", "PIT_DEDICATED",
     "SEQ_B03;SEQ_B04", "F03;F05", "ACTIVE", "[공3/공4] 비상 발톱 급습·광폭 난타"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_hit_crit.mp3", "SFX_PIT_HIT_CRIT", "attack", "PIT_DEDICATED",
     "SEQ_B02;SEQ_B03;SEQ_B04;SEQ_C01;SEQ_C03;SEQ_C04;SEQ_D01;SEQ_E01", "F05;F28;F29", "ACTIVE", "치명타 강타·가드 브레이크 파열"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_hit_gen.mp3", "SFX_PIT_HIT_GEN", "attack", "PIT_DEDICATED",
     "SEQ_C03;SEQ_D02", "F03;F27;F28", "ACTIVE", "범용 기본 정타·동시 격돌(Clash)"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_guard.mp3", "SFX_PIT_GUARD", "defense", "PIT_DEDICATED",
     "SEQ_C02;SEQ_D01", "F03;F29", "ACTIVE", "[방1] 깃털 부풀려 버티기·UI 코너 선택 겸용"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_guard_gen.mp3", "SFX_PIT_GUARD_GEN", "defense", "PIT_DEDICATED",
     "SEQ_C04", "F32", "ACTIVE", "[방3] 맞발톱 쳐내기 무금속 각질 패리"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_dodge.mp3", "SFX_PIT_DODGE", "defense", "PIT_DEDICATED",
     "SEQ_C01", "F12;H01", "ACTIVE", "[방2] 납작 엎드리기·[이5] 사이드 홉"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_miss.mp3", "SFX_PIT_MISS", "defense", "PIT_DEDICATED",
     "SEQ_B01;SEQ_C01", "F12", "ACTIVE", "공격 빗나감 (Whiff 무진동 큐)"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_grab_pin.mp3", "SFX_PIT_GRAB_PIN", "special_combat", "PIT_DEDICATED",
     "SEQ_D02;SEQ_D03", "F33;F34", "ACTIVE", "[특공 F33-1] 머리 잡아 고정 체결"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_slam.mp3", "SFX_PIT_SLAM", "special_combat", "PIT_DEDICATED",
     "SEQ_D02", "F33", "ACTIVE", "[특공 F33-2] 바닥 찍기 본타격 (5중 레이어)"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_grab_miss.mp3", "SFX_PIT_GRAB_MISS", "special_combat", "PIT_DEDICATED",
     "SEQ_D02", "F33", "ACTIVE", "[특공 F33-3] 잡기 실패·헛잡기 캔슬"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_grab_escape.mp3", "SFX_PIT_GRAB_ESCAPE", "special_combat", "PIT_DEDICATED",
     "SEQ_D03", "F34", "ACTIVE", "[특방 F34-1] 잡힌 머리 풀기 회전 탈출"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_break.mp3", "SFX_PIT_BREAK", "special_combat", "PIT_DEDICATED",
     "SEQ_D03", "F34", "ACTIVE", "[특방 F34-2] 머리 풀고 1.8x 역습 반격"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_groggy.mp3", "SFX_PIT_GROGGY", "special_combat", "PIT_DEDICATED",
     "SEQ_C04;SEQ_D01;SEQ_D02", "F30", "ACTIVE", "스탠딩 그로기 (F30·어지럼 및 비틀거림)"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_knockdown.mp3", "SFX_PIT_KNOCKDOWN", "status", "PIT_DEDICATED",
     "SEQ_B04;SEQ_D02;SEQ_F01", "F13;F14", "ACTIVE", "일반 넉다운(15_Down_Land_30f)/즉시 KO 다운(13_Down_Land_60f)"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_last_stand.mp3", "SFX_PIT_LAST_STAND", "status", "PIT_DEDICATED",
     "SEQ_E01", "F10", "ACTIVE", "투지 버티기 1 HP 생존 (OUTCOME_R2_KO_LAST_STAND ~1.0%)"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_wall_impact.mp3", "SFX_PIT_WALL_IMPACT", "status", "PIT_DEDICATED",
     "SEQ_B04;SEQ_D03", "F31", "ACTIVE", "원형 외벽 격돌 (목재 판자+철망 떨림)"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_ko_slow.mp3", "SFX_PIT_KO_SLOW", "status", "PIT_DEDICATED",
     "SEQ_D02;SEQ_F01", "F33", "ACTIVE", "브루탈 KO 0.4x 타임-슬로우 전환 (F33-A)"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_round1_start.mp3", "SFX_PIT_ROUND1_START", "system", "PIT_DEDICATED",
     "SEQ_A01", "G07", "ACTIVE", "1R 시작 PA 보이스 (First Round... FIGHT!)"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_round2_start.mp3", "SFX_PIT_ROUND2_START", "system", "PIT_DEDICATED",
     "SEQ_A03", "G07", "ACTIVE", "2R 시작 PA 보이스 (Second Round... FIGHT!)"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_round3_start.mp3", "SFX_PIT_ROUND3_START", "system", "PIT_DEDICATED",
     "-", "-", "UNUSED_RESERVED", "[미사용 보존] 2R 체제 전환으로 인게임 미호출 (추후 모드 대비 보존)"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_bell_single.mp3", "SFX_PIT_BELL_SINGLE", "system", "PIT_DEDICATED",
     "SEQ_A01;SEQ_A03;SEQ_F02", "F16;G07", "ACTIVE", "단독 1회 공식 링 벨·베팅 확정 UI 겸용 (F17 무승부 DEPRECATED)"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_ko_bell.mp3", "SFX_PIT_KO_BELL", "system", "PIT_DEDICATED",
     "SEQ_F01", "F13;F14", "ACTIVE", "즉시 KO 확정 공식 3연타 벨"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_crowd_roar.mp3", "SFX_PIT_CROWD_ROAR", "system", "PIT_DEDICATED",
     "SEQ_C03;SEQ_F01;SEQ_F02", "F05;F08;F13;F14;F15;F16;H02", "ACTIVE", "투계장 대환호·배당금 수령 UI 겸용"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_crowd_gasp.mp3", "SFX_PIT_CROWD_GASP", "system", "PIT_DEDICATED",
     "SEQ_C03;SEQ_C04;SEQ_D02;SEQ_D03", "F02;F18;F28;F31;F33", "ACTIVE", "관중 환호·손 휘파람 서지"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_win_ko.mp3", "SFX_PIT_WIN_KO", "system", "PIT_DEDICATED",
     "SEQ_F01", "F13;F14;F15;H02", "ACTIVE", "순수 보이스 KO 승 PA 콜"),
    ("sfx", "assets/audio/pit/sfx/sfx_pit_win_decision.mp3", "SFX_PIT_WIN_DECISION", "system", "PIT_DEDICATED",
     "SEQ_F02", "F16;H02", "ACTIVE", "순수 보이스 2R 판정승 PA 콜 (무승부 0% 배제)"),

    # 3. Shared Common Audio (7, from race)
    ("common_shared", "assets/audio/race/bgm/bgm_lobby_theme.mp3", "BGM_LOBBY", "shared", "COMMON_SHARED",
     "SEQ_A03", "A02;preview.open", "ACTIVE", "공통 배정: 로비/사전 베팅/15초 휴식(SEQ_A03) BGM"),
    ("common_shared", "assets/audio/race/bgm/bgm_result_theme.mp3", "BGM_RESULT", "shared", "COMMON_SHARED",
     "SEQ_F01;SEQ_F02", "H02", "ACTIVE", "공통 배정: 정산/결과 화면 승리 팡파레 (5.75s)"),
    ("common_shared", "assets/audio/race/sfx/sfx_race_ready.mp3", "SFX_INTRO_READY", "shared", "COMMON_SHARED",
     "SEQ_A01", "G01;G02", "ACTIVE", "공통 배정: 아레나 입장 준비 시그널 (Ready)"),
    ("common_shared", "assets/audio/race/sfx/sfx_race_countdown_beep.mp3", "SFX_COUNTDOWN_BEEP", "shared", "COMMON_SHARED",
     "SEQ_A01", "G04;G05;G06", "ACTIVE", "공통 배정: 3-2-1 카운트다운 비프"),
    ("common_shared", "assets/audio/race/sfx/sfx_race_go_beep.mp3", "SFX_UI_BET_LOCK", "shared", "COMMON_SHARED",
     "SEQ_A03;SEQ_E02", "A03;A04", "ACTIVE", "공통 배정: 사전 마감/인플레이 5.0초 전 베팅 락 신호"),
    ("common_shared", "assets/audio/race/sfx/sfx_crowd_cheer.mp3", "SFX_CROWD_SWELL", "shared", "COMMON_SHARED",
     "SEQ_A01;SEQ_E02", "F01;F06;F07;F11", "ACTIVE", "공통 배정: 관중 함성 고조 앰비언스"),
    ("common_shared", "assets/audio/race/sfx/sfx_race_heartbeat.mp3", "SFX_CLIMAX_HEARTBEAT", "shared", "COMMON_SHARED",
     "SEQ_E01;SEQ_E02", "F09;F11", "ACTIVE", "공통 배정: 체력 위기/막판 10초 클라이맥스 심장박동"),

    # 4. Demo (1)
    ("demo", "assets/audio/pit/demo/demo_pit_round1_simulation.mp3", "DEMO_PIT_1R_SIM", "demo", "PIT_DEDICATED",
     "SEQ_A01~SEQ_F01", "F01~F34", "ACTIVE", "1R 실전 사운드 시뮬레이션 데모 (38.03초)"),
]


def main():
    # Verify all sources exist and no extra sfx_pit_*.mp3 missed
    listed_sfx = {Path(e[1]).name for e in AUDIO_ENTRIES if e[0] == "sfx"}
    disk_sfx = {p.name for p in (ROOT_DIR / "assets" / "audio" / "pit" / "sfx").glob("sfx_pit_*.mp3")}
    missing_from_list = disk_sfx - listed_sfx
    if missing_from_list:
        raise RuntimeError(f"매니페스트 미등록 sfx_pit_*.mp3 발견: {sorted(missing_from_list)}")

    for entry in AUDIO_ENTRIES:
        src = ROOT_DIR / entry[1]
        if not src.exists():
            raise FileNotFoundError(f"원본 음원 누락: {src}")

    # Build AUDIO_MANIFEST_v2.3.0.csv (UTF-8 with BOM)
    csv_buf = io.StringIO()
    writer = csv.writer(csv_buf, lineterminator="\r\n")
    writer.writerow([
        "no", "folder", "filename", "audio_id", "category",
        "source_type", "seq_ids", "cue_ids", "status", "size_bytes", "usage_note"
    ])
    for idx, (folder, rel_path, audio_id, category, source_type, seq_ids, cue_ids, status, usage_note) in enumerate(AUDIO_ENTRIES, 1):
        src = ROOT_DIR / rel_path
        writer.writerow([
            idx, folder, src.name, audio_id, category,
            source_type, seq_ids, cue_ids, status, src.stat().st_size, usage_note
        ])
    csv_bytes = ("\ufeff" + csv_buf.getvalue()).encode("utf-8")

    # Write ZIP (ZIP_STORED for lossless, fast MP3 packaging)
    ZIP_PATH.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_STORED) as zf:
        zf.writestr(f"{BUNDLE_NAME}/AUDIO_MANIFEST_v2.3.0.csv", csv_bytes)
        for folder, rel_path, *_ in AUDIO_ENTRIES:
            src = ROOT_DIR / rel_path
            arcname = f"{BUNDLE_NAME}/{folder}/{src.name}"
            zf.write(src, arcname=arcname)

    # Verify ZIP integrity
    with zipfile.ZipFile(ZIP_PATH, "r") as zf:
        bad = zf.testzip()
        if bad is not None:
            raise RuntimeError(f"ZIP 무결성 오류 파일: {bad}")
        namelist = zf.namelist()
        mp3_count = sum(1 for n in namelist if n.lower().endswith(".mp3"))
        csv_count = sum(1 for n in namelist if n.lower().endswith(".csv"))

    size_bytes = ZIP_PATH.stat().st_size
    size_mb = size_bytes / (1024 * 1024)
    print(f"ZIP_CREATED: {ZIP_PATH.relative_to(ROOT_DIR).as_posix()}")
    print(f"TOTAL_FILES: {len(namelist)} (MP3: {mp3_count}, CSV: {csv_count})")
    print(f"ZIP_SIZE: {size_bytes} B ({size_bytes / 1024:.1f} KB / {size_mb:.2f} MB)")
    print(f"TESTZIP_OK: True")


if __name__ == "__main__":
    main()
