"""Regression guard: the workspace enables the viewers-bridge plugin so its two
workbench viewers render as rail rows.

Since vivarium-workbench #1900 the in-tree built-ins (viewers-bridge) are opt-in —
a workspace must list them under ``plugins:`` in workspace.yaml. Without it, the HRA
atlas-browser and model-connectivity viewers silently disappear from the (published)
workbench rail. This pins the enablement and the viewer set so neither regresses.
"""
from pathlib import Path

import yaml

from viva_human_atlas.workbench_viewers import get_viewers

ROOT = Path(__file__).resolve().parents[1]


def test_workspace_enables_viewers_bridge():
    cfg = yaml.safe_load((ROOT / "workspace.yaml").read_text(encoding="utf-8"))
    assert "viewers-bridge" in (cfg.get("plugins") or []), (
        "workspace.yaml must enable the viewers-bridge plugin (plugins: [viewers-bridge]) "
        "or the two workbench viewers won't render on the rail"
    )


def test_package_registers_the_two_viewers():
    viewers = get_viewers(ROOT)
    ids = {v.get("id") for v in viewers}
    assert ids == {"hra-atlas-browser", "model-connectivity-network"}, ids
