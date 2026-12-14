"""Run the Streamlit lab from the repository root."""

import runpy
import sys
from pathlib import Path

source = Path(__file__).resolve().parent / "src"
if str(source) not in sys.path:
    sys.path.insert(0, str(source))

runpy.run_module("math_lab.app", run_name="__main__")
