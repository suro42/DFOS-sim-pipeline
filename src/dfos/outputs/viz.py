from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt


def save_plot(proc: dict, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots()
    ax.plot(proc["x"], proc["df_proc"], label="df (proc)")
    if proc.get("eps_true") is not None:
        ax.plot(proc["x"], proc["eps_true"], linestyle="--", label="eps true")
    ax.set_xlabel("Position x [m]")
    ax.set_ylabel("Signal")
    ax.legend()
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    plt.close(fig)