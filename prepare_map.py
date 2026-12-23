#!/usr/bin/env python3
"""Convert the LOT4 Europe/Mediterranean map archive into the After-Romans blank political setup.

Usage:
  python prepare_map.py LOT4-Europe-Mediterranean.zip
  python prepare_map.py LOT4-Europe-Mediterranean.zip --output after-romans-map.zip
"""
import argparse
import copy
import json
import zipfile

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", help="Original LOT4 ZIP archive")
    parser.add_argument("--output", default="After-Romans-450-blank.zip")
    args = parser.parse_args()

    with zipfile.ZipFile(args.source, "r") as src:
        data = {
            name: json.loads(src.read(name).decode("utf-8"))
            for name in src.namelist()
            if name.endswith(".json")
        }

    required = {"region_simple.json", "country_simple.json", "city.json", "map_info.json", "settings.json"}
    missing = required - data.keys()
    if missing:
        raise SystemExit("Missing LOT4 map files: " + ", ".join(sorted(missing)))

    # Preserve every region polygon and city. Assign every region to one neutral state.
    for feature in data["region_simple.json"]["features"]:
        feature.setdefault("properties", {})["cid"] = "ROM"

    # Country features are label/metadata records; region polygons carry the actual map geometry.
    countries = data["country_simple.json"]["features"]
    if not countries:
        raise SystemExit("LOT4 country metadata is empty; cannot preserve its schema.")
    unified = copy.deepcopy(countries[0])
    unified["id"] = 1
    props = unified.setdefault("properties", {})
    props.update({
        "cid": "ROM",
        "name": "Unified State",
        "color": "#FFFFFF",
        "info": [0, 0, 0, 0, 0, 0],
        "extra": ["", "", "", "", "", "", "", "", "", ""],
    })
    props.pop("cx", None)
    props.pop("cy", None)
    data["country_simple.json"]["features"] = [unified]

    info = data["map_info.json"]
    info["countries"] = 1
    info["title"] = "After-Romans — Unified White State"

    settings = data["settings.json"]
    settings["last_selected_cid"] = "ROM"

    with zipfile.ZipFile(args.output, "w", compression=zipfile.ZIP_DEFLATED) as out:
        for name, obj in data.items():
            out.writestr(name, json.dumps(obj, ensure_ascii=False, separators=(",", ":")))
    print(f"Created {args.output}: {len(data['region_simple.json']['features'])} regions, 1 state, all cities preserved.")

if __name__ == "__main__":
    main()
