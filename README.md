# История раздач Epic Games Store

Статическая страница: все бесплатные раздачи Epic Games Store с декабря 2018 года
(данные — список PC Gamer, ссылки — Epic Store).

- `index.html` — готовая страница (один файл, данные внутри)
- `history.json` — данные: `[{d: дата начала, e: дата конца, t: название, u: ссылка, y: год}]`
- `build.py` — парсер исходного списка → `history.json`
- `build_html.py` — генератор `index.html` из `history.json`

Живёт на GitHub Pages: https://alasgan.github.io/epic-giveaways/
