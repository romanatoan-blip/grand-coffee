// Shared demo data for all three concepts — identical products, prices and scenario.
// [ДЕМО-ДАННЫЕ] see BUSINESS.md §5. Photos: assets/photos/cutout (Blender renders).
window.GC = {
  store: { name: "Grand Coffee", address: "Большая Филёвская, 19/18", metro: "Багратионовская · 5 мин", open: "07:30–22:00" },
  guest: "Аня",
  nextSlot: "8:42",
  queue: 2,
  categories: ["Кофе", "Авторские", "Холодные", "Не кофе", "Выпечка"],
  products: [
    { id: "cappuccino", name: "Капучино", cat: "Кофе", desc: "Двойной эспрессо и плотная молочная пена", sizes: [["S", 250, 250], ["M", 350, 310], ["L", 450, 360]] },
    { id: "flat-white", name: "Флэт уайт", cat: "Кофе", desc: "Больше кофе, меньше молока", sizes: [["—", 200, 290]] },
    { id: "latte", name: "Латте", cat: "Кофе", desc: "Мягкий, молочный, с тонкой пеной", sizes: [["S", 250, 260], ["M", 350, 320], ["L", 450, 370]] },
    { id: "raf", name: "Раф «Гранд»", cat: "Авторские", desc: "Ваниль и солёная карамель на сливках", sizes: [["S", 250, 350], ["M", 350, 410], ["L", 450, 460]] },
    { id: "americano", name: "Американо", cat: "Кофе", desc: "Эспрессо и горячая вода", sizes: [["S", 250, 200], ["M", 350, 260], ["L", 450, 310]] },
    { id: "cocoa", name: "Какао с маршмеллоу", cat: "Не кофе", desc: "Тёмный шоколад и молоко", sizes: [["S", 250, 260], ["M", 350, 320], ["L", 450, 370]] },
    { id: "iced-latte", name: "Айс латте", cat: "Холодные", desc: "Эспрессо поверх холодного молока", sizes: [["M", 350, 320], ["L", 450, 370]] },
    { id: "bumble", name: "Бамбл", cat: "Холодные", desc: "Апельсиновый сок, лёд и эспрессо", sizes: [["—", 350, 350]] },
    { id: "iced-matcha", name: "Айс матча", cat: "Не кофе", desc: "Японская матча на холодном молоке", sizes: [["M", 350, 380], ["L", 450, 430]] },
    { id: "espresso", name: "Эспрессо", cat: "Кофе", desc: "Одинарный или двойной", sizes: [["×1", 30, 160], ["×2", 60, 220]] },
    { id: "tea", name: "Чай листовой", cat: "Не кофе", desc: "Чёрный, зелёный или травяной, 400 мл", sizes: [["—", 400, 250]] },
  ],
  milk: [["Обычное", 0], ["Безлактозное", 40], ["Овсяное", 70], ["Миндальное", 80], ["Кокосовое", 80]],
  extras: [["Ванильный сироп", 50], ["Карамельный сироп", 50], ["Доп. шот эспрессо", 70], ["Корица", 0]],
  // Scenario fixed for all concepts:
  // product card: Капучино M, овсяное, ванильный сироп → 310 + 70 + 50 = 430 ₽
  card: { id: "cappuccino", size: "M", milk: "Овсяное", extras: ["Ванильный сироп"], total: 430 },
  usual: { id: "flat-white", line: "Флэт уайт на овсяном", total: 360 },
  cart: [
    { id: "cappuccino", name: "Капучино", opts: "350 мл · овсяное · ваниль", price: 430, qty: 1 },
    { id: "iced-latte", name: "Айс латте", opts: "450 мл · обычное молоко", price: 370, qty: 1 },
    { id: "bumble", name: "Бамбл", opts: "350 мл · со льдом", price: 350, qty: 1 },
  ],
  cartTotal: 1150,
  slots: ["8:42", "8:45", "8:50", "8:55", "9:00", "9:05"],
  now: "8:31",
  // minutes from now (8:31) for each slot
  slotMin: [11, 14, 19, 24, 29, 34],
};
window.rub = (n) => n.toLocaleString("ru-RU").replace(/\s/g, " ") + " ₽";
window.img = (id) => `../../assets/photos/drinks/${id}.png`;
