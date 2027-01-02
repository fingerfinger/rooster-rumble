/**
 * ROOSTER RUMBLE 웹보드 인증 백엔드 연결 설정
 *
 * Google Apps Script 웹 앱 배포 후 발급된 URL을 아래 `API_URL`에 입력해 주세요.
 * 예: "https://script.google.com/macros/s/AKfycb.../exec"
 */
window.WEBBOARD_AUTH_CONFIG = {
  API_URL: "https://script.google.com/macros/s/AKfycbyc9jXq_7Y0BBULOSyF9_0UhUaTLsKTVCDsQUcHUDqQtuAvaPC76c5_zOzJOGPQ-t0bBw/exec",
  MASTER_EMAIL: "dagonj@gmail.com",
  // 로컬 PC에서 file:// 로 직접 열 때 로그인 화면을 건너뛰고 마스터 미리보기 모드로 진입
  BYPASS_ON_LOCAL_FILE: true
};
