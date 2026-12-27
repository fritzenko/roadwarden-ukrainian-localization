<p align="center">
  <img src="docs/images/title.png" width="640" alt="Головне меню Roadwarden українською">
</p>

<h1 align="center">Roadwarden українською</h1>

<p align="center">
  <a href="https://github.com/fritzenko/roadwarden-ukrainian-localization/releases/latest"><img src="https://img.shields.io/github/v/release/fritzenko/roadwarden-ukrainian-localization?label=%D0%92%D0%B8%D0%BF%D1%83%D1%81%D0%BA" alt="Випуск"></a>
  <img src="https://img.shields.io/badge/Roadwarden-1.2.0-856474" alt="Roadwarden 1.2.0">
  <img src="https://img.shields.io/badge/%D0%9F%D0%BB%D0%B0%D1%82%D1%84%D0%BE%D1%80%D0%BC%D0%B0-Windows-0f2a3f" alt="Платформа: Windows">
</p>

Неофіційна українська локалізація [Roadwarden](https://store.steampowered.com/app/1155970/Roadwarden/) - текстової рольової гри про шляховартового на небезпечному півострові. Перекладено оповідь, розмови, щоденник, мапу, речі та інтерфейс.

**Це лише переклад: самої гри тут немає, її треба мати.** Розробники Roadwarden до локалізації не причетні.

*In English: an unofficial Ukrainian fan translation of Roadwarden by Moral Anxiety Studio. You need your own copy of the game. This repository contains only the Ukrainian text and the code that loads it; the original English text is not included.*

## Завантаження

Файли лежать на сторінці [останнього випуску](https://github.com/fritzenko/roadwarden-ukrainian-localization/releases/latest).

| Файл | Розмір | Для чого |
| --- | --- | --- |
| [**Roadwarden-UA-1.2.0-uk1-setup.exe**](https://github.com/fritzenko/roadwarden-ukrainian-localization/releases/download/v1.2.0-uk1/Roadwarden-UA-1.2.0-uk1-setup.exe) | 1,8 МБ | Інсталятор для Windows: сам знаходить гру в Steam |
| [**Roadwarden-UA-1.2.0-uk1-manual.zip**](https://github.com/fritzenko/roadwarden-ukrainian-localization/releases/download/v1.2.0-uk1/Roadwarden-UA-1.2.0-uk1-manual.zip) | 1,8 МБ | Ті самі файли, щоб скопіювати їх вручну |
| [**SHA256.txt**](https://github.com/fritzenko/roadwarden-ukrainian-localization/releases/download/v1.2.0-uk1/SHA256.txt) | 201 Б | Контрольні суми |

## Знімки екрана

<p align="center">
  <a href="docs/images/camp.png"><img src="docs/images/camp.png" width="49%" alt="Початок подорожі біля військового табору"></a>
  <a href="docs/images/howlers-dell.png"><img src="docs/images/howlers-dell.png" width="49%" alt="Ревунів Діл"></a>
  <a href="docs/images/foggy-lake.png"><img src="docs/images/foggy-lake.png" width="49%" alt="Заїзд на Туманному Озері"></a>
  <a href="docs/images/camp-inside.png"><img src="docs/images/camp-inside.png" width="49%" alt="Усередині військового табору"></a>
  <a href="docs/images/map.png"><img src="docs/images/map.png" width="49%" alt="Мапа півострова"></a>
  <a href="docs/images/settings.png"><img src="docs/images/settings.png" width="49%" alt="Екран «Параметри» з вибором мови та статі"></a>
</p>

## Встановлення

1. Закрийте гру й запустіть `Roadwarden-UA-1.2.0-uk1-setup.exe`.
2. Перевірте теку гри. Якщо інсталятор її не знайшов, укажіть теку, де лежить `Roadwarden.exe`.
3. Натисніть «Встановити» й запускайте гру.

Windows може показати синє вікно «Система Windows захистила ваш ПК», бо програма не має платного цифрового підпису. Натисніть «Докладніше», а тоді «Усе одно виконати». Якщо не хочете запускати інсталятор, скористайтеся архівом.

**Вручну.** Розпакуйте теку `game` з архіву до теки гри та погодьтеся об’єднати теки. У Steam її відкриває «Керувати» → «Переглянути локальні файли».

**Мова та стать героя.** На екрані «Параметри» внизу є дві кнопки: «Мова» перемикає українську й англійську, «Стать» змінює звертання до героя («ти зробив» або «ти зробила»).

**Збереження та файли гри** не змінюються. Локалізація лише додає `game/ukrainian.rpy` і теку `game/tl/ukrainian`.

**Видалення.** Запустіть інсталятор ще раз і натисніть «Видалити переклад». Без нього: зітріть `game/ukrainian.rpy`, `game/ukrainian.rpyc` і теку `game/tl/ukrainian`.

## Що перекладено

Близько 647 тисяч слів оригіналу, тобто майже весь текст: усі місцевості, розмови, сутички, обидва епілоги, щоденник, бестіарій, описи речей, крамниці, підказки та меню.

Слова, які гра просить надрукувати («Про кого ви питаєте?»), можна вводити українською або англійською. Відмінки теж працюють: «Туманна» чи «про Туманну».

Лишилося англійською: імена в подяках і назви `Roadwarden` та `Windy Meadow`. Вікно з технічною помилкою, якщо гра раптом зламається, теж англійське.

### Чесно про якість

Текст перекладено за допомогою ШІ, і людина перечитала не все. Окремі сцени перевірено в самій грі, але від початку до кінця українською її не пройдено. Можливі недоречні слова, сплутаний рід або пропущений рядок.

Перевірено лише версію 1.2.0 зі Steam на Windows 11. Файли локалізації не залежать від системи, тож архів може працювати й деінде, але це не перевірено.

## Знайшли помилку?

Напишіть в [Issues](https://github.com/fritzenko/roadwarden-ukrainian-localization/issues): що написано, як мало б бути, і додайте знімок екрана. Не пишіть про помилки перекладу розробникам гри.

## Як влаштовано репозиторій

```
game/ukrainian.rpy           модуль, який підставляє переклад під час гри
game/tl/ukrainian/*.json     український текст, поділений за місцевостями й темами
installer/                   вихідний код інсталятора (C#)
tools/compare.py             показує переклад поруч з оригіналом із вашої копії гри
tools/build_release.ps1      збирає інсталятор і архів
docs/                        знімки екрана та ПРОЧИТАЙ.txt для архіву
```

Англійського тексту гри тут навмисно немає. Замість оригіналу в JSON стоїть його хеш (перші 16 знаків SHA-1), а модуль рахує такий самий хеш для рядка, який гра збирається показати:

```json
"05f3afa6f7743a8b": "дрімає"
```

### Де правити тексти

| Що | Де |
| --- | --- |
| Меню, екран персонажа, пролог | `01_interface.json`, `02_prologue.json` |
| Мапа, щоденник, речі | `09_map.json`, `27_journal.json`, `21_item_lore.json` та сусідні |
| Місцевості й люди | файли з назвами місць, наприклад `12_pelt_inn.json` |
| Слова, які друкує гравець | `input.json` (ліворуч українське слово, праворуч те, на яке чекає гра) |

Щоб бачити оригінал поруч, потрібні Python 3 і ваша копія гри:

```
python tools/compare.py "C:\Program Files (x86)\Steam\steamapps\common\Roadwarden"
```

Скрипт складе теку `compare` з оригіналом і перекладом та перевірить теги. Не викладайте цю теку: англійський текст належить авторам гри.

Позначки в перекладі:

- `⟨зробив|зробила⟩` - слово залежно від статі героя;
- `⟨#1|монета|монети|монет⟩` - форма за першим числом у рядку;
- `[coins] ⟨[coins]|монета|монети|монет⟩` - форма за числом зі змінної гри;
- `{i}…{/i}`, `[horsename]`, `%s` та інші теги мають лишатися такими, як в оригіналі.

### Як зібрати випуск

Потрібна лише Windows, компілятор уже є в .NET Framework:

```
powershell -ExecutionPolicy Bypass -File tools\build_release.ps1
```

Готові файли з’являться в теці `dist`.

## Права

Roadwarden © Moral Anxiety Studio, видавець Assemble Entertainment. Права на гру, її текст і зображення на знімках екрана належать їхнім власникам. Локалізація аматорська, безкоштовна й поширюється без жодних гарантій; продавати її не можна. Якщо ви представляєте правовласників і маєте зауваження, напишіть в Issues.
