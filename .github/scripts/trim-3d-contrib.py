"""Trim github-profile-3d-contrib SVGs to the calendar and the totals.

The language chart and the radar are dropped. Most work happens in private
repositories, so the chart shows HTML instead of C#, C and Python, and the
radar counts only public commits and PRs, while the calendar and the total
include private contributions.
"""
import sys
import xml.etree.ElementTree as ET

SVG = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG)
DROP = ("translate(40,", "translate(980,")  # language pie, radar

for path in sys.argv[1:]:
    tree = ET.parse(path)
    root = tree.getroot()
    for g in root.findall(f"{{{SVG}}}g"):
        if g.get("transform", "").replace(" ", "").startswith(DROP):
            root.remove(g)
            print(f"{path}: removed {g.get('transform')}")
    tree.write(path, encoding="utf-8", xml_declaration=False)
