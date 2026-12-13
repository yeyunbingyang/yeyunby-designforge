/**
 * DesignForge Real-Project Template · Courseware Auto-Playback Engine (Proposal 1)
 * 悬浮多剧本胶囊 + 向上展开多剧本抽屉 + 虚拟鼠标指针 + 人工操作自动让位
 *
 * 用法：
 *   window.DesignForgeCourseware.mount({
 *     getActivePageKey: () => document.body.dataset.page || 'home',
 *     pageLabels: { home: '首页', list: '列表页' },
 *     pageNavOrder: [
 *       { key: 'home', sel: '.nav[data-page="home"]' },
 *       { key: 'list', sel: '.nav[data-page="list"]' },
 *     ],
 *     scenarios: {
 *       home: [
 *         { name: '主流程演示', steps: [{ sel: '#btnScan', tip: '点击执行扫描' }] },
 *       ],
 *     },
 *     navSelector: '.nav',
 *     stepIntervalMs: 3100,
 *     idleResumeMs: 7000,
 *     onInit: () => {},
 *   });
 */
(() => {
  const STYLE_ID = 'df-courseware-engine-styles';
  const ENGINE_CSS = `
    @keyframes dfDemoBtnPulse {
      0% { box-shadow: 0 0 0 0 rgba(45, 212, 191, .55); }
      70% { box-shadow: 0 0 0 9px rgba(45, 212, 191, 0); }
      100% { box-shadow: 0 0 0 0 rgba(45, 212, 191, 0); }
    }
    @keyframes dfDemoRippleOut {
      0% { transform: translate(-50%, -50%) scale(.25); opacity: .95; }
      100% { transform: translate(-50%, -50%) scale(2.4); opacity: 0; }
    }
    .demo-scan-pulse {
      animation: dfDemoBtnPulse 1.05s ease-out infinite !important;
      border-color: var(--ui-accent, #2dd4bf) !important;
    }
    .demo-ghost-cursor {
      position: fixed; left: 0; top: 0; z-index: 9999; pointer-events: none;
      display: flex; align-items: flex-start; gap: 6px; opacity: 0;
      transition: transform 680ms cubic-bezier(.22, 1, .36, 1), opacity 220ms ease;
      will-change: transform, opacity;
    }
    .demo-ghost-cursor.visible { opacity: 1; }
    .demo-ghost-cursor svg {
      width: 22px; height: 22px;
      filter: drop-shadow(0 3px 6px rgba(0, 0, 0, .45));
      transition: transform 130ms ease;
    }
    .demo-ghost-cursor.clicking svg { transform: scale(.82); }
    .demo-cursor-tip {
      margin-top: 16px; padding: 5px 10px; border-radius: 7px;
      background: rgba(12, 17, 24, .92);
      border: 1px solid var(--ui-accent, #2dd4bf);
      color: #f0fdfa; font-size: 12px; font-weight: 600; white-space: nowrap;
      box-shadow: 0 8px 22px rgba(0, 0, 0, .35);
    }
    .demo-click-ripple {
      position: fixed; z-index: 9998; width: 22px; height: 22px; border-radius: 50%;
      border: 2px solid var(--ui-accent, #2dd4bf); background: rgba(45, 212, 191, .22);
      pointer-events: none;
      animation: dfDemoRippleOut 520ms cubic-bezier(.16, 1, .3, 1) forwards;
    }
    .demo-dock-wrap {
      position: fixed; right: 18px; bottom: 16px; z-index: 96;
      display: flex; flex-direction: column; align-items: flex-end; gap: 8px;
      font-family: system-ui, -apple-system, "Segoe UI", "Microsoft YaHei UI", sans-serif;
    }
    .demo-popover {
      width: 344px; max-width: calc(100vw - 32px); padding: 12px; border-radius: 12px;
      border: 1px solid var(--ui-accent-border, rgba(45, 212, 191, .42));
      background: var(--ui-surface, #131a24); color: var(--ui-text, #eef3f8);
      box-shadow: 0 18px 46px rgba(0, 0, 0, .42);
      display: none; flex-direction: column; gap: 8px;
    }
    .demo-popover.open { display: flex; }
    .demo-pop-head {
      display: flex; align-items: center; justify-content: space-between;
      padding-bottom: 8px;
      border-bottom: 1px solid var(--ui-border-soft, #1d2736);
      font-size: 13px; font-weight: 700;
    }
    .demo-pop-head small { font-weight: 500; font-size: 11px; color: var(--ui-muted, #8b9bb4); }
    .demo-pop-list { display: flex; flex-direction: column; gap: 6px; max-height: 260px; overflow: auto; }
    .demo-scen-btn {
      width: 100%; height: auto !important; padding: 9px 11px !important; border-radius: 8px !important;
      border: 1px solid var(--ui-border, #253142) !important;
      background: var(--ui-surface-2, #18212e) !important;
      display: flex !important; flex-direction: column !important; align-items: flex-start !important; gap: 2px !important;
      text-align: left; cursor: pointer;
    }
    .demo-scen-btn.active {
      border-color: var(--ui-accent, #2dd4bf) !important;
      background: var(--ui-accent-soft, rgba(45, 212, 191, .13)) !important;
    }
    .demo-scen-btn b { font-size: 12px; color: var(--ui-text, #eef3f8); }
    .demo-scen-btn small { font-size: 11px; color: var(--ui-muted, #8b9bb4); }
    .demo-scen-btn.active small { color: var(--ui-accent, #2dd4bf); }
    .demo-mode-bar {
      display: grid; grid-template-columns: repeat(3, 1fr); gap: 4px;
      padding-top: 8px; border-top: 1px solid var(--ui-border-soft, #1d2736);
    }
    .demo-mode-bar button {
      height: 28px !important; padding: 0 4px !important; font-size: 11px !important;
      border-radius: 6px !important; cursor: pointer;
      border: 1px solid var(--ui-border, #253142);
      background: var(--ui-surface-2, #18212e); color: var(--ui-text, #eef3f8);
    }
    .demo-mode-bar button.active {
      background: var(--ui-accent-soft, rgba(45, 212, 191, .14)) !important;
      border-color: var(--ui-accent-border, rgba(45, 212, 191, .45)) !important;
      color: var(--ui-accent, #2dd4bf) !important; font-weight: 700;
    }
    .demo-cycle-dock {
      display: flex; align-items: center; gap: 7px; padding: 5px 8px 5px 11px;
      border-radius: 99px;
      border: 1px solid var(--ui-accent-border, rgba(45, 212, 191, .42));
      background: var(--ui-surface, #131a24); color: var(--ui-text, #eef3f8);
      font-size: 12px; box-shadow: 0 8px 24px rgba(0, 0, 0, .32);
    }
    .demo-cycle-dot {
      width: 8px; height: 8px; border-radius: 50%;
      background: var(--ui-accent, #2dd4bf); flex: none;
    }
    .demo-cycle-dock.paused .demo-cycle-dot { background: var(--ui-muted, #8b9bb4); }
    .demo-scen-trigger {
      height: 26px !important; padding: 0 8px !important; border: 0 !important;
      background: transparent !important; color: var(--ui-text, #eef3f8) !important;
      font-size: 12px !important; font-weight: 600 !important; cursor: pointer;
      white-space: nowrap;
    }
    .demo-scen-trigger:hover { background: var(--ui-surface-hover, rgba(255, 255, 255, .06)) !important; border-radius: 99px; }
    .demo-cycle-dock .demo-mini-btn {
      height: 26px !important; padding: 0 9px !important; font-size: 11px !important;
      border-radius: 99px !important; cursor: pointer; white-space: nowrap;
      border: 1px solid var(--ui-border, #253142);
      background: var(--ui-surface-2, #18212e); color: var(--ui-text, #eef3f8);
    }
    @media (prefers-reduced-motion: reduce) {
      .demo-ghost-cursor { transition: opacity 120ms ease; }
      .demo-scan-pulse { animation: none !important; }
    }
  `;

  let activeInstance = null;

  function mount(config) {
    if (activeInstance) activeInstance.destroy();
    const cfg = Object.assign(
      {
        getActivePageKey: () => document.body.dataset.page || 'home',
        pageLabels: {},
        pageNavOrder: [],
        scenarios: {},
        navSelector: '.nav',
        stepIntervalMs: 3100,
        idleResumeMs: 7000,
        defaultMode: 'page-all',
        onInit: null,
      },
      config || {}
    );

    if (!document.getElementById(STYLE_ID)) {
      const style = document.createElement('style');
      style.id = STYLE_ID;
      style.textContent = ENGINE_CSS;
      document.head.appendChild(style);
    }

    const ghost = document.createElement('div');
    ghost.className = 'demo-ghost-cursor';
    ghost.innerHTML =
      '<svg viewBox="0 0 24 24"><path d="M4 3l14 9-6.2 1.4L9 20z" fill="#ffffff" stroke="#0c1118" stroke-width="1.8" stroke-linejoin="round"/></svg>' +
      '<span class="demo-cursor-tip" id="dfDemoCursorTip">自动演示中</span>';
    document.body.appendChild(ghost);

    const wrap = document.createElement('div');
    wrap.className = 'demo-dock-wrap';
    wrap.innerHTML = `
      <div class="demo-popover" id="dfDemoPopover" role="dialog" aria-label="本页演示剧本">
        <div class="demo-pop-head"><span id="dfDemoPopTitle">本页演示剧本</span><small id="dfDemoPopCount"></small></div>
        <div class="demo-pop-list" id="dfDemoPopList"></div>
        <div class="demo-mode-bar" role="group" aria-label="演示模式">
          <button type="button" data-demo-mode="page-all">本页连播</button>
          <button type="button" data-demo-mode="single">单剧本循环</button>
          <button type="button" data-demo-mode="tour">跨页巡演</button>
        </div>
      </div>
      <div class="demo-cycle-dock" id="dfDemoDock">
        <span class="demo-cycle-dot"></span>
        <button type="button" class="demo-scen-trigger" id="dfDemoScenTrigger">演示就绪 ▾</button>
        <button type="button" class="demo-mini-btn" id="dfDemoCycleToggle">暂停</button>
        <button type="button" class="demo-mini-btn" id="dfDemoNextScen">下个</button>
      </div>`;
    document.body.appendChild(wrap);

    const popover = wrap.querySelector('#dfDemoPopover');
    const dock = wrap.querySelector('#dfDemoDock');
    let manualPaused = false;
    let userIdleUntil = 0;
    let playMode = cfg.defaultMode;
    let activeKey = cfg.getActivePageKey();
    let scenIdx = 0;
    let stepIdx = 0;

    function isPlaybackActive() {
      return !manualPaused && Date.now() >= userIdleUntil;
    }

    function renderDockAndPopover() {
      const key = cfg.getActivePageKey();
      if (key !== activeKey) {
        activeKey = key;
        scenIdx = 0;
        stepIdx = 0;
      }
      const list = cfg.scenarios[key] || [];
      const curScen = list[scenIdx % Math.max(1, list.length)];
      const waitingUser = !manualPaused && Date.now() < userIdleUntil;
      dock.classList.toggle('paused', manualPaused || waitingUser);
      wrap.querySelector('#dfDemoScenTrigger').textContent = curScen
        ? (waitingUser
            ? `手动操作中 · ${curScen.name} ▾`
            : `剧本 ${(scenIdx % list.length) + 1}/${list.length} · ${curScen.name} ▾`)
        : '本页无剧本';
      wrap.querySelector('#dfDemoCycleToggle').textContent = manualPaused ? '继续' : '暂停';
      wrap.querySelector('#dfDemoPopTitle').textContent = `${cfg.pageLabels[key] || key} · 功能剧本`;
      wrap.querySelector('#dfDemoPopCount').textContent = `${list.length} 个剧本`;
      wrap.querySelector('#dfDemoPopList').innerHTML = list
        .map(
          (s, i) => `
          <button type="button" class="demo-scen-btn ${i === scenIdx % list.length ? 'active' : ''}" data-pick-scen="${i}">
            <b>0${i + 1} · ${s.name}</b>
            <small>${s.steps.length} 步${i === scenIdx % list.length ? ' · 当前选中' : ' · 点击立即播放'}</small>
          </button>`
        )
        .join('');
      wrap.querySelectorAll('[data-pick-scen]').forEach((b) => {
        b.onclick = (e) => {
          e.stopPropagation();
          scenIdx = Number(b.dataset.pickScen) || 0;
          stepIdx = 0;
          manualPaused = false;
          userIdleUntil = 0;
          popover.classList.remove('open');
          renderDockAndPopover();
          setTimeout(playNextStep, 180);
        };
      });
      wrap.querySelectorAll('[data-demo-mode]').forEach((b) => {
        b.classList.toggle('active', b.dataset.demoMode === playMode);
      });
    }

    wrap.querySelector('#dfDemoScenTrigger').onclick = (e) => {
      e.stopPropagation();
      popover.classList.toggle('open');
      renderDockAndPopover();
    };
    wrap.querySelector('#dfDemoCycleToggle').onclick = (e) => {
      e.stopPropagation();
      manualPaused = !manualPaused;
      userIdleUntil = 0;
      if (manualPaused) ghost.classList.remove('visible');
      renderDockAndPopover();
    };
    wrap.querySelector('#dfDemoNextScen').onclick = (e) => {
      e.stopPropagation();
      const list = cfg.scenarios[cfg.getActivePageKey()] || [];
      if (list.length) {
        scenIdx = (scenIdx + 1) % list.length;
        stepIdx = 0;
      }
      manualPaused = false;
      userIdleUntil = 0;
      renderDockAndPopover();
      setTimeout(playNextStep, 160);
    };
    wrap.querySelectorAll('[data-demo-mode]').forEach((b) => {
      b.onclick = (e) => {
        e.stopPropagation();
        playMode = b.dataset.demoMode;
        renderDockAndPopover();
      };
    });

    const onUserInteract = (e) => {
      if (!e.isTrusted) return;
      if (wrap.contains(e.target)) return;
      popover.classList.remove('open');
      userIdleUntil = Date.now() + cfg.idleResumeMs;
      ghost.classList.remove('visible');
      renderDockAndPopover();
    };
    window.addEventListener('pointerdown', onUserInteract, true);
    window.addEventListener('keydown', onUserInteract, true);

    function glideAndClick(selectorOrEl, tipText, action) {
      if (!isPlaybackActive()) return;
      const el =
        typeof selectorOrEl === 'function'
          ? selectorOrEl()
          : typeof selectorOrEl === 'string'
            ? document.querySelector(selectorOrEl)
            : selectorOrEl;
      if (!el) return;
      const rect = el.getBoundingClientRect();
      if (!rect.width || !rect.height) return;
      const x = Math.round(rect.left + rect.width * 0.5);
      const y = Math.round(rect.top + rect.height * 0.5);
      const tip = document.getElementById('dfDemoCursorTip');
      if (tip) {
        tip.textContent = tipText || '点击操作';
        tip.style.marginLeft = x > window.innerWidth - 280 ? '-210px' : '0';
      }
      ghost.classList.add('visible');
      ghost.style.transform = `translate3d(${x}px, ${y}px, 0)`;
      setTimeout(() => {
        if (!isPlaybackActive()) return;
        ghost.classList.add('clicking');
        const ripple = document.createElement('span');
        ripple.className = 'demo-click-ripple';
        ripple.style.left = `${x}px`;
        ripple.style.top = `${y}px`;
        document.body.appendChild(ripple);
        setTimeout(() => ripple.remove(), 550);
        el.classList.add('demo-scan-pulse');
        try {
          if (action) action(el);
          else el.click();
        } catch (_) {}
        setTimeout(() => {
          ghost.classList.remove('clicking');
          el.classList.remove('demo-scan-pulse');
        }, 440);
      }, 720);
    }

    function playNextStep() {
      renderDockAndPopover();
      if (!isPlaybackActive()) return;
      const key = cfg.getActivePageKey();
      const list = cfg.scenarios[key];
      if (!list || !list.length) {
        ghost.classList.remove('visible');
        return;
      }
      const sIdx = scenIdx % list.length;
      const scen = list[sIdx];
      if (stepIdx >= scen.steps.length) {
        stepIdx = 0;
        if (playMode === 'page-all') {
          scenIdx = (sIdx + 1) % list.length;
        } else if (playMode === 'tour') {
          if (sIdx + 1 < list.length) {
            scenIdx = sIdx + 1;
          } else if (cfg.pageNavOrder.length) {
            const curNavIdx = cfg.pageNavOrder.findIndex((x) => x.key === key);
            const nextNav = cfg.pageNavOrder[(curNavIdx + 1) % cfg.pageNavOrder.length];
            const navBtn = nextNav && document.querySelector(nextNav.sel);
            if (navBtn) {
              glideAndClick(navBtn, `跨页巡演 · 进入「${cfg.pageLabels[nextNav.key] || nextNav.key}」`, (b) => b.click());
              return;
            }
          }
        }
        renderDockAndPopover();
      }
      const nextScen = list[scenIdx % list.length];
      const st = nextScen.steps[stepIdx];
      stepIdx += 1;
      glideAndClick(st.sel, `${nextScen.name}：${st.tip}`, st.act);
    }

    const navListeners = [];
    if (cfg.navSelector) {
      document.querySelectorAll(cfg.navSelector).forEach((nav) => {
        const fn = (e) => {
          if (e.isTrusted) userIdleUntil = 0;
          popover.classList.remove('open');
          ghost.classList.remove('visible');
          setTimeout(() => {
            renderDockAndPopover();
            playNextStep();
          }, 420);
        };
        nav.addEventListener('click', fn);
        navListeners.push([nav, fn]);
      });
    }

    const initTimer = setTimeout(() => {
      try {
        if (typeof cfg.onInit === 'function') cfg.onInit();
      } catch (_) {}
      setTimeout(() => {
        renderDockAndPopover();
        playNextStep();
      }, 600);
    }, 450);

    const loopTimer = setInterval(playNextStep, cfg.stepIntervalMs);

    activeInstance = {
      playNextStep,
      renderDockAndPopover,
      destroy() {
        clearTimeout(initTimer);
        clearInterval(loopTimer);
        window.removeEventListener('pointerdown', onUserInteract, true);
        window.removeEventListener('keydown', onUserInteract, true);
        navListeners.forEach(([nav, fn]) => nav.removeEventListener('click', fn));
        ghost.remove();
        wrap.remove();
        activeInstance = null;
      },
    };
    return activeInstance;
  }

  window.DesignForgeCourseware = {
    mount,
    destroy: () => activeInstance && activeInstance.destroy(),
  };
})();
