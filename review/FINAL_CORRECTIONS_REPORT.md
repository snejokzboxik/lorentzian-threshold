# FINAL CORRECTIONS REPORT — Lorentzian Well (V13 $\to$ V13.1)

Отчёт фиксирует выполнение каждого обязательного пункта технического задания (`M01–M08`, `N01–N04`, `L01–L03`, `P01–P03`). Все работы выполнены в изолированной директории `V13_1_workspace/` без изменения исходных архивов и без полного пересчёта 123 уровней.

---

## 1. Математическая часть (`M01–M08`)

| Пункт | Суть замечания | Статус | Изменённые файлы и подтверждение |
|---|---|---|---|
| **M01** | Убрать неверное равенство $\bm y_I = \bm y_O$; использовать $\det(\bm y_I, \bm y_O) = 0$ и перенос через $\bm d_J = M^{-1}\bm\varepsilon_J$ | **FIXED / VERIFIED** | `supplement/full_mathematical_proof.tex` (§5, Lemma 6, `eq:det_y`, `eq:det_bilin`), `manuscript/iopjournal-template.tex` (§6, `eq:det_y`). |
| **M02** | Убрать ошибочный знак «$-$» перед интегралом для $f_2(z)$; согласовать знаки при разбиении $\int_z^\infty = \int_{1/2}^\infty - \int_{1/2}^z$ | **FIXED / VERIFIED** | `supplement/full_mathematical_proof.tex` (§3.2 `eq:f123_def` и §4.2 `eq:GO_FO`, Lemma 5), `manuscript/iopjournal-template.tex` (§5.2 `eq:f123`). Знак $G_O = -\sum_\tau F_\tau^O(z)F_{-\tau}^O(t)/(2q_\tau)$ явен; коэффициент $\frac{1}{2}c_\tau^2$ воспроизведён. |
| **M03** | Исправить определение $T_r = \int_z^\infty G_O r_\Delta$, знаки $p^{10}(-T_2 f_3 + T_3 f_2) + p^{12}T_3 f_3$ в $(I-T_p)\RR_O$, условие $U\ge 2 \iff p\le 1/4$ и единый порог $p_g$ | **FIXED / VERIFIED** | `supplement/full_mathematical_proof.tex` (§1 общий $p_g \le \frac{1}{4}$, §3.2 `eq:RO_eq`), `manuscript/iopjournal-template.tex` (§5, §5.2 `eq:RO_eq`). Подтверждены оценки $\|T_k\|_*\le C_g p^{-k}$ и $\|\RR_O\|_*\le C_g p^4$. |
| **M04** | Исправить степени внешних членов $x^j y^k = p^{2j} z^{2(k-j)}$ ($(1,3)$ в $p^2 f_1$, $(3,2)$ на $p^6 z_m^{-2}\log^2 z_m = \frac{1}{4}p^5 L^2$) и единую нормировку $p^{-1/2}f(pu,p)$ | **FIXED / VERIFIED** | `supplement/full_mathematical_proof.tex` (Table 1, §4.2, §5 `eq:yI_yO`), `supplement/proof_src/error_budget.md`, `manuscript/iopjournal-template.tex` (Table 1, §5.2, §6). |
| **M05** | Отделить тождественное сокращение $p^4 L^2$ в точной неявной фазе $\arg Z(p)$ от невычисленных линейных вкладов $p^4 L$ ($C_{22,1,\tau}^{(0)}$ и хвосты); убрать заявления о полном $c_{\mathrm{imp},1}$ | **FIXED / VERIFIED** | `supplement/full_mathematical_proof.tex` (§1 Remark 1, §5 Lemma 6 & proof of T2/T3), `manuscript/iopjournal-template.tex` (§3 Remark 1, §6). |
| **M06** | Заменить «term-by-term» явными разложениями $\phi_{0..3,\sigma}$ и $f_{0..3}$ с $\int t^{\lambda-1}(\log t)^\ell dt$ ($\lambda=0$ и $\lambda=\pm 2\ii s$), оценкой $\int_u^\infty$ с производной $u\partial_u$, и доказательством полноты $D^{(1)}, D^{(2)}$ | **FIXED / VERIFIED** | `supplement/full_mathematical_proof.tex` (§4.1 `eq:antideriv`, `eq:tail_IU`, Lemma 3; §4.2 Lemmas 4–5); компактная сводка в `manuscript/iopjournal-template.tex` (Appendix A). Проверяемо без запуска SymPy; SymPy оставлен перекрёстной проверкой (`recurrence_degree4.py`, `degree4_matching_symbolic.py`: PASS). |
| **M07** | Восстановить фазовую ветвь по первоисточнику Ishkhanyan (2026) (`eq:p0`), показать $|Z|>0$, избежать IFT без оценки производной, выполнить переход T2 $\to$ T3 через $\delta = \log(p/p_0)$ и пояснить недостаточность T1 | **FIXED / VERIFIED** | `supplement/full_mathematical_proof.tex` (§1, §5), `manuscript/iopjournal-template.tex` (§2, §6). |
| **M08** | Проверить знаки $K_I = -K_O = \frac{g}{2(1+s^2)^2}$, строго объяснить $(W-\Pi_\sigma)' = \phi_{0,\sigma}^2 - S_\sigma = \ord(u^{-3})$, указать область $\Re\mu>0$ интеграла Меллина и полюс/конечную часть при $\mu=-2$ без дублирования | **FIXED / VERIFIED** | `supplement/full_mathematical_proof.tex` (§6 `eq:W_diff`, `eq:I_WI`), `manuscript/iopjournal-template.tex` (§7 `eq:Wdiff`--`eq:WO_const`), подтверждено символьно в `degree4_matching_symbolic.py`. |
| **Near-Crit** | Околокритический предел $s\downarrow 0$: норма мажоранты $\frac{g}{4u^2} \le \frac{5}{16} < 1$, DCT для $\int_1^\infty$, фаза гамма-коэффициента, $\lim s^2 B_\sigma$; отделить скорость $\ord(s^2)$ и равномерность по $s\downarrow 0$ | **FIXED / VERIFIED** (предел) / **OPEN** (равномерность и скорость) | `supplement/full_mathematical_proof.tex` (Proposition 1, Remark 2), `manuscript/iopjournal-template.tex` (§3 Proposition 1, §7 proof, §9). Равномерность T1–T3 по $s\downarrow 0$ явно отмечена `OPEN`. |

---

## 2. Вычислительная часть и воспроизводимость (`N01–N04`)

| Пункт | Суть замечания | Статус | Изменённые файлы и наблюдаемые результаты |
|---|---|---|---|
| **N01** | Убрать жёсткие пути `C:\projects\cm\quant`, включить `v10_run.py` и сырые CSV V10, обновить `requirements.txt` и `reproducibility.md`, не перезаписывать сырые CSV | **FIXED / VERIFIED** | Все скрипты в `supplement/code/` переведены на `Path(__file__).resolve()`; добавлены `v10_run.py`, `v10_coefficients.csv`, `v10_eigenvalues.csv`, `reproducibility.md`, `requirements.txt` (`python==3.12.8`, `sympy==1.13.1`, `mpmath==1.3.0`, `matplotlib==3.9.3`). Тесты запущены из чистого каталога `supplement/`. |
| **N02** | Заменить ненадёжную эвристику `abs(tail_O_U2)*exp(-42)` на строгую сумму модулей $O(U^{-4})$; сохранить полные значения $A, B$ и постатейные ошибки; уточнить $D'(p) = p^3[4(1+|\log p|)-1]$ | **FIXED / VERIFIED** | `supplement/code/v13_spectral_verify.py` (`conservative_u4_tail_bound`): на `g=4, sigma=1` сертифицированная граница `6.444e-39` заменила `6.007e-39`; итоговый максимум по всем 16 парам в `data/v13_1_coefficients.csv` равен `3.013815031e-37 <= 3.02e-37` (на `g=0.5, sigma=1`). Многоотсечная проверка (`--mode verify-quad`, `g=0.5, sigma=0`, `tmax=18,21,24`) подтвердила `|B(18)-B(21)| = 5.46e-34 <= 1.62e-33` и `|B(21)-B(24)| = 2.16e-39 <= 9.94e-39`. `v13_diagnostics.py` пишет 45–72 значащие цифры и все постатейные вклады в `data/v13_1_residuals*.csv`. |
| **N03** | Согласовать Taylor-56 $\to$ **Order-36 / Taylor-36** (`dps=36, tol=1e-22, Y=38`); описать общие и независимые части решателей; оставить $(g=0.5, \sigma=0, n=6)$ неразрешённым по $T_0^{\mathrm{diag}}$ | **FIXED / VERIFIED** | `v13_spectral_verify.py`, `reproducibility.md`, `iopjournal-template.tex` (§8, Appendix B): порядок унифицирован на **Order-36** (`taylor_step` default `order=36`). Контрольный прогон из `v13_convergence.csv` на пороговом уровне $(g=1, \sigma=0, n=1)$ задокументирован в `review/test_logs.txt`. Точка $(g=0.5, \sigma=0, n=6)$ честно зафиксирована как `T0=UNRESOLVED` (`rel_delta_T0=5.705%`) и `PARTIAL_RESOLVED`. |
| **N04** | Явное определение `THRESHOLD` ($n\ge 1, p_0 < 0.15$), дедупликация 126 $\to$ 123, разности на графиках в `mpmath`, независимые `status_Q0` и `status_Qp`, чистый набор векторных PDF/SVG | **FIXED / VERIFIED** | `v13_diagnostics.py`: 123 уникальных уровня (22 `NON_THRESHOLD`, 101 `THRESHOLD`; `R0`: 101/101, `Qp`: 101/101, `Q0`: 101/101, `T0`: 100/101). `v13_plots.py`: вычисления координат в `mpmath` (`dps=90`), без `xlim`/`ylim` обрезки данных и без служебных заголовков/путей. Сгенерированы `figure2..figure6` + `fig_v13_error_budget`. |

---

## 3. Литература и физические модели (`L01–L03`)

| Пункт | Суть замечания | Статус | Подтверждение и детали |
|---|---|---|---|
| **L01** | Сравнение с Shahverdyan & Ishkhanyan (2026), Moritz PRA 63/64 (2001), Ishkhanyan (2026) Sci. Rep. / Fortschr. Phys. / PLA 599 | **PARTIAL / BLOCKER** (`NOVELTY_PARTIAL`) | Полный текст `doi:10.1080/10652469.2026.2750861` недоступен без подписки Taylor & Francis (`is_oa=False`). Все 6 сопутствующих DOI верифицированы через Crossref API (в т.ч. исправлена ссылка на *Phys. Lett. A* **599**, 132267 и имя автора Harald Friedrich для PRA 63/64); сводная матрица в `review/LITERATURE_COMPARISON.md`. |
| **L02** | Сверка отображения двухфотонной модели Раби по первоисточнику C. F. Lo (*Sci. Rep.* **10**, 14792, 2020) | **VERIFIED** | Получен полный JATS XML (`PMCID: PMC7481210`, 26 формул). Проверены уравнения (2), (3), (10)--(23): $g = (\omega_0/(2\omega))^2$, $E_{\mathrm{Rabi}} = -\hbar\omega(\frac{1}{2}+p)$, чётность и нормируемость по Фурье. Выведено точное следствие для зазора Раби: $\frac{5}{2}A(g)^2 p_0^4 L_0^2$ (Corollary 1 в рукописи). |
| **L03** | Оптические ловушки: 1D-оговорка и масштаб $^{87}\mathrm{Rb}$ без завышенных прикладных заявлений | **FIXED / VERIFIED** | `manuscript/iopjournal-template.tex` (§1): приведён масштаб $^{87}\mathrm{Rb}$ ($g\approx 3.2\times 10^6 \gg 5$), убраны заявления об улучшении кубитов/часов и лишние ссылки. |

---

## 4. Итоговая IOP-рукопись и сборка (`P01–P03`)

| Пункт | Суть замечания | Статус | Подтверждение |
|---|---|---|---|
| **P01** | Полноценная IOP-статья на базе `iopjournal.cls` с адаптацией патчей V13 на научном английском без placeholder-ов и markdown-кавычек | **FIXED / VERIFIED** | `manuscript/iopjournal-template.tex`: 10 разделов + 2 приложения + 16 библиографических ссылок из `bib-refs.bib`. Исключены *«complete fourth-order expansion»* и внутренние названия. |
| **P02** | Единая система обозначений без коллизий (`L_0` vs `\LL_0`, `\DD` vs `D`, `\mathcal I_\sigma`, `\Pi_\sigma`, `z_m`), удаление служебных следов (`prior_v3_B.csv`, `archived`, `V13.1`, `PASS`), обновление DOI | **FIXED / VERIFIED** | Проведена сквозная вычитка по `notation_map.md` и тексту PDF (`scratch_tex/manuscript_check.txt`). Все фигуры в `manuscript/figures/` векторные (PDF) и обсуждены в тексте. |
| **P03** | Компиляция с BibTeX до разрешения всех ссылок, проверка PDF, отказ от неподтверждённой формализации Lean | **FIXED / VERIFIED** (`lean: NOT_RUN`) | `pdflatex` + `bibtex` + 2$\times$`pdflatex`: exit codes `0`, 0 undefined refs/cites, 0 duplicate labels, 16 страниц `manuscript.pdf`. Проверен также `supplement/full_mathematical_proof.pdf` (exit codes `0`, 0 warnings). Lean 4 не запускался и не заявлен. |
