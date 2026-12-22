"""Check published notebooks, optional fresh execution and rendered local links.

Run from any directory. Fresh execution keeps results in memory and uses each
lesson's directory so its existing relative data paths retain their meaning.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import nbformat
import yaml
from bs4 import BeautifulSoup
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_ERROR = ("KeyError", "'preposição'")

SAVED_ONLY = {
    "encontro_12/enc_12.ipynb": "reads remote Parquet and installs Colab dependencies",
}

# These checks compare independent implementations and known data invariants.
# They stay outside the teaching cells and are never saved into the notebooks.
CHECKS = {
    "encontro_1/enc_1.ipynb": """
assert diferenca_entre_anos == ano_morte - ano_nascimento
""",
    "encontro_2/enc_2.ipynb": """
assert 'preposição' not in frequencias
assert media == sum(valores) / len(valores)
assert linguas == ['português', 'inglês', 'francês']
assert textos_por_categoria == {'artigo': 2, 'ensaio': 2, 'resenha': 1}
""",
    "encontro_3/enc_3.ipynb": """
import statistics
assert frequencias_explicitas == frequencias
assert sum(frequencias.values()) == len(tokens_mertonian)
assert 1 / len(tokens_mertonian) <= ttr_mertonian <= 1
assert calcular_média([1, 2, 9]) == statistics.mean([1, 2, 9])
assert calcular_mediana([9, 1, 2]) == statistics.median([9, 1, 2])
assert calcular_mediana([9, 1, 2, 8]) == statistics.median([9, 1, 2, 8])
assert calcular_ttr(['a', 'a', 'a']) == 1/3
assert calcular_ttr(['a', 'b', 'c']) == 1
""",
    "encontro_4/enc_4.ipynb": """
assert (obras_df['n_types'] <= obras_df['n_tokens']).all()
assert (obras_df['n_tokens'] > 0).all()
assert np.allclose(obras_df['ttr'], obras_df['n_types'] / obras_df['n_tokens'])
assert gapminder_df.shape == (1704, 6)
assert (gapminder_df.groupby('country')['year'].nunique() == 12).all()
""",
    "encontro_5/enc_5.ipynb": """
assert len(arxiv_df) == 3387
assert np.isclose(sample_variance, np.var(values, ddof=1))
assert np.isclose(sample_standard_deviation, np.std(values, ddof=1))
assert np.isclose(var_categories, arxiv_df['n_categories'].var(ddof=1))
assert arxiv_df['n_categories'].quantile([0.25, 0.5, 0.75]).tolist() == [1, 2, 3]
assert pd.Series([1, 2, 3, 4]).quantile(0.25) == 1.75
""",
    "encontro_6/enc_6.ipynb": """
assert normalised_shannon_entropy(pd.Series(['a', 'a'])) == 0
assert np.isclose(normalised_shannon_entropy(pd.Series(['a', 'b'])), 1)
assert np.isclose(normalised_shannon_entropy(pd.Series(['a', None])), 1)
try:
    normalised_shannon_entropy(pd.Series([], dtype='object'))
except ValueError:
    pass
else:
    raise AssertionError('Empty entropy must be undefined')
assert 0 <= norm_entropy_categories <= 1
assert abs(abstract_values.skew()) < 0.25
assert abs((abstract_mean - abstract_values.min()) - (abstract_values.max() - abstract_mean)) < 10
""",
    "encontro_7/enc_7.ipynb": """
assert len(longcat_authors) == 182
assert arxiv_df['n_authors'].max() == len(longcat_authors)
assert (author_counts > 0).all()
""",
    "encontro_8/enc_8.ipynb": """
assert np.isclose(pearson_between_ranks.statistic, authors_abstract_spearman.statistic)
assert np.isclose(pearson_r, title_abstract_pearson.statistic)
assert round(log_pearson.statistic, 3) == 0.118
assert np.isclose(log_spearman.statistic, authors_abstract_spearman.statistic)
assert len(without_max_authors) == len(arxiv_df) - 1
assert np.allclose(np.diag(arxiv_spearman_matrix), 1)
assert len(gapminder_df) == 1704
assert np.allclose(gapminder_spearman_matrix, gapminder_spearman_matrix.T)
assert np.isclose(
    gapminder_spearman_matrix.loc['gdpPercap', 'lifeExp'],
    gapminder_df['gdpPercap'].rank().corr(gapminder_df['lifeExp'].rank()),
)
""",
    "encontro_8/enc_8-parte2.ipynb": """
import numpy as np
assert len(gapminder_2007) == 142
assert np.isclose(
    gdp_life_spearman.statistic,
    gapminder_2007['gdpPercap'].corr(
        gapminder_2007['lifeExp'], method='spearman'
    ),
)
assert len(ax.artists) == 0
assert ax.get_legend().get_title().get_text() == 'Continentes'
assert len(population_labels) > 1
areas = pd.Series(
    scatter.collections[0].get_sizes(),
    index=gapminder_df.loc[gapminder_2007.index, 'country'].to_numpy(),
)
populations = gapminder_2007['pop'].set_axis(areas.index)
assert round(populations['Portugal'] / populations['Iceland']) == 35
assert round(areas['Portugal'] / areas['Iceland'], 1) == 2.3
""",
    "encontro_9/enc_9.ipynb": """
assert len(gaussian_values) == n_observacoes
assert abs(sample_mean) < 0.05
assert abs(sample_std - 1) < 0.05
assert np.isclose(stats.norm.cdf(0), 0.5)
assert abs(model_probability - observed_proportion) < 0.02
assert np.allclose([lower_quantile, upper_quantile], [-1.96, 1.96], atol=0.001)
""",
    "encontro_10/enc_10.ipynb": """
assert n_observations == 397 and k_vpo == 247
assert np.isclose(p_hat, 247/397)
assert np.isclose(model_standard_error, np.sqrt(p_hat * (1-p_hat) / n_observations))
assert np.allclose(standard_errors[1:], standard_errors[:-1] / 2)
assert (
    0 <= bootstrap_result.confidence_interval.low
    < p_hat < bootstrap_result.confidence_interval.high <= 1
)
assert abs(bootstrap_result.standard_error - model_standard_error) < 0.002
assert abs(within_interval - 0.95) < 0.01
assert abs(variances_n.mean() - 0.8) < 0.01
assert abs(variances_n_minus_1.mean() - 1) < 0.01
""",
    "encontro_10/enc_10-parte2.ipynb": """
assert len(lexdec_df) == 1659 and len(correct_df) == 1594
assert n_participants == 21 and n_words == 79
assert np.isclose(participant_mean, participant_df['mean_rt'].mean())
assert np.isclose(participant_median, participant_df['mean_rt'].median())
assert np.isclose(
    observed_rho,
    word_df['frequency_log'].rank().corr(word_df['mean_rt'].rank()),
)
assert np.allclose(
    [participant_trial_mean, word_trial_mean], correct_df['rt_log'].mean()
)
assert not np.isclose(participant_mean, observed_trial_mean, rtol=0, atol=1e-6)
for result in [mean_bootstrap_result, median_bootstrap_result,
               spearman_bootstrap_result]:
    assert len(result.bootstrap_distribution) == n_bootstrap
    assert np.isfinite(result.bootstrap_distribution).all()
    assert np.isclose(
        result.standard_error, result.bootstrap_distribution.std(ddof=1)
    )
    assert result.confidence_interval.low < result.confidence_interval.high
assert spearman_bootstrap_result.confidence_interval.high < 0
""",
    "encontro_11/enc_11.ipynb": """
assert len(upworthy_df) == 22666
assert np.isclose(observed_difference, 32/2091 - 18/2014)
# With both margins fixed, the clicks in one group are hypergeometric, which
# gives the exact version of the two-sided permutation p-value.
clicks = stats.hypergeom(4105, 50, 2091)
exact_p_value = 2 * min(clicks.sf(31), clicks.cdf(32))
for p_value in [loop_p_value, permutation_p_value]:
    assert abs(p_value - exact_p_value) < 4 * monte_carlo_error
assert effect_ci_low < 0 < observed_difference < effect_ci_high
# One bar per possible difference: no empty bins inside the null distribution.
assert len(difference_edges) - 1 == round(np.ptp(null_df['diferenca_pp']) / step_pp) + 1
""",
    "encontro_5/datasaurus.ipynb": """
assert len(datasaurus_df) == 1846
assert datasaurus_df['dataset'].nunique() == 13
assert (datasaurus_df.groupby('dataset').size() == 142).all()
assert np.isclose(cohens_d(np.array([1, 2, 3]), np.array([2, 3, 4])), -1)
for name in ['dino', 'star']:
    points = datasaurus_df.query('dataset == @name')
    assert round(points['x'].corr(points['y']), 2) == -0.06
""",
}


def check_execution_state(
    notebook: nbformat.NotebookNode, path: Path, *, require_contiguous_counts: bool = True
) -> int:
    """Validate execution counts where available and check notebook errors."""
    cells = [cell for cell in notebook.cells if cell.cell_type == "code"]
    counts = [cell.execution_count for cell in cells]
    if require_contiguous_counts and counts != list(range(1, len(cells) + 1)):
        raise ValueError(f"{path}: inconsistent execution counts: {counts}")
    if not require_contiguous_counts and not any(cell.outputs for cell in cells):
        raise ValueError(f"{path}: expected saved outputs")
    errors = []
    for cell in cells:
        for output in cell.outputs:
            if output.output_type == "error":
                error = (output.ename, output.evalue)
                if "raises-exception" not in cell.metadata.get("tags", []):
                    raise ValueError(f"{path}: unmarked error: {error}")
                errors.append(error)
    expected = [EXPECTED_ERROR] if path.name == "enc_2.ipynb" else []
    if errors != expected:
        raise ValueError(f"{path}: expected {expected}, found {errors}")
    return len(cells)


def check_cell_options(notebook: nbformat.NotebookNode, path: Path) -> None:
    """Reject Quarto options Quarto would ignore and labels it would reject."""
    labels = set()
    for index, cell in enumerate(notebook.cells):
        if cell.cell_type != "code":
            continue
        lines = cell.source.splitlines()
        first = next((n for n, line in enumerate(lines) if line.strip()), None)
        if first and lines[first].startswith("#|"):
            raise ValueError(f"{path}: cell {index}: blank lines before '#|' options")
        for line in lines:
            if not line.startswith("#|"):
                break
            key, _, value = line[2:].partition(":")
            if key.strip() == "label":
                if value.strip() in labels:
                    raise ValueError(f"{path}: cell {index}: duplicate label {value.strip()}")
                labels.add(value.strip())


def check_notebook(path: Path, execute: bool) -> int:
    """Check format/state and optionally execute in a fresh local kernel."""
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)
    check_cell_options(notebook, path)
    relative = path.relative_to(ROOT).as_posix()
    saved_only = relative in SAVED_ONLY
    code_count = check_execution_state(
        notebook, path, require_contiguous_counts=not saved_only
    )
    if execute and saved_only:
        print(f"SKIP fresh execution {relative}: {SAVED_ONLY[relative]}")
    elif execute:
        extra = nbformat.v4.new_code_cell(CHECKS[relative])
        if notebook.nbformat_minor < 5:
            extra.pop("id", None)
        notebook.cells.append(extra)
        client = NotebookClient(
            notebook,
            timeout=600,
            kernel_name="python3",
            allow_errors=False,
            record_timing=False,
            resources={"metadata": {"path": str(path.parent)}},
        )
        client.execute()
        notebook.cells.pop()
        check_execution_state(notebook, path)
        warnings = [
            output.text
            for cell in notebook.cells
            for output in cell.get("outputs", [])
            if output.get("name") == "stderr"
        ]
        if warnings:
            print(f"STDERR {relative}: {warnings}", file=sys.stderr)
    print(f"PASS {path.relative_to(ROOT)} ({code_count} code cells)", flush=True)
    return code_count


def check_site(sources: list[str]) -> None:
    """Check configured pages, image descriptions and local resource targets."""
    site = ROOT / "_site"
    documents: dict[Path, BeautifulSoup] = {}
    figures = 0
    links = 0

    def document(path: Path) -> BeautifulSoup:
        path = path.resolve()
        if path not in documents:
            documents[path] = BeautifulSoup(path.read_text(), "html.parser")
        return documents[path]

    for source in sources:
        page = site / Path(source).with_suffix(".html")
        soup = document(page)
        main = soup.select_one("main")
        if main is None or len(main.select("h1")) != 1:
            raise ValueError(f"{page}: expected one main heading")
        if source.endswith(".ipynb"):
            if not main.select_one('img[alt="Abrir no Google Colab"]'):
                raise ValueError(f"{page}: missing Portuguese Colab description")
            if not main.select_one(".lesson-runtime-note"):
                raise ValueError(f"{page}: missing saved-output explanation")
            if soup.title is None or soup.title.get_text().startswith(
                ("enc_", "datasaurus –")
            ):
                raise ValueError(f"{page}: filename used as page title")
        for image in main.select("img"):
            if not image.get("alt", "").strip():
                raise ValueError(f"{page}: missing image description")
            if "figure-html" in image.get("src", ""):
                figure = image.find_parent("figure")
                if figure is None or figure.select_one("figcaption") is None:
                    raise ValueError(f"{page}: missing plot caption")
                figures += 1
        for element in soup.select("[href], [src]"):
            for attribute in ("href", "src"):
                value = element.get(attribute)
                if not value:
                    continue
                parts = urlsplit(value)
                if parts.scheme or parts.netloc:
                    continue
                local = unquote(parts.path)
                if local.startswith("/"):
                    target = site / local.lstrip("/")
                elif local:
                    target = page.parent / local
                else:
                    target = page
                target = target.resolve()
                if target.is_dir():
                    target /= "index.html"
                if not target.exists():
                    raise ValueError(f"{page}: missing local resource {value}")
                if parts.fragment and target.suffix == ".html":
                    target_soup = document(target)
                    fragment = unquote(parts.fragment)
                    if not target_soup.find(id=fragment) and not target_soup.find(
                        attrs={"name": fragment}
                    ):
                        raise ValueError(f"{page}: missing anchor {value}")
                links += 1
    homepage = document(site / "index.html")
    if homepage.select(".resource-grid, .resource-card") or homepage.find(
        ["h1", "h2", "h3"], string="Materiais"
    ):
        raise ValueError("Homepage: obsolete Materiais section")
    print(
        f"PASS site: {len(sources)} pages, {figures} plots, "
        f"{links} local links/resources"
    )


def main() -> None:
    """Run the selected checks without changing source files or saved outputs."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--execute", action="store_true", help="execute fresh kernels")
    parser.add_argument("--site", action="store_true", help="check the rendered _site")
    arguments = parser.parse_args()
    config = yaml.safe_load((ROOT / "_quarto.yml").read_text())
    sources = config["project"]["render"]
    # The kernelspec launches `python`; select the interpreter of this environment.
    environment_bin = str(Path(sys.executable).parent)
    os.environ["PATH"] = environment_bin + os.pathsep + os.environ["PATH"]
    count = 0
    notebooks = [ROOT / source for source in sources if source.endswith(".ipynb")]
    for path in notebooks:
        count += check_notebook(path, arguments.execute)
    print(f"PASS notebooks: {len(notebooks)} notebooks, {count} code cells")
    if arguments.site:
        check_site(sources)


if __name__ == "__main__":
    main()
