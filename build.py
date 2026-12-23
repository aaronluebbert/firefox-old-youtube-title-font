# zips the extension folder for upload to addons.mozilla.org
import json
import pathlib
import zipfile

root = pathlib.Path(__file__).parent
src = root / "extension"
version = json.loads((src / "manifest.json").read_text())["version"]
out = root / "dist" / f"old-youtube-title-font-{version}.zip"
out.parent.mkdir(exist_ok=True)

with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(src.rglob("*")):
        if f.is_file():
            z.write(f, f.relative_to(src).as_posix())

print(out)
