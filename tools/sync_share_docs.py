#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ROOSTER RUMBLE 공유 폴더(01_Documents) 자동 동기화 배포 도구
- 웹보드 배포 상태와 동일한 최신 문서를 공유 폴더 명명 규칙(ROOSTER_RUMBLE_<문서명>_v<버전>.<확장자>)에 맞춰 배포
- 대체·폐기된 구버전 Rumble Pit 문서는 삭제하지 않고 01_Documents/versions/ 로 안전 아카이빙
- 배포본 MD/HTML 내부 문서 간 상대 링크를 공유 폴더 정식 파일명으로 자동 치환
- data/*.csv 마스터 데이터를 01_Documents/data/ 에 동기화
"""

from __future__ import annotations

import os
import re
import shutil
import sys
import urllib.parse
from pathlib import Path

if sys.platform.startswith("win"):
    try:
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8")
    except Exception:
        pass

ROOT_DIR = Path(r"d:\OneDrive\업무_진행\C\ROOSTER RUMBLE")
SHARE_DIR = Path(r"D:\OneDrive\업무_진행\C\ROOSTER RUMBLE_share\ROOSTER RUMBLE_Derby Race\01_Documents")
VERSIONS_DIR = SHARE_DIR / "versions"

# v2.3.0 분리 개편으로 대체·폐기된 구버전 Rumble Pit 파일 -> versions/ 이동
ARCHIVE_MAP: list[tuple[str, str]] = [
    ("ROOSTER_RUMBLE_Rumble_Pit_MVP_구성안_v2.2.1.md", "ROOSTER_RUMBLE_Rumble_Pit_MVP_구성안_v2.2.1.md"),
    ("ROOSTER_RUMBLE_Rumble_Pit_MVP_구성안_v2.2.1.html", "ROOSTER_RUMBLE_Rumble_Pit_MVP_구성안_v2.2.1.html"),
    ("ROOSTER_RUMBLE_Rumble_Pit_승패_판정_정의서_v2.2.1.md", "ROOSTER_RUMBLE_Rumble_Pit_승패_판정_정의서_v2.2.1.md"),
    ("ROOSTER_RUMBLE_Rumble_Pit_승패_판정_정의서_v2.2.1.html", "ROOSTER_RUMBLE_Rumble_Pit_승패_판정_정의서_v2.2.1.html"),
    ("ROOSTER_RUMBLE_Rumble_Pit_전투_시퀀스_구성_개편안_v2.2.1.md", "ROOSTER_RUMBLE_Rumble_Pit_전투_시퀀스_구성_개편안_v2.2.1.md"),
    ("ROOSTER_RUMBLE_Rumble_Pit_전투_시퀀스_구성_개편안_v2.2.1.html", "ROOSTER_RUMBLE_Rumble_Pit_전투_시퀀스_구성_개편안_v2.2.1.html"),
    ("ROOSTER_RUMBLE_Rumble_Pit_전투_시뮬레이션_규칙_정의서_v2.2.0.md", "ROOSTER_RUMBLE_Rumble_Pit_전투_시뮬레이션_규칙_정의서_v2.2.0.md"),
    ("ROOSTER_RUMBLE_Rumble_Pit_전투_시뮬레이션_규칙_정의서_v2.2.0.html", "ROOSTER_RUMBLE_Rumble_Pit_전투_시뮬레이션_규칙_정의서_v2.2.0.html"),
    ("ROOSTER_RUMBLE_Rumble_Pit_기획방향_v2.2.0.md", "ROOSTER_RUMBLE_Rumble_Pit_기획방향_v2.2.0.md"),
    ("ROOSTER_RUMBLE_Rumble_Pit_선수_공격_방어_동작_구성안_v2.2.0.md", "ROOSTER_RUMBLE_Rumble_Pit_선수_공격_방어_동작_구성안_v2.2.0.md"),
    ("ROOSTER_RUMBLE_Rumble_Pit_웹_로비_기본_구성_요소_정의_v2.2.0.md", "ROOSTER_RUMBLE_Rumble_Pit_웹_로비_기본_구성_요소_정의_v2.2.0.md"),
    ("ROOSTER_RUMBLE_Rumble_Pit_인게임_사운드_구성안_v2.2.0.md", "ROOSTER_RUMBLE_Rumble_Pit_인게임_사운드_구성안_v2.2.0.md"),
    ("ROOSTER_RUMBLE_Rumble_Pit_전투_장면_인게임_구성안_v2.2.0.md", "ROOSTER_RUMBLE_Rumble_Pit_전투_장면_인게임_구성안_v2.2.0.md"),
    ("ROOSTER_RUMBLE_Rumble_Pit_데모_선수_동작_프롬프트_v2.1.0.md", "ROOSTER_RUMBLE_Rumble_Pit_데모_선수_동작_프롬프트_v2.1.0.md"),
    ("Rumble_Pit_SFX_사운드보드.html", "Rumble_Pit_SFX_사운드보드_v2.2.0.html"),
    # Derby Race v2.3.0 분리 개편으로 대체된 구버전 파일 -> versions/ 이동
    ("ROOSTER_RUMBLE_Derby_Race_MVP_구성안_v2.1.0.md", "ROOSTER_RUMBLE_Derby_Race_MVP_구성안_v2.1.0.md"),
    ("ROOSTER_RUMBLE_Derby_Race_순위_산출_정의_v2.1.0.md", "ROOSTER_RUMBLE_Derby_Race_순위_산출_정의_v2.1.0.md"),
    ("ROOSTER_RUMBLE_Derby_Race_베팅_및_배당_정의_v2.1.0.md", "ROOSTER_RUMBLE_Derby_Race_베팅_및_배당_정의_v2.1.0.md"),
    ("ROOSTER_RUMBLE_Derby_Race_배당률_산출_정의_v2.1.0.md", "ROOSTER_RUMBLE_Derby_Race_배당률_산출_정의_v2.1.0.md"),
    ("ROOSTER_RUMBLE_Derby_Race_배당률_쉬운_요약_가이드_v2.1.0.md", "ROOSTER_RUMBLE_Derby_Race_배당률_쉬운_요약_가이드_v2.1.0.md"),
    ("ROOSTER_RUMBLE_Derby_Race_사운드_구성안_v1.1.0.md", "ROOSTER_RUMBLE_Derby_Race_사운드_구성안_v1.1.0.md"),
    # Derby Race v2.4.0 개편으로 대체된 v2.3.0 파일 -> versions/ 이동
    ("ROOSTER_RUMBLE_Derby_Race_MVP_구성안_v2.3.0.md", "ROOSTER_RUMBLE_Derby_Race_MVP_구성안_v2.3.0.md"),
    ("ROOSTER_RUMBLE_Derby_Race_MVP_구성안_v2.3.0.html", "ROOSTER_RUMBLE_Derby_Race_MVP_구성안_v2.3.0.html"),
    ("ROOSTER_RUMBLE_Derby_Race_01_UI_UX_구성안_v2.3.0.md", "ROOSTER_RUMBLE_Derby_Race_01_UI_UX_구성안_v2.3.0.md"),
    ("ROOSTER_RUMBLE_Derby_Race_01_UI_UX_구성안_v2.3.0.html", "ROOSTER_RUMBLE_Derby_Race_01_UI_UX_구성안_v2.3.0.html"),
    ("ROOSTER_RUMBLE_Derby_Race_02_대진표_스케줄_정의서_v2.3.0.md", "ROOSTER_RUMBLE_Derby_Race_02_대진표_스케줄_정의서_v2.3.0.md"),
    ("ROOSTER_RUMBLE_Derby_Race_02_대진표_스케줄_정의서_v2.3.0.html", "ROOSTER_RUMBLE_Derby_Race_02_대진표_스케줄_정의서_v2.3.0.html"),
    ("ROOSTER_RUMBLE_Derby_Race_03_베팅_배당_정산_정의서_v2.3.0.md", "ROOSTER_RUMBLE_Derby_Race_03_베팅_배당_정산_정의서_v2.3.0.md"),
    ("ROOSTER_RUMBLE_Derby_Race_03_베팅_배당_정산_정의서_v2.3.0.html", "ROOSTER_RUMBLE_Derby_Race_03_베팅_배당_정산_정의서_v2.3.0.html"),
    ("ROOSTER_RUMBLE_Derby_Race_04_순위_산출_정의서_v2.3.0.md", "ROOSTER_RUMBLE_Derby_Race_04_순위_산출_정의서_v2.3.0.md"),
    ("ROOSTER_RUMBLE_Derby_Race_04_순위_산출_정의서_v2.3.0.html", "ROOSTER_RUMBLE_Derby_Race_04_순위_산출_정의서_v2.3.0.html"),
    ("ROOSTER_RUMBLE_Derby_Race_05_인게임_주행_구성안_v2.3.0.md", "ROOSTER_RUMBLE_Derby_Race_05_인게임_주행_구성안_v2.3.0.md"),
    ("ROOSTER_RUMBLE_Derby_Race_05_인게임_주행_구성안_v2.3.0.html", "ROOSTER_RUMBLE_Derby_Race_05_인게임_주행_구성안_v2.3.0.html"),
    ("ROOSTER_RUMBLE_Derby_Race_06_연출_사운드_에셋_구성안_v2.3.0.md", "ROOSTER_RUMBLE_Derby_Race_06_연출_사운드_에셋_구성안_v2.3.0.md"),
    ("ROOSTER_RUMBLE_Derby_Race_06_연출_사운드_에셋_구성안_v2.3.0.html", "ROOSTER_RUMBLE_Derby_Race_06_연출_사운드_에셋_구성안_v2.3.0.html"),
    ("ROOSTER_RUMBLE_Derby_Race_07_선수_스탯_스타일_정의서_v2.3.0.md", "ROOSTER_RUMBLE_Derby_Race_07_선수_스탯_스타일_정의서_v2.3.0.md"),
    ("ROOSTER_RUMBLE_Derby_Race_07_선수_스탯_스타일_정의서_v2.3.0.html", "ROOSTER_RUMBLE_Derby_Race_07_선수_스탯_스타일_정의서_v2.3.0.html"),
    ("ROOSTER_RUMBLE_Derby_Race_08_DB_API_통신_예외_명세서_v2.3.0.md", "ROOSTER_RUMBLE_Derby_Race_08_DB_API_통신_예외_명세서_v2.3.0.md"),
    ("ROOSTER_RUMBLE_Derby_Race_08_DB_API_통신_예외_명세서_v2.3.0.html", "ROOSTER_RUMBLE_Derby_Race_08_DB_API_통신_예외_명세서_v2.3.0.html"),
    ("ROOSTER_RUMBLE_Derby_Race_배당률_쉬운_요약_가이드_v2.3.0.md", "ROOSTER_RUMBLE_Derby_Race_배당률_쉬운_요약_가이드_v2.3.0.md"),
    ("ROOSTER_RUMBLE_Derby_Race_배당률_쉬운_요약_가이드_v2.3.0.html", "ROOSTER_RUMBLE_Derby_Race_배당률_쉬운_요약_가이드_v2.3.0.html"),
    # Derby Race v2.4.0 -> v2.5.0/v2.5.1, Rumble Pit v2.3.0 -> v2.3.1, 통합 v2.2.0 -> v2.2.1 아카이브
    ("ROOSTER_RUMBLE_Derby_Race_MVP_구성안_v2.4.0.md", "ROOSTER_RUMBLE_Derby_Race_MVP_구성안_v2.4.0.md"),
    ("ROOSTER_RUMBLE_Derby_Race_MVP_구성안_v2.4.0.html", "ROOSTER_RUMBLE_Derby_Race_MVP_구성안_v2.4.0.html"),
    ("ROOSTER_RUMBLE_Derby_Race_01_UI_UX_구성안_v2.4.0.md", "ROOSTER_RUMBLE_Derby_Race_01_UI_UX_구성안_v2.4.0.md"),
    ("ROOSTER_RUMBLE_Derby_Race_01_UI_UX_구성안_v2.4.0.html", "ROOSTER_RUMBLE_Derby_Race_01_UI_UX_구성안_v2.4.0.html"),
    ("ROOSTER_RUMBLE_Derby_Race_03_베팅_배당_정산_정의서_v2.4.0.md", "ROOSTER_RUMBLE_Derby_Race_03_베팅_배당_정산_정의서_v2.4.0.md"),
    ("ROOSTER_RUMBLE_Derby_Race_03_베팅_배당_정산_정의서_v2.4.0.html", "ROOSTER_RUMBLE_Derby_Race_03_베팅_배당_정산_정의서_v2.4.0.html"),
    ("ROOSTER_RUMBLE_Derby_Race_05_인게임_주행_구성안_v2.4.0.md", "ROOSTER_RUMBLE_Derby_Race_05_인게임_주행_구성안_v2.4.0.md"),
    ("ROOSTER_RUMBLE_Derby_Race_05_인게임_주행_구성안_v2.4.0.html", "ROOSTER_RUMBLE_Derby_Race_05_인게임_주행_구성안_v2.4.0.html"),
    ("ROOSTER_RUMBLE_Derby_Race_06_연출_사운드_에셋_구성안_v2.4.0.md", "ROOSTER_RUMBLE_Derby_Race_06_연출_사운드_에셋_구성안_v2.4.0.md"),
    ("ROOSTER_RUMBLE_Derby_Race_06_연출_사운드_에셋_구성안_v2.4.0.html", "ROOSTER_RUMBLE_Derby_Race_06_연출_사운드_에셋_구성안_v2.4.0.html"),
    ("ROOSTER_RUMBLE_Derby_Race_08_DB_API_통신_예외_명세서_v2.4.0.md", "ROOSTER_RUMBLE_Derby_Race_08_DB_API_통신_예외_명세서_v2.4.0.md"),
    ("ROOSTER_RUMBLE_Derby_Race_08_DB_API_통신_예외_명세서_v2.4.0.html", "ROOSTER_RUMBLE_Derby_Race_08_DB_API_통신_예외_명세서_v2.4.0.html"),
    ("ROOSTER_RUMBLE_Derby_Race_배당률_쉬운_요약_가이드_v2.4.0.md", "ROOSTER_RUMBLE_Derby_Race_배당률_쉬운_요약_가이드_v2.4.0.md"),
    ("ROOSTER_RUMBLE_Derby_Race_배당률_쉬운_요약_가이드_v2.4.0.html", "ROOSTER_RUMBLE_Derby_Race_배당률_쉬운_요약_가이드_v2.4.0.html"),
    ("ROOSTER_RUMBLE_Rumble_Pit_MVP_구성안_v2.3.0.md", "ROOSTER_RUMBLE_Rumble_Pit_MVP_구성안_v2.3.0.md"),
    ("ROOSTER_RUMBLE_Rumble_Pit_MVP_구성안_v2.3.0.html", "ROOSTER_RUMBLE_Rumble_Pit_MVP_구성안_v2.3.0.html"),
    ("ROOSTER_RUMBLE_Rumble_Pit_03_베팅_배당_정산_정의서_v2.3.0.md", "ROOSTER_RUMBLE_Rumble_Pit_03_베팅_배당_정산_정의서_v2.3.0.md"),
    ("ROOSTER_RUMBLE_Rumble_Pit_03_베팅_배당_정산_정의서_v2.3.0.html", "ROOSTER_RUMBLE_Rumble_Pit_03_베팅_배당_정산_정의서_v2.3.0.html"),
    ("ROOSTER_RUMBLE_Rumble_Pit_08_DB_API_통신_예외_명세서_v2.3.0.md", "ROOSTER_RUMBLE_Rumble_Pit_08_DB_API_통신_예외_명세서_v2.3.0.md"),
    ("ROOSTER_RUMBLE_Rumble_Pit_08_DB_API_통신_예외_명세서_v2.3.0.html", "ROOSTER_RUMBLE_Rumble_Pit_08_DB_API_통신_예외_명세서_v2.3.0.html"),
    ("ROOSTER_RUMBLE_통합_MVP_구성안_v2.2.0.md", "ROOSTER_RUMBLE_통합_MVP_구성안_v2.2.0.md"),
    ("ROOSTER_RUMBLE_통합_MVP_구성안_v2.2.0.html", "ROOSTER_RUMBLE_통합_MVP_구성안_v2.2.0.html"),
]

# 로컬 정본 -> 공유 폴더 정식 파일명 매핑
DEPLOY_MAP: list[tuple[str, str]] = [
    # Rumble Pit v2.3.0/v2.3.1 (9쌍 = 18개)
    ("Rumble Pit MVP 구성안.md", "ROOSTER_RUMBLE_Rumble_Pit_MVP_구성안_v2.3.1.md"),
    ("Rumble_Pit_MVP_구성안.html", "ROOSTER_RUMBLE_Rumble_Pit_MVP_구성안_v2.3.1.html"),
    ("Rumble_Pit_01_UI_UX_구성안.md", "ROOSTER_RUMBLE_Rumble_Pit_01_UI_UX_구성안_v2.3.0.md"),
    ("Rumble_Pit_01_UI_UX_구성안.html", "ROOSTER_RUMBLE_Rumble_Pit_01_UI_UX_구성안_v2.3.0.html"),
    ("Rumble_Pit_02_대진표_생성_정의서.md", "ROOSTER_RUMBLE_Rumble_Pit_02_대진표_생성_정의서_v2.3.0.md"),
    ("Rumble_Pit_02_대진표_생성_정의서.html", "ROOSTER_RUMBLE_Rumble_Pit_02_대진표_생성_정의서_v2.3.0.html"),
    ("Rumble_Pit_03_베팅_배당_정산_정의서.md", "ROOSTER_RUMBLE_Rumble_Pit_03_베팅_배당_정산_정의서_v2.3.1.md"),
    ("Rumble_Pit_03_베팅_배당_정산_정의서.html", "ROOSTER_RUMBLE_Rumble_Pit_03_베팅_배당_정산_정의서_v2.3.1.html"),
    ("Rumble_Pit_04_승패_판정_정의서.md", "ROOSTER_RUMBLE_Rumble_Pit_04_승패_판정_정의서_v2.3.0.md"),
    ("Rumble_Pit_04_승패_판정_정의서.html", "ROOSTER_RUMBLE_Rumble_Pit_04_승패_판정_정의서_v2.3.0.html"),
    ("Rumble_Pit_05_전투_진행_구성안.md", "ROOSTER_RUMBLE_Rumble_Pit_05_전투_진행_구성안_v2.3.0.md"),
    ("Rumble_Pit_05_전투_진행_구성안.html", "ROOSTER_RUMBLE_Rumble_Pit_05_전투_진행_구성안_v2.3.0.html"),
    ("Rumble_Pit_06_연출_사운드_구성안.md", "ROOSTER_RUMBLE_Rumble_Pit_06_연출_사운드_구성안_v2.3.0.md"),
    ("Rumble_Pit_06_연출_사운드_구성안.html", "ROOSTER_RUMBLE_Rumble_Pit_06_연출_사운드_구성안_v2.3.0.html"),
    ("Rumble_Pit_07_선수_스탯_스타일_육성_정의서.md", "ROOSTER_RUMBLE_Rumble_Pit_07_선수_스탯_스타일_육성_정의서_v2.3.0.md"),
    ("Rumble_Pit_07_선수_스탯_스타일_육성_정의서.html", "ROOSTER_RUMBLE_Rumble_Pit_07_선수_스탯_스타일_육성_정의서_v2.3.0.html"),
    ("Rumble_Pit_08_DB_API_통신_예외_명세서.md", "ROOSTER_RUMBLE_Rumble_Pit_08_DB_API_통신_예외_명세서_v2.3.1.md"),
    ("Rumble_Pit_08_DB_API_통신_예외_명세서.html", "ROOSTER_RUMBLE_Rumble_Pit_08_DB_API_통신_예외_명세서_v2.3.1.html"),
    # Rumble Pit 연동 3종
    ("Rumble_Pit_애니메이션_연출_기획대비_작업현황_비교.md", "ROOSTER_RUMBLE_Rumble_Pit_애니메이션_연출_기획대비_작업현황_비교_v2.3.0.md"),
    ("Rumble_Pit_SFX_사운드보드.html", "ROOSTER_RUMBLE_Rumble_Pit_SFX_사운드보드_v2.3.0.html"),
    ("Rumble_Pit_웹_로비_UI_샘플.html", "ROOSTER_RUMBLE_Rumble_Pit_웹_로비_UI_샘플.html"),
    # Derby Race v2.4.0/v2.5.0/v2.5.1 (10쌍 = 20개)
    ("Derby Race MVP 구성안.md", "ROOSTER_RUMBLE_Derby_Race_MVP_구성안_v2.5.1.md"),
    ("Derby_Race_MVP_구성안.html", "ROOSTER_RUMBLE_Derby_Race_MVP_구성안_v2.5.1.html"),
    ("Derby_Race_01_UI_UX_구성안.md", "ROOSTER_RUMBLE_Derby_Race_01_UI_UX_구성안_v2.5.0.md"),
    ("Derby_Race_01_UI_UX_구성안.html", "ROOSTER_RUMBLE_Derby_Race_01_UI_UX_구성안_v2.5.0.html"),
    ("Derby_Race_02_대진표_스케줄_정의서.md", "ROOSTER_RUMBLE_Derby_Race_02_대진표_스케줄_정의서_v2.4.0.md"),
    ("Derby_Race_02_대진표_스케줄_정의서.html", "ROOSTER_RUMBLE_Derby_Race_02_대진표_스케줄_정의서_v2.4.0.html"),
    ("Derby_Race_03_베팅_배당_정산_정의서.md", "ROOSTER_RUMBLE_Derby_Race_03_베팅_배당_정산_정의서_v2.5.1.md"),
    ("Derby_Race_03_베팅_배당_정산_정의서.html", "ROOSTER_RUMBLE_Derby_Race_03_베팅_배당_정산_정의서_v2.5.1.html"),
    ("Derby_Race_04_순위_산출_정의서.md", "ROOSTER_RUMBLE_Derby_Race_04_순위_산출_정의서_v2.4.0.md"),
    ("Derby_Race_04_순위_산출_정의서.html", "ROOSTER_RUMBLE_Derby_Race_04_순위_산출_정의서_v2.4.0.html"),
    ("Derby_Race_05_인게임_주행_구성안.md", "ROOSTER_RUMBLE_Derby_Race_05_인게임_주행_구성안_v2.5.0.md"),
    ("Derby_Race_05_인게임_주행_구성안.html", "ROOSTER_RUMBLE_Derby_Race_05_인게임_주행_구성안_v2.5.0.html"),
    ("Derby_Race_06_연출_사운드_에셋_구성안.md", "ROOSTER_RUMBLE_Derby_Race_06_연출_사운드_에셋_구성안_v2.5.0.md"),
    ("Derby_Race_06_연출_사운드_에셋_구성안.html", "ROOSTER_RUMBLE_Derby_Race_06_연출_사운드_에셋_구성안_v2.5.0.html"),
    ("Derby_Race_07_선수_스탯_스타일_정의서.md", "ROOSTER_RUMBLE_Derby_Race_07_선수_스탯_스타일_정의서_v2.4.0.md"),
    ("Derby_Race_07_선수_스탯_스타일_정의서.html", "ROOSTER_RUMBLE_Derby_Race_07_선수_스탯_스타일_정의서_v2.4.0.html"),
    ("Derby_Race_08_DB_API_통신_예외_명세서.md", "ROOSTER_RUMBLE_Derby_Race_08_DB_API_통신_예외_명세서_v2.5.1.md"),
    ("Derby_Race_08_DB_API_통신_예외_명세서.html", "ROOSTER_RUMBLE_Derby_Race_08_DB_API_통신_예외_명세서_v2.5.1.html"),
    ("Derby Race 배당률 쉬운 요약 가이드.md", "ROOSTER_RUMBLE_Derby_Race_배당률_쉬운_요약_가이드_v2.5.1.md"),
    ("Derby_Race_배당률_쉬운_요약_가이드.html", "ROOSTER_RUMBLE_Derby_Race_배당률_쉬운_요약_가이드_v2.5.1.html"),
    ("Derby_Race_사운드보드.html", "ROOSTER_RUMBLE_Derby_Race_사운드보드.html"),
    ("Derby_Race_보이스_261022_청음보드.html", "ROOSTER_RUMBLE_Derby_Race_보이스_261022_청음보드.html"),
    ("Derby_Race_외부AI_보이스_생성_가이드_및_대사표.md", "ROOSTER_RUMBLE_Derby_Race_외부AI_보이스_생성_가이드_및_대사표.md"),
    ("Derby_Race_유저_가이드.html", "ROOSTER_RUMBLE_Derby_Race_유저_가이드.html"),
    ("cue_table_v6.csv", "cue_table_v6.csv"),
    ("camera_frames_v3.csv", "camera_frames_v3.csv"),
    ("fx_names_v5.csv", "fx_names_v5.csv"),
    # Rumble Farm · 통합 · 공통
    ("Rumble Farm MVP 구성안.md", "ROOSTER_RUMBLE_Rumble_Farm_MVP_구성안_v2.1.0.md"),
    ("Rumble_Farm_MVP_구성안.html", "ROOSTER_RUMBLE_Rumble_Farm_MVP_구성안_v2.1.0.html"),
    ("통합 MVP 구성안.md", "ROOSTER_RUMBLE_통합_MVP_구성안_v2.2.1.md"),
    ("통합_MVP_구성안.html", "ROOSTER_RUMBLE_통합_MVP_구성안_v2.2.1.html"),
    ("통합_MVP_전체_게임_플로우차트.md", "ROOSTER_RUMBLE_통합_MVP_전체_게임_플로우차트_v2.2.0.md"),
    ("통합_MVP_전체_게임_플로우차트.html", "ROOSTER_RUMBLE_통합_MVP_전체_게임_플로우차트_v2.2.0.html"),
    ("ROOSTER_RUMBLE_예외_상황_메시지_마스터.md", "ROOSTER_RUMBLE_예외_상황_메시지_마스터_v2.2.0.md"),
    ("ROOSTER_RUMBLE_예외_상황_메시지_마스터.html", "ROOSTER_RUMBLE_예외_상황_메시지_마스터_v2.2.0.html"),
    ("ROOSTER_RUMBLE_선수_색상_개선안.md", "ROOSTER_RUMBLE_선수_색상_개선안_v2.2.0.md"),
    ("ROOSTER_RUMBLE_선수_색상_개선안.html", "ROOSTER_RUMBLE_선수_색상_개선안_v2.2.0.html"),
    ("통합 MVP 마스터 데이터 테이블.md", "ROOSTER_RUMBLE_통합_MVP_마스터_데이터_테이블_v2.1.0.md"),
    ("Rumble_Pit_유저_가이드.html", "ROOSTER_RUMBLE_Rumble_Pit_유저_가이드.html"),
]


def build_link_map() -> dict[str, str]:
    """원본 파일명(및 URL 인코딩 변형) -> 공유 폴더 정식 파일명 매핑."""
    link_map: dict[str, str] = {}
    for src, dst in DEPLOY_MAP:
        link_map[src] = dst
        enc = urllib.parse.quote(src, safe="._-()")
        if enc != src:
            link_map[enc] = dst
    return link_map


def rewrite_links(content: str, ext: str, link_map: dict[str, str]) -> str:
    """MD/HTML 내부의 로컬 문서 상대 링크를 공유 폴더 정식 파일명으로 치환."""
    # 긴 키부터 치환하여 부분 일치 방지
    items = sorted(link_map.items(), key=lambda kv: len(kv[0]), reverse=True)

    if ext == ".md":
        def repl_md_link(m: re.Match[str]) -> str:
            prefix, target, suffix = m.group(1), m.group(2), m.group(3)
            # 앵커 분리
            anchor = ""
            base = target
            if "#" in target:
                base, anc = target.split("#", 1)
                anchor = "#" + anc
            decoded = urllib.parse.unquote(base)
            if base in link_map:
                new_base = link_map[base]
            elif decoded in link_map:
                new_base = link_map[decoded]
            else:
                return m.group(0)
            return f"{prefix}{new_base}{anchor}{suffix}"

        # Markdown link: ](target)
        content = re.sub(r"(\]\()([^)\s]+)(\))", repl_md_link, content)

        # Obsidian wikilink: [[file.md#anchor|label]] or [[file.md]]
        def repl_wiki(m: re.Match[str]) -> str:
            inner = m.group(1)
            label = ""
            if "|" in inner:
                path_part, label_part = inner.split("|", 1)
                label = "|" + label_part
            else:
                path_part = inner
            if path_part.startswith("#"):
                return m.group(0)
            anchor = ""
            base = path_part
            if "#" in path_part:
                base, anc = path_part.split("#", 1)
                anchor = "#" + anc
            if base in link_map:
                return f"[[{link_map[base]}{anchor}{label}]]"
            return m.group(0)

        content = re.sub(r"\[\[([^\]]+)\]\]", repl_wiki, content)

    elif ext == ".html":
        def repl_href(m: re.Match[str]) -> str:
            attr, quote, target = m.group(1), m.group(2), m.group(3)
            if target.startswith(("#", "http://", "https://", "mailto:", "javascript:", "data:")):
                return m.group(0)
            anchor = ""
            base = target
            if "#" in target:
                base, anc = target.split("#", 1)
                anchor = "#" + anc
            decoded = urllib.parse.unquote(base)
            decoded_leaf = decoded.rsplit("/", 1)[-1]
            if base in link_map:
                new_base = link_map[base]
            elif decoded in link_map:
                new_base = link_map[decoded]
            elif decoded_leaf in link_map and base.startswith(("../", "./")):
                new_base = link_map[decoded_leaf]
            else:
                return m.group(0)
            return f'{attr}={quote}{new_base}{anchor}{quote}'

        content = re.sub(r'(href|src)=(["\'])([^"\']+)\2', repl_href, content)

    return content


def archive_old_files() -> int:
    VERSIONS_DIR.mkdir(parents=True, exist_ok=True)
    moved = 0
    for old_name, arch_name in ARCHIVE_MAP:
        src = SHARE_DIR / old_name
        if src.exists():
            dst = VERSIONS_DIR / arch_name
            if dst.exists():
                dst.unlink()
            shutil.move(str(src), str(dst))
            print(f"  [아카이브] {old_name} -> versions/{arch_name}")
            moved += 1
    return moved


def sync_data_csvs() -> int:
    src_data = ROOT_DIR / "data"
    dst_data = SHARE_DIR / "data"
    dst_data.mkdir(parents=True, exist_ok=True)
    copied = 0
    for csv_file in sorted(src_data.glob("*.csv")):
        shutil.copy2(csv_file, dst_data / csv_file.name)
        copied += 1
    # Rumble Pit 사운드보드 ZIP 번들 및 오디오 에셋 동기화
    src_zip = ROOT_DIR / "assets/audio/pit/Rumble_Pit_Audio_All_v2.3.0.zip"
    if src_zip.exists():
        dst_zip = SHARE_DIR / "assets/audio/pit/Rumble_Pit_Audio_All_v2.3.0.zip"
        dst_zip.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_zip, dst_zip)
        copied += 1
    return copied


def deploy_documents(link_map: dict[str, str]) -> int:
    deployed = 0
    for src_name, dst_name in DEPLOY_MAP:
        src = ROOT_DIR / src_name
        if not src.exists():
            print(f"  [누락 경고] 로컬 원본 없음: {src_name}")
            continue
        dst = SHARE_DIR / dst_name
        ext = src.suffix.lower()
        if ext in (".md", ".html"):
            text = src.read_text(encoding="utf-8")
            rewritten = rewrite_links(text, ext, link_map)
            dst.write_text(rewritten, encoding="utf-8")
            shutil.copystat(src, dst)
        else:
            shutil.copy2(src, dst)
        deployed += 1
    return deployed


def verify_share_dir() -> int:
    print("\n[검증] 공유 폴더(01_Documents) 무결성 점검...")
    errors = 0

    # 1. 배포 파일 실존 확인
    missing = [dst for _, dst in DEPLOY_MAP if not (SHARE_DIR / dst).exists()]
    if missing:
        print(f"  [실패] 배포 누락 파일 {len(missing)}개: {missing}")
        errors += len(missing)
    else:
        print(f"  [통과] 배포 대상 {len(DEPLOY_MAP)}개 파일 전수 실존 확인")

    # 2. 비표준 중복 사본(ROOSTER_RUMBLE_ 접두사 누락 Rumble Pit 파일) 검사
    non_std = [
        p.name for p in SHARE_DIR.iterdir()
        if p.is_file()
        and (p.name.startswith("Rumble_Pit_") or p.name.startswith("Rumble Pit "))
    ]
    if non_std:
        print(f"  [실패] 비표준 중복 럼블핏 파일 잔존: {non_std}")
        errors += len(non_std)
    else:
        print("  [통과] 비표준 중복 럼블핏 파일 0건")

    # 3. Rumble Pit (v2.3.0/v2.3.1), Derby Race (v2.4.0/v2.5.0/v2.5.1), 통합 MVP (v2.2.1) 정본 로컬 문서 링크 실존 검사
    pit_v230_docs = [
        dst for _, dst in DEPLOY_MAP
        if ("Rumble_Pit_" in dst and ("_v2.3.0." in dst or "_v2.3.1." in dst))
        or ("Derby_Race_" in dst and ("_v2.4.0." in dst or "_v2.5.0." in dst or "_v2.5.1." in dst))
        or ("통합_MVP_구성안_v2.2.1." in dst)
    ]
    broken_links: list[tuple[str, str]] = []
    for doc_name in pit_v230_docs:
        p = SHARE_DIR / doc_name
        text = p.read_text(encoding="utf-8")
        if p.suffix.lower() == ".html":
            for target in re.findall(r'href="([^"]+)"', text):
                if target.startswith(("#", "http://", "https://", "mailto:", "javascript:", "data:", "file://", "${")):
                    continue
                base = urllib.parse.unquote(target.split("#", 1)[0])
                if not base:
                    continue
                if not (SHARE_DIR / base).exists():
                    broken_links.append((doc_name, target))
        elif p.suffix.lower() == ".md":
            for target in re.findall(r"\]\(([^)\s]+)\)", text):
                if target.startswith(("#", "http://", "https://", "mailto:")):
                    continue
                base = urllib.parse.unquote(target.split("#", 1)[0])
                if not base or base.startswith("file://"):
                    continue
                if not (SHARE_DIR / base).exists():
                    broken_links.append((doc_name, target))

    if broken_links:
        print(f"  [실패] 깨진 로컬 링크 {len(broken_links)}건:")
        for doc_name, tgt in broken_links[:20]:
            print(f"    - {doc_name} -> {tgt}")
        errors += len(broken_links)
    else:
        print(f"  [통과] Rumble Pit · Derby Race · 통합 MVP 정본 {len(pit_v230_docs)}개 내부 문서·CSV 링크 100% 실존 확인")

    return errors


def main() -> int:
    print("=" * 64)
    print(" 📂 ROOSTER RUMBLE 공유 폴더(01_Documents) 동기화 배포")
    print("=" * 64)
    if not SHARE_DIR.exists():
        print(f"[오류] 공유 폴더 접근 불가: {SHARE_DIR}")
        return 1

    link_map = build_link_map()
    moved = archive_old_files()
    csv_cnt = sync_data_csvs()
    deployed = deploy_documents(link_map)
    print(f"\n  • 구버전 아카이빙(versions/): {moved}개")
    print(f"  • 마스터 CSV 동기화(data/): {csv_cnt}개")
    print(f"  • 정식 문서 배포/갱신: {deployed}개")

    errs = verify_share_dir()
    if errs:
        print(f"\n❌ 검증 실패 ({errs}건)")
        return 1

    print("\n" + "=" * 64)
    print(" ✅ 공유 폴더(01_Documents) 동기화 및 검증 완료")
    print("=" * 64)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
