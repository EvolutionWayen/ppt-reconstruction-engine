"""Structural inspection for PPTX packages; does not certify GUI editability."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from zipfile import ZipFile
from lxml import etree

NS = {"p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "a": "http://schemas.openxmlformats.org/drawingml/2006/main"}


def inspect_pptx(path: str | Path) -> dict:
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(path)
    with ZipFile(path) as archive:
        names = set(archive.namelist())
        if "[Content_Types].xml" not in names or "ppt/presentation.xml" not in names:
            raise ValueError("Missing required PresentationML package parts")
        slides = sorted(n for n in names if n.startswith("ppt/slides/slide") and n.endswith(".xml"))
        report = {"package_valid_zip": True, "slide_count": len(slides), "slides": []}
        for slide_name in slides:
            root = etree.fromstring(archive.read(slide_name))
            tree = root.find(".//p:spTree", NS)
            if tree is None:
                raise ValueError(f"{slide_name}: missing p:spTree")
            counts = {
                "native_shapes": len(tree.findall("p:sp", NS)),
                "pictures": len(tree.findall("p:pic", NS)),
                "connectors": len(tree.findall("p:cxnSp", NS)),
                "groups": len(tree.findall("p:grpSp", NS)),
                "graphic_frames": len(tree.findall("p:graphicFrame", NS)),
                "text_runs": len(tree.findall(".//a:r", NS)),
            }
            names_in_order = []
            for node in tree:
                nv = node.find("./p:nvSpPr/p:cNvPr", NS)
                if nv is None:
                    nv = node.find("./p:nvPicPr/p:cNvPr", NS)
                if nv is None:
                    nv = node.find("./p:nvCxnSpPr/p:cNvPr", NS)
                if nv is not None:
                    names_in_order.append(nv.get("name"))
            report["slides"].append({"part": slide_name, **counts, "shape_tree_order": names_in_order})
    report["editable_native_object_count"] = sum(
        s["native_shapes"] + s["connectors"] + s["graphic_frames"] for s in report["slides"])
    report["disclaimer"] = "Package structure only; no PowerPoint application round-trip or rendering test was performed."
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pptx", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = inspect_pptx(args.pptx)
    text = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
