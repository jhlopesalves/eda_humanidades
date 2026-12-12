# Inventory of level 4 and level 5 findings

Review of *Estatística Descritiva e Inferencial em Python para Humanidades*, December 2026, branch `revisao-2026-12`. Levels 1–3 were fixed in the branch's commits and are described in [`relatorio.md`](relatorio.md); this file lists what was **not** changed: level 4 (good, could be elevated) and level 5 (missing or misplaced) findings, plus every level 3 idea that exceeded the one-cell limit (tagged *Level 3 idea beyond the local limit*).

The same entries are in [`inventario.csv`](inventario.csv), one row per finding. Locations name the file, the section heading and the first words of the cell; cell numbers are never used. Portuguese text from the course is quoted as written.

## Summary

| Group | Level 4 | Level 5 | Total |
|---|---:|---:|---:|
| Encontro 1 — Primeiros passos | 5 | 5 | 10 |
| Encontro 2 — Fundamentos de Python | 3 | 5 | 8 |
| Encontro 3 — Funções e métricas lexicais | 7 | 4 | 11 |
| Encontro 4 — NumPy e pandas | 3 | 4 | 7 |
| Interlúdio — Datasaurus Dozen | 2 | 1 | 3 |
| Encontro 5 — Estatística descritiva e visualização | 2 | 3 | 5 |
| Encontro 6 — Forma, normalidade e dispersão | 3 | 2 | 5 |
| Encontro 7 — Relações entre variáveis | 2 | 1 | 3 |
| Encontro 8 — Correlação, associação e visualização | 4 | 2 | 6 |
| Encontro 9 — Distribuição normal | 0 | 3 | 3 |
| Encontro 10 — Amostragem, incerteza e bootstrap | 4 | 1 | 5 |
| Encontro 11 — Testes de hipóteses | 2 | 4 | 6 |
| Encontro 12 — Corpus jornalístico e projeto final | 4 | 3 | 7 |
| Course level | 7 | 5 | 12 |
| **All** | **48** | **43** | **91** |

Priorities: 19 high, 33 medium, 39 low. Level 3 ideas recorded here because they exceeded the local limit: E01-10, E03-01, E03-09, E04-05, E04-06, E05-04, E08-03, E08-05, E10-02, E10-04, E11-03, E12-04.

## Encontro 1 — Primeiros passos

Scope: `encontro_1/enc_1.ipynb`, homework and answer key.

### E01-01 · Level 5 — missing or misplaced · section

- **Location:** encontro_1/enc_1.ipynb § 1.4 Listas estruturadas e citações em bloco — "Quando precisamos organizar itens, etapas ou hipóteses, podemos utilizar listas:"
- **Finding:** The section is titled after lists and explains when ordered and unordered lists are useful, but never shows their Markdown syntax (`-`, `1.`, nesting by indentation). Headings, emphasis, block quotes, formulas and images all get a syntax block; lists are the only element described without one.
- **Why it matters:** A reader working alone cannot produce a list from this page; the subsection promises a skill it does not teach, and later homework cells expect students to write structured Markdown answers.
- **Proposal:** Add a Markdown code block with `- item`, `1. item` and one nested item (two-space indent), followed by the rendered result, mirroring the 'Títulos e ênfase' pattern.
- **Effort:** small · **Priority:** medium — closes a visible gap in the first lesson · **Depends on:** —

### E01-02 · Level 5 — missing or misplaced · section

- **Location:** encontro_1/enc_1.ipynb § 1.1 Células e estado de execução (runtime)
- **Finding:** The lesson explains cells and runtime state but not the Colab workflow a self-taught reader needs: that a notebook opened from the site's badge is a temporary copy (Arquivo › Salvar uma cópia no Drive), how to restart the runtime (Ambiente de execução › Reiniciar sessão), and that variables disappear when the session disconnects.
- **Why it matters:** The course is meant to stand alone. Without these three facts a student loses work or meets NameError after an idle disconnect and has no way to diagnose it from the material.
- **Proposal:** Add a short callout to § 1.1 with the three menu paths and one sentence on session timeouts; link it from the 1.2 callout on execution order.
- **Effort:** small · **Priority:** high — first-contact friction for readers without an instructor · **Depends on:** —

### E01-03 · Level 5 — missing or misplaced · section

- **Location:** encontro_1/enc_1.ipynb § 1.2 Uma nota essencial sobre a ordem de execução (callout) and Síntese
- **Finding:** Execution-order dependence is stated but never demonstrated; the Síntese says the reader 'observed' it.
- **Why it matters:** Hidden state is the most common notebook failure; a concrete two-cell demonstration (run a cell that uses a name defined later, or re-run an accumulating cell) makes the rule memorable.
- **Proposal:** After the callout add two tiny cells: `contador = 0` and `contador = contador + 1; print(contador)`, with a sentence asking the reader to run the second cell three times and then restart the runtime.
- **Effort:** small · **Priority:** medium — reinforces a rule the whole course depends on · **Depends on:** E01-02

### E01-04 · Level 4 — could be elevated · cell

- **Location:** encontro_1/enc_1.ipynb § 2. Operadores aritméticos e precedência — "Python pode avaliar **expressões aritméticas**"
- **Finding:** Precedence is presented as PEMDAS with left-to-right evaluation, but two Python-specific exceptions are not mentioned: `**` is right-associative (`2 ** 3 ** 2 == 512`) and binds tighter than a unary minus on its left (`-2 ** 2 == -4`). PEMDAS is also an English-language school mnemonic that Brazilian readers will not recognise.
- **Why it matters:** `-x ** 2` appears naturally in formulas (e.g. the normal density in Encontro 9), and the unary-minus case is a classic source of silent errors.
- **Proposal:** Add one sentence and a two-line cell with `-2 ** 2` and `(-2) ** 2`; replace the PEMDAS sentence with the Brazilian school order (parênteses; potências; multiplicação e divisão; adição e subtração) or drop it.
- **Effort:** small · **Priority:** low — refinement · **Depends on:** —

### E01-05 · Level 4 — could be elevated · cell

- **Location:** encontro_1/enc_1.ipynb § 2 — cell `print("10 / 3 =", 10 / 3)`
- **Finding:** The output shows `3.3333333333333335`; the prose says 'aproximadamente 3.333...' but does not explain the trailing 5 (binary floating point).
- **Why it matters:** Readers notice the 5 and the course later compares floating-point results (means, standard deviations, `np.isclose` in checks). A one-line explanation now prevents confusion later.
- **Proposal:** Add a sentence: floats are stored in binary with finite precision, so `0.1 + 0.2 == 0.3` is False; compare floats with a tolerance (forward reference to `math.isclose`).
- **Effort:** small · **Priority:** medium — prevents a recurring misconception · **Depends on:** —

### E01-06 · Level 4 — could be elevated · course

- **Location:** encontro_1/enc_1.ipynb § 4.2 — callout 'Descobrir, consultar e experimentar' (link to str documentation); encontro_3/enc_3.ipynb § Consultando uma solução da comunidade (link to `str.translate()`)
- **Finding:** The link is pinned to docs.python.org/3.14, while Colab runs whatever Python version Google provides (not necessarily 3.14); the `help()` outputs saved in the notebook also come from 3.14.
- **Why it matters:** Minor mismatch between documentation and the reader's runtime; method signatures shown by `help()` differ slightly between versions.
- **Proposal:** Link to https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str (version-neutral).
- **Effort:** small · **Priority:** low — cosmetic · **Depends on:** —

### E01-07 · Level 5 — missing or misplaced · meeting

- **Location:** encontro_1/homework/enc_1_homework.ipynb Bloco B — "Aplique `type()` a 5 valores diferentes (incluindo `None`, um float, um bool)"
- **Finding:** `None` is required by the exercise but is never introduced in Encontro 1 (the type table lists `str`, `int`, `float`, `bool`).
- **Why it matters:** An exercise should practise what was taught; `None` also matters later (missing values, `.get()` default, `NaN` vs `None` in pandas).
- **Proposal:** Add a row `None | NoneType | ausência de valor` to the type table in § 4 with one sentence, or drop `None` from the exercise.
- **Effort:** small · **Priority:** medium — exercise/lesson mismatch · **Depends on:** —

### E01-08 · Level 5 — missing or misplaced · meeting

- **Location:** encontro_1/homework/enc_1_homework.ipynb (whole)
- **Finding:** The homework practises arithmetic, types and strings but not Markdown (half of the lesson), operator precedence, `dir()`/`help()`, or the logical operators `and`/`or`/`not`, which Encontro 2 immediately builds on with De Morgan's laws.
- **Why it matters:** The homework arc should rehearse what the next meeting assumes; Encontro 2 opens by 'retaking' logical operators that were never practised.
- **Proposal:** Add a Bloco D: (1) a Markdown cell with a heading, a list, a quote and an inline formula; (2) predict-then-run `2 + 3 * 4 ** 2`; (3) one combined boolean expression with `and`/`or`/`not` on `in` tests.
- **Effort:** medium · **Priority:** medium — strengthens the homework arc · **Depends on:** E01-01

### E01-09 · Level 4 — could be elevated · cell

- **Location:** encontro_1/homework/enc_1_homework.ipynb Bloco A — "Machado publicou um livro em 1881 e outro em 1899."
- **Finding:** The item mentions two books but then speaks of 'o primeiro e o último livro' and '2 intervalos', which implies a third book (Quincas Borba, 1891). The requested 'valor de cada intervalo' (9.0) is a hypothetical equal split, not the real gaps (10 and 8).
- **Why it matters:** Ambiguous wording makes a simple arithmetic exercise confusing and invites a wrong historical reading.
- **Proposal:** Name the three novels (1881, 1891, 1899) and ask for the total span, the mean interval (`/`), and the two actual intervals.
- **Effort:** small · **Priority:** low — clarity · **Depends on:** —

### E01-10 · Level 4 — could be elevated · cell · *Level 3 idea beyond the local limit*

- **Location:** encontro_1/homework/enc_1_respostas_hw.ipynb Bloco A — cell "# Páginas por dia + sobra no último dia"
- **Finding:** The key answers 'quantos dias usa ao todo' with `(total + por_dia - 1) // por_dia`, a ceiling-division idiom that the lesson never shows; with only `//` and `%` taught, `dias_completos + 1` (justified by the non-zero remainder) is what a student can derive.
- **Why it matters:** Answer keys should be reachable from the lesson; an unexplained trick reads as magic.
- **Proposal:** Show the derivable answer first (`dias_completos + 1`, since `paginas_ultimo_dia > 0`), then present the idiom as an aside. (A one-line explanatory comment was added in this review; the restructuring is left here.)
- **Effort:** small · **Priority:** low — refinement · **Depends on:** —

## Encontro 2 — Fundamentos de Python

Scope: `encontro_2/enc_2.ipynb`, homework and answer key.

### E02-01 · Level 5 — missing or misplaced · section

- **Location:** encontro_2/enc_2.ipynb 'Retomada do Encontro 1' — § Leis de De Morgan and #### Operadores de comparação
- **Finding:** Two new topics are introduced inside the unnumbered recap: De Morgan's laws and the comparison operators (`==`, `!=`, `<`, `>`, `<=`, `>=`). Comparison operators were not covered in Encontro 1, yet they sit as a level-4 heading under 'Leis de De Morgan', and the first comparison example (`materia == "História"`) appears before the operators are explained in context.
- **Why it matters:** A recap should recap; new syntax hidden under a recap heading is easy to skip, and comparisons are used in every later meeting (filters, boolean masks).
- **Proposal:** Promote 'Operadores de comparação' to a numbered section (e.g. § 1 'Comparações e valores booleanos') placed before De Morgan, and keep the recap to the bullet list and the first cell.
- **Effort:** medium · **Priority:** medium — structure of a foundational meeting · **Depends on:** —

### E02-02 · Level 4 — could be elevated · cell

- **Location:** encontro_2/enc_2.ipynb — cell "nacionalidade_valida = ("
- **Finding:** The De Morgan demonstration evaluates both sides only for the case where both are False ('Brasileiro'). Equivalence is a claim about all cases; a second nationality (e.g. 'Chilena') would show both sides turning True together.
- **Why it matters:** One case cannot illustrate an equivalence; showing the True case makes the law observable.
- **Proposal:** Wrap the two prints in a `for nacionalidade in ["Brasileiro", "Chilena"]:` loop once loops are introduced, or add a second pair of prints with another value.
- **Effort:** small · **Priority:** low — refinement · **Depends on:** E02-01

### E02-03 · Level 5 — missing or misplaced · section

- **Location:** encontro_2/enc_2.ipynb § 1.1 Tokenização (cell `tokens = sample_text.split()`) through § 2. Listas heterogêneas e aninhadas
- **Finding:** Lists are used from § 1.1 onwards (`split()` returns one; § 1.2 says 'Strings e listas são sequências ordenadas') but the list type itself is never introduced: no literal syntax `[a, b]`, no `type(tokens)`, no statement that lists are mutable (unlike strings, whose immutability Encontro 1 stressed). § 2 starts directly with heterogeneous and nested lists, and `.append()` is first mentioned in passing in § 4.
- **Why it matters:** For a course that assumes zero Python, the central data structure of Encontros 2–4 deserves an explicit introduction; mutability in particular is the contrast that makes `.append()` (in place) vs `.lower()` (returns new) intelligible.
- **Proposal:** Add a short § 1.3 'Listas' after tokenization: literal syntax, `type(tokens)`, `len`, indexing reuse, `.append()` modifying in place, and one sentence contrasting with string immutability from Encontro 1.
- **Effort:** medium · **Priority:** high — prerequisite for the next three meetings · **Depends on:** —

### E02-04 · Level 5 — missing or misplaced · meeting

- **Location:** encontro_2/enc_2.ipynb — cells `statement = (`, `sample_text = (` and `texto = (\n"""`
- **Finding:** Three syntactic devices appear without explanation: implicit concatenation of adjacent string literals inside parentheses, triple-quoted multi-line strings (here wrapped in redundant parentheses), and line continuation inside parentheses for long boolean expressions.
- **Why it matters:** A beginner copying these cells cannot tell which parentheses are necessary; the redundant parentheses around the triple-quoted string add noise.
- **Proposal:** Add one sentence where `sample_text` is first defined explaining that adjacent literals inside parentheses are joined, and one where `texto` is defined introducing triple quotes; drop the redundant parentheses around the triple-quoted string.
- **Effort:** small · **Priority:** low — readability · **Depends on:** —

### E02-05 · Level 5 — missing or misplaced · section

- **Location:** encontro_2/enc_2.ipynb § 5. Funções embutidas — "Algumas funções úteis para os exemplos deste curso são:"
- **Finding:** The table lists `abs`, `round`, `min`, `max`, `sorted`, `all`, `any`, but only `len` and `sum` are used afterwards in the lesson. `round` is described as 'arredonda x para n casas decimais' without noting round-half-to-even (`round(2.5) == 2`) and binary representation (`round(2.675, 2) == 2.67`).
- **Why it matters:** Functions listed but never exercised are not learned; the homework then asks students to 'remember' them. `round` behaviour surprises students who compare results by hand.
- **Proposal:** Add one short cell applying `min`, `max`, `sorted`, `round(media, 1)` and `any(len(t) > 10 for t in tokens)`-free equivalents (e.g. `max(len(t) ...)` via a loop) to the `valores` list, and a footnote on `round(2.5)`.
- **Effort:** small · **Priority:** medium — tables without practice · **Depends on:** —

### E02-06 · Level 5 — missing or misplaced · section

- **Location:** encontro_2/enc_2.ipynb § 6. Dicionários
- **Finding:** The section covers creation, `in`, access by key and `.get()`, but never shows inserting or updating a key (`frequencias[tag] = 1`, `frequencias[tag] += 1`). The Encontro 2 homework (Bloco C) asks students to build a frequency dictionary with `frequencias[token] = frequencias.get(token, 0) + 1`, and Encontro 3 builds on it.
- **Why it matters:** The homework requires an operation the lesson did not teach; counting by hand with a dictionary is the course's flagship 'mechanism before abstraction'.
- **Proposal:** Add § 6.4 'Inserir e atualizar valores' with assignment by key and the `.get(chave, 0) + 1` update pattern on a three-token example, ending the meeting with the counting loop that the homework then applies.
- **Effort:** small · **Priority:** high — homework depends on it · **Depends on:** —

### E02-07 · Level 4 — could be elevated · cell

- **Location:** encontro_2/homework/enc_2_respostas_hw.ipynb Bloco B — cells 'OPÇÃO 1' and 'OPÇÃO 2'
- **Finding:** Deleting `’` (instead of replacing it with a space) produces `luniversalisme` and merges `scientist’s` with the plural `Scientists` into `scientists` (count 2). The key does not comment on these artefacts.
- **Why it matters:** This is exactly the kind of preprocessing decision the course wants students to notice (token definitions shape counts); the key has a ready-made example.
- **Proposal:** Add a short note after Bloco C: list the affected tokens and contrast `replace("’", "")` with `replace("’", " ")`.
- **Effort:** small · **Priority:** low — enrichment · **Depends on:** —

### E02-08 · Level 4 — could be elevated · meeting

- **Location:** encontro_2/homework/enc_2_homework.ipynb and enc_2_respostas_hw.ipynb — titles
- **Finding:** Titles disagree with each other and with the lesson: 'Encontro 2: Estrutura de Dados' (homework), 'Homework Encontro 2 (Respostas)' (key), 'Encontro 2: Fundamentos de Python' (lesson).
- **Why it matters:** Inconsistent naming makes the homework arc harder to navigate; see course item C-05.
- **Proposal:** Use 'Encontro 2: Fundamentos de Python — Tarefa' and '… — Gabarito'.
- **Effort:** small · **Priority:** low — consistency · **Depends on:** C-05

## Encontro 3 — Funções e métricas lexicais

Scope: `encontro_3/enc_3.ipynb`, homework and answer key.

### E03-01 · Level 4 — could be elevated · section · *Level 3 idea beyond the local limit*

- **Location:** encontro_3/enc_3.ipynb § 1. Pré-processamento e normalização de texto — list item '3. substituição de quebras de linha por espaços' and cell `mertonian_norms = """`
- **Finding:** The normalization recipe lists replacing line breaks with spaces as a step, and the code does `.replace("\n", " ")`, but Encontro 2 § 1.1 already taught that `split()` without arguments treats newlines as separators. Removing that call leaves the 169 tokens unchanged (verified).
- **Why it matters:** Presenting a no-op as a necessary step contradicts the previous lesson and teaches cargo-cult preprocessing, in a meeting whose point is that every preprocessing decision should be justified.
- **Proposal:** Drop step 3 and the `.replace("\n", " ")` call, or keep it and add one sentence: 'Para `split()`, esta etapa é redundante; ela importaria se segmentássemos por `" "`'.
- **Effort:** small · **Priority:** low — consistency between meetings · **Depends on:** —

### E03-02 · Level 5 — missing or misplaced · section

- **Location:** encontro_3/enc_3.ipynb § 2. Testando propriedades de strings — "Neste encontro, utilizaremos quatro deles"
- **Finding:** Four predicates are introduced (`startswith`, `isalpha`, `isdigit`, `isspace`) but none is used again in the lesson; three reappear only in the homework and `startswith` never does.
- **Why it matters:** Methods shown only through `help()` and toy calls are not connected to the lesson's text-processing pipeline; the homework then depends on them for its central cleaning loop.
- **Proposal:** Close § 2 with one cell that applies `isalpha` to `tokens_mertonian` (e.g. list the non-alphabetic tokens such as `ego…`), linking the predicates to the warning about Unicode punctuation in § 1.
- **Effort:** small · **Priority:** medium — connects §2 to the rest of the lesson and to the homework · **Depends on:** —

### E03-03 · Level 5 — missing or misplaced · meeting

- **Location:** encontro_3/enc_3.ipynb § Iteração sobre tipos e frequências com `.items()`; enc_3_homework.ipynb § 3 'Retorna uma tupla' and § 6 'unpacking'
- **Finding:** Tuples are never introduced, yet `.items()` yields them, `for tipo, frequencia in ...` unpacks them, and the homework asks students to return a tuple and unpack it. The lesson writes `(tipo, frequência)` without naming the type.
- **Why it matters:** Returning several values from a function is new syntax for a zero-Python reader, and tuples come back in Encontros 4–8 (`.shape`, `zip`, `subplots`).
- **Proposal:** In the `.items()` subsection add two sentences and a cell: `par = ("the", 14)`, `type(par)`, `tipo, frequencia = par`; mention immutability in contrast with lists.
- **Effort:** small · **Priority:** medium — needed by the homework · **Depends on:** E02-03

### E03-04 · Level 4 — could be elevated · cell

- **Location:** encontro_3/enc_3.ipynb § 5.1 Uma função para a média — cell `def calcular_média(valores: list[float]) -> float:`
- **Finding:** The first function a beginner sees already carries type annotations (`list[float]`, `-> float`), so `def`, parameters, `return` and annotation syntax arrive in the same line. `calcular_mediana` is also annotated `-> float` but returns an `int` for odd-length integer lists (output 'Mediana, n ímpar: 3').
- **Why it matters:** Cognitive load at the first contact with functions; the annotation/return mismatch is visible in the output the lesson prints.
- **Proposal:** Define `calcular_média(valores)` without annotations first, call it, then show the annotated version in § 5.1's second paragraph. Mention that the annotation documents intent and that the odd case returns the element itself.
- **Effort:** small · **Priority:** low — pedagogy · **Depends on:** —

### E03-05 · Level 5 — missing or misplaced · cell

- **Location:** encontro_3/enc_3.ipynb § Verificação com exemplos simples — cell `média_exemplo = calcular_média(`
- **Finding:** Calls use keyword arguments (`valores=[2, 4, 6]`, `tokens=[...]`), a syntax the lesson does not explain; § 5 explains parameter vs argument only for positional calls.
- **Why it matters:** Students will not know whether `valores=` is an assignment, a requirement, or optional style.
- **Proposal:** Add one sentence in § 5: 'Também podemos nomear o parâmetro na chamada, `calcular_média(valores=[2, 4, 6])`, o que torna explícita a correspondência'.
- **Effort:** small · **Priority:** low — small gap · **Depends on:** —

### E03-06 · Level 4 — could be elevated · cell

- **Location:** encontro_3/enc_3.ipynb — cell `média_comprimentos = calcular_média(`
- **Finding:** The cell prints mean 5.53 and median 4.0 for token lengths, right after § 4.3 explained that the mean is more sensitive to extreme values, but the gap is left uninterpreted.
- **Why it matters:** This is the first real-data case where mean and median differ noticeably. Encontro 5 (§ 3) deliberately refuses to infer shape from that comparison alone, so the remark here should point forward rather than state a rule.
- **Proposal:** Add two sentences after the cell: the gap suggests that a minority of long tokens pulls the mean up; Encontro 5 will check this kind of claim with a histogram instead of deducing the shape from two numbers.
- **Effort:** small · **Priority:** medium — bridges to Encontro 5 · **Depends on:** —

### E03-07 · Level 5 — missing or misplaced · meeting

- **Location:** encontro_3/homework/enc_3_homework.ipynb and enc_3_respostas_hw.ipynb — 'O que construiremos: 3. Uma análise comparativa entre obras.'
- **Finding:** The homework promises a comparative analysis between works, but neither the template nor the key contains one; the key analyses only `leonardo_da_vinci.txt`.
- **Why it matters:** The comparison is where the lesson's TTR warning (dependence on text length) would bite: the five books range from ~58k to ~930k tokens. Without it, the homework never practises the lesson's main caveat.
- **Proposal:** Add a § 7: run the pipeline over the five files in a loop, tabulate tokens, types, TTR and hapax ratio, then compare TTR on equal-length prefixes (e.g. first 50,000 tokens) and discuss the change.
- **Effort:** medium · **Priority:** high — the missing step is the one that exercises the lesson's main caveat · **Depends on:** E03-08

### E03-08 · Level 4 — could be elevated · meeting

- **Location:** encontro_3/homework/enc_3_respostas_hw.ipynb § 3 'Função 1: processar_livro()' — criteria 'não começa com dígito' and 'é alfabético'
- **Finding:** The cleaning loop (§ 2) already replaces every character that is neither alphabetic nor whitespace with a space, so after `split()` every token is alphabetic and none starts with a digit: two of the 'três condições' can never fail. `isalpha()` also implies 'não começa com dígito'.
- **Why it matters:** Students are asked to implement filters whose effect they cannot observe; the redundancy hides the real lesson (that the cleaning step already decided what counts as a word).
- **Proposal:** Keep only `len(token) > 1`, or move the alphabetic/digit filters before a cleaning step that preserves digits, and ask students to count how many tokens each filter removes.
- **Effort:** small · **Priority:** medium — exercise design · **Depends on:** —

### E03-09 · Level 4 — could be elevated · meeting · *Level 3 idea beyond the local limit*

- **Location:** encontro_3/homework/enc_3_respostas_hw.ipynb § 5 'Função 2: calcular_metricas()' and § 6 — key `"tokens_unicos"`
- **Finding:** The metric dictionary calls the number of types `tokens_unicos`, while the lesson (§ 3) insists on the token/type distinction and the printed label says 'Tipos distintos'.
- **Why it matters:** Terminology drift on the exact distinction the meeting teaches.
- **Proposal:** Rename the key and variable to `tipos` (or `n_tipos`) in the template and key (cells in § 5, § 6 and 'Entendendo o output').
- **Effort:** small · **Priority:** medium — terminology at the core of the meeting · **Depends on:** —

### E03-10 · Level 4 — could be elevated · cell

- **Location:** encontro_3/homework/enc_3_homework.ipynb — cell `from pathlib import Path` (function `carregar_livro`)
- **Finding:** `carregar_livro` downloads each book with `urlretrieve` into the current directory before reading it, leaving a copy of every file it loads; the Leonardo text also begins with a BOM (`\ufeff`) because it is read as `utf-8` rather than `utf-8-sig`.
- **Why it matters:** Side effects in a helper the student is told not to worry about; running the key locally from the repository writes the book into `encontro_3/homework/` (observed during this review).
- **Proposal:** Read the text directly: `urlopen(url).read().decode('utf-8-sig')`, or read the local `../data/` copy when it exists.
- **Effort:** small · **Priority:** low — hygiene · **Depends on:** —

### E03-11 · Level 4 — could be elevated · meeting

- **Location:** encontro_3/homework/enc_3_homework.ipynb — '## Livros disponíveis'
- **Finding:** The list marks only Crime and Punishment as an English translation; the Leonardo notebooks are also an English translation (from Italian, by J. P. Richter) and Shakespeare is English, so three of five texts are in English and two in Portuguese.
- **Why it matters:** Cross-book comparisons of TTR or hapax ratio mix languages with different morphology; the key itself warns that the hapax ratio depends on 'língua e sua morfologia'.
- **Proposal:** Add the language of each text to the list and a sentence warning that comparisons should be made within a language.
- **Effort:** small · **Priority:** low — context for E03-07 · **Depends on:** E03-07

## Encontro 4 — NumPy e pandas

Scope: `encontro_4/enc_4.ipynb`, homework, answer key and `data/`.

### E04-01 · Level 5 — missing or misplaced · meeting

- **Location:** encontro_4/enc_4.ipynb (whole) and enc_4_homework.ipynb § 2 'Execute a célula abaixo para carregar o arquivo .csv'
- **Finding:** The lesson works only with a four-row invented table built from dictionaries; reading a real file with `pd.read_csv` never appears in the lesson. The homework hands students a ready-made `read_csv` cell for Gapminder, and Encontro 5 onwards loads every dataset from CSV (with `dtype=`, local path fallbacks and URLs).
- **Why it matters:** Loading a file, checking its shape and dtypes and deciding what a row is form the first step of every later analysis; it is taught nowhere.
- **Proposal:** Add a short § 14 'Lendo uma tabela de arquivo' using `encontro_4/data/gapminderDataFiveYear.csv`: `pd.read_csv`, `shape`, `info()`, `head()`, and the question 'o que uma linha representa?' (país × ano). The homework can then start from that cell.
- **Effort:** medium · **Priority:** high — first real dataset, used by every later meeting · **Depends on:** —

### E04-02 · Level 5 — missing or misplaced · cell

- **Location:** encontro_4/enc_4.ipynb § 7. Estrutura e inspeção do DataFrame — cell `obras_df.describe()` and the paragraph after it
- **Finding:** `describe()` shows `std` and the quartiles (`25%`, `75%`), and the prose names them, but neither the standard deviation nor quartiles have been defined yet (SD arrives in the Datasaurus interlude and Encontro 5; quartiles are never formally defined — see E06-01).
- **Why it matters:** Readers meet numbers they cannot interpret; a forward reference sets expectations.
- **Proposal:** Add one sentence: '`std` e os quartis serão definidos nos Encontros 5 e 6; por ora, observe apenas a estrutura da saída'.
- **Effort:** small · **Priority:** low — forward reference · **Depends on:** E06-01

### E04-03 · Level 5 — missing or misplaced · meeting

- **Location:** encontro_4/homework/enc_4_homework.ipynb exercício 10 — 'apresente a mesma contagem em proporção (frequência relativa)'
- **Finding:** Relative frequency and `value_counts(normalize=True)` are required but the lesson defines only absolute frequency (§ 12) and never shows `normalize`.
- **Why it matters:** Exercise/lesson mismatch; relative frequency is also the basis of the ECDF (Encontro 5) and of proportions in Encontros 10–11.
- **Proposal:** Add a two-line subsection to § 12 defining relative frequency (count / n) and showing `value_counts(normalize=True)` on `classe_tamanho`.
- **Effort:** small · **Priority:** medium — needed by the homework and later meetings · **Depends on:** —

### E04-04 · Level 4 — could be elevated · meeting

- **Location:** encontro_4/homework/enc_4_respostas_hw.ipynb exercícios 8, 9 e 11
- **Finding:** The key computes mean/median of `lifeExp` and the mean by continent over all 1,704 country-years, and counts 'observações' per continent (Africa 624 = 52 países × 12 anos), without any interpretation. The lesson's central callout ('O que uma linha representa?') and DATASETS.md both stress that pooled years repeat the same countries and that these means are unweighted by population.
- **Why it matters:** The homework is where students should practise the lesson's main habit; the key models the opposite (summaries without a unit of observation).
- **Proposal:** Add a question 'O que uma linha representa?' after exercise 3; in the key, interpret 624 as 52 países × 12 anos and add one sentence to exercise 11 noting that the mean pools years and gives each country-year equal weight.
- **Effort:** small · **Priority:** medium — reinforces the lesson's core habit · **Depends on:** —

### E04-05 · Level 4 — could be elevated · cell · *Level 3 idea beyond the local limit*

- **Location:** encontro_4/enc_4.ipynb § 2 — cells 'A mesma expressão pode ter comportamentos diferentes' and 'Compare as duas multiplicações'
- **Finding:** Two consecutive Markdown cells explain the same contrast (list `* 2` repeats, array `* 2` multiplies) almost verbatim.
- **Why it matters:** Redundancy dilutes the explanation; the first cell could present expectations, the second interpret the output.
- **Proposal:** Keep the prediction in the first cell and use the second only for the explicit loop equivalent. (The duplicated sentence in the second cell was removed in this review.)
- **Effort:** small · **Priority:** low — polish · **Depends on:** —

### E04-06 · Level 4 — could be elevated · cell · *Level 3 idea beyond the local limit*

- **Location:** encontro_4/enc_4.ipynb § 13 — cell `#| echo: false` with `resumo_por_tamanho.style.format(`
- **Finding:** The formatted table is produced by hidden code (`echo: false`), so site readers see a captioned table they cannot reproduce; `.style` is never introduced. The same pattern recurs in the Datasaurus interlude and Encontros 6 and 8.
- **Why it matters:** Readers learn from what they see; hidden presentation code is fine, but they should know it exists and where it is.
- **Proposal:** Use `#| code-fold: true` with a 'Mostrar formatação' summary instead of `echo: false`, consistently across the course.
- **Effort:** small · **Priority:** low — transparency · **Depends on:** —

### E04-07 · Level 5 — missing or misplaced · course

- **Location:** encontro_4/data/goodreads.csv
- **Finding:** The file is kept in the repository but read by no notebook (DATASETS.md says so); its provenance and licence are unresolved.
- **Why it matters:** Unused third-party data with unclear licence adds maintenance and redistribution risk without teaching value.
- **Proposal:** Either remove it (with a DATASETS.md note) or use it in a homework where its `publisher_family` column serves a grouping exercise once its source is documented.
- **Effort:** small · **Priority:** low — housekeeping · **Depends on:** —

## Interlúdio — Datasaurus Dozen

Scope: `encontro_5/datasaurus.ipynb`.

### DS-01 · Level 5 — missing or misplaced · meeting

- **Location:** encontro_5/datasaurus.ipynb § 2.3 Variância, § 2.4 Desvio-padrão and § 3 Cohen's d
- **Finding:** The interlude sits between Encontros 4 and 5 and uses sample variance, standard deviation, pooled SD and Cohen's d, each with a one-paragraph definition, before Encontro 5 introduces dispersion properly (§ 3.1 'Desvio-padrão', with the explicit loop). Encontro 5 then presents the SD as new.
- **Why it matters:** The reader meets the same concepts twice in reverse order of depth; the interlude's punchline ('these summaries miss structure') lands better once the summaries are understood.
- **Proposal:** Either move the interlude after Encontro 5 § 3 (and before § 4), or keep it in place and add a sentence to Encontro 5 § 3.1 linking back: 'No Interlúdio, usamos o desvio-padrão sem construí-lo; agora o calculamos passo a passo'.
- **Effort:** small · **Priority:** medium — course sequence · **Depends on:** —

### DS-02 · Level 4 — could be elevated · section

- **Location:** encontro_5/datasaurus.ipynb § 2. Resumos marginais through § 4.1
- **Finding:** The Datasaurus Dozen is famous for sharing means, SDs and the Pearson correlation; the interlude deliberately limits itself to marginal summaries, but never mentions that a joint summary (r ≈ −0.06 in all sets) also fails. Encontro 8 introduces correlation without returning to the Datasaurus.
- **Why it matters:** The strongest version of the lesson is that even a bivariate summary misses the structure; that sets up Encontro 8's warning that correlation measures one specific form of association.
- **Proposal:** Add a forward note in § 4.1 and, in Encontro 8 § 1, a short callback computing `r` for dino and star.
- **Effort:** small · **Priority:** medium — strengthens two meetings · **Depends on:** —

### DS-03 · Level 4 — could be elevated · section

- **Location:** encontro_5/datasaurus.ipynb § 6. Comparações em linguística de corpus
- **Finding:** The section is reference-dense (Gries 2008/2024, Brezina, Winter, DP formula in a details block) but has no computation; DP is defined and never calculated.
- **Why it matters:** Encontro 12 returns to dispersion with DP; a tiny worked example here (three corpus parts) would make the formula concrete and connect the two meetings.
- **Proposal:** Inside the details block, compute DP for a toy item over three parts with a four-line pandas cell, and link forward to Encontro 12.
- **Effort:** small · **Priority:** low — enrichment · **Depends on:** —

## Encontro 5 — Estatística descritiva e visualização

Scope: `encontro_5/enc_5.ipynb`.

### E05-01 · Level 5 — missing or misplaced · meeting

- **Location:** encontro_5/enc_5.ipynb § 3.1 Desvio-padrão — callout 'Convenção do denominador'
- **Finding:** The callout promises that 'a justificativa inferencial dessa convenção será retomada mais adiante', but no later meeting explains why the sample variance divides by n−1; Encontros 9–11 use `ddof=1` without justification.
- **Why it matters:** An unfulfilled promise on a point students always ask about; the course has the tools (simulation in Encontro 9) to show it in a few lines.
- **Proposal:** In Encontro 9 or 10, add a short simulation: draw many samples of size 5 from N(0, 1), average the variance computed with n and with n−1, and compare with σ² = 1. Update the callout to point to that section.
- **Effort:** small · **Priority:** high — explicit promise not kept · **Depends on:** —

### E05-02 · Level 5 — missing or misplaced · cell

- **Location:** encontro_5/enc_5.ipynb § 1 — cell `arxiv_df = arxiv_df.astype(`
- **Finding:** The cell converts several columns to `category`, `string` and `bool` with no explanation; the preceding prose discusses interpretation of numeric columns, not dtype conversion. Two conversions are no-ops (`has_doi`, `has_journal_ref` are already `bool`).
- **Why it matters:** `category` dtype affects later behaviour (groupby observed categories, sorting); readers should know why it is used.
- **Proposal:** Add two sentences before the cell: categorical columns become `category` (finite set of labels, less memory, explicit categories); free text becomes `string`. Drop the no-op bool entries.
- **Effort:** small · **Priority:** low — explanation · **Depends on:** —

### E05-03 · Level 5 — missing or misplaced · course

- **Location:** encontro_5/enc_5.ipynb § 2 'Trata-se de uma variável quantitativa discreta'; encontro_4/enc_4.ipynb § 3 '`area` é uma variável categórica'
- **Finding:** Variable types are introduced piecemeal (categórica in Encontro 4, quantitativa discreta in Encontro 5, contínua in Encontro 6/9) without a single typology (nominal, ordinal, discrete, continuous) that the course can refer back to.
- **Why it matters:** Choice of summary and plot depends on variable type, a point the course makes repeatedly; a reference table avoids re-explaining.
- **Proposal:** Add a short typology table at the start of Encontro 5 § 2 with one arXiv column per type (top_level: nominal; decade: ordinal; n_categories: discreta; abstract_n_words treated as quase contínua).
- **Effort:** small · **Priority:** medium — conceptual backbone · **Depends on:** —

### E05-04 · Level 4 — could be elevated · section · *Level 3 idea beyond the local limit*

- **Location:** encontro_5/enc_5.ipynb § Sensibilidade à escolha dos intervalos (three histograms with 15, 12 and 8 bins)
- **Finding:** The three panels use pandas' default style while the surrounding figures use seaborn with despine and grid; titles mix '-' and '—'. The 8-bin panel's bars are not centred on the integers, which the prose describes only as 'se aproxima de uma barra para cada valor'.
- **Why it matters:** Visual inconsistency inside a section about representation choices; showing the bin edges would make the point sharper.
- **Proposal:** Draw the three panels with a shared helper and mark bin edges (`edgecolor`) and integer ticks; unify the dash.
- **Effort:** small · **Priority:** low — polish · **Depends on:** —

### E05-05 · Level 4 — could be elevated · meeting

- **Location:** encontro_5/enc_5.ipynb — final paragraph 'O tipo de variável orientou o histograma discreto'
- **Finding:** The closing paragraph works as a synthesis but has no '## Síntese' heading, unlike Encontros 1–4; there is also no homework for Encontros 5 and 6 (see C-03).
- **Why it matters:** Consistent structure helps navigation in the published site's table of contents.
- **Proposal:** Add '## Síntese' before the paragraph.
- **Effort:** small · **Priority:** low — consistency · **Depends on:** C-03

## Encontro 6 — Forma, normalidade e dispersão

Scope: `encontro_6/enc_6.ipynb`.

### E06-01 · Level 5 — missing or misplaced · course

- **Location:** encontro_6/enc_6.ipynb § 2.2 Comparação com uma distribuição normal: gráfico Q–Q; encontro_5/enc_5.ipynb § 2 (`describe()` 'quartis'); encontro_4/enc_4.ipynb § 7
- **Finding:** Quantiles and quartiles are used from Encontro 4 onwards (describe output, 'a metade central dos dados', Q–Q 'quantis teóricos', percentile intervals in Encontro 10) but never defined, and pandas' default linear interpolation (which makes the 25% of `[1, 2, 3, 4]` equal 1.75) is never mentioned.
- **Why it matters:** The Q–Q plot, the ECDF reading and the percentile bootstrap interval all rest on the quantile concept; a reader cannot interpret 'quantis teóricos' without it.
- **Proposal:** Add a short subsection to Encontro 5 § 3 ('Quantis e quartis'): definition via the ECDF, `quantile([0.25, 0.5, 0.75])` on `n_categories`, one sentence on interpolation conventions. Reference it from Encontro 6 § 2.2 and Encontro 10.
- **Effort:** small · **Priority:** high — prerequisite for Q–Q and percentile intervals · **Depends on:** —

### E06-02 · Level 4 — could be elevated · cell

- **Location:** encontro_6/enc_6.ipynb § 1 — cell `def plot_hist_ecdf(`
- **Finding:** The mean and median lines in the histogram are drawn with matplotlib's default colour cycle and differ only by line style; the helper has no docstring, unlike the course's other helpers.
- **Why it matters:** The two reference lines are the point of the annotation; relying on dashed vs solid alone is fragile in print and for colour-blind readers.
- **Proposal:** Give the lines explicit contrasting colours (e.g. black dashed for the mean, darkorange solid for the median) and add a one-line docstring.
- **Effort:** small · **Priority:** low — figure legibility · **Depends on:** —

### E06-03 · Level 4 — could be elevated · section

- **Location:** encontro_6/enc_6.ipynb § 2.3 Comparação com uma referência de Poisson
- **Finding:** The Poisson reference is used to show overdispersion, but the lesson does not say why a Poisson would be a natural first model for word counts (independent events at a constant rate) or name the usual next step (negative binomial / gamma–Poisson mixture) beyond 'modelagem de contagens'.
- **Why it matters:** Without the mechanism, the 13.3× ratio reads as a curiosity rather than evidence that abstracts differ in their underlying rates — the linguistic point.
- **Proposal:** Add two sentences: Poisson assumes one common rate; heterogeneity of rates across articles inflates the variance (mixture), which is what D ≫ 1 signals; mention the negative binomial as the standard model for that situation.
- **Effort:** small · **Priority:** low — conceptual depth · **Depends on:** —

### E06-04 · Level 4 — could be elevated · course

- **Location:** encontro_6/enc_6.ipynb title cell '# Encontro 6: Estatística descritiva e análise de distribuições'; _quarto.yml sidebar '6 - Forma e dispersão'; index.qmd 'Forma, normalidade e dispersão'
- **Finding:** The same meeting carries three different titles across page title, sidebar, home page and README. Similar drift exists for Encontros 7, 8 and 10 (see C-05).
- **Why it matters:** Readers navigating between the home page, sidebar and page heading cannot be sure they are on the same lesson.
- **Proposal:** Choose one title per meeting and use it in the notebook heading, pagetitle, sidebar, index.qmd and README.
- **Effort:** small · **Priority:** low — consistency · **Depends on:** C-05

### E06-05 · Level 5 — missing or misplaced · section

- **Location:** encontro_6/enc_6.ipynb § 3.2 Entropia de Shannon normalizada
- **Finding:** Normalised entropy divides by ln K with K = observed levels, so `decade` (one observed level) gets 0 and two near-equal top-level categories get ~1. The lesson explains this, but never shows how the value changes if a rare category is added or merged, the property that makes normalised entropy hard to compare across classifications.
- **Why it matters:** The callout warns that 'agrupar níveis altera as proporções e o máximo de referência'; one small computed example would make the warning concrete.
- **Proposal:** Add a cell computing the normalised entropy of `primary_category` after merging `cs.DL`, `cs.IR` and `cs.CY` into 'outros', and comment on the change.
- **Effort:** small · **Priority:** low — enrichment · **Depends on:** —

## Encontro 7 — Relações entre variáveis

Scope: `encontro_7/enc_7.ipynb` and homework.

### E07-01 · Level 5 — missing or misplaced · meeting

- **Location:** encontro_7/homework/enc_7_homework.ipynb (whole)
- **Finding:** The homework practises scatter plots and log axes but not the two other pillars of the lesson: investigating an extreme observation at the source (the LongCat section) and computing/reading Pearson's r. There is no answer key for Encontros 7, 8 and 9 (see C-03).
- **Why it matters:** Outlier verification is the lesson's methodological core; students never rehearse it.
- **Proposal:** Add an exercise: find the article with the most words in its title, open its arXiv page, check the count, decide (with justification) whether to keep it; then compute Pearson's r for `title_n_words` × `abstract_n_words` with and without it.
- **Effort:** small · **Priority:** medium — homework arc · **Depends on:** C-03

### E07-02 · Level 4 — could be elevated · section

- **Location:** encontro_7/enc_7.ipynb § Transformação logarítmica and § Escala logarítmica no eixo
- **Finding:** The lesson computes `log10` of a toy array and changes the axis scale, but never states the practical constraint that zero and negative values have no logarithm (`n_authors ≥ 1` here, so the issue is invisible), nor mentions `log1p` or symlog for counts that include zero — which students will meet with word counts in Encontros 3 and 12.
- **Why it matters:** Applying `np.log10` to counts with zeros produces `-inf` silently; this is the most common failure when students reuse the technique.
- **Proposal:** Add one sentence and a two-value demonstration (`np.log10([0, 1])` → `-inf`, `0`), with a pointer to `np.log1p` and to the fact that the choice changes interpretation.
- **Effort:** small · **Priority:** medium — prevents a frequent error · **Depends on:** —

### E07-03 · Level 4 — could be elevated · course

- **Location:** encontro_7/enc_7.ipynb cell order: Colab badge cell precedes the raw front-matter cell (also enc_8.ipynb)
- **Finding:** In Encontros 7 and 8 the raw YAML cell is the second cell, while all other notebooks place it first. Quarto still picks it up (verified on the rendered title), but the convention is inconsistent and fragile.
- **Why it matters:** A future Quarto change or a notebook tool that only reads the first raw cell would silently drop the page title and toc-depth.
- **Proposal:** Move the raw front-matter cell to the top in both notebooks.
- **Effort:** small · **Priority:** low — robustness · **Depends on:** —

## Encontro 8 — Correlação, associação e visualização

Scope: `encontro_8/enc_8.ipynb`, `enc_8-parte2.ipynb` and homework.

### E08-01 · Level 5 — missing or misplaced · section

- **Location:** encontro_8/enc_8.ipynb § Correlação de Pearson — 'Podemos ler a fórmula como uma sequência de operações'
- **Finding:** Pearson's r is explained as four operations (centre, multiply, sum, standardise) but only computed through `stats.pearsonr`. Spearman, by contrast, is built explicitly from ranks. The course's 'mechanism before abstraction' standard (explicit SD loop in Encontro 5, explicit counting in Encontro 3) is not applied to the course's central bivariate statistic.
- **Why it matters:** Students who see r only as a library output cannot reason about why one extreme point moves it (the sensitivity section that follows) or why rank transformation changes it.
- **Proposal:** Before `stats.pearsonr`, add a short NumPy cell implementing the four steps for `title_n_words` × `abstract_n_words` and compare with SciPy (0.156).
- **Effort:** small · **Priority:** high — consistency with the course's pedagogy · **Depends on:** —

### E08-02 · Level 4 — could be elevated · section

- **Location:** encontro_8/enc_8.ipynb § Correlação de Spearman — paragraph 'Isso responde à pergunta sobre `log10(n_authors)` do Encontro 7'
- **Finding:** The prose answers Encontro 7's question 'O coeficiente mudaria se transformássemos uma variável?' only in words. Computed, Pearson for log10(n_authors) × abstract_n_words is 0.118 versus 0.084 on the raw counts, while Spearman stays 0.111 — a concrete confirmation of the table above it.
- **Why it matters:** Showing the number closes the loop opened in Encontro 7 and demonstrates invariance of Spearman under monotone transformation with real data.
- **Proposal:** Add one cell printing Pearson and Spearman for the raw and log-transformed author counts side by side.
- **Effort:** small · **Priority:** medium — closes an explicit question · **Depends on:** —

### E08-03 · Level 4 — could be elevated · course · *Level 3 idea beyond the local limit*

- **Location:** encontro_8/enc_8-parte2.ipynb § Marcações do eixo logarítmico — cells with `ticker.StrMethodFormatter("{x:,.0f}")`; scripts/generate_gapminder_figure.py
- **Finding:** Axis labels use the English thousands separator (`1,000`, `10,000`), which a Brazilian reader parses as a decimal comma (1,000 = one). The prose even presents `1,000` and `2,000` as examples.
- **Why it matters:** A localisation mismatch on the course's flagship figure, which is also the home-page image.
- **Proposal:** Use a formatter that writes `1.000` / `10.000` (e.g. `ticker.FuncFormatter(lambda x, _: f"{x:,.0f}".replace(",", "."))`), or `10 mil`, and update the paragraph explaining `{x:,.0f}`.
- **Effort:** small · **Priority:** medium — audience-facing figure · **Depends on:** —

### E08-04 · Level 4 — could be elevated · section

- **Location:** encontro_8/enc_8-parte2.ipynb § População representada pelo tamanho; index.qmd hero figure alt text; scripts/generate_gapminder_figure.py (`areas = 23 + (1313 - 23) * fraction`)
- **Finding:** Both the lesson figure and the home-page figure map population to marker area affinely between the minimum and maximum population, so areas preserve order but not ratios for smaller countries (Portugal has 35× Iceland's population but 2.3× its area). This review added a qualifying sentence to the lesson; the figure encoding itself and the home-page alt text ('a área dos círculos representa a população') are unchanged.
- **Why it matters:** Area-proportional encoding is the honest default for bubble charts; the current mapping understates differences among small and mid-sized countries.
- **Proposal:** Use `size_norm=(0, pop.max())` with `sizes=(0, 3500)` (area ∝ population) plus a minimum visible size handled explicitly, and add a population size guide; mirror the change in the figure script.
- **Effort:** medium · **Priority:** medium — figure encoding on the home page · **Depends on:** —

### E08-05 · Level 4 — could be elevated · cell · *Level 3 idea beyond the local limit*

- **Location:** encontro_8/enc_8-parte2.ipynb — cell 'fig.suptitle(' with `x=0.786` (and the final figure cell)
- **Finding:** The figure title is aligned with a hand-tuned `x=0.786, ha="right"`, which breaks whenever the figure size, legend or fonts change.
- **Why it matters:** Magic numbers in a lesson about deliberate figure construction model fragile practice.
- **Proposal:** Use `fig.suptitle(..., x=ax.get_position().x0, ha="left")` after `tight_layout`, or `ax.set_title(loc="left")` for the main title.
- **Effort:** small · **Priority:** low — polish · **Depends on:** —

### E08-06 · Level 5 — missing or misplaced · meeting

- **Location:** encontro_8/homework/enc_8_homework.ipynb (whole)
- **Finding:** The homework repeats the lesson's Gapminder 2007 analysis (scatter, Pearson/Spearman, Spearman matrix) almost exactly, so students reproduce rather than transfer; nothing practises the second part's skills (log axes, hue/size encodings, legend control).
- **Why it matters:** Transfer to a new pair of variables or dataset is what shows understanding.
- **Proposal:** Ask for the same analysis on 1952 (or on `pop` × `lifeExp`) and for one encoding decision from part 2, with a short justification.
- **Effort:** small · **Priority:** medium — homework arc · **Depends on:** C-03

## Encontro 9 — Distribuição normal

Scope: `encontro_9/enc_9.ipynb` and homework.

### E09-01 · Level 5 — missing or misplaced · section

- **Location:** encontro_9/enc_9.ipynb § Notação para a área acumulada — 'Software calcula probabilidades normais numericamente'
- **Finding:** The lesson states that differences of cumulative probabilities give interval areas but never computes one: `stats.norm.cdf` and `ppf` never appear in a teaching cell (only in the hidden CHECKS), the shaded P(−1 ≤ X ≤ 1) is never given a value (0.683), and the 68–95–99.7 pattern is not mentioned. The theoretical CDF F(x) is used in § O efeito do desvio-padrão without being introduced.
- **Why it matters:** Encontro 10 part 2 uses `stats.t.ppf` and Encontro 11 interprets tail probabilities; the CDF/quantile functions of a model are the bridge, and the sample ECDF the course built is the natural comparison.
- **Proposal:** After the integral paragraph, add a cell: `stats.norm.cdf(1) - stats.norm.cdf(-1)` (0.683) next to `np.mean(np.abs(gaussian_values) <= 1)` from the simulated sample, and `stats.norm.ppf(0.975)` (1.96); define F(x) next to F̂(x).
- **Effort:** small · **Priority:** high — needed by Encontros 10–11 · **Depends on:** —

### E09-02 · Level 5 — missing or misplaced · course

- **Location:** encontro_9/enc_9.ipynb § História da distribuição normal (de Moivre) and encontro_10/enc_10.ipynb § Cinco mil amostras e a distribuição amostral
- **Finding:** The course never states the central limit theorem or the normal approximation to the binomial, although Encontro 9 tells de Moivre's binomial-approximation story and Encontro 10's histogram of 5,000 simulated proportions is visibly bell-shaped around p with SD √(p(1−p)/n).
- **Why it matters:** This is the conceptual link between 'distribuição normal' and 'amostragem e incerteza', and it explains why the Wald interval 0.622 ± 1.96·0.0243 agrees with the BCa interval [0.574, 0.670].
- **Proposal:** In Encontro 10, after the binomial SE, overlay the normal density N(p, SE²) on the histogram of simulated proportions and name the result (normal approximation / CLT), pointing back to de Moivre in Encontro 9.
- **Effort:** small · **Priority:** high — missing bridge between two meetings · **Depends on:** E09-01

### E09-03 · Level 5 — missing or misplaced · meeting

- **Location:** encontro_9/homework/enc_9_homework.ipynb (whole)
- **Finding:** The introduction promises to 'formular hipóteses sobre essas distribuições' with unknown parameters, but the exercises only ask for describe(), an ECDF and histograms; there is no Q–Q plot, no KDE, and no question about the generating family or parameter estimates (A ≈ N(10, 2), B ≈ N(15, 2), C ≈ N(10, 5), D ≈ N(9.7, 2) from the data).
- **Why it matters:** The parameter/statistic distinction and the Q–Q plot are the lesson's main tools; the homework stops before using them.
- **Proposal:** Add: (1) a Q–Q plot per column; (2) 'que família e que parâmetros você proporia para cada amostra? Justifique com estatísticas e gráficos'; (3) a short answer key revealing the generating parameters if they can be reconstructed (see DATASETS.md, which records that they were not preserved).
- **Effort:** small · **Priority:** medium — homework arc · **Depends on:** C-03

## Encontro 10 — Amostragem, incerteza e bootstrap

Scope: `encontro_10/enc_10.ipynb` and `enc_10-parte2.ipynb`.

### E10-01 · Level 4 — could be elevated · section

- **Location:** encontro_10/enc_10.ipynb § Alternância entre duas construções and § Simplificação para uma resposta binária
- **Finding:** The lesson opens with Peters's real question (is construction associated with givenness?), marginalises it away 'temporariamente', and the course never comes back to it — Encontro 11 tests a difference of proportions on other data.
- **Why it matters:** The 2 × 2 table is a ready-made, linguistically meaningful example for Encontro 11's permutation test of two proportions (VPO rate for given vs new), and returning to it would close the narrative the lesson opens.
- **Proposal:** In Encontro 11 (or as an Encontro 10 homework), compute the VPO proportion by givenness and test the difference by permutation, with the dependence caveat already written in Encontro 10.
- **Effort:** medium · **Priority:** medium — narrative continuity, reuses existing data · **Depends on:** —

### E10-02 · Level 4 — could be elevated · section · *Level 3 idea beyond the local limit*

- **Location:** encontro_10/enc_10.ipynb § Bootstrap — cell `observed_vpo = particle_df["vpo"].tolist()` (explicit Python loop)
- **Finding:** The explicit bootstrap loop calls `rng.choice` once per draw (5,000 × 397 ≈ 2 million calls), which takes tens of seconds; the variable `observed_vpo` is redefined from array to list between cells.
- **Why it matters:** A slow cell in Colab discourages re-running; the redefinition makes the later `stats.bootstrap(data=(observed_vpo,))` depend on cell order.
- **Proposal:** Keep the loop but draw one resample per iteration with `rng.choice(observed_vpo, size=n_observations)` (still explicit) and keep `observed_vpo` as one type throughout.
- **Effort:** small · **Priority:** low — execution time · **Depends on:** —

### E10-03 · Level 5 — missing or misplaced · meeting

- **Location:** encontro_10/ (no homework folder) and encontro_10/enc_10-parte2.ipynb
- **Finding:** Encontros 10 and 11, the two inferential meetings, have no homework, so students never run a bootstrap or choose a resampling unit on their own before the final project.
- **Why it matters:** The resampling-unit decision is the most transferable idea of part 2 and the hardest to learn by reading.
- **Proposal:** Add a homework using `lexdec`: bootstrap the per-word median RT and compare word-level vs trial-level resampling for the proportion of correct answers.
- **Effort:** medium · **Priority:** medium — homework arc · **Depends on:** C-03

### E10-04 · Level 4 — could be elevated · section · *Level 3 idea beyond the local limit*

- **Location:** encontro_10/enc_10-parte2.ipynb — cross-references such as '@fig-lexdec-ensaios' and '@tbl-lexdec-media-mediana'
- **Finding:** Quarto cross-references render as 'Figura 3' on the site but appear as raw '@fig-…' text when the notebook is opened in Colab, which the badge invites readers to do.
- **Why it matters:** Readers in Colab see unexplained tokens in the prose.
- **Proposal:** Pair each reference with a short descriptive phrase ('o histograma acima', 'a tabela de médias e medianas') so the sentence reads well in both environments.
- **Effort:** small · **Priority:** low — Colab readability · **Depends on:** —

### E10-05 · Level 4 — could be elevated · section

- **Location:** encontro_10/enc_10-parte2.ipynb § 8.6 Alcance dos esquemas de reamostragem (callout 'Duas dimensões de dependência')
- **Finding:** The lesson correctly states that neither the participant nor the item bootstrap represents the crossed design, but stops there; it does not name the standard tools (mixed-effects models with crossed random effects, or the two-way/pigeonhole bootstrap).
- **Why it matters:** Readers who meet this design in their own data need a term to search for.
- **Proposal:** Add one sentence naming mixed-effects models with crossed random effects for participants and items (e.g. Baayen, Davidson & Bates 2008) and the two-way bootstrap as further reading.
- **Effort:** small · **Priority:** low — pointer · **Depends on:** —

## Encontro 11 — Testes de hipóteses

Scope: `encontro_11/enc_11.ipynb`.

### E11-01 · Level 5 — missing or misplaced · section

- **Location:** encontro_11/enc_11.ipynb § 6.1 O que será permutado?
- **Finding:** The permutation test treats the 4,105 impressions as exchangeable units, but the notebook never states this assumption or asks what was randomised. DATASETS.md notes that the archive does not say whether an impression is a distinct visitor, and Encontro 10 part 2 devoted a section to resampling units.
- **Why it matters:** Exchangeability is the whole justification of the test; if one visitor generated several impressions, the null distribution is too narrow — the very lesson of Encontro 10.
- **Proposal:** Add a paragraph in § 6.1: under random assignment of impressions to headlines, H₀ makes the labels exchangeable; state what the archive does and does not document about the unit of randomisation, linking to DATASETS.md and to Encontro 10 § 8.
- **Effort:** small · **Priority:** high — validity condition of the meeting's main test · **Depends on:** —

### E11-02 · Level 5 — missing or misplaced · section

- **Location:** encontro_11/enc_11.ipynb § 8.2 O valor-p ('retorna duas vezes a menor delas')
- **Finding:** The two-sided p-value depends on a convention. For these data the exact conditional (hypergeometric) test gives 0.085 by doubling the smaller tail (the Monte Carlo result is 0.089), Fisher's exact test, which sums the less likely tables, gives 0.066, and the two-proportion z-test gives 0.063. The decision at α = 0.05 is the same, but readers who check with another tool will see different numbers.
- **Why it matters:** A reader who meets `fisher_exact` or a z-test in the literature, or in Encontro 12's references, will not know why the p-values differ; the comparison also shows that the permutation test approximates an exact test.
- **Proposal:** Add a short 'Comparação com testes clássicos' callout computing `stats.fisher_exact` and the z-test on the 2 × 2 table, explaining the two-sided conventions in one paragraph.
- **Effort:** small · **Priority:** medium — connects to standard practice · **Depends on:** —

### E11-03 · Level 5 — missing or misplaced · meeting · *Level 3 idea beyond the local limit*

- **Location:** encontro_11/enc_11.ipynb — cells 'O próximo passo é dizer ao SciPy **qual estatística**' / 'Agora precisamos informar ao SciPy qual quantidade', cells '### Cliff's delta' / '### 9.2. Uma alternativa não paramétrica: Cliff's delta', cells '### 8.3. Lendo o valor-p' / '### 8.4. Aplicando a regra de decisão', and the two code cells assigning `permutation_p_value`
- **Finding:** Four pairs of near-duplicate cells remain from editing: two paragraphs announcing the statistic, two introductions of Cliff's delta (one unnumbered), two interpretation paragraphs of p ≈ 0.089 around a repeated assignment of `permutation_p_value`. (This review fixed the broken numbering and the stray hypothesis list, but left the redundant cells.)
- **Why it matters:** Redundancy makes the most conceptually dense meeting longer and harder to follow.
- **Proposal:** Merge each pair: keep the numbered Cliff's delta section, keep one interpretation before the decision cell, drop the first `permutation_p_value` assignment.
- **Effort:** small · **Priority:** medium — readability of a dense meeting · **Depends on:** —

### E11-04 · Level 4 — could be elevated · section

- **Location:** encontro_11/enc_11.ipynb § Um experimento com uma moeda justa (cells `coin_flips = []`, `flip = coin_rng.integers(`, `large_sample = coin_rng.integers(`)
- **Finding:** The coin experiment uses an unseeded generator, so the saved outputs (one flip, 0.52 in 100 flips) cannot be reproduced, and no instruction tells the reader to re-run the flip cell repeatedly, which is what the accumulating list is designed for. The paragraph placed under the heading discusses the burden of proof, not the coin.
- **Why it matters:** As published, the 'experiment' shows a single flip and one proportion, which barely illustrates sampling variability; the deliberate design is invisible to site readers.
- **Proposal:** Add an instruction ('execute a célula abaixo várias vezes'), show 10 samples of 100 flips in one cell (as Encontro 10 does with 10 samples), seed the generator for the published run, and move the burden-of-proof paragraph to § 5.2.
- **Effort:** small · **Priority:** medium — makes the demonstration work on the site · **Depends on:** —

### E11-05 · Level 4 — could be elevated · course

- **Location:** encontro_11/enc_11.ipynb cell `def cohens_d(first_group, second_group):` vs encontro_5/datasaurus.ipynb cell `def cohens_d(`
- **Finding:** The course defines Cohen's d twice with different pooled SDs under the same name and symbol s_pooled: weighted by n − 1 in the Datasaurus interlude and an unweighted average of the two variances in Encontro 11. Here the numerical difference is negligible (0.05805 vs 0.05819), but the definitions differ.
- **Why it matters:** Students comparing the two meetings will find two formulas for one named statistic.
- **Proposal:** Reuse the interlude's definition in Encontro 11, or note explicitly that with nearly equal group sizes the two versions coincide.
- **Effort:** small · **Priority:** low — terminology consistency · **Depends on:** —

### E11-06 · Level 5 — missing or misplaced · section

- **Location:** encontro_11/enc_11.ipynb § 6.3 Procedimento para permutação — 'O SciPy realizará as redistribuições para nós'
- **Finding:** The permutation test goes straight to `stats.permutation_test`. Encontro 10 part 2 states 'A implementação manual precederá a função do SciPy' and builds every bootstrap by hand first, but no explicit shuffle loop (`rng.permutation` of the pooled 0/1 vector, split, difference) ever appears in Encontro 11.
- **Why it matters:** The permutation is the meeting's central mechanism; writing it as a five-line loop makes 'redistribuir os resultados entre as condições' concrete and lets readers check SciPy's output.
- **Proposal:** Before the SciPy call, add a cell with an explicit loop of 10,000 permutations using `rng.permutation`, its null distribution and p-value, then show that `stats.permutation_test` reproduces it.
- **Effort:** small · **Priority:** high — consistency with the course's mechanism-first approach · **Depends on:** —

## Encontro 12 — Corpus jornalístico e projeto final

Scope: `encontro_12/enc_12.ipynb` and `final_project/`.

### E12-01 · Level 5 — missing or misplaced · section

- **Location:** encontro_12/enc_12.ipynb § 6.2 Interpretação dos componentes; cell with comment '# 5. Títulos e eixos interpretativos (conferir com a tabela de cargas).'
- **Finding:** The PCA figure labels its axes with linguistic interpretations ('← mais verbos | mais nomes próprios e entidades →'), and the code comment and § 6.2 tell the reader to check them against the loadings and the explained variance, but the notebook never displays `pca.components_` or `explained_variance_ratio_`. No loadings table exists.
- **Why it matters:** The interpretive labels are unverifiable claims on the course's closing figure (also used in the README).
- **Proposal:** Add a cell after the figure printing a loadings table (`pd.DataFrame(pca.components_.T, index=caracteristicas_linguisticas, columns=['CP1', 'CP2'])`) and the explained-variance ratios, and adjust the axis labels to match. In the same pass, change the in-figure guide 'Ponto branco: centro da seção' to match the grey centroid marker and drop the § 6.2 sentence that asks readers to reinterpret it. Requires re-running Encontro 12 in Colab (see report).
- **Effort:** small · **Priority:** high — unsupported claims in a published figure · **Depends on:** —

### E12-02 · Level 5 — missing or misplaced · meeting

- **Location:** encontro_12/enc_12.ipynb § 5.5 (ANOVA F), § 5.7 (Holm), § 6 (PCA), § 3.1 (regex `\b`), § 4 (spaCy NER)
- **Finding:** The final meeting introduces ANOVA's F statistic, family-wise error and Holm's procedure, PCA with standardisation, regular expressions, `query()` with `@`, `*args`, statsmodels and scikit-learn, each in one paragraph. Most of these are not prepared by earlier meetings.
- **Why it matters:** Encontro 12 is described as bringing together procedures developed throughout the course, but many of them first appear here; for a zero-Python audience the jump is steep.
- **Proposal:** Either split Encontro 12 into two parts (lexical dispersion and annotation; multivariate comparison) or move F/Holm to Encontro 11 (as the k-group extension of the permutation test) and present PCA as an optional appendix.
- **Effort:** large · **Priority:** medium — course progression · **Depends on:** C-01

### E12-03 · Level 4 — could be elevated · course

- **Location:** encontro_12/enc_12.ipynb § 3.3 ($O_i$, $E_i$) vs encontro_5/datasaurus.ipynb details 'Deviation of Proportions' ($v_i$, $s_i$)
- **Finding:** DP is defined twice with different notation (v_i/s_i following Gries in the interlude; O_i/E_i in Encontro 12) and different names (DP vs D_P).
- **Why it matters:** Inconsistent notation for the same measure across meetings.
- **Proposal:** Adopt Gries's v_i and s_i in both places, or state in Encontro 12 that O_i and E_i correspond to the interlude's v_i and s_i.
- **Effort:** small · **Priority:** low — notation · **Depends on:** —

### E12-04 · Level 4 — could be elevated · cell · *Level 3 idea beyond the local limit*

- **Location:** encontro_12/enc_12.ipynb § 5.2 — cell `colunas = nlp_df.query(`
- **Finding:** A Series of sentence lengths for the section `colunas` is named `colunas`, the Portuguese word for DataFrame columns, used throughout the course in that sense.
- **Why it matters:** Reading `colunas.mean()` invites the wrong interpretation.
- **Proposal:** Rename to `secao_colunas` / `secao_ilustrissima` (cells in § 5.2 and § 5.3).
- **Effort:** small · **Priority:** low — naming · **Depends on:** —

### E12-05 · Level 5 — missing or misplaced · meeting

- **Location:** encontro_12/final_project/enc_12_final_project.ipynb (whole); encontro_12/enc_12.ipynb (no link)
- **Finding:** The final project is linked from no page (not from Encontro 12, the home page or the README), uses the Brown Corpus (absent from DATASETS.md), and requires methods the course does not teach: statsmodels formula OLS, `anova_lm`, ANOVA assumptions (§ 6.1 'concentre-se nos pressupostos'), t-tests (§ 6.4 question 3) and Tukey HSD (optional).
- **Why it matters:** The capstone is hard to find and asks for unprepared tools; Encontro 12 itself uses a permutation F, so the classical ANOVA table is new.
- **Proposal:** Link the project from the end of Encontro 12 and the home page; add the Brown Corpus to DATASETS.md; either replace § 6.2 with the permutation F of Encontro 12 or add a short worked example of `ols`/`anova_lm` and its assumptions to Encontro 12.
- **Effort:** medium · **Priority:** high — capstone discoverability and fairness · **Depends on:** E12-02

### E12-06 · Level 4 — could be elevated · cell

- **Location:** encontro_12/enc_12.ipynb § 5.4 — cell `alpha = 0.05` (`if resultado_permutacao.pvalue < alpha`) vs encontro_11/enc_11.ipynb (`if permutation_p_value <= alpha`)
- **Finding:** The decision rule is 'p ≤ α' in Encontro 11 and 'p < α' in Encontro 12.
- **Why it matters:** Minor, but the course stresses fixing the decision rule in advance; it should be the same rule.
- **Proposal:** Use the same comparison in both meetings and state it once in Encontro 11 § 8.1.
- **Effort:** small · **Priority:** low — consistency · **Depends on:** —

### E12-07 · Level 4 — could be elevated · cell

- **Location:** encontro_12/enc_12.ipynb § 2.3 Mediana do comprimento por seção — cell `noticias_df.groupby("categoria")["n_palavras"].median()`
- **Finding:** The median table lists sections named `2015` and `2016` (and `bichos` with a median of one segment), which look like scraping or URL-parsing artefacts in the source dataset. The prose mentions only the NaN medians.
- **Why it matters:** The final meeting is the place to show that category labels in scraped data need validation before they become grouping variables.
- **Proposal:** Add two sentences after the table naming these categories as probable collection artefacts, with one line of code counting their records, and note that the seven selected sections are not affected.
- **Effort:** small · **Priority:** low — data-quality example · **Depends on:** —

## Course level

Scope: the course as a whole, the pages and `scripts/`.

### Progression and prerequisites

The course promises, implicitly, a reader with no Python: Encontro 1 explains `print` and `+`. The first four meetings mostly keep that promise, with four concrete gaps that later meetings depend on: lists are used before being introduced (E02-03), dictionary updates are needed by the Encontro 2 homework before Encontro 3 teaches them (E02-06), tuples appear through `.items()` and multiple return values without a name (E03-03), and no lesson reads a CSV file before every later lesson does (E04-01). From Encontro 5 onwards the gap shifts to tooling: matplotlib's Figure/Axes model is used everywhere and never explained (C-02). Encontro 12 and the final project then introduce ANOVA, Holm, PCA, regular expressions, spaCy, scikit-learn and statsmodels in quick succession (E12-02, E12-05). The course should state its prerequisites and close these gaps (C-01).

The statistical progression is sound in its descriptive half: mean and median by hand (Encontros 2–3), dispersion with an explicit loop (Encontro 5), shape and reference distributions (Encontro 6), association (Encontros 7–8). The inferential half has four missing links (C-11): the n−1 justification promised in Encontro 5 (E05-01), model CDFs and quantiles (E09-01), the normal approximation that connects Encontros 9 and 10 (E09-02), and an explicit permutation mechanism before SciPy's function (E11-06). The validity condition of the Encontro 11 test (what was randomised) is not discussed (E11-01).

### Redundancy and placement across meetings

- The Datasaurus interlude teaches variance, SD and Cohen's d before Encontro 5 does (DS-01).
- Cohen's d is defined twice with different pooled SDs (E11-05); DP is defined twice with different notation (E12-03).
- Encontro 10 opens Peters's givenness question and the course never closes it, while Encontro 11 needs exactly such a two-proportion example (E10-01).
- Encontro 11 keeps four pairs of near-duplicate cells (E11-03); Encontro 4 repeats one explanation in adjacent cells (E04-05).
- New topics are hidden inside recaps (comparison operators under 'Retomada do Encontro 1', E02-01).

### Terminology and presentation consistency

Titles drift between notebook, sidebar, home page and README; instructor lines, section numbering and closing sections vary (C-05). Identifiers switch between Portuguese and English and sometimes carry accents (C-06). Prose mixes decimal comma and decimal point (C-07), and the flagship figure uses an English thousands separator (E08-03). The token/type distinction taught in Encontro 3 is blurred by `tokens_unicos` in its own homework (E03-09). Homework alt text and register differ from the lessons (C-04, C-12).

### Datasets

Every dataset used in the lessons is documented in DATASETS.md except the Brown Corpus used by the final project (E12-05). Five files are unused (E04-07, C-10). The Project Gutenberg texts keep their licence boilerplate, which changes the Encontro 3 homework counts. That level 2 finding is in the report (stop-and-report), because fixing it requires changing either the data or the exercise. Encontro 11 reads its CSV from GitHub although a local copy exists, which keeps it out of the automatic execution check (C-08).

### Homework arc

Homework exists for Encontros 1–4 and 7–9, with answer keys only for 1–4; Encontros 5, 6, 10 and 11 have none (C-03). Several exercises practise less than the lesson teaches (E01-08, E07-01, E08-06, E09-03) or require what it does not teach (E01-07, E02-06, E04-03, E12-05). The Encontro 3 homework promises a comparison between books that never comes, although that comparison would exercise the lesson's main caveat (E03-07).

### Course-level entries

#### C-01 · Level 5 — missing or misplaced · course

- **Location:** index.qmd, about.qmd, README.md (course description); encontro_1/enc_1.ipynb (start from zero)
- **Finding:** The course never states its prerequisites. Encontro 1 assumes zero Python (it explains `print` and `+`), but by Encontros 8–12 readers meet, often without introduction: matplotlib's Figure/Axes model (C-02), format specifications such as `:.3f` and `:,` (used from Encontro 3), list comprehensions (used before Encontro 10 explains them), `lambda` (Encontro 3 homework, Encontro 12), regular expressions, `query()` with `@`, `*args`, `!pip`, scikit-learn and statsmodels. Earlier gaps (lists E02-03, dictionary updates E02-06, tuples E03-03, `read_csv` E04-01) compound this.
- **Why it matters:** A standalone course for humanities students needs either an explicit 'what you should already know' statement or a promise kept to the end; at the moment the zero-Python promise of Encontro 1 is broken quietly from Encontro 8 onwards.
- **Proposal:** Add a 'Pré-requisitos e percurso' paragraph to about.qmd and the home page (zero Python; basic secondary-school mathematics), then close the gaps listed in the dependent items, and add a one-page 'Referência rápida de Python' appendix covering the syntax used after Encontro 4.
- **Effort:** large · **Priority:** high — defines who the course is for · **Depends on:** C-02, E02-03, E02-06, E03-03, E04-01, E12-02

#### C-02 · Level 5 — missing or misplaced · course

- **Location:** encontro_5/enc_5.ipynb § Histograma discreto com Seaborn (first `fig, ax = plt.subplots(figsize=(8, 6))`) and all later figure cells
- **Finding:** From Encontro 5 onwards nearly every figure uses `fig, ax = plt.subplots()`, `ax.set(...)`, `sns.despine`, `tight_layout`, and Encontro 8 part 2 relies on the Figure/Axes distinction (`fig.suptitle` vs `ax.set_title`), but the object model is never introduced; Encontro 5 also mixes the pyplot state interface (`plt.title`) with the object interface in adjacent cells.
- **Why it matters:** Students copy the boilerplate without knowing which object they are modifying, which is exactly what breaks when they combine plots.
- **Proposal:** Add a short subsection in Encontro 5 before the first seaborn figure: Figure vs Axes, `plt.subplots`, passing `ax=` to seaborn, and why the course prefers the object interface; use it consistently from there on.
- **Effort:** small · **Priority:** high — used in every later meeting · **Depends on:** —

#### C-03 · Level 5 — missing or misplaced · course

- **Location:** encontro_*/homework/ (all) and encontro_12/final_project/
- **Finding:** Homework exists for Encontros 1–4 and 7–9 only; answer keys exist only for 1–4. Encontros 5, 6, 10 and 11, which carry the core statistical material (dispersion, shape, sampling, bootstrap, tests), have no exercises; the final project has no key or rubric.
- **Why it matters:** The course aims to stand alone; self-learners need practice and a way to check it, particularly in the inferential half.
- **Proposal:** Add homework for Encontros 5–6 and 10–11 (see E07-01, E08-06, E09-03, E10-03), write keys for Encontros 7–9, and add a short rubric or reference solution outline for the final project.
- **Effort:** large · **Priority:** high — practice for the statistical half of the course · **Depends on:** —

#### C-04 · Level 4 — could be elevated · course

- **Location:** homework and answer keys: enc_2_homework 'citamos ... em aula', enc_3_homework 'o que aprendemos hoje', enc_4_respostas_hw 'NO ENTANTO, Não usem', 'pssst', 'Homework' titles; enc_11.ipynb comment 'em sala' (fixed in this review)
- **Finding:** The homework notebooks keep classroom-handout language (references to 'em aula', 'hoje', addressing 'vocês', English 'Homework', jokes in comments) while the lessons were rewritten in a neutral, standalone register.
- **Why it matters:** Inconsistent register signals unfinished material and refers to a classroom the self-learner never attended.
- **Proposal:** One editorial pass over the homework notebooks to match the lessons' register; rename 'Homework' to 'Tarefa' and 'Respostas' to 'Gabarito' consistently.
- **Effort:** medium · **Priority:** medium — standalone quality · **Depends on:** C-05

#### C-05 · Level 4 — could be elevated · course

- **Location:** notebook headings, `pagetitle`, _quarto.yml sidebar, index.qmd and README.md for Encontros 4–8 and 10; '**Instrutor:**' line; section numbering
- **Finding:** Titles drift across the five places that name each meeting (e.g. Encontro 6: 'Estatística descritiva e análise de distribuições' / 'Forma e dispersão' / 'Forma, normalidade e dispersão'). The instructor line is present in Encontros 1, 2, 4, 5–9 and the interlude but absent in 3, 10, 10 parte 2, 11 and 12, and is formatted two ways. Encontros 1–6, 10 parte 2, 11 and 12 number their sections; 7, 8, 8 parte 2, 9 and 10 do not. The closing section is 'Síntese', 'Síntese do encontro', 'Síntese da análise' or missing (Encontro 5).
- **Why it matters:** The course is otherwise carefully edited; these inconsistencies are visible in the sidebar and table of contents.
- **Proposal:** Define a header template (title, instructor line, one-paragraph summary, numbered sections, '## Síntese', activity link) and apply it to every lesson; align sidebar and home-page titles.
- **Effort:** medium · **Priority:** low — polish, visible site-wide · **Depends on:** —

#### C-06 · Level 4 — could be elevated · course

- **Location:** identifiers across notebooks: `calcular_média`, `média_exemplo` (Encontro 3), `média_tokens` (Encontro 4), `média` (Encontro 2 key) vs `sample_variance`, `author_counts` (Encontros 5–11) vs `n_observacoes`, `colunas_numericas` mixed with English names in Encontros 7–9
- **Finding:** Variable names switch between Portuguese (Encontros 1–4, 12), English (5–11) and mixtures within one cell; some identifiers carry accents, while Encontro 1 deliberately uses unaccented `diferenca_entre_anos`.
- **Why it matters:** Readers cannot infer a convention to follow; accented identifiers are legal but awkward to type on many keyboards and in some tools.
- **Proposal:** State a convention in Encontro 1 § 3 (e.g. Portuguese, snake_case, no accents) and apply it progressively; at minimum remove accents from identifiers.
- **Effort:** medium · **Priority:** low — consistency · **Depends on:** —

#### C-07 · Level 4 — could be elevated · course

- **Location:** prose numbers across meetings, e.g. Encontro 5 'aproximadamente `2.18`', '`2_349` dos `3_387`'; Encontro 6 '`172,09`'; Encontro 8 '$r\approx0{,}156$'; Encontro 10 '0,622'
- **Finding:** Prose mixes decimal point and decimal comma, and writes thousands as `3.387`, `3_387` or `3387`, sometimes within one paragraph (Encontro 6 had `0.797` and `0,797` two cells apart; fixed in this review).
- **Why it matters:** In pt-BR, `1.000` and `1,000` mean different things; the course should model one convention for prose and explain the difference from Python output.
- **Proposal:** Adopt pt-BR conventions in prose (decimal comma, point for thousands) and keep code formatting only for values quoted verbatim from output; add one sentence in Encontro 1 on Python's decimal point.
- **Effort:** medium · **Priority:** low — consistency (see E08-03 for figures) · **Depends on:** E08-03

#### C-08 · Level 4 — could be elevated · course

- **Location:** encontro_11/enc_11.ipynb cell `upworthy_df = pd.read_csv(upworthy_url)`; scripts/check_course.py `SAVED_ONLY`; data URLs in Encontros 3–9 (`refs/heads/main`) vs Encontro 10 parte 2 (pinned commits)
- **Finding:** Encontro 11 reads its CSV only from GitHub although the same file is in `encontro_11/data/`; that is why `check_course.py --execute` skips it, even though a fresh run reproduces every non-random output (verified in this review). Data URLs elsewhere point to the moving `main` branch, while Encontro 10 parte 2 pins commits.
- **Why it matters:** A local-path fallback, as in Encontros 5–10, would bring Encontro 11 under the automatic execution check; pinned URLs protect published outputs from silent data changes.
- **Proposal:** Give Encontro 11 the same local-first loading pattern and remove it from `SAVED_ONLY`; pin all data URLs to a release tag.
- **Effort:** small · **Priority:** high — brings a published notebook under the execution check · **Depends on:** —

#### C-09 · Level 4 — could be elevated · course

- **Location:** scripts/check_course.py; scripts/requirements.txt; encontro_12/enc_12.ipynb
- **Finding:** The checker executes only the rendered lessons: homework and answer keys are never run (this review found stale execution counts in three keys and a key that writes downloaded books into its folder). Encontro 12 depends on packages absent from `requirements.txt` (pyarrow, spaCy and its Portuguese model, scikit-learn, statsmodels), so it cannot be re-executed in the pinned environment, and its outputs come from Colab with pandas 2.
- **Why it matters:** Two kinds of saved-output error in this review (Encontro 12's stale Holm column and the Encontro 3 key's mixed Python versions) would have been caught by execution.
- **Proposal:** Add a `--homework` option that executes the answer keys in a temporary directory, and a `requirements-enc12.txt` (pinned) so Encontro 12 can be re-executed locally.
- **Effort:** medium · **Priority:** medium — reproducibility · **Depends on:** —

#### C-10 · Level 5 — missing or misplaced · course

- **Location:** DATASETS.md; encontro_5/data/arxiv_subset.csv and the three aggregated arXiv tables; encontro_4/data/goodreads.csv; Brown Corpus (final project)
- **Finding:** Four arXiv tables and `goodreads.csv` are unused; the Brown Corpus used by the final project is not documented; the Project Gutenberg texts keep licence boilerplate that changes the homework's counts (see report, stop-and-report item).
- **Why it matters:** Data documentation is one of the course's stated standards; unused files with unresolved provenance add risk without value.
- **Proposal:** Remove or justify unused files, document the Brown Corpus (NLTK distribution, licence), and record how Gutenberg texts were trimmed once the boilerplate decision is made.
- **Effort:** small · **Priority:** medium — data documentation · **Depends on:** E04-07, E12-05

#### C-11 · Level 5 — missing or misplaced · course

- **Location:** inference arc: Encontro 5 callout 'Convenção do denominador'; Encontro 9; Encontro 10; Encontro 11; Encontro 12 § 5.7
- **Finding:** Seen as an arc, the inferential half has four structural gaps: the n−1 justification promised in Encontro 5 never arrives (E05-01), the model CDF and quantile functions are never used (E09-01), the normal approximation/CLT links Encontros 9 and 10 only implicitly (E09-02), and multiple comparisons appear for the first time in the final meeting (E12-02). There is no regression at all, although the final project's ANOVA is fitted as an OLS model.
- **Why it matters:** Each gap is small; together they leave the reader without the standard vocabulary (sampling distribution → normal approximation → test → multiplicity) used in the literature they will read.
- **Proposal:** Treat these items as one revision of Encontros 9–11, and decide explicitly whether regression is in or out of scope (and say so in about.qmd).
- **Effort:** large · **Priority:** high — coherence of the inferential half · **Depends on:** E05-01, E09-01, E09-02, E12-02

#### C-12 · Level 4 — could be elevated · course

- **Location:** homework notebooks — Colab badge `alt="Open In Colab"`
- **Finding:** Lessons use the Portuguese alt text 'Abrir no Google Colab' (checked by `check_course.py --site`); homework notebooks keep Colab's English default.
- **Why it matters:** Accessibility text in the wrong language for screen-reader users of a Portuguese course.
- **Proposal:** Replace the alt text in the 12 homework/key/project notebooks.
- **Effort:** small · **Priority:** low — accessibility consistency · **Depends on:** —
