// One icon family for all concepts: 24px grid, 1.75 stroke, round caps/joins.
window.ICON = {
  plus: '<path d="M12 5v14M5 12h14"/>',
  minus: '<path d="M5 12h14"/>',
  check: '<path d="M5 12.5l4.2 4.2L19 7"/>',
  clock: '<circle cx="12" cy="12" r="8.25"/><path d="M12 7.5V12l3 2"/>',
  bag: '<path d="M5.5 8.5h13l-1 11.25h-11z"/><path d="M9 8.5V7a3 3 0 0 1 6 0v1.5"/>',
  repeat: '<path d="M4.5 12a7.5 7.5 0 0 1 12.8-5.3L19.5 9"/><path d="M19.5 4.5V9H15"/><path d="M19.5 12a7.5 7.5 0 0 1-12.8 5.3L4.5 15"/><path d="M4.5 19.5V15H9"/>',
  pin: '<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
  wallet: '<rect x="3.75" y="6.5" width="16.5" height="12" rx="2"/><path d="M3.75 10h16.5"/><path d="M16 14.25h1.5"/>',
  chev: '<path d="M9 5.5l6.5 6.5L9 18.5"/>',
  close: '<path d="M6.5 6.5l11 11M17.5 6.5l-11 11"/>',
  note: '<path d="M5 5.75h14v9.5l-4 3.5H5z"/><path d="M15 18.75v-3.5h4"/>',
  search: '<circle cx="11" cy="11" r="6.25"/><path d="M15.5 15.5L20 20"/>',
  sun: '<circle cx="12" cy="12" r="3.75"/><path d="M12 3.5v2M12 18.5v2M3.5 12h2M18.5 12h2M6 6l1.4 1.4M16.6 16.6 18 18M6 18l1.4-1.4M16.6 7.4 18 6"/>',
};
window.icon = (name, size = 24, sw = 1.75) =>
  `<svg class="i i-${name}" width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="${sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICON[name]}</svg>`;
