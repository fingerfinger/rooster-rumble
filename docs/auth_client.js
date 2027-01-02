/**
 * ROOSTER RUMBLE 웹보드 회원 인증 · 내 계정 · 마스터 관리자 클라이언트
 * - Google Apps Script 웹 앱 백엔드(Code.gs)와 CORS Simple Request(text/plain)로 통신
 * - 로컬 file:// 실행 시 BYPASS_ON_LOCAL_FILE 설정에 따라 자동 미리보기 모드 지원
 */
(function () {
  'use strict';

  const TOKEN_KEY = 'rooster_auth_session_token_v2';
  const USER_CACHE_KEY = 'rooster_auth_user_cache_v2';

  let currentUser = null;
  let currentIsLocalBypass = false;
  let originalVisibilitySnapshot = null;
  let signupVerifiedToken = '';
  let signupVerifiedEmail = '';
  let signupCooldownTimer = null;
  let emailChgCooldownTimer = null;

  let adminUsersCache = [];
  let adminUserFilter = 'all';
  let adminDraftsCache = [];
  let adminApprovedMembers = [];
  let selectedDraftId = '';

  function getConfig() {
    const cfg = window.WEBBOARD_AUTH_CONFIG || {};
    return {
      apiUrl: String(cfg.API_URL || '').trim(),
      masterEmail: String(cfg.MASTER_EMAIL || 'dagonj@gmail.com').trim(),
      bypassLocal: cfg.BYPASS_ON_LOCAL_FILE !== false
    };
  }

  function isLocalFileProtocol() {
    return window.location.protocol === 'file:';
  }

  function getStoredToken() {
    try {
      return localStorage.getItem(TOKEN_KEY) || sessionStorage.getItem(TOKEN_KEY) || '';
    } catch (e) {
      return '';
    }
  }

  function saveSessionToken(token, user) {
    try {
      localStorage.setItem(TOKEN_KEY, token);
      sessionStorage.setItem(TOKEN_KEY, token);
      localStorage.setItem(USER_CACHE_KEY, JSON.stringify(user || {}));
    } catch (e) {}
  }

  function clearSessionToken() {
    try {
      localStorage.removeItem(TOKEN_KEY);
      sessionStorage.removeItem(TOKEN_KEY);
      localStorage.removeItem(USER_CACHE_KEY);
    } catch (e) {}
  }

  async function apiCall(action, payload) {
    const cfg = getConfig();
    if (!cfg.apiUrl) {
      return {
        ok: false,
        error: '인증 백엔드 URL이 아직 설정되지 않았습니다. docs/auth_config.js의 API_URL을 입력해 주세요.'
      };
    }

    const bodyObj = Object.assign({ action: action }, payload || {});
    if (!bodyObj.token) {
      const tok = getStoredToken();
      if (tok) bodyObj.token = tok;
    }

    try {
      const res = await fetch(cfg.apiUrl, {
        method: 'POST',
        headers: { 'Content-Type': 'text/plain;charset=utf-8' },
        body: JSON.stringify(bodyObj),
        redirect: 'follow'
      });
      const text = await res.text();
      let json = null;
      try {
        json = JSON.parse(text);
      } catch (parseErr) {
        return { ok: false, error: '백엔드 응답 형식 오류입니다. Apps Script 배포 설정("모든 사용자")을 확인해 주세요.' };
      }
      return json;
    } catch (err) {
      return { ok: false, error: '서버 통신 실패: 네트워크 연결 또는 Apps Script 웹 앱 URL을 확인해 주세요.' };
    }
  }

  function setMsg(elId, text, type) {
    const el = document.getElementById(elId);
    if (!el) return;
    el.textContent = text || '';
    el.classList.remove('is-error', 'is-success', 'is-info');
    if (type === 'error') el.classList.add('is-error');
    else if (type === 'success') el.classList.add('is-success');
    else if (type === 'info') el.classList.add('is-info');
  }

  function setButtonLoading(btn, loading, loadingText) {
    if (!btn) return;
    if (loading) {
      if (!btn.dataset.origText) btn.dataset.origText = btn.textContent;
      btn.disabled = true;
      btn.textContent = loadingText || '처리 중...';
    } else {
      btn.disabled = false;
      if (btn.dataset.origText) {
        btn.textContent = btn.dataset.origText;
        delete btn.dataset.origText;
      }
    }
  }

  function startCooldown(btn, seconds, timerType) {
    if (!btn) return;
    let remain = seconds;
    const orig = btn.dataset.origText || btn.textContent;
    btn.disabled = true;
    btn.textContent = remain + '초 후 재발송';

    const existingTimer = timerType === 'signup' ? signupCooldownTimer : emailChgCooldownTimer;
    if (existingTimer) clearInterval(existingTimer);

    const timer = setInterval(() => {
      remain--;
      if (remain <= 0) {
        clearInterval(timer);
        btn.disabled = false;
        btn.textContent = orig;
      } else {
        btn.textContent = remain + '초 후 재발송';
      }
    }, 1000);

    if (timerType === 'signup') signupCooldownTimer = timer;
    else emailChgCooldownTimer = timer;
  }

  function formatDateTimeShort(isoStr) {
    if (!isoStr) return '-';
    try {
      const d = new Date(isoStr);
      if (isNaN(d.getTime())) return String(isoStr).slice(0, 16);
      const y = d.getFullYear();
      const m = String(d.getMonth() + 1).padStart(2, '0');
      const day = String(d.getDate()).padStart(2, '0');
      const hh = String(d.getHours()).padStart(2, '0');
      const mm = String(d.getMinutes()).padStart(2, '0');
      return `${y}-${m}-${day} ${hh}:${mm}`;
    } catch (e) {
      return String(isoStr);
    }
  }

  function esc(str) {
    return String(str || '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  // =========================================================================
  // 인증 게이트 뷰 전환 (로그인 / 회원가입 / 비밀번호 찾기)
  // =========================================================================

  function switchAuthView(viewName) {
    const views = ['checking', 'login', 'signup', 'forgot', 'signupDone'];
    views.forEach(v => {
      const el = document.getElementById('authView_' + v);
      if (el) el.style.display = (v === viewName) ? 'block' : 'none';
    });

    setMsg('gateLoginMsg', '', '');
    setMsg('gateSignupMsg', '', '');
    setMsg('gateForgotMsg', '', '');

    if (viewName === 'login') {
      const el = document.getElementById('gateEmailInput');
      if (el) setTimeout(() => el.focus(), 60);
    } else if (viewName === 'signup') {
      const el = document.getElementById('signupEmailInput');
      if (el && !el.disabled) setTimeout(() => el.focus(), 60);
    } else if (viewName === 'forgot') {
      const el = document.getElementById('forgotEmailInput');
      if (el) setTimeout(() => el.focus(), 60);
    }
  }

  function snapshotOriginalBoardVisibility() {
    if (originalVisibilitySnapshot || !window.BOARD_DATA || !window.BOARD_DATA.items) return;
    originalVisibilitySnapshot = {};
    window.BOARD_DATA.items.forEach(item => {
      originalVisibilitySnapshot[item.id] = {
        is_hidden: item.is_hidden === true,
        is_pinned: item.is_pinned === true,
        is_issue: item.is_issue === true
      };
    });
  }

  function restoreOriginalBoardVisibility() {
    if (!originalVisibilitySnapshot || !window.BOARD_DATA || !window.BOARD_DATA.items) return;
    window.BOARD_DATA.items.forEach(item => {
      const orig = originalVisibilitySnapshot[item.id];
      if (orig) {
        item.is_hidden = orig.is_hidden;
        item.is_pinned = orig.is_pinned;
        item.is_issue = orig.is_issue;
      }
    });
  }

  function resetSignupForm() {
    signupVerifiedToken = '';
    signupVerifiedEmail = '';
    const emailEl = document.getElementById('signupEmailInput');
    const codeEl = document.getElementById('signupCodeInput');
    const pwEl = document.getElementById('signupPasswordInput');
    const pw2El = document.getElementById('signupPasswordConfirm');
    const nameEl = document.getElementById('signupNameInput');
    const step2 = document.getElementById('signupStep2Wrap');
    const badge = document.getElementById('signupVerifiedBadge');
    const codeRow = document.getElementById('signupCodeRow');

    if (emailEl) { emailEl.value = ''; emailEl.disabled = false; }
    if (codeEl) { codeEl.value = ''; codeEl.disabled = false; }
    if (pwEl) pwEl.value = '';
    if (pw2El) pw2El.value = '';
    if (nameEl) nameEl.value = '';
    if (step2) step2.classList.add('is-locked');
    if (badge) badge.style.display = 'none';
    if (codeRow) codeRow.style.display = 'none';
    setMsg('gateSignupMsg', '', '');
  }

  // =========================================================================
  // 로그인 / 회원가입 / 비밀번호 찾기 처리
  // =========================================================================

  async function handleLoginSubmit(e) {
    if (e) e.preventDefault();
    const email = (document.getElementById('gateEmailInput')?.value || '').trim();
    const password = document.getElementById('gatePasswordInput')?.value || '';
    const btn = document.getElementById('btnLoginSubmit');

    if (!email || !password) {
      setMsg('gateLoginMsg', '이메일과 비밀번호를 모두 입력해 주세요.', 'error');
      return;
    }

    setMsg('gateLoginMsg', '⏳ 인증 서버에서 로그인 정보를 확인하고 있습니다 (약 1~3초 소요)...', 'info');
    setButtonLoading(btn, true, '⏳ 로그인 확인 중...');

    const res = await apiCall('login', { email: email, password: password });
    setButtonLoading(btn, false);

    if (!res.ok) {
      setMsg('gateLoginMsg', res.error || '로그인에 실패했습니다.', 'error');
      return;
    }

    setMsg('gateLoginMsg', '', '');
    saveSessionToken(res.token, res.user);
    completeAuthorization(res.user, false);
  }

  async function handleSendSignupCode() {
    const emailEl = document.getElementById('signupEmailInput');
    const btn = document.getElementById('btnSendSignupCode');
    const email = (emailEl?.value || '').trim();

    if (!email) {
      setMsg('gateSignupMsg', '아이디로 사용할 이메일을 입력해 주세요.', 'error');
      return;
    }

    setMsg('gateSignupMsg', '⏳ 인증메일을 발송하는 중입니다 (약 1~3초 소요)...', 'info');
    setButtonLoading(btn, true, '⏳ 발송 중...');

    const res = await apiCall('request_signup_code', { email: email });
    setButtonLoading(btn, false);

    if (!res.ok) {
      setMsg('gateSignupMsg', res.error || '인증메일 발송에 실패했습니다.', 'error');
      return;
    }

    const codeRow = document.getElementById('signupCodeRow');
    if (codeRow) codeRow.style.display = 'flex';
    setMsg('gateSignupMsg', res.message || '인증코드가 메일로 발송되었습니다.', 'success');
    startCooldown(btn, 60, 'signup');
    const codeInput = document.getElementById('signupCodeInput');
    if (codeInput) setTimeout(() => codeInput.focus(), 60);
  }

  async function handleVerifySignupCode() {
    const emailEl = document.getElementById('signupEmailInput');
    const codeEl = document.getElementById('signupCodeInput');
    const btn = document.getElementById('btnVerifySignupCode');
    const email = (emailEl?.value || '').trim();
    const code = (codeEl?.value || '').trim();

    if (!email || !code) {
      setMsg('gateSignupMsg', '이메일과 메일로 받은 6자리 인증코드를 입력해 주세요.', 'error');
      return;
    }

    setMsg('gateSignupMsg', '인증코드 확인 중...', 'info');
    setButtonLoading(btn, true, '확인 중...');

    const res = await apiCall('verify_signup_code', { email: email, code: code });
    setButtonLoading(btn, false);

    if (!res.ok) {
      setMsg('gateSignupMsg', res.error || '인증코드가 올바르지 않습니다.', 'error');
      return;
    }

    signupVerifiedToken = res.signup_token;
    signupVerifiedEmail = email.toLowerCase();

    if (emailEl) emailEl.disabled = true;
    if (codeEl) codeEl.disabled = true;
    const codeRow = document.getElementById('signupCodeRow');
    if (codeRow) codeRow.style.display = 'none';
    const badge = document.getElementById('signupVerifiedBadge');
    if (badge) badge.style.display = 'flex';

    const step2 = document.getElementById('signupStep2Wrap');
    if (step2) step2.classList.remove('is-locked');

    setMsg('gateSignupMsg', '이메일 인증 완료! 비밀번호와 실명을 입력하고 가입을 신청해 주세요.', 'success');
    const pwEl = document.getElementById('signupPasswordInput');
    if (pwEl) setTimeout(() => pwEl.focus(), 60);
  }

  async function handleSignupSubmit(e) {
    if (e) e.preventDefault();
    const password = document.getElementById('signupPasswordInput')?.value || '';
    const password2 = document.getElementById('signupPasswordConfirm')?.value || '';
    const name = (document.getElementById('signupNameInput')?.value || '').trim();
    const btn = document.getElementById('btnSignupSubmit');

    if (!signupVerifiedToken || !signupVerifiedEmail) {
      setMsg('gateSignupMsg', '먼저 이메일 인증을 완료해 주세요.', 'error');
      return;
    }
    if (password.length < 6) {
      setMsg('gateSignupMsg', '비밀번호는 최소 6자 이상으로 입력해 주세요.', 'error');
      return;
    }
    if (password !== password2) {
      setMsg('gateSignupMsg', '비밀번호 확인이 일치하지 않습니다.', 'error');
      return;
    }
    if (name.length < 2) {
      setMsg('gateSignupMsg', '실명을 2자 이상 입력해 주세요.', 'error');
      return;
    }

    setMsg('gateSignupMsg', '⏳ 가입 신청 및 마스터 알림 발송 중입니다 (약 2~4초 소요)...', 'info');
    setButtonLoading(btn, true, '⏳ 신청 처리 중...');

    const res = await apiCall('submit_signup', {
      email: signupVerifiedEmail,
      signup_token: signupVerifiedToken,
      password: password,
      name: name
    });
    setButtonLoading(btn, false);

    if (!res.ok) {
      setMsg('gateSignupMsg', res.error || '가입 신청에 실패했습니다.', 'error');
      return;
    }

    const doneEmailEl = document.getElementById('signupDoneEmail');
    if (doneEmailEl) doneEmailEl.textContent = signupVerifiedEmail;
    resetSignupForm();
    switchAuthView('signupDone');
  }

  async function handleForgotSubmit(e) {
    if (e) e.preventDefault();
    const email = (document.getElementById('forgotEmailInput')?.value || '').trim();
    const btn = document.getElementById('btnForgotSubmit');

    if (!email) {
      setMsg('gateForgotMsg', '가입하신 이메일 주소를 입력해 주세요.', 'error');
      return;
    }

    setMsg('gateForgotMsg', '⏳ 임시 비밀번호 발급 및 메일 발송 중입니다 (약 1~3초 소요)...', 'info');
    setButtonLoading(btn, true, '⏳ 발송 중...');

    const res = await apiCall('forgot_password', { email: email });
    setButtonLoading(btn, false);

    if (!res.ok) {
      setMsg('gateForgotMsg', res.error || '임시 비밀번호 발송에 실패했습니다.', 'error');
      return;
    }

    setMsg('gateForgotMsg', res.message || '임시 비밀번호가 이메일로 발송되었습니다.', 'success');
    const loginEmail = document.getElementById('gateEmailInput');
    if (loginEmail) loginEmail.value = email;
  }

  // =========================================================================
  // 세션 승인 · 앱 실행 · 헤더 UI 동기화 · 로그아웃
  // =========================================================================

  function completeAuthorization(user, isLocalBypass) {
    currentUser = user;
    currentIsLocalBypass = !!isLocalBypass;
    window.isAppAuthorized = true;
    window.currentUserRole = (user && user.role === 'master') ? 'master' : 'viewer';

    snapshotOriginalBoardVisibility();
    restoreOriginalBoardVisibility();

    const overlay = document.getElementById('authGateOverlay');
    if (overlay) {
      overlay.style.opacity = '0';
      overlay.style.pointerEvents = 'none';
      setTimeout(() => { overlay.style.display = 'none'; }, 240);
    }

    if (typeof window.launchAppContent === 'function') {
      window.launchAppContent();
    }
    updateAuthHeaderUI(currentIsLocalBypass);

    // 권한 전환(마스터 <-> 일반) 및 재로그인 시에도 필독·사이드바·목록을 확실히 최신 상태로 재렌더링
    if (window.BOARD_DATA && window.BOARD_DATA.items) {
      if (typeof window.loadPinnedIssues === 'function') {
        window.loadPinnedIssues(window.BOARD_DATA.items);
      }
      if (typeof window.renderSidebarMenu === 'function') {
        window.renderSidebarMenu(window.BOARD_DATA.menu_sections, window.BOARD_DATA.items);
      }
      if (typeof window.selectMenuItem === 'function') {
        window.selectMenuItem('view_issues');
      } else if (typeof window.renderCurrentItems === 'function') {
        window.renderCurrentItems();
      }
    }

    if (currentIsLocalBypass) {
      if (typeof window.showToast === 'function') {
        window.showToast('로컬 미리보기(file://) 모드로 열람 중입니다.', '💻');
      }
      return;
    }

    if (user.must_change_password) {
      if (typeof window.showToast === 'function') {
        window.showToast('임시 비밀번호로 로그인되었습니다. 새 비밀번호로 변경해 주세요.', '🔑');
      }
      setTimeout(() => openAccountModal('password', true), 350);
    } else if (user.role === 'master') {
      if (typeof window.showToast === 'function') {
        window.showToast(`👑 ${user.name} (${user.email}) 마스터 로그인 완료`, '👑');
      }
      refreshMasterPendingBadge();
      handleAdminHashRoute();
    } else {
      if (typeof window.showToast === 'function') {
        window.showToast(`🔓 ${user.name}님 환영합니다.`, '🔓');
      }
    }
  }

  function updateAuthHeaderUI(isLocalBypass) {
    const bypass = (typeof isLocalBypass === 'boolean') ? isLocalBypass : currentIsLocalBypass;
    const isMaster = (window.currentUserRole === 'master');
    const masterBadge = document.getElementById('masterHeaderBadge');
    if (masterBadge) masterBadge.style.display = isMaster ? 'flex' : 'none';

    const adminBtn = document.getElementById('btnOpenAdminPanel');
    if (adminBtn) adminBtn.style.display = (isMaster && !bypass) ? 'inline-flex' : 'none';

    const accountBtn = document.getElementById('btnOpenAccountModal');
    if (accountBtn) {
      if (currentUser && !bypass) {
        accountBtn.style.display = 'inline-flex';
        const label = document.getElementById('headerUserLabel');
        if (label) label.textContent = currentUser.name || currentUser.email;
      } else {
        accountBtn.style.display = 'none';
      }
    }

    const lockBtn = document.getElementById('btnHeaderLogout');
    if (lockBtn) lockBtn.style.display = bypass ? 'none' : 'inline-flex';

    const masterCacheSection = document.getElementById('masterCacheResetSection');
    if (masterCacheSection) masterCacheSection.style.display = isMaster ? 'block' : 'none';
  }

  async function refreshMasterPendingBadge() {
    if (!currentUser || currentUser.role !== 'master' || !getConfig().apiUrl) return;
    const res = await apiCall('admin_list_users', {});
    if (res.ok) {
      const badge = document.getElementById('adminPendingBadge');
      if (badge) {
        if (res.pending_count > 0) {
          badge.textContent = String(res.pending_count);
          badge.style.display = 'inline-flex';
        } else {
          badge.style.display = 'none';
        }
      }
    }
  }

  function handleAdminHashRoute() {
    const hash = window.location.hash || '';
    if (hash === '#admin-users') {
      openAdminModal('users');
    } else if (hash === '#admin-notify') {
      openAdminModal('notify');
    }
  }

  async function handleLogout() {
    const tok = getStoredToken();
    if (tok && getConfig().apiUrl) {
      apiCall('logout', { token: tok }).catch(() => {});
    }
    clearSessionToken();
    currentUser = null;
    window.isAppAuthorized = false;
    window.currentUserRole = 'viewer';

    closeAccountModal();
    closeAdminModal();
    if (typeof window.closeSettingsModal === 'function') window.closeSettingsModal();

    const overlay = document.getElementById('authGateOverlay');
    if (overlay) {
      overlay.style.display = 'flex';
      overlay.style.pointerEvents = 'auto';
      setTimeout(() => { overlay.style.opacity = '1'; }, 10);
    }
    const pwEl = document.getElementById('gatePasswordInput');
    if (pwEl) pwEl.value = '';
    switchAuthView('login');

    if (typeof window.showToast === 'function') {
      window.showToast('안전하게 로그아웃되었습니다.', '🔒');
    }
  }

  // =========================================================================
  // 내 계정 설정 모달 (비밀번호 변경 · 연결 이메일 변경)
  // =========================================================================

  function openAccountModal(defaultTab, forceNotice) {
    if (!currentUser) return;
    const modal = document.getElementById('accountModal');
    if (!modal) return;

    const nameEl = document.getElementById('accDisplayName');
    const emailEl = document.getElementById('accDisplayEmail');
    const roleEl = document.getElementById('accDisplayRole');
    const tempWarn = document.getElementById('accTempPwNotice');

    if (nameEl) nameEl.textContent = currentUser.name || '-';
    if (emailEl) emailEl.textContent = currentUser.email || '-';
    if (roleEl) roleEl.textContent = currentUser.role === 'master' ? '👑 마스터 관리자' : '👤 승인 회원';
    if (tempWarn) tempWarn.style.display = (forceNotice || currentUser.must_change_password) ? 'block' : 'none';

    switchAccountTab(defaultTab || 'password');
    modal.classList.add('active');
  }

  function closeAccountModal() {
    const modal = document.getElementById('accountModal');
    if (modal) modal.classList.remove('active');
    setMsg('accPwMsg', '', '');
    setMsg('accEmailMsg', '', '');
  }

  function switchAccountTab(tabName) {
    ['password', 'email'].forEach(t => {
      const panel = document.getElementById('accPanel_' + t);
      const btn = document.getElementById('accTab_' + t);
      if (panel) panel.style.display = (t === tabName) ? 'block' : 'none';
      if (btn) btn.classList.toggle('active', t === tabName);
    });
    setMsg('accPwMsg', '', '');
    setMsg('accEmailMsg', '', '');
  }

  async function handleChangePasswordSubmit(e) {
    if (e) e.preventDefault();
    const curPw = document.getElementById('accCurrentPw')?.value || '';
    const newPw = document.getElementById('accNewPw')?.value || '';
    const newPw2 = document.getElementById('accNewPwConfirm')?.value || '';
    const btn = document.getElementById('btnAccSavePw');

    if (!curPw || newPw.length < 6) {
      setMsg('accPwMsg', '현재 비밀번호를 입력하고, 새 비밀번호는 최소 6자 이상으로 설정해 주세요.', 'error');
      return;
    }
    if (newPw !== newPw2) {
      setMsg('accPwMsg', '새 비밀번호와 확인 입력이 일치하지 않습니다.', 'error');
      return;
    }

    setMsg('accPwMsg', '비밀번호 변경 중...', 'info');
    setButtonLoading(btn, true, '저장 중...');
    const res = await apiCall('change_password', { current_password: curPw, new_password: newPw });
    setButtonLoading(btn, false);

    if (!res.ok) {
      setMsg('accPwMsg', res.error || '비밀번호 변경에 실패했습니다.', 'error');
      return;
    }

    if (currentUser) currentUser.must_change_password = false;
    const tempWarn = document.getElementById('accTempPwNotice');
    if (tempWarn) tempWarn.style.display = 'none';

    document.getElementById('accCurrentPw').value = '';
    document.getElementById('accNewPw').value = '';
    document.getElementById('accNewPwConfirm').value = '';
    setMsg('accPwMsg', res.message || '비밀번호가 변경되었습니다.', 'success');
    if (typeof window.showToast === 'function') window.showToast('비밀번호가 변경되었습니다.', '🔑');
  }

  async function handleSendEmailChangeCode() {
    const newEmail = (document.getElementById('accNewEmail')?.value || '').trim();
    const btn = document.getElementById('btnSendEmailChgCode');

    if (!newEmail) {
      setMsg('accEmailMsg', '변경할 새 이메일 주소를 입력해 주세요.', 'error');
      return;
    }

    setMsg('accEmailMsg', '새 이메일로 인증코드 발송 중...', 'info');
    setButtonLoading(btn, true, '발송 중...');
    const res = await apiCall('request_email_change_code', { new_email: newEmail });
    setButtonLoading(btn, false);

    if (!res.ok) {
      setMsg('accEmailMsg', res.error || '인증코드 발송에 실패했습니다.', 'error');
      return;
    }

    setMsg('accEmailMsg', res.message || '새 이메일로 인증코드를 발송했습니다.', 'success');
    startCooldown(btn, 60, 'emailChg');
  }

  async function handleConfirmEmailChangeSubmit(e) {
    if (e) e.preventDefault();
    const newEmail = (document.getElementById('accNewEmail')?.value || '').trim();
    const code = (document.getElementById('accEmailChgCode')?.value || '').trim();
    const currentPw = document.getElementById('accEmailChgPw')?.value || '';
    const btn = document.getElementById('btnConfirmEmailChg');

    if (!newEmail || !code || !currentPw) {
      setMsg('accEmailMsg', '새 이메일, 6자리 인증코드, 현재 비밀번호를 모두 입력해 주세요.', 'error');
      return;
    }

    setMsg('accEmailMsg', '이메일 변경 처리 중...', 'info');
    setButtonLoading(btn, true, '변경 중...');
    const res = await apiCall('confirm_email_change', {
      new_email: newEmail,
      code: code,
      current_password: currentPw
    });
    setButtonLoading(btn, false);

    if (!res.ok) {
      setMsg('accEmailMsg', res.error || '이메일 변경에 실패했습니다.', 'error');
      return;
    }

    if (currentUser) {
      currentUser.email = res.new_email;
      saveSessionToken(getStoredToken(), currentUser);
    }
    const emailEl = document.getElementById('accDisplayEmail');
    if (emailEl) emailEl.textContent = res.new_email;
    document.getElementById('accNewEmail').value = '';
    document.getElementById('accEmailChgCode').value = '';
    document.getElementById('accEmailChgPw').value = '';
    setMsg('accEmailMsg', res.message || '이메일이 변경되었습니다.', 'success');
    if (typeof window.showToast === 'function') window.showToast('연결된 이메일이 변경되었습니다.', '✉️');
  }

  // =========================================================================
  // 마스터 관리자 패널 (회원 승인 · 변경 알림 초안 수정 및 발송)
  // =========================================================================

  function openAdminModal(defaultTab) {
    if (!currentUser || currentUser.role !== 'master') {
      if (typeof window.showToast === 'function') window.showToast('마스터 권한이 필요합니다.', '⚠️');
      return;
    }
    const modal = document.getElementById('adminModal');
    if (!modal) return;
    modal.classList.add('active');
    switchAdminTab(defaultTab || 'users');
  }

  function closeAdminModal() {
    const modal = document.getElementById('adminModal');
    if (modal) modal.classList.remove('active');
  }

  function switchAdminTab(tabName) {
    ['users', 'notify'].forEach(t => {
      const panel = document.getElementById('adminPanel_' + t);
      const btn = document.getElementById('adminTab_' + t);
      if (panel) panel.style.display = (t === tabName) ? 'block' : 'none';
      if (btn) btn.classList.toggle('active', t === tabName);
    });

    if (tabName === 'users') {
      loadAdminUsers();
    } else if (tabName === 'notify') {
      loadAdminDrafts();
    }
  }

  async function loadAdminUsers() {
    const wrap = document.getElementById('adminUsersTableWrap');
    if (wrap) wrap.innerHTML = '<div class="admin-loading">회원 목록을 불러오는 중...</div>';

    const res = await apiCall('admin_list_users', {});
    if (!res.ok) {
      if (wrap) wrap.innerHTML = `<div class="admin-empty">${esc(res.error || '불러오기 실패')}</div>`;
      return;
    }

    adminUsersCache = res.users || [];
    const quotaEl = document.getElementById('adminQuotaLabel');
    if (quotaEl && res.quota_remaining !== undefined) {
      quotaEl.textContent = `오늘 Gmail 남은 발송 한도: ${res.quota_remaining}건`;
    }

    const badge = document.getElementById('adminPendingBadge');
    if (badge) {
      if (res.pending_count > 0) {
        badge.textContent = String(res.pending_count);
        badge.style.display = 'inline-flex';
      } else {
        badge.style.display = 'none';
      }
    }

    const pendingTabBadge = document.getElementById('adminTabPendingCount');
    if (pendingTabBadge) {
      pendingTabBadge.textContent = res.pending_count > 0 ? ` (${res.pending_count})` : '';
    }

    renderAdminUsersTable();
  }

  function setAdminUserFilter(filter) {
    adminUserFilter = filter;
    ['all', 'pending', 'approved', 'rejected'].forEach(f => {
      const btn = document.getElementById('btnUserFilter_' + f);
      if (btn) btn.classList.toggle('active', f === filter);
    });
    renderAdminUsersTable();
  }

  function renderAdminUsersTable() {
    const wrap = document.getElementById('adminUsersTableWrap');
    if (!wrap) return;

    const list = adminUsersCache.filter(u => {
      if (adminUserFilter === 'all') return true;
      return u.status === adminUserFilter;
    });

    if (list.length === 0) {
      wrap.innerHTML = '<div class="admin-empty">해당 조건의 회원이 없습니다.</div>';
      return;
    }

    const statusBadge = s => {
      if (s === 'approved') return '<span class="status-pill is-approved">승인 완료</span>';
      if (s === 'pending') return '<span class="status-pill is-pending">승인 대기</span>';
      return '<span class="status-pill is-rejected">반려됨</span>';
    };

    let html = `
      <table class="admin-table">
        <thead>
          <tr>
            <th>실명</th>
            <th>이메일 (ID)</th>
            <th>권한</th>
            <th>상태</th>
            <th>신청일</th>
            <th>최근 로그인</th>
            <th style="text-align:right;">관리</th>
          </tr>
        </thead>
        <tbody>`;

    list.forEach(u => {
      let actions = '';
      if (u.role === 'master') {
        actions = '<span class="admin-muted-tag">마스터</span>';
      } else {
        const safeEmail = esc(u.email);
        const safeName = esc(u.name);
        if (u.status === 'pending' || u.status === 'rejected') {
          actions += `<button type="button" class="admin-mini-btn is-primary" onclick="window.WebboardAuth.decideUser('${safeEmail}', 'approve', '${safeName}')">승인</button>`;
        }
        if (u.status === 'pending' || u.status === 'approved') {
          actions += `<button type="button" class="admin-mini-btn" onclick="window.WebboardAuth.decideUser('${safeEmail}', 'reject', '${safeName}')">반려/정지</button>`;
        }
        actions += `<button type="button" class="admin-mini-btn is-danger" onclick="window.WebboardAuth.decideUser('${safeEmail}', 'delete', '${safeName}')">삭제</button>`;
      }

      html += `
        <tr>
          <td><strong>${esc(u.name)}</strong></td>
          <td style="font-family:'JetBrains Mono',monospace;font-size:0.82rem;">${esc(u.email)}</td>
          <td>${u.role === 'master' ? '👑 마스터' : '일반 회원'}</td>
          <td>${statusBadge(u.status)}</td>
          <td class="tabular">${formatDateTimeShort(u.created_at)}</td>
          <td class="tabular">${formatDateTimeShort(u.last_login_at)}</td>
          <td style="text-align:right;white-space:nowrap;">${actions}</td>
        </tr>`;
    });

    html += '</tbody></table>';
    wrap.innerHTML = html;
  }

  async function decideUser(email, decision, name) {
    const labelMap = {
      approve: `${name} (${email}) 님의 가입을 승인하고 완료 메일을 발송할까요?`,
      reject: `${name} (${email}) 님의 계정을 반려/정지 상태로 변경할까요?`,
      delete: `${name} (${email}) 님의 계정을 영구 삭제할까요?`
    };
    if (!confirm(labelMap[decision] || '처리할까요?')) return;

    const res = await apiCall('admin_update_user_status', { target_email: email, decision: decision });
    if (!res.ok) {
      alert(res.error || '처리 중 오류가 발생했습니다.');
      return;
    }

    if (typeof window.showToast === 'function') {
      window.showToast(res.message || '처리되었습니다.', decision === 'approve' ? '✅' : 'ℹ️');
    }
    loadAdminUsers();
  }

  // --- 변경 알림 초안 관리 · 수정 · 발송 ---

  async function loadAdminDrafts() {
    const listEl = document.getElementById('adminDraftList');
    if (listEl) listEl.innerHTML = '<div class="admin-loading">알림 목록 불러오는 중...</div>';

    const res = await apiCall('admin_list_drafts', {});
    if (!res.ok) {
      if (listEl) listEl.innerHTML = `<div class="admin-empty">${esc(res.error || '불러오기 실패')}</div>`;
      return;
    }

    adminDraftsCache = res.drafts || [];
    adminApprovedMembers = res.approved_members || [];

    const quotaEl = document.getElementById('adminQuotaLabel');
    if (quotaEl && res.quota_remaining !== undefined) {
      quotaEl.textContent = `오늘 Gmail 남은 발송 한도: ${res.quota_remaining}건`;
    }
    const allCntEl = document.getElementById('notifyAllMemberCount');
    if (allCntEl) allCntEl.textContent = String(adminApprovedMembers.length);

    renderNotifyMemberCheckboxes([]);
    renderDraftList();

    if (selectedDraftId && adminDraftsCache.some(d => d.draft_id === selectedDraftId)) {
      selectDraft(selectedDraftId);
    } else if (adminDraftsCache.length > 0) {
      selectDraft(adminDraftsCache[0].draft_id);
    } else {
      startNewDraft();
    }
  }

  function renderDraftList() {
    const listEl = document.getElementById('adminDraftList');
    if (!listEl) return;

    if (adminDraftsCache.length === 0) {
      listEl.innerHTML = '<div class="admin-empty">등록된 알림 초안이 없습니다.<br>상단 [+ 새 공지 작성]을 눌러 작성하거나, 배포 시 자동 생성됩니다.</div>';
      return;
    }

    listEl.innerHTML = adminDraftsCache.map(d => {
      const isSelected = d.draft_id === selectedDraftId;
      const isSent = d.status === 'sent';
      return `
        <button type="button" class="draft-list-item ${isSelected ? 'active' : ''}" onclick="window.WebboardAuth.selectDraft('${esc(d.draft_id)}')">
          <div class="draft-item-top">
            <span class="status-pill ${isSent ? 'is-approved' : 'is-pending'}">${isSent ? '발송 완료 (' + d.sent_count + '명)' : '발송 대기'}</span>
            <span class="draft-item-date">${formatDateTimeShort(isSent ? d.sent_at : d.created_at)}</span>
          </div>
          <div class="draft-item-subject">${esc(d.subject)}</div>
        </button>`;
    }).join('');
  }

  function selectDraft(draftId) {
    selectedDraftId = draftId;
    const d = adminDraftsCache.find(item => item.draft_id === draftId);
    if (!d) return;

    renderDraftList();
    setMsg('notifyEditorMsg', '', '');

    const isSent = d.status === 'sent';
    document.getElementById('notifySubjectInput').value = d.subject || '';
    document.getElementById('notifyBodyInput').value = d.body || '';
    document.getElementById('notifySubjectInput').disabled = isSent;
    document.getElementById('notifyBodyInput').disabled = isSent;

    const metaEl = document.getElementById('notifyDraftMeta');
    if (metaEl) {
      metaEl.textContent = isSent
        ? `발송 완료 (${formatDateTimeShort(d.sent_at)} · 총 ${d.sent_count}명 발송)`
        : `발송 대기 초안 · ${d.changed_summary || '수정 후 회원에게 발송할 수 있습니다.'}`;
    }

    const modeAll = document.getElementById('notifyModeAll');
    const modeSel = document.getElementById('notifyModeSelected');
    if (modeAll && modeSel) {
      modeAll.checked = d.recipients_mode !== 'selected';
      modeSel.checked = d.recipients_mode === 'selected';
      modeAll.disabled = isSent;
      modeSel.disabled = isSent;
    }
    renderNotifyMemberCheckboxes(d.recipients_emails || [], isSent);
    toggleNotifyRecipientBox();

    const btnSave = document.getElementById('btnNotifySave');
    const btnSend = document.getElementById('btnNotifySend');
    const btnDel = document.getElementById('btnNotifyDelete');
    if (btnSave) btnSave.style.display = isSent ? 'none' : 'inline-flex';
    if (btnSend) btnSend.style.display = isSent ? 'none' : 'inline-flex';
    if (btnDel) btnDel.style.display = 'inline-flex';
  }

  function startNewDraft() {
    selectedDraftId = '';
    renderDraftList();
    setMsg('notifyEditorMsg', '', '');

    const today = new Date();
    const dateStr = `${today.getFullYear()}-${String(today.getMonth() + 1).padStart(2, '0')}-${String(today.getDate()).padStart(2, '0')}`;
    document.getElementById('notifySubjectInput').value = `[ROOSTER RUMBLE 웹보드] 업데이트 안내 (${dateStr})`;
    document.getElementById('notifyBodyInput').value = '안녕하세요.\nROOSTER RUMBLE 산출물 웹보드에 신규/수정 내용이 반영되었습니다.\n\n[주요 변경 사항]\n- \n\n웹보드에 접속해 최신 문서를 확인해 주세요.';
    document.getElementById('notifySubjectInput').disabled = false;
    document.getElementById('notifyBodyInput').disabled = false;

    const metaEl = document.getElementById('notifyDraftMeta');
    if (metaEl) metaEl.textContent = '새 알림 초안 작성 중 (저장하거나 바로 발송할 수 있습니다.)';

    const modeAll = document.getElementById('notifyModeAll');
    const modeSel = document.getElementById('notifyModeSelected');
    if (modeAll && modeSel) {
      modeAll.checked = true;
      modeSel.checked = false;
      modeAll.disabled = false;
      modeSel.disabled = false;
    }
    renderNotifyMemberCheckboxes([], false);
    toggleNotifyRecipientBox();

    document.getElementById('btnNotifySave').style.display = 'inline-flex';
    document.getElementById('btnNotifySend').style.display = 'inline-flex';
    document.getElementById('btnNotifyDelete').style.display = 'none';
  }

  function renderNotifyMemberCheckboxes(selectedEmails, disabled) {
    const box = document.getElementById('notifyMemberChecklist');
    if (!box) return;
    const set = new Set((selectedEmails || []).map(e => String(e).toLowerCase()));
    if (adminApprovedMembers.length === 0) {
      box.innerHTML = '<div class="admin-empty" style="padding:10px;">승인된 회원이 없습니다.</div>';
      return;
    }
    box.innerHTML = adminApprovedMembers.map(m => {
      const checked = set.has(m.email.toLowerCase()) ? 'checked' : '';
      return `
        <label class="notify-member-chk">
          <input type="checkbox" class="notify-recipient-item" value="${esc(m.email)}" ${checked} ${disabled ? 'disabled' : ''}>
          <span><strong>${esc(m.name)}</strong> (${esc(m.email)})</span>
        </label>`;
    }).join('');
  }

  function toggleNotifyRecipientBox() {
    const modeSel = document.getElementById('notifyModeSelected');
    const box = document.getElementById('notifyMemberChecklist');
    if (box) {
      box.style.display = (modeSel && modeSel.checked) ? 'grid' : 'none';
    }
  }

  function collectDraftPayload() {
    const subject = (document.getElementById('notifySubjectInput')?.value || '').trim();
    const body = (document.getElementById('notifyBodyInput')?.value || '').trim();
    const modeSel = document.getElementById('notifyModeSelected');
    const recipientsMode = (modeSel && modeSel.checked) ? 'selected' : 'all';
    const recipientsEmails = Array.from(document.querySelectorAll('.notify-recipient-item:checked')).map(el => el.value);
    return {
      draft_id: selectedDraftId,
      subject: subject,
      body: body,
      recipients_mode: recipientsMode,
      recipients_emails: recipientsEmails
    };
  }

  async function handleSaveDraft() {
    const payload = collectDraftPayload();
    if (!payload.subject || !payload.body) {
      setMsg('notifyEditorMsg', '메일 제목과 본문을 모두 입력해 주세요.', 'error');
      return;
    }
    const btn = document.getElementById('btnNotifySave');
    setButtonLoading(btn, true, '저장 중...');
    const res = await apiCall('admin_save_draft', payload);
    setButtonLoading(btn, false);

    if (!res.ok) {
      setMsg('notifyEditorMsg', res.error || '초안 저장 실패', 'error');
      return;
    }
    selectedDraftId = res.draft_id || selectedDraftId;
    setMsg('notifyEditorMsg', res.message || '초안이 저장되었습니다.', 'success');
    loadAdminDrafts();
  }

  async function handleSendDraft(testOnly) {
    const payload = collectDraftPayload();
    if (!payload.subject || !payload.body) {
      setMsg('notifyEditorMsg', '메일 제목과 본문을 모두 입력해 주세요.', 'error');
      return;
    }

    if (!testOnly) {
      const targetDesc = payload.recipients_mode === 'selected'
        ? `선택한 ${payload.recipients_emails.length}명`
        : `승인된 전체 회원 ${adminApprovedMembers.length}명`;
      if (payload.recipients_mode === 'selected' && payload.recipients_emails.length === 0) {
        setMsg('notifyEditorMsg', '발송할 회원을 1명 이상 선택해 주세요.', 'error');
        return;
      }
      if (!confirm(`[${payload.subject}]\n\n${targetDesc}에게 변경 알림 메일을 지금 발송하시겠습니까?`)) {
        return;
      }
    }

    payload.test_only = !!testOnly;
    const btn = document.getElementById(testOnly ? 'btnNotifyTest' : 'btnNotifySend');
    setMsg('notifyEditorMsg', testOnly ? '테스트 메일 발송 중...' : '회원들에게 메일 발송 중...', 'info');
    setButtonLoading(btn, true, '발송 중...');

    const res = await apiCall('admin_send_draft', payload);
    setButtonLoading(btn, false);

    if (!res.ok) {
      setMsg('notifyEditorMsg', res.error || '발송에 실패했습니다.', 'error');
      return;
    }

    setMsg('notifyEditorMsg', res.message || '발송 완료', 'success');
    if (typeof window.showToast === 'function') {
      window.showToast(res.message || '발송 완료', '📢');
    }
    if (!testOnly) {
      loadAdminDrafts();
    } else if (res.quota_remaining !== undefined) {
      const quotaEl = document.getElementById('adminQuotaLabel');
      if (quotaEl) quotaEl.textContent = `오늘 Gmail 남은 발송 한도: ${res.quota_remaining}건`;
    }
  }

  async function handleDeleteDraft() {
    if (!selectedDraftId) return;
    if (!confirm('선택한 알림 초안(또는 이력)을 삭제하시겠습니까?')) return;
    const res = await apiCall('admin_delete_draft', { draft_id: selectedDraftId });
    if (!res.ok) {
      setMsg('notifyEditorMsg', res.error || '삭제 실패', 'error');
      return;
    }
    selectedDraftId = '';
    if (typeof window.showToast === 'function') window.showToast('삭제되었습니다.', '🗑️');
    loadAdminDrafts();
  }

  // =========================================================================
  // 초기 부트스트랩
  // =========================================================================

  async function initWebboardAuth() {
    const cfg = getConfig();

    // 1) 로컬 PC에서 file:// 로 직접 열람 시: 간편 로컬 미리보기 모드
    if (isLocalFileProtocol() && cfg.bypassLocal) {
      completeAuthorization({
        email: cfg.masterEmail,
        name: '로컬 미리보기',
        role: 'master',
        must_change_password: false
      }, true);
      return;
    }

    // API URL 미설정 안내 배너 표시
    const setupWarn = document.getElementById('authSetupWarning');
    if (setupWarn) {
      setupWarn.style.display = cfg.apiUrl ? 'none' : 'block';
    }

    // 2) 저장된 세션 토큰이 있으면 로딩 스피너 표시 후 백엔드에 유효성 검증
    const savedToken = getStoredToken();
    if (savedToken && cfg.apiUrl) {
      const overlay = document.getElementById('authGateOverlay');
      if (overlay) {
        overlay.style.display = 'flex';
        overlay.style.opacity = '1';
      }
      switchAuthView('checking');
      const res = await apiCall('check_session', { token: savedToken });
      if (res.ok && res.user) {
        completeAuthorization(res.user, false);
        return;
      }
      clearSessionToken();
    }

    // 3) 미로그인 상태 -> 로그인 게이트 표시
    window.isAppAuthorized = false;
    const overlay = document.getElementById('authGateOverlay');
    if (overlay) {
      overlay.style.display = 'flex';
      overlay.style.opacity = '1';
    }
    switchAuthView('login');
  }

  // 전역 공개 API
  window.WebboardAuth = {
    init: initWebboardAuth,
    updateHeaderUI: updateAuthHeaderUI,
    switchAuthView: switchAuthView,
    resetSignupForm: resetSignupForm,
    handleLoginSubmit: handleLoginSubmit,
    handleSendSignupCode: handleSendSignupCode,
    handleVerifySignupCode: handleVerifySignupCode,
    handleSignupSubmit: handleSignupSubmit,
    handleForgotSubmit: handleForgotSubmit,
    logout: handleLogout,
    openAccountModal: openAccountModal,
    closeAccountModal: closeAccountModal,
    switchAccountTab: switchAccountTab,
    handleChangePasswordSubmit: handleChangePasswordSubmit,
    handleSendEmailChangeCode: handleSendEmailChangeCode,
    handleConfirmEmailChangeSubmit: handleConfirmEmailChangeSubmit,
    openAdminModal: openAdminModal,
    closeAdminModal: closeAdminModal,
    switchAdminTab: switchAdminTab,
    loadAdminUsers: loadAdminUsers,
    setAdminUserFilter: setAdminUserFilter,
    decideUser: decideUser,
    loadAdminDrafts: loadAdminDrafts,
    selectDraft: selectDraft,
    startNewDraft: startNewDraft,
    toggleNotifyRecipientBox: toggleNotifyRecipientBox,
    handleSaveDraft: handleSaveDraft,
    handleSendDraft: handleSendDraft,
    handleDeleteDraft: handleDeleteDraft
  };

  // 기존 lockSession 호출 호환 유지
  window.lockSession = handleLogout;
})();
