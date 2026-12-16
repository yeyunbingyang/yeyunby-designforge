/**
 * DesignForge 通用交互演示引擎，保留旧模板接口
 * 悬浮多剧本胶囊 + 向上展开多剧本抽屉 + 虚拟鼠标指针 + 人工操作自动让位
 *
 * 用法：
 *   window.DesignForgeDemo.mount({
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
    .demo-dock-wrap, .demo-dock-wrap * {box-sizing:border-box}
    .demo-dock-wrap {max-width:calc(100vw - 30px); z-index:10001}
    .demo-popover {max-height:65vh; overflow:auto}
    .demo-cycle-dock {max-width:100%}
    .demo-scen-trigger {min-width:0; overflow:hidden; text-overflow:ellipsis}
    .demo-feedback {max-width:min(350px,100%);padding:7px 12px;background:var(--ui-surface,#131a24);color:var(--ui-text,#eef3f8);font-size:13px;border-radius:10px;overflow-wrap:anywhere}
    .demo-feedback:empty {display:none}
    .demo-ghost-cursor {display:none}
    .demo-ghost-cursor.visible {display:flex}
    .demo-cursor-tip {white-space:normal;max-width:210px}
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
        autoPlay: true,
        waitMs: 2500,
        onReset: null,
        scrollIntoView: false,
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
        <div class="demo-mode-bar">
          <button type="button" id="dfDemoReplay">重新播放</button>
          <button type="button" id="dfDemoReset">重置</button>
        </div>
      </div>
      <div class="demo-feedback" id="dfDemoFeedback" role="status"></div>
      <div class="demo-cycle-dock" id="dfDemoDock">
        <span class="demo-cycle-dot"></span>
        <button type="button" class="demo-scen-trigger" id="dfDemoScenTrigger">演示就绪 ▾</button>
        <button type="button" class="demo-mini-btn" id="dfDemoCycleToggle">暂停</button>
        <button type="button" class="demo-mini-btn" id="dfDemoStep">单步</button>
        <button type="button" class="demo-mini-btn" id="dfDemoNextScen">下一组</button>
      </div>`;
    document.body.appendChild(wrap);

    const popover = wrap.querySelector('#dfDemoPopover');
    const dock = wrap.querySelector('#dfDemoDock');
    const $ = sel => wrap.querySelector(sel);
    const trigger = $('#dfDemoScenTrigger');
    const toggle = $('#dfDemoCycleToggle');
    const message = $('#dfDemoFeedback');
    const motion = matchMedia('(prefers-reduced-motion: reduce)');
    const events = new AbortController();
    const scope = cfg.root || document;
    const host = scope === document ? document.body : scope;
    let key = cfg.getActivePageKey();
    let scenario = 0, step = 0, timer, revision = 0, highlighted;
    let mode = cfg.defaultMode;
    let paused = cfg.autoPlay === false || motion.matches;
    let waiting = false, visible = true, idle, busy = false, destroyed = false;
    const list = () => cfg.scenarios[key] || [];
    const current = () => list()[scenario];
    const blocked = () => destroyed || document.hidden || !visible || waiting || popover.classList.contains('open');

    function listen(el, name, fn, capture = false) {
      el.addEventListener(name, fn, { capture, signal: events.signal });
    }

    function cancel() {
      revision++;
      clearTimeout(timer);
      busy = false;
      ghost.classList.remove('visible', 'clicking');
      if (highlighted) highlighted.classList.remove('demo-scan-pulse');
    }

    function syncPage() {
      const next = cfg.getActivePageKey();
      if (next === key) return;
      key = next;
      scenario = step = 0;
      message.textContent = '';
    }

    function render() {
      syncPage();
      const item = current();
      const position = item ? Math.min(step + (busy ? 1 : 0), item.steps.length) : 0;
      trigger.textContent = item
        ? `${waiting ? '手动操作 · ' : ''}${item.name} · ${position}/${item.steps.length} ▴`
        : '本页无演示';
      trigger.setAttribute('aria-expanded', popover.classList.contains('open'));
      toggle.textContent = paused || waiting ? '继续' : '暂停';
      dock.classList.toggle('paused', paused || waiting);
      $('#dfDemoPopTitle').textContent = (cfg.pageLabels[key] || key) + ' · 交互演示';
      $('#dfDemoPopCount').textContent = list().length + ' 个剧本';
      const container = $('#dfDemoPopList');
      container.replaceChildren();
      list().forEach((item, index) => {
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'demo-scen-btn' + (scenario === index ? ' active' : '');
        btn.dataset.pickScen = index;
        const name = document.createElement('b');
        name.textContent = (index + 1) + ' · ' + item.name;
        const detail = document.createElement('small');
        detail.textContent = item.steps.length + ' 步' + (index === scenario ? ' · 当前选中' : '');
        btn.append(name, detail);
        btn.onclick = () => select(index);
        container.appendChild(btn);
      });
      wrap.querySelectorAll('[data-demo-mode]').forEach(btn => {
        btn.classList.toggle('active', btn.dataset.demoMode === mode);
        btn.setAttribute('aria-pressed', btn.dataset.demoMode === mode);
      });
    }

    function schedule(delay = 0) {
      clearTimeout(timer);
      if (!paused && !blocked()) timer = setTimeout(() => advance(false), delay);
    }

    function settle() {
      cancel();
      clearTimeout(idle);
      waiting = false;
      popover.classList.remove('open');
    }

    function pause() {
      settle();
      paused = true;
      render();
    }

    function resume() {
      settle();
      paused = false;
      render();
      schedule();
    }

    function fail(text) {
      pause();
      message.textContent = text + '，请检查后重试';
    }

    function reset() {
      pause();
      step = 0;
      message.textContent = '';
      try {
        if (cfg.onReset) cfg.onReset(key, scenario);
        render();
      } catch { fail('场景重置失败'); return false; }
      return true;
    }

    function select(index) {
      if (!list()[index]) return;
      scenario = index;
      if (reset()) resume();
    }

    function resolve(sel) {
      const el = typeof sel === 'function' ? sel() :
        typeof sel === 'string' ? scope.querySelector(sel) : sel;
      if (!el || !host.contains(el) || wrap.contains(el) || el.matches(':disabled,[aria-disabled="true"]')) return null;
      const rect = el.getBoundingClientRect();
      return rect.width && rect.height && getComputedStyle(el).visibility !== 'hidden' ? el : null;
    }

    function advance(single) {
      if (busy || blocked() || (paused && !single)) return;
      syncPage();
      if (!current()?.steps.length) return fail('当前页面没有可用步骤');
      let nav;
      if (step >= current().steps.length) {
        if (mode === 'tour' && scenario === list().length - 1 && cfg.pageNavOrder.length > 1) {
          const index = cfg.pageNavOrder.findIndex(item => item.key === key);
          nav = cfg.pageNavOrder[(index + 1) % cfg.pageNavOrder.length];
        } else {
          if (mode !== 'single') scenario = (scenario + 1) % list().length;
          step = 0;
          if (cfg.onReset) {
            try { cfg.onReset(key, scenario); syncPage(); }
            catch { return fail('场景重置失败'); }
          }
        }
      }
      const action = nav ? {sel: nav.sel, tip: '进入' + (cfg.pageLabels[nav.key] || nav.key)} : current()?.steps[step];
      if (!action) return fail('缺少步骤');
      const id = ++revision;
      const pageKey = key;
      const started = Date.now();
      busy = true;
      render();
      function attempt() {
        if (destroyed || id !== revision) return;
        if (cfg.getActivePageKey() !== pageKey) { cancel(); render(); schedule(450); return; }
        let el;
        try { el = resolve(action.sel); }
        catch { return fail('选择器无效'); }
        if (!el) {
          if (Date.now() - started >= cfg.waitMs) return fail('找不到可操作目标');
          timer = setTimeout(attempt, 100);
          return;
        }
        const tip = action.tip || '观察这一操作';
        message.textContent = tip;
        if (cfg.scrollIntoView) el.scrollIntoView({block: 'nearest', behavior: 'instant'});
        const rect = el.getBoundingClientRect();
        const x = rect.left + rect.width / 2, y = rect.top + rect.height / 2;
        const label = ghost.querySelector('.demo-cursor-tip');
        label.textContent = tip;
        label.style.display = x > innerWidth - 265 || innerWidth < 540 ? 'none' : '';
        ghost.style.transform = `translate3d(${x}px, ${y}px, 0)`;
        if (!motion.matches) ghost.classList.add('visible');
        timer = setTimeout(async () => {
          if (destroyed || revision !== id || blocked()) return;
          try {
            if (cfg.getActivePageKey() !== pageKey || resolve(action.sel) !== el) return fail('目标已变化');
            if (!motion.matches) {
              ghost.classList.add('clicking');
              highlighted = el;
              el.classList.add('demo-scan-pulse');
              const ripple = document.createElement('span');
              ripple.className = 'demo-click-ripple';
              ripple.style.left = x + 'px';
              ripple.style.top = y + 'px';
              document.body.appendChild(ripple);
              setTimeout(() => { ripple.remove(); el.classList.remove('demo-scan-pulse'); }, 550);
            }
            if (action.act) await action.act(el);
            else if (action.value !== undefined) {
              el.value = action.value;
              for (const type of ['input', 'change']) el.dispatchEvent(new Event(type, {bubbles: true}));
            } else el.click();
            if (destroyed || revision !== id) return;
            if (nav && cfg.getActivePageKey() !== nav.key) return fail('页面没有切换');
            if (!nav) step++;
            busy = false;
            ghost.classList.remove('clicking');
            if (single) ghost.classList.remove('visible');
            render();
            schedule(Math.max(100, cfg.stepIntervalMs - (Date.now() - started)));
          } catch { if (revision === id) fail('步骤执行失败'); }
        }, motion.matches || single ? 0 : 720);
      }
      attempt();
    }

    function next() { pause(); advance(true); }
    toggle.onclick = () => paused || waiting ? resume() : pause();
    $('#dfDemoNextScen').onclick = () => select((scenario + 1) % list().length);
    $('#dfDemoStep').onclick = next;
    $('#dfDemoReset').onclick = reset;
    $('#dfDemoReplay').onclick = () => select(scenario);
    function openMenu(open) {
      cancel();
      popover.classList.toggle('open', open);
      render();
      if (!open) schedule(300);
    }
    trigger.onclick = () => openMenu(!popover.classList.contains('open'));
    wrap.querySelectorAll('[data-demo-mode]').forEach(btn => {
      btn.onclick = () => { mode = btn.dataset.demoMode; openMenu(false); trigger.focus(); };
    });

    function takeover(event) {
      if (!event.isTrusted) return;
      if (event.key === 'Escape' && popover.classList.contains('open')) {
        openMenu(false); trigger.focus(); return;
      }
      if (wrap.contains(event.target)) return;
      settle();
      if (!paused) {
        waiting = true;
        idle = setTimeout(() => { waiting = false; render(); schedule(); }, cfg.idleResumeMs);
      }
      render();
    }
    for (const type of ['pointerdown', 'keydown', 'wheel']) listen(window, type, takeover, true);
    function updateVisibility() {
      cancel();
      render();
      schedule(450);
    }
    listen(document, 'visibilitychange', updateVisibility);
    listen(motion, 'change', () => { if (motion.matches) pause(); });
    const observer = new IntersectionObserver(entries => {
      if (destroyed) return;
      visible = entries[0].isIntersecting;
      updateVisibility();
    });
    observer.observe(host);
    if (cfg.navSelector) {
      listen(host, 'click', event => {
        if (event.target.closest(cfg.navSelector)) queueMicrotask(() => {
          if (!destroyed) { syncPage(); render(); if (!busy) schedule(450); }
        });
      });
    }
    activeInstance = {
      pause, resume, next, reset, replay: () => select(scenario),
      playNextStep: () => advance(false), renderDockAndPopover: render,
      destroy() {
        if (destroyed) return;
        destroyed = true;
        settle();
        observer.disconnect();
        events.abort();
        ghost.remove();
        wrap.remove();
        activeInstance = null;
      },
    };
    try { cfg.onInit?.(); render(); }
    catch { fail('场景初始化失败'); }
    return activeInstance;
  }

  const engine = {mount, destroy: () => activeInstance?.destroy()};
  window.DesignForgeDemo = engine;
  window.DesignForgeCourseware = engine;
})();
