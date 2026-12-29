"""Collect the six production Forge mods and upstream notices."""
from pathlib import Path
from shutil import copy2, copytree
from sys import argv
from zipfile import ZipFile

FILES = {
    "sable-DC": ["dist/sable-forge-1.20.1-2.0.6.jar"],
    "Simulated-Project-DC": [
        f"{name}/build/libs/create-{name}-forge-1.20.1-1.3.3.jar"
        for name in ("simulated", "aeronautics", "offroad")
    ],
    "create-propulsion-simulated-DC": [
        "build/libs/create-propulsion-simulated-forge-1.20.1-2.1.jar"
    ],
    "aeronautics-utility-objects-DC": [
        "build/libs/create-aeronautics-transmission-linkage-forge-1.20.1-0.2.9-1201-forge.jar"
    ],
}

project, ref = argv[1:]
src = Path("src")
mods = Path("out/mods")
docs = Path("out/notices") / project
mods.mkdir(parents=True, exist_ok=True)
docs.mkdir(parents=True, exist_ok=True)
for relative in FILES[project]:
    path = src / relative
    with ZipFile(path) as jar:
        if jar.testzip() or not any(p.endswith(".class") for p in jar.namelist()):
            raise ValueError(f"Invalid archive: {path}")
        if b"[[mods]]" not in jar.read("META-INF/mods.toml"):
            raise ValueError(f"Missing Forge metadata: {path}")
    print(path.name, path.stat().st_size)
    copy2(path, mods)

for filename in ("LICENSE", "LICENSE.md", "LICENSES", "THIRD_PARTY_NOTICES.md", "README.md"):
    item = src / filename
    if item.is_dir():
        copytree(item, docs / filename)
    elif item.is_file():
        copy2(item, docs)
url = f"https://github.com/SHZSZHS/{project}"
(docs / "SOURCE.txt").write_text(
    f"{url}/tree/{ref}\n{url}/archive/{ref}.zip\n", encoding="utf-8"
)
