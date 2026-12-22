"""Gera o cartão de compartilhamento de 1200 × 630 pixels."""

from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory

import matplotlib as mpl
import pandas as pd
from PIL import Image, ImageDraw, ImageFont

from generate_gapminder_figure import (
    DATASET,
    ROOT,
    THEMES,
    YEAR,
    newsreader_instance,
    plot_gapminder,
)


def main() -> None:
    """Reutiliza a figura editorial e as fontes locais no cartão."""
    data = pd.read_csv(DATASET)
    data = data.loc[data["year"] == YEAR]
    style = THEMES["claro"]

    with TemporaryDirectory() as directory, mpl.rc_context(
        dict(mpl.rcParamsDefault) | {"font.family": "DejaVu Sans"}
    ):
        fonts = Path(directory)
        title = newsreader_instance(fonts, 500, 36)
        body = newsreader_instance(fonts, 400, 18)
        figure_font = newsreader_instance(fonts, 500, 27)
        figure = plot_gapminder(data, "claro", figure_font)
        with BytesIO() as buffer:
            figure.savefig(buffer, format="png", dpi=78, transparent=True)
            buffer.seek(0)
            plot = Image.open(buffer).convert("RGBA")

        card = Image.new("RGB", (1200, 630), "#ffffff")
        draw = ImageDraw.Draw(card)
        draw.rectangle((0, 0, 1199, 9), fill="#cf1020")
        draw.multiline_text(
            (64, 185),
            "Estatística Descritiva e\nInferencial em Python\npara Humanidades",
            font=ImageFont.truetype(title, 52),
            fill=style["text"],
            spacing=15,
        )
        draw.multiline_text(
            (64, 387),
            "Jhonatan H. Lopes\nFaculdade de Letras da UFMG",
            font=ImageFont.truetype(body, 30),
            fill=style["muted"],
            spacing=6,
        )
        card.paste(plot, (668, 131), plot)
        card.save(ROOT / "assets/images/cartao-social.png", optimize=True)


if __name__ == "__main__":
    main()
