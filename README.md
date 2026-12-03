# Lorentzian threshold quantization — V13.1 working repository

Закрытый исследовательский проект для подготовки статьи в Journal of Physics A: Mathematical and Theoretical. Базовая версия — финальный пакет V13.1 коллеги от 3 декабря 2026 года. Это рабочая рукопись, не опубликованная статья.

## Что открыть

- `manuscript/iopjournal-template.tex` — основной LaTeX (IOP), редактировать здесь.
- `supplement/full_mathematical_proof.tex` — полное математическое доказательство, сверять с основным текстом.
- `supplement/data/` — исходные и производные CSV; исходные результаты не перезаписывать.
- `supplement/code/` — вычислительный код; тяжёлый пересчёт не нужен для редакции статьи.
- `review/` — отчёты коллеги и результаты локальной проверки.
- `reference/` — старая IOP-версия исключительно для сравнения стиля.
- `AGENTS.md` — обязательные правила работы агента.
- `START_CODEX.md` — задание для первого запуска ChatGPT/Codex.
- `README_RU.md` — оригинальный README коллеги, сохранён без правок.

## Быстрый старт на Windows (PowerShell)

Распаковать ZIP в отдельную папку, открыть её в терминале и в Codex/редакторе. Использовать Python 3.12 (исходный протокол: 3.12.8); установку Python выполнить отдельно, не через pip.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r supplement/requirements.txt
.\.venv\Scripts\python.exe quick_check.py
```

Скрипт копирует только код и таблицы во временную папку, проверяет рекурсию, сокращение логарифма, мажоранту хвоста и статусы остатков. Он не запускает поиск собственных значений и не изменяет оригинальные таблицы. Можно отложить даже этот тест: его результат из среды ChatGPT находится в `review/local-audit/smoke_test.txt`.

## Git и GitHub

До подтверждения научного приоритета репозиторий должен быть **private**. Не включать токены, пароли, закрытые тексты издателей и секреты. Если это отдельная новая папка (не существующий git-репозиторий):

```powershell
git init -b main
git add .
git commit -m "Import V13.1 research and IOP manuscript"
```

Если Git попросит имя/email для коммита, настройте их своими значениями. При установленном GitHub CLI и наличии разрешений:

```powershell
gh auth login
gh repo create lorentzian-threshold --private --source=. --remote=origin --push
git switch -c manuscript/final-review
```

Либо создайте пустой приватный репозиторий `lorentzian-threshold` через https://github.com/new и добавьте его точный HTTPS URL:

```powershell
git remote add origin https://github.com/YOUR_ACCOUNT/lorentzian-threshold.git
git push -u origin main
git switch -c manuscript/final-review
```

Замените YOUR_ACCOUNT на свой логин. Если репозиторий с таким именем уже существует, не перезаписывайте его: выберите новый или согласуйте импорт отдельной веткой. Не выполнять оба способа создания. Удалённый репозиторий пока не создан этим пакетом. При завершении правок `git push -u origin manuscript/final-review` и PR в main.

## Сборка

На ноутбуке при установленном TeX Live/MiKTeX: `cd manuscript; pdflatex -interaction=nonstopmode -halt-on-error iopjournal-template.tex; bibtex iopjournal-template; pdflatex -interaction=nonstopmode -halt-on-error iopjournal-template.tex; pdflatex -interaction=nonstopmode -halt-on-error iopjournal-template.tex`. Запускать поочерёдно, проверяя коды возврата; альтернативно latexmk. Дополнение: `cd supplement; pdflatex -interaction=nonstopmode -halt-on-error full_mathematical_proof.tex` дважды (из корня проекта). Overleaf обновлять только после утверждения финального diff; для него архивировать содержимое `manuscript/`, исключив артефакты компиляции. Вычислительная работа в GitHub/Codex не требует полного расчёта на ноутбуке.

## Статус

Основная рукопись и доказательство импортированы неизменёнными. Оригинальные PDF сохранены как контрольные артефакты. Сверка доступных формул Shahverdyan–Ishkhanyan остаётся открытой; полное математическое рецензирование и окончательная редактура — задачи следующей ветки. Нельзя считать компиляцию или SymPy-проверку подтверждением всей теоремы. Дополнительные комментарии — `review/local-audit/NOTES.md`.
