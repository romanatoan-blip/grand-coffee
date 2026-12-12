# Аудит инструментов (этап 1) — 12.12.2026

Среда: облачный контейнер Claude Code (Linux, 4 CPU, 15 ГБ RAM), Node 22, Python 3.13,
Chromium + Playwright (предустановлен), ImageMagick, ffmpeg, git. Сеть — по allowlist.

## Доступность

| Инструмент | Статус | Как используем |
|---|---|---|
| Claude Code + субагенты | ✅ | Исследования (бизнес, Drinkit, визуал), продукт, независимое ревью |
| Claude Design | ❌ нет в среде | Концепции — код-прототипы HTML/CSS, снятые Playwright |
| Figma MCP | ❌ не подключён (ListConnectors пуст) | Дизайн-система в коде + DESIGN.md; Figma — по запросу при подключении |
| Google Stitch | ❌ нужен Stitch MCP/API | Изучены методики из google-labs-code/stitch-skills (GitHub) |
| Генерация изображений | ❌ нет | **Замена:** фотореалистичный 3D-рендер в Blender Cycles (`bpy` 5.3.1 с PyPI), assets/render |
| Анализ скриншотов | ✅ (чтение изображений моделью) | Визуальный QA каждой итерации |
| Playwright / Chromium | ✅ | Скриншоты 320/360/390/430/768, e2e-тесты |
| Claude Artifacts | ✅ | Публикация доски концепций для просмотра заказчиком |
| Google Fonts | ✅ через fonts.googleapis.com / fonts.gstatic.com | Шрифты скачаны локально (self-host) |
| GitHub (raw/clone) | ✅ | Исходники навыков, шрифтов |
| gh API | ❌ аккаунт GitHub не привязан | Не требуется |
| Mobbin, Dribbble, Behance, App Store, Google Play, drinkit.io, yandex.ru, core.telegram.org | ❌ закрыты сетевой политикой | Только веб-поиск (тексты). Скриншоты Drinkit не получены — см. ограничения |

## Дизайнерские навыки (исходники изучены, не устанавливались глобально)

| Навык | Источник | Решение |
|---|---|---|
| Frontend Design (Anthropic) | anthropics/skills | **Берём:** двухпроходный план токенов, проверка на «дефолтность», одна смелая деталь, список AI-клише |
| Emil Design Engineering | emilkowalski/skills | **Берём:** кривые (`--ease-out: cubic-bezier(.23,1,.32,1)`, drawer `cubic-bezier(.32,.72,0,1)`), длительности <300 мс, `scale(.97)` на нажатие, не анимировать из `scale(0)`, CSS-переходы для прерываемости |
| Impeccable | pbakaus/impeccable | **Берём:** craft-floor (контраст, состояния, запреты: glass-декор, боковые полоски, эмодзи-иконки) и critique-rubric для ревьюера |
| Frontend App Builder (OpenAI) | openai/plugins | **Берём:** цикл «утверждённый концепт = спецификация → реализация → сравнение скриншотов до соответствия» |
| Design Taste (tasteskill) | Leonxlnx/taste-skill | **Частично:** принципы «реальные фото, без подписей под картинками». Тулчейн заточен под лендинги — не применяем |
| Stitch skills | google-labs-code/stitch-skills | Только методика (react-components); без Stitch API неприменимо |
| UI UX Pro Max, Hallmark | не найдены как проверяемые источники | Не используем |
| Apple HIG | знания + apple-design из emilkowalski/skills | Тач-цели ≥44 pt, safe areas, системные жесты |
| Framer Motion (Motion) | npm | Решение на этапе реализации: CSS-переходы по умолчанию, Motion — только для пружин/жестов |

Конфликт инструкций снят так: Frontend Design задаёт направление, Impeccable — нижнюю
планку качества, Emil — моторику, App Builder — процесс соответствия эталону.

## Ограничения, о которых нужно знать заказчику
1. Скриншоты Drinkit и визуальных референсов **не просмотрены** (хосты закрыты).
   Выводы о них — из текстов. Чтобы закрыть пробел: разрешить хосты сторов в настройках
   сети среды или приложить 6–10 скриншотов в references/drinkit/.
2. Фото напитков — 3D-рендеры (демо). Для запуска нужна съёмка реальных напитков.
3. Карточка Яндекс Карт недоступна: отзывы, фото, айдентика кофейни не получены.
