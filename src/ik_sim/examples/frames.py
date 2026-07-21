from dataclasses import dataclass
from typing import Literal

import mujoco as mj
import mujoco.viewer as mjviewer
import tyro

from ik_sim import IK_SIM_EMPTY_SCENE_MJCF


@dataclass
class Args:
    viewer: Literal["native", "viser"] = "native"

@dataclass
class Frame:
    pass

def run_native(model: mj.MjModel, data: mj.MjData) -> None:

    pass


def run_viser(model: mj.MjModel, data: mj.MjData) -> None:
    pass


def main() -> int:
    args = tyro.cli(Args)

    spec = mj.MjSpec.from_file(IK_SIM_EMPTY_SCENE_MJCF.as_posix())
    model = spec.compile()
    data = mj.MjData(model)

    match args.viewer:
        case "native":
            run_native(model, data)
        case "viser":
            run_viser(model, data)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
