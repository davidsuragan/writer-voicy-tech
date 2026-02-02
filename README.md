# Writer Voice Tech 🎙️

Бұл жоба [writer.voicy.tech](https://writer.voicy.tech) сайтын қолданып, аудио
файлдарды мәтінге айналдыруға арналған python клиенті.

> **Ескерту:** Сервистің аудионы тануға арналған күнделікті тегін лимиті — **3
> сағат**.

!!Сервис жұмыс жасамай тұр

## Орнату

```bash
pip install requests
```

## Қолдану

Жобаның құрылымы:

- `src/client.py` — Негізгі логикасы бар класс.
- `src/config.py` — Баптаулар мен `SESSION_ID` (токен).
- `upload.py` — Аудионы серверге жүктеп, ID алу.
- `get_text.py` — Жүктелген аудионың мәтінін алу.

### Токенді қалай алуға болады?

1. [writer.voicy.tech](https://writer.voicy.tech/) сайтына кіріңіз.
2. Браузердің әзірлеуші құралдарын ашыңыз (F12 -> Application -> Cookies).
3. `session` мәнін көшіріп алып, `src/config.py` ішіндегі `SESSION_ID`-ге
   қойыңыз.

![Session cookie screenshot](src/example.jpg)

### Іске қосу:

1. Аудионы жүктеу:

```bash
python upload.py аудио_файл.mp3
```

(ID автоматты түрде `last_id.txt` файлына сақталады)

2. Мәтінді алу:

```bash
python get_text.py
```

Мәтін дайын болғанда экранға шығады және `result.txt` файлына сақталады.

---
