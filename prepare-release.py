"""Prepare the current aggregation configuration against a published release."""

import re
import shutil
import subprocess
import sys
from pathlib import Path
import xml.etree.ElementTree as ET

version = sys.argv[1]
if not re.fullmatch(r"\d+\.\d+\.\d+", version):
    raise SystemExit("Expected a released Chenile version, such as 2.1.36")
root = Path(__file__).resolve().parent
subprocess.run(
    ["git", "rev-parse", "--verify", f"refs/tags/{version}^{{commit}}"],
    cwd=root,
    check=True,
    stdout=subprocess.DEVNULL,
)
namespace = {"m": "http://maven.apache.org/POM/4.0.0"}
pom = (root / "pom.xml").read_text()
parent = ET.fromstring(pom).find("m:parent/m:version", namespace).text
pom = pom.replace(f"<version>{parent}</version>", f"<version>{version}</version>", 1)
project = root / "target/release-project"
project.mkdir(parents=True, exist_ok=True)
(project / "pom.xml").write_text(pom)
shutil.copytree(root / "site-resources", project / "site-resources", dirs_exist_ok=True)
print(f"Prepared Javadoc aggregation against Chenile {version} in {project}")
