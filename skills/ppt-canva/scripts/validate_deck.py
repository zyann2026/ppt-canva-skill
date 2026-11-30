#!/usr/bin/env python3
"""Validate a PPTX/PDF deck against the ppt-canva hard gates that can be checked mechanically."""
import argparse, json, re, subprocess, sys
from pathlib import Path

RESIDUAL = re.compile(r"lorem|placeholder|reallygreatsite|123-456|item \d+|initial consultation|data collection|accounting process|reporting & support|connor hamilton|june 2030", re.I)
REQUIRED = ["STAGED-APPROVALS","FONT-LOCK","RULE-COVERAGE","SHAPE-MAP","VISUAL-RELEVANCE","CONTEXT-ELEMENTS","ELEMENT-COMPLETENESS","RESIDUAL-TEXT","TEXT-FIT","FONT-SCALE","COLLISION","VISUAL-AUDIT"]
SLIDE_SPECIFIC = {"SHAPE-MAP","VISUAL-RELEVANCE","CONTEXT-ELEMENTS","ELEMENT-COMPLETENESS","TEXT-FIT","FONT-SCALE","COLLISION","VISUAL-AUDIT"}

def check_pptx(path):
    from pptx import Presentation
    prs = Presentation(path)
    failures = []
    width, height = prs.slide_width, prs.slide_height
    def walk(shapes):
        for shape in shapes:
            if shape.shape_type == 6:
                yield from walk(shape.shapes)
            else:
                yield shape

    for idx, slide in enumerate(prs.slides, 1):
        for shape in walk(slide.shapes):
            if shape.has_text_frame and shape.text.strip() and RESIDUAL.search(shape.text):
                failures.append(f"slide {idx}: residual template text in grouped shape {shape.shape_id}")
            if shape.has_text_frame and len(shape.text.strip()) > 80:
                for para in shape.text_frame.paragraphs:
                    spacing = para.line_spacing
                    if isinstance(spacing, float) and spacing < 1.15:
                        failures.append(f"slide {idx}: body line spacing {spacing} below 1.15")
        for shape in slide.shapes:
            if str(shape.shape_type) not in ("TEXT_BOX (17)", "PICTURE (13)", "AUTO_SHAPE (1)"):
                continue
            if shape.left is None:
                continue
            if shape.left < 0 or shape.top < 0 or shape.left + shape.width > width or shape.top + shape.height > height:
                # Full-slide backgrounds are allowed to bleed exactly to the slide edge.
                if not (shape.left == 0 and shape.top == 0 and shape.width == width and shape.height == height):
                    failures.append(f"slide {idx}: shape {shape.shape_id} {shape.name} is clipped by the slide edge")
    return failures

def check_pdf(path):
    text = subprocess.run(["pdftotext", path, "-"], capture_output=True, text=True, check=True).stdout
    return [f"residual template text found: {m.group(0)}" for m in RESIDUAL.finditer(text)]

def check_manifest(path):
    data = json.loads(Path(path).read_text())
    by_id = {item.get("id"): item for item in data.get("items", [])}
    failures = []
    for item_id in REQUIRED:
        item = by_id.get(item_id)
        if not item:
            failures.append(f"manifest missing {item_id}")
        elif item.get("status") != "PASS" or len(item.get("evidence", "")) < 24:
            failures.append(f"manifest {item_id} lacks PASS evidence")
        elif item_id in SLIDE_SPECIFIC and not re.search(r"slide\s*\d+", item.get("evidence", ""), re.I):
            failures.append(f"manifest {item_id} evidence must cite a slide number")
    return failures

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("pptx")
    parser.add_argument("--pdf")
    parser.add_argument("--manifest")
    args = parser.parse_args()
    failures = check_pptx(args.pptx)
    if args.pdf:
        failures += check_pdf(args.pdf)
    if args.manifest:
        failures += check_manifest(args.manifest)
    if failures:
        print("FAIL")
        for failure in failures:
            print("-", failure)
        return 1
    print("MECHANICAL PASS - visual audit still required")
    return 0

if __name__ == "__main__":
    sys.exit(main())
