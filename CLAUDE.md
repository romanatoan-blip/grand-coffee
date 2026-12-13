# Grand Coffee — Telegram Mini App

Telegram Mini App для кофейни Grand Coffee (Москва, Большая Филёвская 19/18к2):
заказ кофе навынос, самовывоз, оплата при получении. Продуктовый ориентир — Drinkit
(логика, не стиль). Общение с заказчиком — на русском.

## В начале каждой сессии
1. Прочитать PROGRESS.md (текущий этап, решения, открытые вопросы) и TASKS.md.
2. Не генерировать проект заново — продолжать с текущего состояния.

## Постоянные правила
- Факты о реальной кофейне — только с источником. Метки: [ПОДТВЕРЖДЕНО], [ПРЕДПОЛОЖЕНИЕ], [ДЕМО-ДАННЫЕ].
- Визуальное направление утверждает заказчик. После утверждения дизайн-система в DESIGN.md
  — единственный источник стиля; новые экраны строятся только из её компонентов.
- Не заявлять о тестах/файлах, которых нет. Каждый экран проверяется скриншотом
  (320/360/390/430; 768 для персонала) и разбором изображения.
- Сервер — источник истины для цен, прав и статусов. Клиенту не доверять.
- Реальные платежи и приём настоящих заказов — только после отдельного согласования.
- Не копировать логотип, название, графику Drinkit.
- Шрифты self-host (concepts/shared/fonts → frontend). Фото напитков: assets/render
  (Blender Cycles, `bpy`), затем `feather.py` → assets/photos/drinks.

## Инструменты
- Рендер: `python render_drinks.py [ids] --samples 80 --size 800` (venv с bpy 5.3.1, py3.13).
- Скриншоты концепций: `node concepts/shoot.mjs <concept> [width] [dpr]`.
- Главная v2: `cd concepts/home-v2 && node shoot.mjs v2-hod 320,360,390,430 [--full]` (проверяет переполнение и ошибки).
- Выпечка: `python assets/render/render_bakery.py [ids] --samples 80 --size 800 --out DIR` → feather.py.
- Playwright: глобальный `/opt/node22/lib/node_modules/playwright`, `chromium.launch()` без опций.

## Карта документов
BUSINESS · RESEARCH · VISUAL_RESEARCH · DRINKIT_ANALYSIS · PRODUCT · USER_FLOWS · ART_DIRECTION ·
DESIGN_REVIEW · DESIGN · ARCHITECTURE · TASKS · PROGRESS · QA_REPORT · docs/TOOLS_AUDIT
