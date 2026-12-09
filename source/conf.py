import os
import shutil
import sys

_here = os.path.dirname(__file__)
_workspace = os.path.abspath(os.path.join(_here, "..", ".."))
sys.path.insert(0, os.path.abspath(os.path.join(_here, "_ext")))


def _compiler():
    if os.name == "nt":
        preferred = os.path.join(
            os.environ.get("ProgramFiles", r"C:\Program Files"),
            "LLVM",
            "bin",
            "clang.exe",
        )
        if os.path.isfile(preferred):
            return preferred
    return shutil.which("clang")


project = "Xent"
author = "Project Xent"
copyright = "2026, Project Xent"
release = "0.4.3"
version = "0.4.3"

extensions = ["hawkmoth", "xent_autodoc"]
primary_domain = "c"
templates_path = ["_templates"]
exclude_patterns = []
locale_dirs = ["locale/"]
gettext_compact = False

html_theme = "alabaster"
html_theme_options = {
    "description": "Native cross-platform UI in C23.",
    "fixed_sidebar": True,
    "page_width": "1120px",
    "sidebar_width": "252px",
    "show_relbars": True,
    "show_powered_by": False,
    "github_button": False,
    "sidebar_collapse": True,
    "font_family": (
        'Georgia, "Source Han Serif SC", "Noto Serif CJK SC", '
        '"Songti SC", "STSong", "SimSun", serif'
    ),
    "code_font_family": (
        'ui-monospace, "Cascadia Mono", "Cascadia Code", Consolas, '
        '"SF Mono", Menlo, "DejaVu Sans Mono", monospace'
    ),
}
html_sidebars = {
    "**": [
        "about.html",
        "searchbox.html",
        "globaltoc.html",
        "localtoc.html",
        "readingmodes.html",
    ]
}
html_static_path = ["_static"]
html_css_files = ["xent.css"]
html_js_files = ["codecopy.js"]

hawkmoth_root = _workspace
hawkmoth_compiler = _compiler()
hawkmoth_clang = [
    "-std=c23",
    "-I" + os.path.join(_workspace, "xent-core", "include"),
    "-I" + os.path.join(_workspace, "xent-kit", "include"),
    "-I" + os.path.join(_workspace, "fluxent", "include"),
    "-I" + os.path.join(_workspace, "fluxent", "dev", "include"),
    "-I" + os.path.join(_workspace, "cwinrt", "include"),
]
if os.name == "nt":
    hawkmoth_clang.insert(0, "--target=x86_64-pc-windows-msvc")
