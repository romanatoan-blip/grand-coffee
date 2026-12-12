# Источники визуальных референсов — Grand Coffee

Дата: 2026-12-12.

## Статус скриншотов

Скачать скриншоты сторонних приложений и сайтов **не удалось**: сеть сессии ограничена.
- `curl https://apps.apple.com/...`: прокси вернул **403** (хост не разрешён). Обходить не пытались.
- `curl https://fonts.google.com/metadata/fonts`: **403**.
- WebFetch для work.co, wolffolins.com, clay.global, benji.org, emilkowal.ski, instrument.com: хост не резолвится (не разрешён).
- Разрешён только `raw.githubusercontent.com`. Через него скачаны метаданные и бинарники шрифтов (google/fonts), исходники Vaul и skill-файлы Emil Kowalski.

Поэтому в папке есть только **собственные рендеры шрифтов**, которые сделаны локально из TTF-файлов google/fonts через Pillow + fontTools:

| Файл | Что внутри |
|---|---|
| `fonts/specimen-sans-display.png` | 12 гротесков, кириллица, 54px |
| `fonts/specimen-serif-display.png` | 21 антиква, кириллица, 54px |
| `fonts/specimen-text-ui.png` | Текстовые гарнитуры: «Флэт уайт · 290 ₽ · №17 · «Филёвский парк»» |
| `fonts/specimen-figures.png` | Цифры по умолчанию и с `tnum` (цены, время, № заказа) |
| `fonts/specimen-mono.png` | Моноширинные: JetBrains Mono, Martian Mono, IBM Plex Mono |
| `fonts/specimen-playfair-opsz.png` | Playfair 2 при opsz 8 / 24 / 72 / 1200 |
| `fonts/pairs-product-card.png` | 3 рекомендованные пары в макете карточки товара |

## URL для ручного сбора скриншотов (открыть в браузере и сохранить сюда)

### Кофе и фудтех
- Blank Street, App Store: https://apps.apple.com/us/app/blank-street/id1525240321
- Blank Street, айдентика Wolff Olins: https://wolffolins.com/work/blank-street
- Blank Street, разбор айдентики: https://abduzeedo.com/blank-street-coffee-unveils-new-brand-identity-wolff-olins
- Blank Street, Daily Coffee News: https://dailycoffeenews.com/2025/09/10/design-details-blank-street-adds-a-blank-space/
- Blue Bottle, App Store: https://apps.apple.com/app/id1440573734
- Blue Bottle × Work & Co (2025): https://work.co/news/blue-bottle-launches-new-mobile-app/
- Philz Coffee × Work & Co: https://work.co/news/philz-app , https://www.fastcompany.com/90163781/new-philz-app-takes-the-preciousness-out-of-third-wave-coffee
- Philz, App Store: https://apps.apple.com/us/app/philz-coffee/id1298298285
- Joe & the Juice × Clay: https://clay.global/work/joe-and-the-juice
- Joe & the Juice, App Store: https://apps.apple.com/us/app/id1347116229
- Sweetgreen, App Store: https://apps.apple.com/us/app/sweetgreen/id594329490
- Sweetgreen, bowl builder (разбор): https://desirabilitylab.com/backfill/backfill-2025-379-sweetgreen-bowl-customization
- Starbucks, showcase: https://screensdesign.com/showcase/starbucks
- Drinkit, App Store: https://apps.apple.com/app/id1495622004
- Яндекс Лавка, App Store: https://apps.apple.com/us/app/id1515819287
- ВкусВилл, App Store: https://apps.apple.com/ru/app/id1399903464
- Coffee Collective (Awwwards): https://www.awwwards.com/sites/coffee-collective
- Little Amps Coffee (Awwwards HM, 2025): https://www.awwwards.com/sites/little-amps-coffee

### Вне кофе
- Nike SNKRS × Instrument: https://www.instrument.com/work/snkrs
- Nike SNKRS, showcase: https://screensdesign.com/showcase/nike-snkrs-sneakers-apparel
- SSENSE × Dinamo (шрифт): https://abcdinamo.com/custom/typeface-ssense-favorit-montreal
- SSENSE, App Store: https://apps.apple.com/us/app/-/id1418754101
- Aesop (Suisse Int'l): https://fontalternatives.com/inspiration/aesop-suisse/
- Kinfolk, редизайн: https://www.itsnicethat.com/articles/kinfolk-redesign-charlotte-heal
- Kinfolk, шрифт (Klim): https://klim.co.nz/in-use/kinfolk-magazine
- Cereal × Studio Faculty: https://www.studiofaculty.com/work/cereal-magazine
- Family, «Family Values» (Benji Taylor): https://benji.org/family-values
- Family-компоненты в вебе (Jakub Krehel): https://jakub.kr/components/family-components
- Vaul: https://github.com/emilkowalski/vaul , https://emilkowal.ski/ui/building-a-drawer-component
- Emil Kowalski skills: https://github.com/emilkowalski/skills
- Rauno Freiberg: https://rauno.me/craft/interaction-design , https://devouringdetails.com
- Revolut 10: https://www.revolut.com/news/revolut_launches_revolut_10_as_it_targets_primary_accounts_and_passes_35m_customers_worldwide
- Monzo × Liquid Glass: https://developer.apple.com/news/?id=1q3azf1j
- Wolt, motion (ProtoPie): https://www.protopie.io/blog/how-wolt-uses-protopie-for-product-motion-design
- Apple, пошаговый конфигуратор Mac (2026): https://appleinsider.com/articles/26/01/31/online-apple-store-makes-buying-a-mac-more-like-buying-an-iphone

### Платформа
- Telegram Mini Apps: https://core.telegram.org/bots/webapps
- Changelog Bot API: https://core.telegram.org/bots/api-changelog
- Viewport (community docs): https://docs.telegram-mini-apps.com/platform/viewport

### Галереи, куда стоит зайти вручную (нужен логин или браузер)
- Mobbin: https://mobbin.com (поиск: Blank Street, Sweetgreen, Blue Bottle, Joe & the Juice)
- Refero: https://refero.design
- Godly: https://godly.website · SiteInspire: https://www.siteinspire.com · Land-book: https://land-book.com · Lapa Ninja: https://www.lapa.ninja
