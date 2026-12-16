"""Add the MPC UI version to the generated Stream skin."""
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

path = Path(sys.argv[1]) / "version.xml"
version = ET.parse(path)
ui_version = version.getroot().find("uiversion")
if ui_version is None:
    ui_version = ET.SubElement(version.getroot(), "uiversion")
    ui_version.text = "0.1.0.0"
    ET.indent(version, space="\t")
    version.write(path, encoding="utf-8", xml_declaration=True)
