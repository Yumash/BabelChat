![BabelChat](https://github.com/Yumash/BabelChat/raw/main/assets/icon.png)

# BabelChat

**Ломаем языковой барьер в World of Warcraft**  
Переводчик чата в реальном времени — приложение-компаньон + аддон WoW

[English version](https://github.com/Yumash/BabelChat/blob/v3.5.0-alpha.6/README.md) | [Versión en español](https://github.com/Yumash/BabelChat/blob/v3.5.0-alpha.6/README_es.md)

[![License](https://img.shields.io/badge/License-MIT-blue.svg)](https://github.com/Yumash/BabelChat/blob/main/LICENSE) [![Python](https://img.shields.io/badge/Python-3.12+-yellow.svg)](https://python.org) [![Release](https://img.shields.io/github/v/release/Yumash/BabelChat?include_prereleases)](https://github.com/Yumash/BabelChat/releases) [![CurseForge](https://img.shields.io/curseforge/dt/1491616?logo=curseforge&logoColor=white&label=CurseForge&color=F16436)](https://www.curseforge.com/wow/addons/babelchat) [![Wago](https://img.shields.io/badge/Wago-Addons-C1272D?logo=wago&logoColor=white)](https://addons.wago.io/addons/96d2BEGO)

---

![BabelChat Демо](https://github.com/Yumash/BabelChat/raw/main/assets/demo.webp)

*Оверлей открывается, сворачивается, таскается по экрану, английская строка становится русской — а внизу аддон подписывает ту же строку прямо в чате. [Исходное качество](https://github.com/Yumash/BabelChat/raw/main/assets/demo.mp4).*

## Быстрый старт · 3.5.0-alpha.6

> **Экспериментальная сборка. В игре не проверена.** Для первого запуска выберите вкладку без личной информации. Компаньон читает пиксели экрана. Отдельный аддон нужен только для внутриигрового словаря.

1. Скачайте [альфа-релиз](https://github.com/Yumash/BabelChat/releases/tag/v3.5.0-alpha.6). В Windows запустите `BabelChat-Setup.exe` или распакуйте `BabelChat.zip`. Для Linux доступны AppImage, DEB и RPM.
2. Откройте WoW в окне или без рамки. Создайте вкладку для нужных каналов. Спрячьте личку, уберите из этой области уведомления и оверлей.
3. В мастере BabelChat выберите язык интерфейса и выделите строки чата. Укажите письменность сообщений. Для кириллицы выберите восточнославянскую модель. Нажмите «Проверить» и сверьте распознанные строки. На Wayland разрешите показ экрана в системном диалоге.
4. Локально работают известные фразы и команды. Для полных предложений включите онлайн-перевод и выберите MyMemory без ключа либо настройте GigaChat, DeepL или Microsoft. Резервные сервисы включаются отдельно.
5. Выберите язык, который не нужно переводить, язык входящего перевода и язык ответа. Проверьте сводку. Вернитесь в WoW и дождитесь **новой** реплики. Старые строки показаны для контекста. Для русского перевода попробуйте `kick next` или `don't pull`.

После обновления проверьте настройки источника. Приложение сохраняет прежний выбор языков. Сеть изначально выключена. Если английский чат пропускается, выберите русский в поле языка, который не нужно переводить.

## История и приватность

Откройте **Настройки → История чата**. Обновите статистику за пять минут, найдите сообщение по каналу, игроку или тексту среди последних 100 реплик. Можно скопировать оригинал или явно отправить его выбранному сервису. Быстрые ответы копируются в буфер на английском, русском или испанском. Вставляете и отправляете их вы. Для словаря гильдии импортируйте JSON вида `{"snow":"северная башня"}`, проверьте замену и примените словарь. Совпадение всей реплики даёт локальный перевод, отдельные термины подсвечиваются пояснениями в истории.

В Windows захват приостанавливается, когда активное окно не распознано как WoW. Проверка перекрытия в девяти точках не замечает все уведомления. В Linux автоматической проверки фокуса нет. Распознанная личка исключена из перевода до отдельного разрешения, но OCR может ошибиться. Не оставляйте конфиденциальный текст в области захвата. Продолжения сообщений без заголовка могут пропускаться. Автоматического перехода на файл чата нет.

При онлайн-переводе текст получает сторонний сервис. Кэш может хранить оригиналы и переводы семь дней. Очистка истории сеанса сохраняет сообщения в оверлее и кэш. Для кэша есть отдельная кнопка. В alpha.6 диагностика OCR по желанию записывает канал и длину сообщения в `babelchat_raw.log`. В старых журналах могут быть полные реплики. Не публикуйте ключи, конфиги, резервные копии или журналы с перепиской.

### Из исходников (Windows)

```bash
git clone --branch v3.5.0-alpha.6 https://github.com/Yumash/BabelChat.git
cd BabelChat
pip install -r requirements.txt
python -m app.main
```

### Из исходников (Linux)

Установите GTK 4, PyGObject, Cairo и gtk4-layer-shell с typelib для GObject. Для захвата в Wayland нужны PipeWire, портал демонстрации экрана и GStreamer с pipewiresrc. При запуске из исходников программа может скачать недостающие модели OCR даже при выключенном онлайн-переводе.

```bash
git clone --branch v3.5.0-alpha.6 https://github.com/Yumash/BabelChat.git
cd BabelChat
python3 -m venv --system-site-packages .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m app.main_gtk
```

Компаньон считывает область чата, выбранную в его настройках. В `/babel config`
есть переключатель словаря и ссылка на скачивание компаньона.

### Аддон WoW (ручная установка)

Скопируй `addon/BabelChat/` в `World of Warcraft/_retail_/Interface/AddOns/BabelChat/`

## Словарь WoW

BabelChat включает словарь **438 игровых терминов** на **14 языках**, по категориям:

| Категория      | Примеры                              | Кол-во |
| -------------- | ------------------------------------ | ------ |
| Социальные     | ty, thx, np, gj, lol, gg, brb, omw   | 83     |
| Рейд и данж    | trash, wipe, nerf, ninja, boe, cd    | 63     |
| Классы и спеки | warrior, dk, ret, bm, disc, resto    | 59     |
| Сленг          | glhf, copium, pug, brez, kite, diff  | 51     |
| Бой            | aggro, aoe, cc, dps, heal, tank, dot | 39     |
| Группы         | lfm, lf1m, lf2m, premade             | 36     |
| Эндгейм        | delve, keystone, affix, warband, ksm | 26     |
| Статы          | hp, mana, crit, haste, mastery       | 25     |
| Профессии      | jc, bs, enchant, herb, alch, tailor  | 17     |
| Статус         | afk, oom, brb, omw                   | 14     |
| Роли           | tank, healer, dps                    | 11     |
| Торговля       | wtb, wts, wtt, cod, mats, bis        | 9      |
| Гильдия        | gm, officer, recruit, gbank          | 5      |

Ещё две категории своего файла данных не имеют: названия зон и комплектов
предметов приходят из LibBabble, и у каждой в настройках аддона своя галка.

Термины из словаря подсвечиваются в строке чата — не больше трёх в строке,
первых по тексту. Сама строка не меняется: значение появляется в подсказке,
когда наводишь на термин курсор (или кликаешь), поэтому после написанного ничего
не дописывается и копия чата даёт ровно то, что написали. При работе с оверлеем
выключи внутриигровой словарь командой `/babel off`.

### Как добавить новый термин

Отредактируй файл `addon/BabelChat/Data/*.lua`:

```lua
["newterm"] = {
    enUS = "English translation",
    esES = "Traducción española",
    ruRU = "Русский перевод",
    deDE = "Deutsche Übersetzung",
    frFR = "Traduction française",
    -- ... (14 языков)
},
```

## Технологии

| Компонент          | Технология                                                                  |
| ------------------ | --------------------------------------------------------------------------- |
| Приложение         | Python 3.12, PyQt6 (Windows) / GTK4 + layer-shell (Linux)                   |
| OCR                | RapidOCR и захват экрана на Windows и Linux |
| Определение языка  | lingua-py (офлайн)                                                          |
| Перевод            | GigaChat, MyMemory, DeepL, Microsoft — в этом порядке                       |
| Кэш                | SQLite + LRU                                                                |
| Сборка             | PyInstaller → .exe (Windows) / AppImage, .deb, .rpm (Linux)                 |
| Аддон              | Lua 5.1, WoW API                                                            |
| Тесты              | 1146 тестов (pytest)                                                        |

## Разработка

```bash
python -m app.main        # Запуск (Windows)
python -m app.main_gtk    # Запуск (Linux)
pytest                    # Тесты
ruff check .              # Линтер

# Сборка бинарников
pyinstaller build.spec          # Windows .exe
pyinstaller build-linux.spec    # Linux бинарник
```

## Поддержать проект

Проект создан тремя авторами:

| Компонент                                                                  | Автор               | Поддержать                                              |
| -------------------------------------------------------------------------- | ------------------- | ------------------------------------------------------- |
| **Начало словаря** — 314 терминов из 438 и сама идея подсказки в чате  | **Pirson**          | [Buy Me a Coffee](https://buymeacoffee.com/franciscorb) |
| **Приложение-компаньон** — оверлей, провайдеры перевода, OCR, стриминг | **Andrey Yumashev** | [Donate](https://yumatech.ru/donate/)             |

## Документация

- **[Руководство пользователя](https://github.com/Yumash/BabelChat/blob/v3.5.0-alpha.6/docs/user/README_ru.md)** — быстрый старт, настройка, FAQ
- **[Техническая документация](https://github.com/Yumash/BabelChat/blob/v3.5.0-alpha.6/docs/tech/README.md)** — архитектура, OCR, pipeline, аддон


## Поддержать разработку

BabelChat бесплатен и останется бесплатным. Если он выручил тебя в пуге, вот
куда пойдут деньги: на лимиты перевода сверх бесплатных тарифов и на время
разработки.

[**Поддержать картой — СБП, Visa, Mastercard**](https://pay.cloudtips.ru/p/ea5537e6)

| | |
| --- | --- |
| USDT TRC20 | `TGaUz963ZaCoHrfoDDgy1sCvSrK1wsZvcx` |
| BTC | `1BkYvFT8iBVG3GfTqkR2aBkABNkTrhYuja` |
| TON | `UQDFaHBN1pcQZ7_9-w1E_hS_JNfGf3d0flS_467w7LOQ7xbK` |

## Благодарности

- **[WoW Translator](https://www.curseforge.com/wow/addons/wow-translator)** от **Pirson** (лицензия MIT) — глоссарий WoW-терминов на 14 языках. Словарь BabelChat основан на данных этого аддона.

## Авторы

- **Andrey Yumashev** — [@Yumash](https://github.com/Yumash) — приложение-компаньон, оверлей, OCR
- **Pirson** — [CurseForge](https://www.curseforge.com/wow/addons/wow-translator) — словарь WoW и движок перевода
- **AhegaoZKun** — [@AhegaoZKun](https://github.com/AhegaoZKun) — поддержка Linux/Wayland, Rust-сканеры памяти, бэкенд Microsoft Translator
- **Claude** (Anthropic) — AI-соавтор

## Лицензия

[MIT License](https://github.com/Yumash/BabelChat/blob/main/LICENSE)
