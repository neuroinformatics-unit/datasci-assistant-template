"""Check the shared figure style loads in Matplotlib."""

from pathlib import Path

import matplotlib.pyplot as plt

STYLE = Path(__file__).resolve().parents[1] / "figures.mplstyle"


def test_figures_style() -> None:
    """figures.mplstyle loads without warnings and embeds TrueType fonts."""
    # Unknown or malformed keys warn, and pytest turns warnings into errors.
    with plt.style.context(STYLE):
        assert plt.rcParams["pdf.fonttype"] == 42
