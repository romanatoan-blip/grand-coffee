// Home v2 (stage 12) — one demo scenario for all three compositions.
// [ДЕМО-ДАННЫЕ]: prices and items are placeholders until the real menu arrives (BUSINESS.md §6).
// Context: weekday, 8:31, December, guest «Аня», 1 croissant already added from «Добавить сегодня?».
const T = (id) => `../../assets/photos/trim/${id}.png`;
window.H = {
  guest: "Аня",
  daypart: "утро", // утро | день | вечер — drives «Добавить сегодня?» and «Сезонное» copy
  usual: [
    { id: "flat-white", name: "Флэт уайт", opts: "на овсяном · 200 мл", price: 360, tint: "#E9D6C2", times: 14 },
    { id: "cappuccino", name: "Капучино", opts: "350 мл · ваниль", price: 430, tint: "#EADFD0", times: 5 },
    { id: "iced-latte", name: "Айс латте", opts: "450 мл · без сахара", price: 370, tint: "#E4DCCF", times: 3 },
  ],
  today: [ // «Добавить сегодня?» — к утреннему флэт уайту
    { id: "croissant", name: "Круассан", note: "из печи в 7:40", price: 190, qty: 1 },
    { id: "cinnamon-roll", name: "Синнабон", note: "с корицей", price: 230, qty: 0 },
    { id: "cookie", name: "Печенье", note: "шоколад", price: 120, qty: 0 },
    { id: "espresso", name: "Доп. шот", note: "в любой кофе", price: 70, qty: 0 },
  ],
  like: [ // «Вам может понравиться» — рядом с флэт уайтом по вкусу
    { id: "raf", name: "Раф «Гранд»", note: "ваниль, солёная карамель", price: 350, tag: "авторский", tint: "#EFE3CF" },
    { id: "latte", name: "Латте", note: "мягче флэт уайта", price: 260, tint: "#ECE2D4" },
    { id: "iced-matcha", name: "Айс матча", note: "без кофеина", price: 380, tint: "#DFE5CF" },
    { id: "americano", name: "Американо", note: "чистый вкус зерна", price: 200, tint: "#E6DED6" },
  ],
  season: { // «Сезонное» — декабрь
    title: "Зима в Филях",
    line: "Тёплое, чтобы донести до парка",
    items: [
      { id: "cocoa", name: "Какао с маршмеллоу", price: 260, tint: "#D9C1AE" },
      { id: "raf", name: "Пряный раф", price: 390, tint: "#E3CDB2" },
      { id: "tea", name: "Чай с облепихой", price: 250, tint: "#E7C9A3" },
    ],
  },
  popular: [
    { id: "cappuccino", name: "Капучино", price: 250, from: true },
    { id: "latte", name: "Латте", price: 260, from: true },
    { id: "bumble", name: "Бамбл", price: 350 },
    { id: "iced-latte", name: "Айс латте", price: 320, from: true },
    { id: "americano", name: "Американо", price: 200, from: true },
  ],
  cart: { count: 1, total: 190 },
};
window.T = T;
window.rub = (n) => n.toLocaleString("ru-RU").replace(/\s/g, " ") + " ₽";
