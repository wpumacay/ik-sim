from dataclasses import dataclass, field
from enum import StrEnum
from typing import Protocol

import numpy as np


class ViewerType(StrEnum):
    NONE = "none"
    MUJOCO_NATIVE = "mujoco-native"
    MUJOCO_VISER = "mujoco-viser"


class FrameHandle(Protocol):
    @property
    def pos(self) -> np.ndarray: ...

    @pos.setter
    def pos(self, xyz: np.ndarray) -> None: ...

    @property
    def quat(self) -> np.ndarray: ...

    @quat.setter
    def quat(self, wxyz: np.ndarray) -> None: ...


class SphereHandle(FrameHandle, Protocol):
    @property
    def radius(self) -> float: ...

    @radius.setter
    def radius(self, value: float) -> None: ...


class BoxHandle(FrameHandle, Protocol):
    @property
    def half_extents(self) -> np.ndarray: ...

    @half_extents.setter
    def half_extents(self, value: np.ndarray) -> None: ...


@dataclass
class ViewerObjHandles:
    frames: dict[str, FrameHandle] = field(default_factory=dict)
    spheres: dict[str, SphereHandle] = field(default_factory=dict)
    boxes: dict[str, BoxHandle] = field(default_factory=dict)


class Viewer(Protocol):
    def update(self) -> None: ...

    def render(self) -> None: ...

    def add_frame(self, pos: np.ndarray, quat: np.ndarray, size: float) -> FrameHandle: ...
