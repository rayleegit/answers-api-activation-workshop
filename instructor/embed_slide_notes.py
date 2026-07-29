#!/usr/bin/env python3
import html
import re
import shutil
import tempfile
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
DECK = ROOT / "outputs" / "youcom-hermes-workshop-outline.pptx"
NOTES = ROOT / "instructor" / "slide-by-slide-notes.md"

P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"

ET.register_namespace("p", P_NS)
ET.register_namespace("a", A_NS)


def parse_slide_notes(markdown: str) -> dict[int, list[str]]:
    sections: dict[int, list[str]] = {}
    matches = list(re.finditer(r"^## Slide (\d+) - (.+)$", markdown, re.MULTILINE))
    for idx, match in enumerate(matches):
        slide_num = int(match.group(1))
        heading = f"Slide {slide_num}: {match.group(2).strip()}"
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(markdown)
        body = markdown[start:end].strip()

        lines = [heading, ""]
        in_fence = False
        for raw_line in body.splitlines():
            line = raw_line.rstrip()
            if line.startswith("```"):
                in_fence = not in_fence
                continue
            if not in_fence:
                line = re.sub(r"`([^`]+)`", r"\1", line)
            lines.append(line)

        cleaned: list[str] = []
        previous_blank = False
        for line in lines:
            if not line.strip():
                if not previous_blank:
                    cleaned.append("")
                previous_blank = True
                continue
            cleaned.append(line.strip())
            previous_blank = False
        sections[slide_num] = cleaned
    return sections


def make_paragraph(text: str) -> ET.Element:
    paragraph = ET.Element(f"{{{A_NS}}}p")
    if text:
        run = ET.SubElement(paragraph, f"{{{A_NS}}}r")
        rpr = ET.SubElement(run, f"{{{A_NS}}}rPr")
        rpr.set("lang", "en-US")
        t = ET.SubElement(run, f"{{{A_NS}}}t")
        t.text = html.unescape(text)
    return paragraph


def replace_notes_body(xml: bytes, lines: list[str]) -> bytes:
    root = ET.fromstring(xml)
    for shape in root.findall(f".//{{{P_NS}}}sp"):
        ph = shape.find(f".//{{{P_NS}}}ph")
        if ph is None or ph.attrib.get("type") != "body":
            continue

        tx_body = shape.find(f"{{{P_NS}}}txBody")
        if tx_body is None:
            tx_body = ET.SubElement(shape, f"{{{P_NS}}}txBody")

        tx_body.clear()
        ET.SubElement(tx_body, f"{{{A_NS}}}bodyPr")
        ET.SubElement(tx_body, f"{{{A_NS}}}lstStyle")
        for line in lines:
            tx_body.append(make_paragraph(line))
        return ET.tostring(root, encoding="utf-8", xml_declaration=True)

    raise RuntimeError("Could not find notes body placeholder")


def main() -> None:
    slide_notes = parse_slide_notes(NOTES.read_text(encoding="utf-8"))

    with zipfile.ZipFile(DECK, "r") as zin:
        slide_count = sum(1 for name in zin.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", name))

    if sorted(slide_notes) != list(range(1, slide_count + 1)):
        raise RuntimeError(f"Expected notes for slides 1-{slide_count}, found {sorted(slide_notes)}")

    with tempfile.NamedTemporaryFile(suffix=".pptx", delete=False) as tmp:
        tmp_path = Path(tmp.name)

    with zipfile.ZipFile(DECK, "r") as zin, zipfile.ZipFile(tmp_path, "w", compression=zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            match = re.match(r"ppt/notesSlides/notesSlide(\d+)\.xml$", item.filename)
            if match:
                slide_num = int(match.group(1))
                data = replace_notes_body(data, slide_notes[slide_num])
            zout.writestr(item, data)

    shutil.move(tmp_path, DECK)
    print(f"Embedded instructor notes into {DECK}")


if __name__ == "__main__":
    main()
