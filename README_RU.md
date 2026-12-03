# Lorentzian Well — Пакет сдачи версии V13.1

Данный архив (`Lorentzian_V13_final_submission_package.zip`) содержит доработанную статью для *Journal of Physics A: Mathematical and Theoretical* (IOP), полное самодостаточное математическое дополнение с доказательствами, переносимый вычислительный пакет без жёстких локальных путей и рецензионные отчёты о закрытии замечаний `M01–M08`, `N01–N04`, `L01–L03` и `P01–P03`.

## Структура пакета

- `manuscript/` — итоговая рукопись IOP (`iopjournal-template.tex`, `iopjournal.cls`, `bib-refs.bib`, векторные `figures/figure2..6.pdf`, скомпилированный `manuscript.pdf`). Отдельный чистый архив `Lorentzian_V13_Overleaf_clean.zip` содержит только исходники для импорта в Overleaf (`iopjournal-template.tex`, `iopjournal.cls`, `bib-refs.bib`, `figures/`).
- `supplement/` —
  - `full_mathematical_proof.tex` и `full_mathematical_proof.pdf` — полное самодостаточное доказательство теорем T1–T4 и околокритического предела без опоры на SymPy;
  - `proof_src/` — рабочие исходные модули доказательств (обновлённые под M01–M08);
  - `code/` — переносимые скрипты (`Path(__file__).resolve()`) вместе с `v10_run.py`:
    - `recurrence_degree4.py`, `degree4_matching_symbolic.py` — независимая символьная верификация;
    - `v13_spectral_verify.py` — режимы `--mode audit-tail`, `--mode verify-quad`, `--mode verify-subset`;
    - `v13_diagnostics.py` — постатейное распространение неопределённостей и дедупликация в `v13_1_residuals*.csv`;
    - `near_critical_check.py` — околокритическая проверка (`--verify-one` / `--full`);
    - `v13_plots.py` — построение векторных графиков из полных строк CSV через `mpmath`;
  - `data/` — исходные кешированные CSV V10/V13 (без скрытых изменений) и производные полноточные таблицы `v13_1_coefficients.csv`, `v13_1_residuals.csv`, `v13_1_residuals_latest.csv`;
  - `figures/` — векторные PDF/SVG графики (включая расширенный график бюджета ошибок `fig_v13_error_budget`);
  - `reproducibility.md`, `requirements.txt` — инструкции и версии библиотек.
- `review/` —
  - `FINAL_CORRECTIONS_REPORT.md` — статус закрытия `M01–M08`, `N01–N04`, `L01–L03`, `P01–P03`;
  - `PROOF_STATUS.md` — таблица доказанных утверждений и явно отмеченных `OPEN` пунктов;
  - `LITERATURE_COMPARISON.md` — сверка первоисточников (включая полный XML C. F. Lo 2020 и блокер по Shahverdyan & Ishkhanyan 2026);
  - `test_logs.txt` — дословные логи контрольных запусков из чистого каталога;
  - `input_hashes.txt` — SHA-256 контрольные суммы всех исходных входных архивов/файлов и отчёт об отсутствующих на диске файлах.

## Ключевые ограничения и статус готовности

- В основной теореме строго доказаны неявная оценка $R_p = \mathcal O_{g,\sigma}(p^4(1+|\log p|))$ (сокращение $p^4\log^2 p$), явный ведущий логарифмический член четвёртого порядка $2A(g)^2 p_0^4 \log^2 p_0$, предел $R_0/(p_0^4\log^2 p_0)\to 2A(g)^2$, а также отдельно доказанный околокритический предел $s\downarrow 0$ и следствие $\frac{5}{2}A(g)^2$ для двухфотонной модели Раби (по Lo 2020).
- **OPEN:** полные коэффициенты при $p_0^4\log p_0$ и $p_0^4$, равномерность остатка при $s\downarrow 0$, аналитическая скорость $\mathcal O(s^2)$ сходимости околокритического интеграла, формальная проверка Lean 4 и сверка полных формул закрытой статьи Shahverdyan & Ishkhanyan (2026, `NOVELTY_PARTIAL`).
