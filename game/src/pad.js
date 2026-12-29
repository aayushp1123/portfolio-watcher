// Xbox controller input, travel/settings menus and the controls table. No dependencies.
const DEADZONE = .14, LOOK_CURVE = 1.6, TRIGGER_ON = .5, TRIGGER_REARM = .3, AIM_ON = .35;
const NAV_DELAY = .38, NAV_REPEAT = .13; // seconds
const BTN = { A: 0, B: 1, X: 2, Y: 3, LB: 4, RB: 5, LT: 6, RT: 7, VIEW: 8, MENU: 9, LS: 10, RS: 11, UP: 12, DOWN: 13, LEFT: 14, RIGHT: 15 };
const GAMEPLAY = [['X', 'jump'], ['Y', 'use'], ['B', 'roll'], ['LB', 'weapon'], ['RB', 'reload'], ['LS', 'crouch'], ['RS', 'recenter'],
  ['UP', 'cheer'], ['DOWN', 'walk'], ['RIGHT', 'time'], ['LEFT', 'camera']];
const LABELS = { use: ['Y', 'E'], cheer: ['Up', 'T'], jump: ['X', 'Space'], roll: ['B', 'Q'], weapon: ['LB', 'X'], reload: ['RB', 'R'], attack: ['RT', 'F'], crouch: ['LS', 'C'] };

const CSS = `
.pad-veil{position:fixed;inset:0;z-index:60;display:flex;align-items:center;justify-content:center;padding:14px;background:#0006}
.pad-panel{width:min(380px,100%);max-height:100%;display:flex;flex-direction:column;gap:10px;padding:16px;border-radius:14px;background:#0d0d12f5;border:1px solid #fff2;color:#fff;font:15px system-ui,sans-serif;text-align:left}
.pad-panel h2{font:700 18px system-ui,sans-serif;color:#ffb000;margin:0}
.pad-list{display:flex;flex-direction:column;gap:6px;overflow-y:auto;touch-action:pan-y;padding:4px}
.pad-list button{display:flex;justify-content:space-between;gap:12px;flex:none;width:100%;min-height:44px;align-items:center;padding:8px 14px;border:0;border-radius:9px;background:#fff1;color:#fff;font:600 15px system-ui,sans-serif;text-align:left;cursor:pointer}
.pad-list button:hover{background:#fff3}
.pad-list button:focus{background:#ffb000;color:#111;outline:3px solid #fff;outline-offset:1px}
.pad-list button[aria-pressed=false] .pad-state{opacity:.75}
.pad-foot{font-size:13px;color:#ccc}
.pad-note{position:fixed;z-index:61;left:50%;bottom:12px;transform:translateX(-50%);width:max-content;max-width:calc(100% - 24px);padding:8px 14px;border-radius:9px;background:#0d0d12e6;color:#fff;font:13px system-ui,sans-serif;pointer-events:none;text-align:center}
.pad-help{width:min(780px,100%);padding:12px 14px;border-radius:12px;background:#0009;color:#fff;font:14px/1.3 system-ui,sans-serif;text-align:left}
.pad-cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(225px,100%),1fr));gap:10px 22px;align-items:start}
.pad-help table{width:100%;border-collapse:collapse}
.pad-help caption{text-align:left;font-weight:700;color:#ffb000;padding-bottom:4px}
.pad-help th{width:1%;white-space:nowrap;text-align:left;font-weight:700;padding:3px 12px 3px 0;vertical-align:top}
.pad-help td{padding:3px 0;color:#ddd}
.pad-help details{margin-top:10px}
.pad-help summary{cursor:pointer;font-weight:600;padding:6px 0;border-radius:6px}
.pad-help summary:focus-visible{outline:3px solid #ffb000}`;

function injectStyle() {
  if (document.getElementById('pad-style')) return;
  document.head.append(Object.assign(document.createElement('style'), { id: 'pad-style', textContent: CSS }));
}
function element(tag, className, text = '') {
  return Object.assign(document.createElement(tag), { className, textContent: text });
}
// Radial deadzone: no output inside it, then rescaled so output starts at 0 and still reaches 1.
function readStick(x = 0, y = 0, curve = 1) {
  const length = Math.hypot(x, y);
  if (length < DEADZONE) return [0, 0];
  const strength = Math.min(1, (length - DEADZONE) / (1 - DEADZONE)) ** curve;
  return [x / length * strength, y / length * strength];
}

export function makePad({ onMap = null, onPress = () => {}, onMenu = () => {}, places = [], options = () => [] } = {}) {
  injectStyle();
  const pad = { on: false, last: 'keys', blocked: false, menu: false };
  let device = null, held = [], triggerFired = false, startHeld = false;
  let menu = null;             // { kind, veil, rows, index, returnFocus }
  let navDirection = 0, navTimer = 0;
  let ignoreA = false;         // A chose a menu row: don't sprint until it is released
  let ignoredKey = null;       // key that closed a menu: its auto-repeat must not reach the game

  function clearFields() {
    Object.assign(pad, { lx: 0, ly: 0, rx: 0, ry: 0, lt: 0, rt: 0, sprint: false, brake: false, aim: false, horn: false, lift: false });
  }
  clearFields();

  function findDevice() {
    if (pad.blocked) return null;
    try {
      const connected = [...navigator.getGamepads()].filter(p => p && p.connected);
      return connected.find(p => p.mapping === 'standard') || connected[0] || null;
    } catch {
      pad.blocked = true;
      const note = element('div', 'pad-note', "This page isn't letting the browser read controllers. The keyboard still works.");
      note.setAttribute('role', 'status');
      document.body.append(note);
      setTimeout(() => note.remove(), 12000);
      return null;
    }
  }
  const isDown = i => !!device?.buttons[i]?.pressed;
  const triggerValue = i => device.buttons[i]?.value || 0;

  // ---- menus ----
  const readRows = kind => kind === 'travel' ? places.map(label => ({ label })) : options();
  function focusRow(index) {
    const count = menu.rows.length;
    if (!count) return;
    menu.index = (index + count) % count;
    menu.rows[menu.index].focus();
  }
  function fillRows() {
    const items = readRows(menu.kind), list = menu.veil.querySelector('.pad-list');
    while (menu.rows.length > items.length) menu.rows.pop().remove();
    items.forEach((item, i) => {
      let row = menu.rows[i];
      if (!row) {
        row = menu.rows[i] = element('button', '');
        row.type = 'button';
        row.onclick = () => choose(i);
        row.onfocus = () => { if (menu) menu.index = i; };
        list.append(row);
      }
      row.replaceChildren(element('span', '', item.label));
      if (menu.kind === 'options') {
        row.append(element('span', 'pad-state', item.on ? 'On' : 'Off'));
        row.setAttribute('aria-pressed', !!item.on);
      }
    });
  }
  function open(kind) {
    const returnFocus = menu ? menu.returnFocus : document.activeElement;
    menu?.veil.remove();
    const title = kind === 'travel' ? 'Travel' : 'Settings';
    const veil = element('div', 'pad-veil'), panel = element('div', 'pad-panel');
    panel.setAttribute('role', 'dialog');
    panel.setAttribute('aria-modal', 'true');
    panel.setAttribute('aria-label', title);
    panel.append(element('h2', '', title), element('div', 'pad-list'), element('div', 'pad-foot',
      pad.last === 'pad' ? 'A choose, B close' : 'Arrows and Enter to choose, Escape to close'));
    veil.append(panel);
    // Clicks in the menu must not also shoot or move the camera.
    for (const type of ['pointerdown', 'mousedown', 'mouseup', 'click', 'touchstart', 'wheel'])
      veil.addEventListener(type, e => e.stopPropagation(), { passive: true });
    veil.addEventListener('click', e => { if (e.target === veil) pad.close(); });
    menu = { kind, veil, rows: [], index: 0, returnFocus };
    pad.menu = true;
    navTimer = NAV_DELAY;
    clearFields();
    fillRows();
    document.body.append(veil);
    if (document.pointerLockElement) document.exitPointerLock();
    focusRow(0);
  }
  function choose(index) {
    if (!menu?.rows[index]) return;
    if (menu.kind === 'travel') { pad.close(); onMenu('travel', index); return; }
    onMenu('option', options()[index].key);
    if (menu?.kind === 'options') { fillRows(); focusRow(index); }
  }
  const toggle = kind => menu?.kind === kind ? pad.close() : open(kind);
  pad.openTravel = () => open('travel');
  pad.openOptions = () => open('options');
  pad.close = () => {
    if (!menu) return;
    const { veil, returnFocus } = menu;
    menu = null;
    pad.menu = false;
    ignoreA = isDown(BTN.A);
    veil.remove();
    returnFocus?.focus?.({ preventScroll: true });
  };

  // ---- keyboard: capture phase, so the game never sees keys meant for a menu ----
  addEventListener('keydown', e => {
    if (e.isTrusted) pad.last = 'keys';
    if (e.code === ignoredKey && e.repeat) { e.preventDefault(); e.stopImmediatePropagation(); return; }
    ignoredKey = null;
    if (!menu || e.ctrlKey || e.metaKey || e.altKey) return;
    e.stopImmediatePropagation();
    if (e.code === 'Space') return; // the focused button handles it natively
    e.preventDefault();
    const step = { ArrowDown: 1, ArrowUp: -1, Tab: e.shiftKey ? -1 : 1 }[e.key];
    if (step) return focusRow(menu.index + step);
    if (e.repeat) return;
    if (e.key === 'Enter') choose(menu.index);
    else if (e.key === 'Escape' || (e.code === 'KeyO' && menu.kind === 'options')) pad.close();
    if (!menu) ignoredKey = e.code;
  }, true);
  addEventListener('pointerdown', e => { if (e.isTrusted) pad.last = 'keys'; }, true);

  function navigate(rawY, pressed, dt) {
    const direction = isDown(BTN.UP) || rawY < -.5 ? -1 : isDown(BTN.DOWN) || rawY > .5 ? 1 : 0;
    if (direction !== navDirection) {
      navDirection = direction;
      navTimer = NAV_DELAY;
      if (menu && direction) focusRow(menu.index + direction);
    } else if (menu && direction && (navTimer -= dt) <= 0) {
      navTimer = NAV_REPEAT;
      focusRow(menu.index + direction);
    }
    if (menu && pressed('B')) pad.close();
    else if (menu && pressed('A')) choose(menu.index);
  }

  /** Call once per frame; dt is in seconds. */
  pad.poll = (dt = 0) => {
    device = findDevice();
    pad.on = !!device;
    clearFields();
    if (!device) { held = []; triggerFired = false; navDirection = 0; ignoreA = false; return; }
    const before = held, menuWasOpen = pad.menu;
    held = device.buttons.map(b => b.pressed);
    const pressed = name => held[BTN[name]] && !before[BTN[name]];
    const [lx, ly] = readStick(device.axes[0], device.axes[1]);
    const [rx, ry] = readStick(device.axes[2], device.axes[3], LOOK_CURVE);
    const lt = triggerValue(BTN.LT), rt = triggerValue(BTN.RT);
    if (lx || ly || rx || ry || lt > TRIGGER_REARM || rt > TRIGGER_REARM || held.some((down, i) => down && !before[i])) pad.last = 'pad';
    if (!held[BTN.A]) ignoreA = false;

    navigate(ly, pressed, dt);
    if (pressed('VIEW')) (onMap ? onMap() : toggle('travel'));
    else if (pressed('MENU')) toggle('options');

    const press = action => { if (!menuWasOpen && !pad.menu) onPress(action); };
    for (const [name, action] of GAMEPLAY) if (pressed(name)) press(action);
    if (rt < TRIGGER_REARM) triggerFired = false;
    else if (rt > TRIGGER_ON && !triggerFired) { triggerFired = true; press('attack'); }

    if (pad.menu) return;
    const holdA = held[BTN.A] && !ignoreA;
    Object.assign(pad, { lx, ly, rx, ry, lt, rt, sprint: holdA, brake: holdA, lift: !!held[BTN.RB], aim: lt > AIM_ON, horn: !!held[BTN.LS] });
  };

  /** True once per A press. Reads the controller itself, so poll() need not be running yet. */
  pad.startA = () => {
    device = findDevice();
    const down = isDown(BTN.A), fresh = down && !startHeld && !pad.menu;
    startHeld = down;
    if (fresh) pad.last = 'pad';
    return fresh;
  };

  pad.rumble = (strong = .5, weak = .5, ms = 120) => {
    try {
      device?.vibrationActuator?.playEffect?.('dual-rumble', { startDelay: 0, duration: ms,
        strongMagnitude: Math.min(1, Math.max(0, strong)), weakMagnitude: Math.min(1, Math.max(0, weak)) })?.catch?.(() => {});
    } catch { /* rumble is optional */ }
  };
  pad.label = action => LABELS[action]?.[pad.last === 'pad' ? 0 : 1] ?? '';
  return pad;
}

export function helpHTML() {
  injectStyle();
  const table = (caption, rows) => `<table><caption>${caption}</caption><tbody>${rows.map(([control, action]) =>
    `<tr><th scope="row">${control}</th><td>${action}</td></tr>`).join('')}</tbody></table>`;
  return `<div class="pad-help"><div class="pad-cols">${table('Controller: on foot', [
    ['Left stick', 'Move, click to crouch'], ['Right stick', 'Look, click to recenter'], ['A (hold)', 'Sprint'], ['X', 'Jump'], ['B', 'Roll'],
    ['Y', 'Open door, get in car'], ['LT / RT', 'Aim / attack'], ['LB / RB', 'Change weapon / reload']])}${table('Controller: driving', [
    ['Right trigger', 'Gas'], ['Left trigger', 'Brake, reverse'], ['Left stick', 'Steer, click for horn'], ['A', 'Handbrake'], ['Hold RB', 'Wheelie on a dirt bike'], ['Y', 'Get out']])}${table('Controller: any time', [
    ['D-pad up', 'Weather'], ['D-pad right', 'Skip time'], ['D-pad down', 'Walk or jog'], ['D-pad left', 'Camera'], ['View', 'Map'], ['Menu', 'Settings']])}</div>
<details><summary>Keyboard and mouse</summary><div class="pad-cols">${table('Moving', [
    ['WASD', 'Move'], ['Shift', 'Sprint'], ['Space', 'Jump'], ['Q', 'Roll'], ['C', 'Crouch'], ['Z', 'Walk'], ['E', 'Door or car']])}${table('Everything else', [
    ['X', 'Weapon'], ['F or click', 'Attack'], ['Right mouse (hold)', 'Aim'], ['R', 'Reload'], ['N', 'Skip 3 hours'], ['B', 'Rain'], ['O', 'Settings'], ['M', 'Map'], ['+ and -', 'Zoom the small map'], ['H', 'Horn'], ['G', 'Fast mode']])}</div></details></div>`;
}
