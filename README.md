# isaac-worlds

A catalogue of the worlds and robots on NVIDIA's Isaac Sim 4.5 asset server that we use in Isaac Sim (RTX) scenes: names, paths, credits, and a script that checks they still exist. **No NVIDIA files are in this repository.** Everything is loaded from the server by URL.

## Status

- `assets.tsv` lists 34 files (11 worlds, 23 robots and grippers). On 2026-12-20 all 34 answered HTTP 200 (`python check_assets.py`, only HEAD requests, nothing downloaded).
- Not every entry has been rendered or checked visually. Some robot files only load completely from the server, because local copies of many of them are small stubs without meshes.
- The server also has more worlds (Digital Twin Warehouse, Modular Warehouse, Jetracer, Terrains) and about 50 robot folders (ANYbotics, Agility, 1X, Fourier, Sanctuary AI, Kuka, Kawasaki, Denso, Rethink, Yaskawa, Carter, Kaya, forklift and more) that are not listed here yet.

## Requirements and setup

- Python 3.8 or newer and an internet connection. `check_assets.py` uses only the standard library, nothing to install.
- To use the worlds and robots in a scene you need Isaac Sim 4.5 (pip) and an NVIDIA RTX GPU, as described in the other Isaac repos (`pip install "isaacsim[all,extscache]==4.5.0" --extra-index-url https://pypi.nvidia.com`, then `export OMNI_KIT_ACCEPT_EULA=YES`).

```bash
git clone https://github.com/darshmenon/isaac-worlds.git && cd isaac-worlds
python3 check_assets.py        # every line should start with OK
```

## Use

```python
ROOT = "https://omniverse-content-production.s3-us-west-2.amazonaws.com/Assets/Isaac/4.5/Isaac/"
from isaacsim.core.utils.stage import add_reference_to_stage
add_reference_to_stage(usd_path=ROOT + "Environments/Simple_Warehouse/warehouse.usd", prim_path="/World/Env")
add_reference_to_stage(usd_path=ROOT + "Robots/Unitree/Go2/go2.usd", prim_path="/World/Go2")
```

```bash
python check_assets.py        # every line should start with OK
```

## Notes from using them

- Simple Room is small: large scenes do not fit. Use a warehouse for groups of robots and for navigation.
- The robot bounding box is infinite until the payloads finish loading, so wait for a finite box before placing or aiming anything.
- Floors in some worlds (for example Rivermark) may not sit at z = 0.

## Credits

NVIDIA Isaac Sim 4.5 assets (worlds and robots), used under NVIDIA's asset terms. Credit NVIDIA Isaac Sim wherever pictures or clips made with them are shown, and do not republish the USD files. Robot makers whose models appear: Unitree, Boston Dynamics, Franka, Kinova, Techman, Fanuc, Festo, Flexiv, Clearpath, iRobot, ROBOTIS TurtleBot3, Bitcraze, Wonik Allegro, Shadow Robot, Robotiq, NVIDIA Jetbot.

MIT licence for `check_assets.py` and this catalogue, see [LICENSE](LICENSE).
