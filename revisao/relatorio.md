# Review report — `revisao-2026-12`

Review of every notebook and page of *Estatística Descritiva e Inferencial em Python para Humanidades*: the 12 lessons and their second parts, the Datasaurus interlude, 12 homework notebooks and answer keys, the final project, `index.qmd`, `about.qmd`, `DATASETS.md`, `_quarto.yml` and `scripts/`. Base: `main` at `b2c81e8`. Levels 1–3 were fixed in 20 commits; levels 4–5 are in [`inventario.md`](inventario.md) and [`inventario.csv`](inventario.csv).

## 1. Summary counts

| Meeting | L1 fixed | L2 fixed | L2 not applied | L3 applied | L4 | L5 |
|---|---:|---:|---:|---:|---:|---:|
| Encontro 1 (+ homework, key) | – | 3 | – | 3 | 5 | 5 |
| Encontro 2 (+ homework, key) | – | 1 | – | 4 | 3 | 5 |
| Encontro 3 (+ homework, key) | – | – | 1 | – | 7 | 4 |
| Encontro 4 (+ homework, key) | – | 1 | – | 3 | 3 | 4 |
| Interlúdio Datasaurus | – | – | – | – | 2 | 1 |
| Encontro 5 | – | – | – | 3 | 2 | 3 |
| Encontro 6 | – | 1 | – | 2 | 3 | 2 |
| Encontro 7 (+ homework) | 1 | 1 | – | 1 | 2 | 1 |
| Encontro 8, partes 1–2 (+ homework) | – | 2 | – | 2 | 4 | 2 |
| Encontro 9 (+ homework) | – | – | – | – | 0 | 3 |
| Encontro 10, partes 1–2 | – | 2 | – | 1 | 4 | 1 |
| Encontro 11 | 2 | 1 | – | 4 | 2 | 4 |
| Encontro 12 (+ final project) | – | 1 | 1 | – | 4 | 3 |
| Course level | – | – | – | – | 7 | 5 |
| **Total** | **3** | **13** | **2** | **23** | **48** | **43** |

No broken links were found (§ 6). The pinned environment installed without problems, so that stop condition did not arise.

## 2. Level 1 and level 2 fixes

### Level 1

| # | Location | What was wrong | Evidence | Fix | Commit |
|---|---|---|---|---|---|
| 1 | `encontro_7/homework/enc_7_homework.ipynb`, question after the two plots: "O que muda visualmente quando usamos a escala logarítmica no eixo…" | Malformed formula `$(x$)`: the math closes before the parenthesis. | Source text `eixo $(x$)?` | `eixo $x$?` | `48ade70` |
| 2 | `encontro_11/enc_11.ipynb`, cell before "## 5. Hipóteses e inferência" starting "* **Hipótese alternativa `($H_1$)`:**" | A stray copy of the § 5.2 hypothesis list, with the math inside backticks, so the site showed the literal code `($H_1$)`. | Same bullets and formulas appear correctly in § 5.2. After the fix, the rendered page has 0 code spans containing `$H_1$`. | Cell removed (Markdown only). | `a7137bd` |
| 3 | `encontro_11/enc_11.ipynb` § 8 headings | Numbering 8.1, 8.2, **8.1**, 8.3, 8.4, with two headings titled "Interpretando o resultado". | Headings in source; rendered TOC. | Now 8.1 Definindo α, 8.2 O valor-p, 8.3 Lendo o valor-p, 8.4 Aplicando a regra de decisão, 8.5 Limites da interpretação. No prose cross-references to renumber. | `a7137bd` |

### Level 2

| # | Location | What was wrong | Evidence | Fix | Commit |
|---|---|---|---|---|---|
| 1 | `encontro_1/homework/enc_1_homework.ipynb` and `enc_1_respostas_hw.ipynb`, Bloco A, first item and cell "# Anos de nascimento e morte" | The exercise asks for the authors' "idade"; the key prints the year differences as ages. The lesson itself (§ 3) warns that a year difference is not an age. | Eça de Queirós (25 Nov 1845 – 16 Aug 1900) died aged **54**, not 55; Clarice Lispector (10 Dec 1920 – 9 Dec 1977) died aged **56**, not 57. | The exercise asks for the difference between the years and says it is not necessarily the age; the key's labels and variables say "anos entre o nascimento e a morte", with a comment giving the exact ages. Key re-executed: only that cell's output changed. | `05c7d23` |
| 2 | `enc_1_respostas_hw.ipynb`, title | The answer key was titled "Módulo 1: Primeiros Passos" (Módulo 1 covers Encontros 1–6). | Homework title is "Encontro 1". | "Encontro 1: Primeiros Passos". | `05c7d23` |
| 3 | `encontro_1/enc_1.ipynb` § 5, cell "Os dois exemplos utilizam o mesmo método" | Circular, too weak definition: "Strings são imutáveis porque seu conteúdo não é alterado internamente" ("is not altered" also holds for a list nobody modifies). | Text. | "Strings são imutáveis: depois de criada, uma string não pode ter seu conteúdo alterado." | `05c7d23` |
| 4 | `encontro_2/enc_2.ipynb` § Leis de De Morgan | "Em cada linha da tabela, as formas são equivalentes" — the lesson has no truth table. | No table in the section or the meeting. | "As duas equivalências valem para qualquer combinação de valores booleanos de A e B." | `ef7c5da` |
| 5 | `encontro_4/homework/enc_4_homework.ipynb` and key, "Antes de começar" | "Tudo o que você precisa … está no notebook do encontro, sem exceção", followed by "Boa parte … pode ser resolvida com a leitura da documentação". Exercise 10 needs `value_counts(normalize=True)` and relative frequency, absent from the lesson. | Lesson § 12 defines only absolute frequency. | "A maior parte … está no notebook do encontro; o restante, como a frequência relativa do exercício 10, está na documentação oficial." Key re-executed: all outputs identical; one missing execution count (`None` → 15) filled. | `3832e76` |
| 6 | `encontro_6/enc_6.ipynb` § 2.1, paragraph after the histogram/ECDF ("O histograma concentra muitas observações em torno de 140–200 palavras") | Described "uma cauda à direita que alcança 310", while the data are nearly symmetric, and the lesson's own Q–Q reading says both extremes are *shorter* than the normal reference. | Skewness 0.116; excess kurtosis −0.32; mean − min = 134.1, max − mean = 137.9; Q–Q residuals +34.9 at the lowest and −31.1 at the highest point. | "Os comprimentos vão de 38 a 310 palavras, a distâncias semelhantes da média nos dois lados (cerca de 134 e 138 palavras): a distribuição é aproximadamente simétrica." `CHECKS` now asserts \|skew\| < 0.25 and the near-equal distances. | `5bcfcc1` |
| 7 | `encontro_7/enc_7.ipynb` § Comparação das escalas | The two-column block introduced as "As duas vistas abaixo" held three figures. The first (`fig-autores-abstract-log-comparacao`) repeated the earlier log-scale plot with the same caption and alt text, and the third figure wrapped onto a row of its own. | Rendered page: panel with 3 images (Figuras 3–5); Figura 3 = Figura 2. | Duplicate cell removed; the panel now shows the linear view and the log view with adjusted ticks (verified in `_site`). Re-execution only renumbered the three following cells. | `0be6646` |
| 8 | `encontro_8/enc_8-parte2.ipynb` § População representada pelo tamanho | Presented marker area as encoding population, but `sizes=(20, 3500)` maps population *affinely* between its min and max, so area ratios differ greatly from population ratios for smaller countries (misleading encoding as described). | Portugal/Iceland: population ×35.2, area ×2.3; Brazil/Portugal: ×17.9 vs ×11.0; China/USA: ×4.4 vs ×4.3. | One added sentence explains the linear normalisation and quotes the Portugal/Iceland case. `CHECKS` recomputes both ratios from the final figure's marker sizes. The figure itself is unchanged (an area-proportional redesign is E08-04). | `2fd9d70` |
| 9 | `encontro_8/homework/enc_8_homework.ipynb` § Conclusão | Asked students to consider "o resultado da análise de sensibilidade", which no exercise requests. | Exercises 1–4 contain no sensitivity analysis. | The bullet now describes how to do one (recompute without the highest-GDP country, as with LongCat). | `2fd9d70` |
| 10 | `encontro_10/enc_10.ipynb` § Função massa de probabilidade | Attributed P(X = x) = 0 to the normal's support being the whole real line ("Enquanto a normal admite valores em toda a reta real; fazendo com que um ponto exato tenha probabilidade zero"). The reason is continuity: a uniform on [0, 1] also gives points probability zero. Encontro 9 states it correctly. | Encontro 9 § Probabilidade de um valor exato. | "Nela, um ponto exato tem largura zero e, portanto, probabilidade zero… A Bernoulli, por sua vez, é discreta…" | `13245b6` |
| 11 | `encontro_10/enc_10-parte2.ipynb` § 4.4, paragraph after the SE table | "Os dois erros padrão" introduces a table with three values. | Table: 0.0323 (formula), 0.0315 (exact empirical), 0.0314 (bootstrap). | "Os três valores". | `13245b6` |
| 12 | `encontro_11/enc_11.ipynb`, cell after `stats.permutation_test(` | "Agora vamos dizer ao SciPy quais são os dois grupos…" came *after* the call that does this. | Cell order. | "Na chamada acima, informamos ao SciPy…" (Markdown only). | `7153dcf` |
| 13 | `encontro_12/enc_12.ipynb` § 5.7 and § 5.8, Holm tables | Both saved tables showed a column `p-valor_holm` the code never creates, beside the real `p_valor_holm`. It came from a previous version of the cell run in the same Colab session (execution counts jump 32 → 36 → 37 → 41): hidden state published as output. | Code creates only `p_valor_holm`; Colab summary JSON lists both fields. | Stale column removed from `text/plain`, `text/html` and the Colab summary of both outputs. Regenerating the text with pandas *including* the stale column reproduces the saved text byte for byte, which validates the regenerated version without it. Encontro 12 was not re-executed (§ 5). | `73d76fc` |

### Level 2 findings not applied (stop and report)

**A. Project Gutenberg boilerplate in the Encontro 3 texts (homework and key).** All five files in `encontro_3/data/` keep the English licence text after `*** END OF …` (≈ 2,800 tokens each), and `crime_and_punishment.txt` also keeps a 128-token header. The key presents its counts as the book's ("Quantas palavras o livro tem ao todo?"). With the homework's own cleaning rules:

| Text | Tokens with / without licence | Types | Hapax | TTR | Types found only in the licence |
|---|---|---|---|---|---|
| *Dom Casmurro* | 62,284 / 59,491 | 9,431 / 8,805 | 5,066 / 4,724 | 0.1514 / 0.1480 | 626 (6.6% of types; English words in a Portuguese novel) |
| *Memórias Póstumas* | 58,354 / 55,558 | 10,707 / 10,084 | 6,030 / 5,686 | 0.1835 / 0.1815 | 623 |
| Leonardo (used by the key) | 237,667 / 234,869 | 15,591 / 15,428 | 7,416 / 7,367 | 0.0656 / 0.0657 | 163 |

Fixing this requires changing either the dataset or the exercise, so it was not applied. Options: **(1)** trim the boilerplate from the five files (record the procedure and identifiers in DATASETS.md, re-run the key); or **(2)** keep the files and add a step to the exercise, `texto = texto.split("*** END OF")[0]`, with a short paragraph on why corpus files need inspection. Option 2 also teaches the point, which suits Encontro 3.

**B. Encontro 12 PCA figure: legend text and unverifiable axis labels.** The in-figure guide says "Ponto branco: centro da seção" while the centroid marker is grey; § 6.2 asks readers to read "ponto branco" as that marker. The axis labels ("← mais verbos | mais nomes próprios e entidades →") are interpretations that the code comment says to "conferir com a tabela de cargas", but no loadings table or explained variance appears. Fixing either requires re-rendering the figure, which needs Encontro 12's full environment (Folha Parquet, spaCy model, scikit-learn, statsmodels — none pinned in `scripts/requirements.txt`). Options: **(1)** in Colab, change the guide text to "Ponto cinza" (or draw the marker in white), add a loadings/explained-variance cell, adjust the axis labels to the loadings and save; or **(2)** remove the interpretive axis labels until the loadings are shown, keeping neutral "CP1"/"CP2" labels. Inventory E12-01 has the details.

## 3. Level 3 changes

- **Encontro 1** (`7694119`): label "Título normalizado:" for the lowercased title (output updated); Síntese "observamos" → "vimos por que" (the dependence on execution order was explained, not shown); key comment explaining the ceiling-division idiom.
- **Encontro 2** (`739c655`): removed duplicated lead-ins in § 1.1 and § 3.1; removed "Na aula" from the Wikipedia paragraph; added `print(25 in frequencias)` (False) so the cell shows what the prose claims, that `in` tests keys, not values.
- **Encontro 4** (`df35e0c`): explained `if nova_obra not in obras` (re-run guard); removed the sentence repeated across adjacent cells in § 2; homework and key exercise 12: "matenha" → "mantenha", and "duas condições" → "seleção de linhas e de colunas".
- **Encontro 5** (`7190b57`): `ax_hist`/`ax_ecdf` → `ax_observed`/`ax_normal` in the ECDF comparison, where both panels are ECDFs (figure pixel-identical); "acumulam probabilidade" → "acumulam proporções"; fixed a mismatched dash pair.
- **Encontro 6** (`9cdb780`): `0.797` → `0,797`, matching the notebook's decimal comma; re-indented the `pd.concat` block (no output change).
- **Encontro 7** (`68ca5b8`): homework `\(x\)` → `$x$`.
- **Encontro 8** (`462a525`): `sort_values(..., kind="stable")` for the rank table. Tied rows had come out in different orders in Colab and locally (saved 1349/1655 vs fresh 1655/1349); now deterministic (rows 3 and 1618 swap relative to the Colab output). Homework `\(x\)` → `$x$`.
- **Encontro 10** (`68613f5`): two code comments "percentual" → "percentil".
- **Encontro 11** (`1fcc24e`): simplified the garbled "perfeitamente banal … ou se ele é comum…" sentence; "permutacao" → "permutação"; removed "em sala" from a comment; removed stray spaces in the bootstrap-interval f-string, with its saved output corrected by hand and confirmed by a full fresh run.

## 4. The ten inventory items I would do first

1. **E12-01** — Add the PCA loadings and explained variance, and align the axis labels and legend. The closing figure, also shown in the README, makes claims the notebook cannot back; it is one Colab session of work.
2. **C-08** — Give Encontro 11 a local-data fallback and remove it from `SAVED_ONLY`. A fresh run already reproduces every non-random output, so this puts a published notebook under the automatic execution check at almost no cost, and makes the next item safe to edit.
3. **E11-01** — State the exchangeability assumption and the unit of randomisation for the Upworthy test. It is the validity condition of the meeting's main result, and Encontro 10 part 2 spent a whole section teaching it.
4. **E11-06** — Write the permutation as an explicit loop before `stats.permutation_test`. Encontro 10 part 2 promises manual before SciPy, and the permutation is the central mechanism of the meeting.
5. **E09-02** (with **E09-01**) — Introduce the model CDF/quantiles and overlay the normal approximation on Encontro 10's sampling distribution. This is the missing bridge between "distribuição normal" and "amostragem e incerteza", and it explains why the Wald and BCa intervals agree.
6. **E05-01** — Keep the explicit promise to justify n − 1 with a short simulation in Encontro 9/10. It is an unfulfilled promise on a point every student asks about.
7. **E02-06** — Teach dictionary insertion and update (`d[k] = d.get(k, 0) + 1`) in Encontro 2. The Encontro 2 homework requires it before it is taught, and it is the course's flagship mechanism-first operation.
8. **E02-03** — Introduce lists explicitly in Encontro 2, including mutability versus string immutability. Lists carry Encontros 2–4, and `.append()` is otherwise unexplained.
9. **C-02** — Explain matplotlib's Figure/Axes model once in Encontro 5. Every later figure depends on it, and Encontro 8 part 2 builds on the distinction.
10. **E12-05** — Link the final project from Encontro 12 and the home page, document the Brown Corpus, and align its ANOVA section with what the course teaches. The capstone is currently orphaned and asks for tools the course does not provide.

Next in line: E08-01 (Pearson by hand), E04-01 (`read_csv` in the lesson), E03-07 (the missing cross-book comparison), C-03 (homework for Encontros 5, 6, 10 and 11).

## 5. Classification judgements I was unsure about

- **Encontro 1 ages (L2):** a factual error in the key's labels (arguably L1), but the arithmetic is right and the problem is the interpretation, which is the definition of L2.
- **Encontro 1 immutability (L2 vs L3):** I treated "não é alterado" vs "não pode ser alterado" as an imprecise definition rather than a wording preference.
- **Encontro 11 stray hypothesis list (L1 vs L5 redundancy):** classified L1 because it rendered as literal code; the other duplicated cells in Encontro 11 render correctly and went to the inventory (E11-03).
- **Encontro 7 duplicate figure (L2 vs L5):** the prose promised two views and the page showed three with a repeated caption, a prose/output mismatch, so L2.
- **Encontro 8 population area (L2 vs L4):** the prose fix is L2 (misleading reading of the encoding); redesigning the encoding is a separate L4 item (E08-04).
- **Encontro 12 Holm column (L2 vs L1):** output the code cannot produce could count as L1; it does not affect any conclusion, so L2.
- **Gutenberg boilerplate (L2 vs L4):** small for the Leonardo key (1.2% of tokens) but 6.6% of types for the Portuguese novels students may choose, so L2.
- **Encontro 8 stable sort (L3 vs L2):** the saved output was correct for its environment; making it deterministic is a reproducibility improvement, so L3.
- **Encontro 2 `25 in frequencias` and Encontro 4 re-run guard (L3 vs L5):** each adds a line or a sentence inside one cell without changing the lesson's sequence, so L3; larger additions of the same kind stayed in the inventory.
- **Encontro 11 misplaced sentence:** rephrased in place (L2) instead of moving the cell, to stay within one cell.

## 6. Verification

**Environment.** `uv venv .venv --python 3.14` and `uv pip install -r scripts/requirements.txt`: installed numpy 2.5.4, pandas 3.0.6, matplotlib 3.11.2, seaborn 0.13.2, scipy 1.18.1, IPython 9.17.1, ipykernel 7.4.0, nbclient 0.11.0, nbformat 5.11.1. Quarto 1.10.18 (the version pinned in CI). `.venv/` and `_site/` are git-ignored.

**Baseline (before any change, `b2c81e8`).** `python scripts/check_course.py` → PASS (15 notebooks, 395 code cells). `python scripts/check_course.py --execute` → PASS. I also compared every saved output with a fresh execution, including the answer keys. Differences were environment noise only (random pandas Styler ids, Colab DataFrame wrappers in `enc_8`, `memory usage` lines, 1-pixel figure widths and antialiasing in Colab-rendered `enc_8` figures, `%whos` memory addresses). The exceptions were the `enc_8` tie order (fixed) and missing execution counts in the Encontro 2, 3 and 4 keys (the Encontro 4 one was filled when that key was re-executed).

**Before each commit.** `python scripts/check_course.py` → PASS every time. For each changed lesson I ran `check_course.check_notebook(path, execute=True)`, the script's own fresh-kernel run with that notebook's `CHECKS`, through a small wrapper because the CLI cannot select notebooks → PASS. Changed answer keys were executed in a fresh kernel in their own directory → no errors. Each changed notebook was also compared output by output against a fresh run; the only differences were those described in §§ 2–3.

**Re-execution side effects, reported as requested:**
- `encontro_10/enc_10-parte2.ipynb`, cell "#| label: bootstrap-grupos-participantes" (commit `68613f5`): the kernel delivered its two printed lines in two stream chunks, so the saved output became two `stdout` outputs with the same concatenated text. Quarto merges them, and the rendered page shows one block, identical to before (checked in `_site`). The tool was then set to coalesce streams.
- `encontro_8/enc_8.ipynb` (`462a525`): the re-executed rank-table output lost Colab's HTML wrapper and Colab's table-summary MIME entry (plain pandas HTML instead). Three unchanged figures whose fresh renders differ by a pixel of width or by antialiasing kept their saved Colab images.
- `encontro_7/enc_7.ipynb` (`0be6646`): three execution counts shifted by one after the removed cell.
- Running the Encontro 3 key downloads the chosen book into `encontro_3/homework/`. The file created by my baseline run was deleted (inventory E03-10).

**Not executed, with reasons.** Homework templates have no saved outputs, so there was nothing to re-execute (they were validated with `nbformat`). `encontro_11/enc_11.ipynb` is `SAVED_ONLY`; its edits are Markdown plus one f-string whose saved output I corrected by hand. A full fresh run outside the repository reproduced every output except the unseeded coin experiment. `encontro_12/enc_12.ipynb` needs dependencies outside the pinned environment and was not run; only its stale table column was edited, validated as described in § 2.

**Final runs (at `73d76fc`):**
- `python scripts/check_course.py --execute` → PASS for 13 notebooks; Encontros 11 and 12 skipped by design; "PASS notebooks: 15 notebooks, 394 code cells" (395 → 394 after removing the Encontro 7 duplicate).
- `quarto render` → exit 0, 18 pages, no warnings.
- `python scripts/check_course.py --site` → "PASS site: 18 pages, 74 plots, 6700 local links/resources".
- Spot checks in `_site`: Encontro 7 panel has 2 images; Encontro 11 § 8 headings read 8.1–8.5 and no literal `($H_1$)` remains; Encontro 12 contains no `p-valor_holm`.

**External links.** 137 distinct URLs in notebooks and pages. All return 200 except: 3 DOIs whose publisher pages refuse automated requests (all three are registered at doi.org, verified as 302 redirects); Stack Overflow (3 URLs), the UCL history page and LinkedIn, which block automated requests (403/999), so I could not verify them and did not try to get around the blocks; and 5 URL prefixes that the code concatenates (e.g. `https://arxiv.org/abs/`), not links.

**Commits** (`git log --oneline main..HEAD`, before the commit that adds this folder):

```
73d76fc BUG: Remover coluna obsoleta das tabelas de Holm salvas no Encontro 12
1fcc24e DOC: Revisar redação e saída do intervalo bootstrap no Encontro 11
7153dcf BUG: Ajustar ao código a explicação da chamada do teste de permutação no Encontro 11
a7137bd BUG: Remover lista duplicada e corrigir a numeração da seção 8 no Encontro 11
68613f5 DOC: Corrigir "percentual" para "percentil" no Encontro 10, parte 2
13245b6 BUG: Corrigir a justificativa da probabilidade pontual nula no Encontro 10
462a525 MAINT: Tornar estável a ordenação dos postos no Encontro 8
2fd9d70 BUG: Qualificar a codificação da população por área no Encontro 8
68ca5b8 DOC: Usar delimitadores $…$ na tarefa do Encontro 7
0be6646 BUG: Remover figura duplicada da comparação de escalas no Encontro 7
48ade70 BUG: Corrigir fórmula malformada na tarefa do Encontro 7
9cdb780 DOC: Uniformizar decimal e indentação no Encontro 6
5bcfcc1 BUG: Corrigir a descrição da cauda dos comprimentos de abstract no Encontro 6
7190b57 DOC: Nomear eixos e precisar a leitura das ECDFs no Encontro 5
df35e0c DOC: Explicar a guarda de reexecução e enxugar redundâncias no Encontro 4
3832e76 BUG: Corrigir instrução contraditória na tarefa do Encontro 4
739c655 DOC: Ajustar exemplos e redação no Encontro 2
ef7c5da BUG: Remover referência a uma tabela inexistente no Encontro 2
7694119 DOC: Precisar rótulos e explicações no Encontro 1
05c7d23 BUG: Distinguir diferença entre anos e idade na tarefa do Encontro 1
```

The last commit, `DOC: Registrar inventário e relatório da revisão`, adds `revisao/` only; `_quarto.yml` lists its render targets explicitly, so the folder stays off the site. Each meeting-and-level group is one commit and can be reverted on its own. Nothing was pushed, amended or rebased.
