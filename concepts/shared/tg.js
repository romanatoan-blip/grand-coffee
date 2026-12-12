// Simulated Telegram iOS chrome for concept screenshots (status bar + Mini App header).
// In production Telegram draws this itself; we only set its colour via setHeaderColor.
// Usage: tgChrome({ bg: '#fff', fg: '#000' }) — inserts fixed 47px status bar + 56px header.
window.tgChrome = function ({ bg = "#ffffff", fg = "#000000", sub = "мини-приложение", back = false } = {}) {
  // back=true simulates Telegram BackButton.show(): header shows "Назад" instead of "Закрыть"
  const el = document.createElement("div");
  el.className = "tg-chrome";
  el.innerHTML = `
  <div class="tg-status"><span class="tg-time">8:31</span><span class="tg-icons">
    <svg width="18" height="11" viewBox="0 0 18 11"><rect x="0" y="7" width="3" height="4" rx="1"/><rect x="5" y="5" width="3" height="6" rx="1"/><rect x="10" y="2.5" width="3" height="8.5" rx="1"/><rect x="15" y="0" width="3" height="11" rx="1"/></svg>
    <svg width="16" height="11" viewBox="0 0 16 11"><path d="M8 2.2c2.2 0 4.2.8 5.7 2.2l1.2-1.2A9.7 9.7 0 0 0 8 .5 9.7 9.7 0 0 0 1.1 3.2l1.2 1.2A8 8 0 0 1 8 2.2Zm0 3.3c1.3 0 2.5.5 3.4 1.3l1.2-1.2A6.6 6.6 0 0 0 8 3.8c-1.8 0-3.4.7-4.6 1.8l1.2 1.2c.9-.8 2.1-1.3 3.4-1.3Zm0 3.3c-.5 0-.9.2-1.2.5L8 10.5l1.2-1.2c-.3-.3-.7-.5-1.2-.5Z"/></svg>
    <svg width="27" height="12" viewBox="0 0 27 12"><rect x=".5" y=".5" width="23" height="11" rx="3" fill="none" stroke="currentColor" opacity=".4"/><rect x="2" y="2" width="18" height="8" rx="1.8"/><rect x="24.5" y="4" width="1.6" height="4" rx=".8" opacity=".4"/></svg>
  </span></div>
  <div class="tg-head">
    <span class="tg-close">${back ? '<svg width="12" height="20" viewBox="0 0 12 20" style="vertical-align:-4px;margin-right:4px"><path d="M10 2 2 10l8 8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>Назад' : "Закрыть"}</span>
    <span class="tg-title"><b>Grand Coffee</b><i>${sub}</i></span>
    <span class="tg-more"><svg width="22" height="22" viewBox="0 0 22 22"><circle cx="11" cy="11" r="10.25" fill="none" stroke="currentColor" stroke-width="1.5"/><circle cx="6.8" cy="11" r="1.3"/><circle cx="11" cy="11" r="1.3"/><circle cx="15.2" cy="11" r="1.3"/></svg></span>
  </div>`;
  el.style.setProperty("--tg-bg", bg);
  el.style.setProperty("--tg-fg", fg);
  document.body.prepend(el);
  const css = document.createElement("style");
  css.textContent = `
  .tg-chrome{position:fixed;inset:0 0 auto 0;z-index:100;background:var(--tg-bg);color:var(--tg-fg);font-family:-apple-system,"SF Pro Text","Inter",system-ui,sans-serif}
  .tg-status{height:47px;display:flex;align-items:flex-end;justify-content:space-between;padding:0 26px 9px 34px;box-sizing:border-box}
  .tg-time{font-weight:600;font-size:16px;letter-spacing:-.01em}
  .tg-icons{display:flex;gap:6px;align-items:center}.tg-icons svg{fill:currentColor}
  .tg-head{height:56px;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;padding:0 16px;box-sizing:border-box}
  .tg-close{font-size:16px;opacity:.9}
  .tg-title{display:flex;flex-direction:column;align-items:center;line-height:1.15}
  .tg-title{white-space:nowrap}.tg-title b{font-size:16px;font-weight:600}.tg-title i{font-style:normal;font-size:12px;opacity:.55}
  .tg-more{justify-self:end;display:flex}.tg-more svg{fill:currentColor}
  body{padding-top:103px!important}`;
  document.head.appendChild(css);
  requestAnimationFrame(() => scrollTo(0, 0));
};
