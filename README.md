# Busy Beaver Handyman: сайт

## Як влаштовано
- `src/partials/`: спільні частини (шапка, низ, форма, іконки). Змінюєте раз, і зміна йде на всі сторінки.
- `src/content.py`: тексти сторінок послуг і міст.
- `src/pages/`: розділи головної сторінки.
- `assets/site.css`, `assets/site.js`: стилі й скрипти (тут же `CONFIG` з телефоном, email, знижкою).
- `build.py`: збирає сайт у `dist/`. Команда: `python3 build.py`.
- `netlify.toml`: Netlify сам запускає збірку і публікує `dist/`. Адреси без `.html`, наприклад `/services/tv-mounting`.
- `dist/sitemap.xml` і `robots.txt` створюються автоматично для Google.

Окремий бренд. Не має спільних фото, текстів, телефонів, email чи посилань з іншими сайтами.

## Готово
- Головна сторінка: усі розділи брифу a–j, мобільна панель «Call / Get a Quote».
- Логотип і маскот вирізані з прозорим фоном: `images/brand/`.
- Іконки сайту: `favicon-32.png`, `apple-touch-icon.png`.
- Розмітка LocalBusiness (schema.org) у `<head>`.
- Заявки: окрема сторінка `/request-estimate`, одна коротка форма: ім'я, прізвище, телефон, адреса, email (необов'язково). Код: `build_request_estimate()` у `build.py` і `assets/estimate.js`. Надсилає у Netlify-форму `estimate` (поля `first_name`, `last_name`, `name`, `phone`, `address`, `email`, `services`, `page`, `offer`). Після успішної відправки переходить на `/thank-you`. Усі кнопки «Get a Free Estimate» ведуть на цю сторінку; зі сторінок послуг додається `?service=...`, і послуга записується в заявку сама.
- Сторінка Contact має свою форму повідомлень (Netlify-форма `contact`).
- Спливаюче вікно «$50 OFF your first job»: через 6 секунд, один раз на відвідувача. Кнопка веде до форми й додає знижку в заявку. Текст і вимкнення: `CONFIG.offer`.
- Помічник «Ask Busy Beaver» у правому нижньому куті. Відповідає готовими відповідями за ключовими словами, без ШІ й без сервера.

## Замінити перед запуском
- Телефон (859) 800-5955 і email busybeaverky@gmail.com уже стоять (`CONFIG` у `assets/site.js`, `src/partials/schema.html`).
- Домен busybeaverky.com уже стоїть (`DOMAIN` у `build.py`, `src/partials/schema.html`).
- `liveForm: true`: увімкнути після публікації на Netlify. Далі в Netlify: Forms → Form notifications → Email, щоб заявки приходили на пошту.
- Відгуки: посилання «Leave a review» на сторінку Google і підключення Google-відгуків.

## Сторінки (29)
Головна, Services і 9 послуг, Service Areas і 7 міст, Blog і 6 статей, Property Managers, About, Contact.
Головна має галерею «до/після» (`images/work/`), блог бере статті з `src/blog.py`.
Далі: історія й справжні фото на About, умови для Property Managers, відгуки з Thumbtack.

## Фото
- Головний екран: фото фургона Busy Beaver `images/hero/van.webp` (на телефоні `van-1000.webp`) з рівним темним шаром, текст по центру. Це згенероване зображення, не фото справжнього фургона. Під ним темна смужка з чотирма перевагами.
- Блог: `images/blog/<назва-статті>.webp`, послуги: `images/services/<назва>.webp`. Збірка підставляє їх сама. Запити для генерації в `IMAGE-PROMPTS.md`.
- About і «Our work»: лише справжні фото Busy Beaver.
