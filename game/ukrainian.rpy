## Українська локалізація Roadwarden (фанатська, неофіційна).
##
## Цей файл не змінює жодного файлу гри. Щоб прибрати переклад, видаліть
## game/ukrainian.rpy, game/ukrainian.rpyc та теку game/tl/ukrainian.
##
## Тексти лежать у game/tl/ukrainian/*.json як пари «хеш англійського рядка: переклад»,
## тож тексту самої гри тут немає. Рядки без перекладу показуються англійською.
##
## Позначки в перекладах:
##   ⟨зробив|зробила⟩            - форма залежить від обраної статі героя
##   ⟨#1|день|дні|днів⟩          - форма залежить від першого числа (%s або %d) в рядку
##   ⟨[змінна]|день|дні|днів⟩    - форма залежить від числа у змінній гри

default persistent.uk_enabled = True
default persistent.uk_female = False

init -1400 python in uk_l10n:
    import re, json, os, io, hashlib
    from store import persistent, config
    _pkg = renpy.renpy

    TABLE = {}
    INPUT = {}
    TEMPLATES = []
    _cache = {}

    WS = re.compile(ur"\s+", re.U)
    LEAD = re.compile(ur"^\s*", re.U)
    TRAIL = re.compile(ur"\s*$", re.U)
    GENDER = re.compile(ur"\u27e8([^\u27e9#|]*)\|([^\u27e9|]*)\u27e9", re.U)
    PLURAL = re.compile(ur"\u27e8#(\d)\|([^\u27e9|]*)\|([^\u27e9|]*)\|([^\u27e9|]*)\u27e9", re.U)
    HISTORY = re.compile(ur"^(?:\(([a-z]+)\) )?- (.*)$", re.S | re.U)
    WRAPPED = re.compile(ur"^((?:\{(?!/)[^{}]*\})+)(.+?)((?:\{/[^{}]*\})+)$", re.S | re.U)
    CLOCK = re.compile(ur"^(\d+) h (\d\d) min$")
    ATTITUDES = {
        u"friendly": u"дружньо", u"playful": u"грайливо", u"distanced": u"стримано",
        u"intimidating": u"грізно", u"vulnerable": u"вразливо",
    }

    # Запитання, на які гравець відповідає власною вигадкою (ім’я героя, коня, півострова; хеші):
    # ці відповіді не чіпаємо.
    NAMING = {u"7d855950af31df2c", u"ea7fdd5bede12ed7", u"bd3076de6872d76f", u"0727e85aa6099b32",
              u"c648b18e584ccc1e", u"4de281a56ca6b631", u"df76d6d724819916", u"89eb408b0f60f02c",
              u"e8a57e816593c544", u"e443e664e029564f"}

    def norm(s):
        return WS.sub(u" ", s).strip()

    def raw(s):
        return hashlib.sha1(s.encode("utf-8")).hexdigest()[:16]

    def key(s):
        """Хеш рядка гри: під ним лежить переклад."""
        return raw(norm(s))

    def load():
        templates = []
        for fn in sorted(renpy.list_files()):
            if not (fn.startswith("tl/ukrainian/") and fn.endswith(".json")):
                continue
            data = json.loads(renpy.file(fn).read().decode("utf-8"))
            if fn.endswith("/input.json"):
                INPUT.update(data)
            elif fn.endswith("/_templates.json"):
                templates = data
            else:
                TABLE.update(data)
        # Рядки з %s: [частини англійського рядка, хеш цілого рядка]
        for parts, k in templates:
            if k in TABLE:
                TEMPLATES.append((parts, TABLE[k]))

    def fit(s, parts):
        """Чи складається рядок із частин [довжина, хеш, вставка, довжина, хеш, ...]. Повертає вставки або None."""
        def at(pos, i):
            n = parts[i]
            return n == 0 or (pos + n <= len(s) and raw(s[pos:pos + n]) == parts[i + 1])
        last = len(parts) - 2
        end = len(s) - parts[last]
        if end < parts[0] or not at(0, 0) or not at(end, last):
            return None
        pos = parts[0]
        args = []
        for i in range(3, len(parts), 3):
            if i == last:
                p = end
            else:
                p = pos
                while p <= end and not at(p, i):
                    p += 1
                if p > end:
                    return None
            if p < pos or (parts[i - 1] == u"d" and not s[pos:p].isdigit()):
                return None
            args.append(s[pos:p])
            pos = p + parts[i]
        return args

    def plural(n, one, few, many):
        n = abs(n)
        if n % 10 == 1 and n % 100 != 11:
            return one
        if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
            return few
        return many

    def finish(s, args=()):
        def pl(m):
            try:
                n = int(args[int(m.group(1)) - 1])
            except Exception:
                n = 5
            return plural(n, m.group(2), m.group(3), m.group(4))
        s = PLURAL.sub(pl, s)
        return GENDER.sub(lambda m: m.group(2 if persistent.uk_female else 1), s)

    def find(s, depth=0):
        """Повертає переклад нормалізованого рядка або None."""
        t = TABLE.get(key(s))
        if t is not None:
            return finish(t)
        m = CLOCK.match(s)
        if m:
            return u"%s год %s хв" % (m.group(1), m.group(2))
        if depth > 2:
            return None
        m = WRAPPED.match(s)
        if m:
            t = find(m.group(2).strip(), depth + 1)
            if t is not None:
                return m.group(1) + t + m.group(3)
        for parts, tl in TEMPLATES:
            args = fit(s, parts)
            if args is not None:
                it = iter(args)
                def fill(_m):
                    v = next(it, u"")
                    return find(norm(v), depth + 1) or v
                return finish(re.sub(u"%[sd]", fill, tl), args)
        return None

    def by_lines(lines):
        """Рядок із відомих частин, поєднаних переносами (описи місць на мапі)."""
        if len(lines) > 16:
            return None
        for i in range(len(lines) - 1, 0, -1):
            a = TABLE.get(key(u"\n".join(lines[:i])))
            if a is None:
                continue
            rest = lines[i:]
            b = find(norm(u"\n".join(rest))) or by_lines(rest)
            if b is not None:
                return finish(a) + u"\n" + b
        return None

    def lookup(s):
        """Переклад рядка гри. Невідомий рядок повертається без змін."""
        if not persistent.uk_enabled or not s:
            return s
        if not isinstance(s, unicode):
            try:
                s = s.decode("utf-8")
            except Exception:
                return s
        memo = (s, bool(persistent.uk_female))
        r = _cache.get(memo)
        if r is not None:
            return r
        n = norm(s)
        t = find(n) if n else None
        if t is None and u"\n" in s:
            t = by_lines(s.strip().split(u"\n"))
        if t is None and u"\n\n" in s:
            # Рядок, складений грою з кількох абзаців: перекладаємо відомі.
            parts = re.split(u"(\\s*\\n\\s*\\n\\s*)", s)
            out = [p if i % 2 else (find(norm(p)) or p) for i, p in enumerate(parts)]
            if out != parts:
                t = u"".join(out).strip()
        if t is None:
            if LOG and re.search(u"[A-Za-z]{2}", re.sub(ur"\{[^}]*\}|\[[^\]]*\]", u"", n)):
                with io.open(LOG, "a", encoding="utf-8") as f:
                    f.write(n + u"\n")
            r = s
        else:
            lead = LEAD.match(s).group(0)
            # Перед розділовим знаком пробіл не потрібен: «...вивчені звуки» + «, схожі на шипіння».
            if t[:1] in u",;:" or (t[:1] == u"." and t[:3] != u"..."):
                lead = lead.replace(u" ", u"")
            r = lead + t + TRAIL.search(s).group(0)
        if len(_cache) > 20000:
            _cache.clear()
        _cache[memo] = r
        return r

    LOG = os.environ.get("UK_LOG_MISSING")

    # --- Під'єднання до рушія ---------------------------------------------

    _translate_string = _pkg.translation.translate_string

    def translate_string(s, language=_pkg.object.Sentinel("default")):
        r = lookup(s)
        if r is not s:
            return r
        return _translate_string(s)

    _pkg.translation.translate_string = translate_string
    _pkg.exports.translate_string = translate_string
    # __() - ще одне ім’я тієї самої функції (назви сторінок із записами).
    setattr(_pkg.minstore, "__", translate_string)
    setattr(_pkg.store, "__", translate_string)

    # Вставки на зразок [custom1] теж містять готові речення - перекладаємо і їх.
    _convert_field = _pkg.substitutions.Formatter.convert_field

    def convert_field(self, value, conversion):
        v = value[0]
        if isinstance(v, basestring) and len(v) > 1:
            value = (lookup(v),) + tuple(value[1:])
        return _convert_field(self, value, conversion)

    _pkg.substitutions.Formatter.convert_field = convert_field

    # ⟨[змінна]|монета|монети|монет⟩: форма добирається, щойно рушій підставив число.
    VALUE = re.compile(ur"\u27e8(-?\d+)\|([^\u27e9|]*)\|([^\u27e9|]*)\|([^\u27e9|]*)\u27e9", re.U)
    _substitute = _pkg.substitutions.substitute

    def substitute(*args, **kwargs):
        r = _substitute(*args, **kwargs)
        if isinstance(r[0], unicode) and u"\u27e8" in r[0]:
            s = VALUE.sub(lambda m: plural(int(m.group(1)), m.group(2), m.group(3), m.group(4)), r[0])
            return (s,) + tuple(r[1:])
        return r

    _pkg.substitutions.substitute = substitute

    # Архів: «- відповідь» та «(friendly) - відповідь».
    def history(h):
        w = getattr(h, "what", None)
        if not w or not persistent.uk_enabled:
            return
        n = norm(w)
        m = HISTORY.match(n)
        if m:
            t = find(m.group(2))
            if t is not None:
                a = m.group(1)
                h.what = (u"(%s) " % ATTITUDES.get(a, a) if a else u"") + u"- " + t
            return
        h.what = lookup(w)

    config.history_callbacks.append(history)

    # Слова, які гравець вводить із клавіатури: українське слово -> те, на яке чекає гра.
    _input = _pkg.exports.input

    def uk_input(prompt, *args, **kwargs):
        r = _input(prompt, *args, **kwargs)
        if not isinstance(r, basestring) or not isinstance(prompt, basestring):
            return r
        w = norm(r).lower().replace(u"'", u"").replace(u"’", u"")
        if w.startswith(u"про "):
            w = w[4:]
        w = w.replace(u" ", u"")
        # Те саме слово в різних місцевостях може означати різне: спершу словник цього файлу гри.
        try:
            area = renpy.get_filename_line()[0].replace(u"\\", u"/").split(u"/")[-1].split(u".")[0]
        except Exception:
            area = u""
        if key(prompt) in NAMING:
            return INPUT.get(u"%s|%s" % (area, w), r)
        return INPUT.get(u"%s|%s" % (area, w), INPUT.get(w, r))

    _pkg.exports.input = uk_input

    # У піксельному шрифті гри немає кирилиці.
    if persistent.uk_enabled:
        for b in (False, True):
            for i in (False, True):
                config.font_replacement_map["munro.ttf", b, i] = ("philosopher.ttf", b, i)

    load()

    def toggle(name):
        setattr(persistent, name, not getattr(persistent, name))
        # Рушій оновлює вже намальовані написи, лише коли змінюється його мова.
        tag = "english"
        if persistent.uk_enabled:
            tag = "ukrainian_f" if persistent.uk_female else "ukrainian_m"
        _pkg.game.preferences.language = tag
        for c in _pkg.game.contexts:
            c.translate_language = tag
        renpy.restart_interaction()


## Перемикачі мови та статі героя - видно лише на екрані налаштувань.
screen uk_settings():
    zorder 90
    if renpy.get_screen("preferences"):
        hbox:
            xalign 0.5
            yalign 0.985
            spacing 60
            textbutton ("Мова: українська" if persistent.uk_enabled else "Language: English"):
                action Function(uk_l10n.toggle, "uk_enabled")
                text_size 26
            if persistent.uk_enabled:
                textbutton ("Стать: жінка" if persistent.uk_female else "Стать: чоловік"):
                    action Function(uk_l10n.toggle, "uk_female")
                    text_size 26

init 999 python:
    config.always_shown_screens.append("uk_settings")
