# xent-docs

Documentation for Project Xent (v0.4.3). Guides and component pages live under
`source/` as reStructuredText. The C API reference is extracted by
[Hawkmoth](https://hawkmoth.readthedocs.io/) from public headers in the sibling
repositories.

## Workspace Layout

This repository expects the C repositories checked out as siblings:

```text
Xent/
  xent-docs/
  xent-core/
  xent-kit/
  fluxent/
  cwinrt/
```

## Build

```powershell
py -3 -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\sphinx-build -b html source _build/html/en
```

### Simplified Chinese (`zh_CN`)

English in `source/*.rst` is the primary source. Translation catalogs live
under `source/locale/zh_CN/LC_MESSAGES/`:

```powershell
.venv\Scripts\sphinx-build -b gettext source _build/gettext
.venv\Scripts\sphinx-intl update -p _build/gettext -l zh_CN
.venv\Scripts\sphinx-build -b html -D language=zh_CN source _build/html/zh_CN
```

On Windows, `source/conf.py` uses `C:\Program Files\LLVM\bin\clang.exe` when
present so Hawkmoth can parse ``<windows.h>`` headers referenced by fluxent.

## License

0BSD
