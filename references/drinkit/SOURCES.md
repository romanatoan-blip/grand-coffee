# Drinkit: источники и скриншоты для ручного просмотра

Дата сбора: 2026-12-12.

## Почему в папке нет картинок

Сеть контейнера не пустила ни один нужный хост. `WebFetch` ответил `ENOTFOUND`, а `curl` получил от прокси 403 `connect_rejected` на хостах:
apps.apple.com, is1-ssl.mzstatic.com, play.google.com, www.rustore.ru, vc.ru, habr.com, drinkit.io, guest.drinkit.ru.
Обходить блокировку я не пытался. Работал только WebSearch, а он отдаёт заголовки страниц и краткую текстовую выжимку. URL самих изображений (mzstatic / play-lh) через него получить нельзя.

**Скриншотов интерфейса я не видел.** Ниже страницы, где они есть. Откройте их в браузере сами.

## Где лежат скриншоты (открыть вручную)

| Что | URL |
|---|---|
| App Store, RU («Дринкит — кофе и еда») | https://apps.apple.com/ru/app/%D0%B4%D1%80%D0%B8%D0%BD%D0%BA%D0%B8%D1%82-%D0%BA%D0%BE%D1%84%D0%B5-%D0%B8-%D0%B5%D0%B4%D0%B0/id1495622004 |
| App Store, US/EN («Drinkit — order your coffee») | https://apps.apple.com/us/app/drinkit-order-your-coffee/id1495622004 |
| App Store, отзывы | https://apps.apple.com/us/app/drinkit-order-your-coffee/id1495622004?see-all=reviews&platform=ipad |
| RuStore (скриншоты, история версий, отзывы) | https://www.rustore.ru/catalog/app/ru.drinkit , .../versions , .../reviews |
| Google Play (предполагаемый package `ru.drinkit`) | https://play.google.com/store/apps/details?id=ru.drinkit |
| Веб-заказ (гостевой) | https://guest.drinkit.ru/ru |
| Сайт сети | https://drinkit.io/ , https://ae.drinkit.io/ |
| Habr: редизайн карточки продукта (Compose) | https://habr.com/ru/companies/dododev/articles/764540/ |
| Habr: производительность карточки продукта | https://habr.com/ru/companies/dododev/articles/862878/ |
| YouTube-обзор первой кофейни | https://www.youtube.com/watch?v=qEdtQ0MKS88 |
| Appvisor (дублирует скриншоты App Store) | https://appvisor.ru/app/ios/drinkit-kofe-i-eda-124441/ |

Как достать прямые ссылки на изображения: откройте страницу App Store, нажмите правой кнопкой на скриншот и выберите «Копировать адрес изображения». Адрес будет на `is1-ssl.mzstatic.com/image/thumb/...`. Сохраните файлы сюда как `appstore-01.png` и далее.

## Текстовые источники, которые удалось прочитать (через выдачу поиска)

- App Store: описание и release notes (кастомизация, миксы, кнопки +/- в корзине, Liquid Glass) — https://apps.apple.com/us/app/drinkit-order-your-coffee/id1495622004
- vc.ru: цифровая кофейня без кассиров, smart-стойка с QR — https://vc.ru/id5376142/2280417-tsifrovaya-kofeynya-drinkit-ot-dodo-brands
- vc.ru: «Drinkit: как Синий Кит стал digital-платформой» — https://vc.ru/id1439054/3262082-drinkit-kak-siniy-kit-stal-digital-platformoy-dlya-kofeyn
- vc.ru: «Кофе можно будет настроить» (2020) — https://vc.ru/food/122891-kofe-mozhno-budet-nastroit-chto-izvestno-o-cifrovoi-kofeine-dodo-piccy-i-ee-rukovoditelnice
- E1.ru: ячейка с именем гостя и номером заказа, табло — https://www.e1.ru/text/food/2025/08/29/76006228/
- Retail.ru: интервью с А. Умаровым (до 92% заказов через приложение) — https://www.retail.ru/interviews/aleksandr-umarov-drinkit-khotim-otkryt-k-2028-godu-3-tys-kofeen-i-pokorit-mezhdunarodnyy-rynok/
- Incrussia: «Минута — это долго» — https://incrussia.ru/share/rynok-kofeen/
- kod.ru / moskvichmag: нейробариста с Яндексом — https://kod.ru/drinkit-yandex-neurobarista-ai-coffee , https://moskvichmag.ru/?p=500443
- Comunicaffe / Menafn: каналы заказов в Дубае — https://www.comunicaffe.com/how-dubai-orders-coffee-2026-drinkit/ , https://menafn.com/1112076276/fewer-than-8-of-Dubai-coffee-orders-go-through-a-cashier
- Duamentes: UX-гайд для выхода в ОАЭ — https://www.duamentes.com/success-stories/ux-guide-for-drinkit-in-uae/
- irecommend: отзыв о приложении — https://irecommend.ru/content/otlichnaya-kofeinya-s-kraftovymi-napitkami-i-udobnym-mobilnym-prilozheniem
- Sidorinlab: кейс клиентского опыта — https://sidorinlab.ru/blog/kofe-eda-i-texnologii-vmeste-kak-drinkit-obedinyaet-czifrovizacziyu-i-chelovechnost
- LinkedIn: концепт «Magic Drink» — https://ru.linkedin.com/in/mirzo
- Workspace: промо приложения в кофейнях (Vagabond) — https://workspace.ru/cases/drinkit-promo-prilozheniya-v-restorane/
