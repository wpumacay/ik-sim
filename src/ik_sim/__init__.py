from pathlib import Path

IK_SIM_PACKAGE_DIR = Path(__file__).parent
IK_SIM_ASSETS_DIR = IK_SIM_PACKAGE_DIR / "assets"
IK_SIM_REPO_ROOT_DIR = IK_SIM_PACKAGE_DIR.parent.parent
IK_SIM_MENAGERIE_DIR = IK_SIM_REPO_ROOT_DIR / "third_party" / "mujoco_menagerie"

IK_SIM_EMPTY_SCENE_MJCF = IK_SIM_ASSETS_DIR / "scene_empty.xml"
