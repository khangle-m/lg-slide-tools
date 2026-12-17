#!/usr/bin/env python3
"""Read basic PPTX design metadata. No rendering or file mutation."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
from zipfile import BadZipFile, ZipFile
import xml.etree.ElementTree as ET

NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "c": "http://schemas.openxmlformats.org/drawingml/2006/chart",
}


def inspect(path, include_text=False):
    fonts, sizes, colors = Counter(), Counter(), Counter()
    slides = []
    with ZipFile(path) as package:
        presentation = ET.fromstring(package.read("ppt/presentation.xml"))
        canvas = presentation.find("p:sldSz", NS)
        if canvas is None:
            raise ValueError("Missing slide size in presentation.xml")
        names = sorted(
            [name for name in package.namelist()
             if re.fullmatch(r"ppt/slides/slide\d+\.xml", name)],
            key=lambda name: int(re.search(r"slide(\d+)\.xml$", name).group(1)),
        )
        for name in names:
            root = ET.fromstring(package.read(name))
            for item in root.findall(".//a:latin", NS):
                if item.get("typeface"):
                    fonts[item.get("typeface")] += 1
            for item in root.findall(".//a:rPr", NS):
                if item.get("sz"):
                    sizes[str(int(item.get("sz")) / 100)] += 1
            for item in root.findall(".//a:srgbClr", NS):
                if item.get("val"):
                    colors[item.get("val")] += 1
            row = {
                "part": name,
                "text_shapes": len(root.findall(".//p:sp", NS)),
                "native_tables": len(root.findall(".//a:tbl", NS)),
                "chart_references": len(root.findall(".//c:chart", NS)),
                "pictures": len(root.findall(".//p:pic", NS)),
            }
            if include_text:
                row["text"] = [item.text for item in root.findall(".//a:t", NS) if item.text]
            slides.append(row)
    width, height = int(canvas.get("cx")), int(canvas.get("cy"))
    return {
        "slide_count": len(slides),
        "canvas": {"width_emu": width, "height_emu": height,
                   "width_in": round(width / 914400, 6),
                   "height_in": round(height / 914400, 6)},
        "explicit_font_counts": dict(fonts.most_common()),
        "explicit_run_size_pt_counts": dict(sizes.most_common()),
        "explicit_rgb_counts": dict(colors.most_common()),
        "slides": slides,
        "limitations": [
            "Fonts and sizes inherited from masters or themes are not resolved.",
            "No render, text-fit, overlap, source-accuracy, or comprehension check.",
            "Object counts alone do not establish full editability.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pptx", type=Path)
    parser.add_argument("--include-text", action="store_true",
                        help="Include slide text; output may contain confidential content")
    args = parser.parse_args()
    try:
        report = inspect(args.pptx, args.include_text)
    except (OSError, BadZipFile, KeyError, ValueError, ET.ParseError) as error:
        parser.exit(1, "Unable to inspect PPTX: " + str(error) + "\n")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
