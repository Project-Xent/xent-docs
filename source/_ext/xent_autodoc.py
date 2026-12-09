import os
import re

from clang.cindex import CursorKind
from hawkmoth import parser as hm_parser


class _SyntheticComment:
    def __init__(self, line, text="/** */"):
        self.spelling = text
        self.extent = type(
            "_Extent", (), {"start": type("_Loc", (), {"line": line or 1})()}
        )()


_SKIP_MACROS = frozenset({
    "COBJMACROS",
    "WIN32_LEAN_AND_MEAN",
    "NOMINMAX",
    "XENT_NODISCARD",
    "FLUX_API",
    "FLUX_IMPORT",
    "__STDC_WANT_LIB_EXT1__",
})

_GUARD_RE = re.compile(r"^[A-Z0-9_]+_H$")
_TAG_DEF_RE = re.compile(r"\b(?:struct|union|enum)\s+([A-Za-z_]\w*)\s*\{")

_SYNTH_TOP_KINDS = frozenset({
    CursorKind.MACRO_DEFINITION,
    CursorKind.VAR_DECL,
    CursorKind.TYPEDEF_DECL,
    CursorKind.STRUCT_DECL,
    CursorKind.UNION_DECL,
    CursorKind.ENUM_DECL,
    CursorKind.FUNCTION_DECL,
})

_HEADER_DIRS = (
    "../xent-core/include",
    "../xent-kit/include",
    "../fluxent/include",
    "../fluxent/dev/include",
)

_ALL_DEFINED_TAGS = set()
_SEEN_TYPES = set()
_SEEN_MACROS = set()


def _reset_build_state(app):
    _ALL_DEFINED_TAGS.clear()
    _SEEN_TYPES.clear()
    _SEEN_MACROS.clear()
    for rel in _HEADER_DIRS:
        root = os.path.abspath(os.path.join(app.srcdir, rel))
        if not os.path.isdir(root):
            continue
        for dirpath, _, filenames in os.walk(root):
            for fname in filenames:
                if not fname.endswith(".h"):
                    continue
                fpath = os.path.join(dirpath, fname)
                try:
                    with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
                        _ALL_DEFINED_TAGS.update(_TAG_DEF_RE.findall(f.read()))
                except OSError:
                    pass


def _same_file(cc, target_norm):
    loc = cc.location
    if loc is None or loc.file is None:
        return False
    return os.path.normcase(os.path.abspath(loc.file.name)) == target_norm


def _should_skip_macro(cc):
    name = cc.spelling
    if not name or name.startswith("_") or name in _SKIP_MACROS:
        return True
    toks = list(cc.get_tokens())
    # Skip header include guards (#define FOO_H with no expansion value tokens).
    if len(toks) <= 1 and _GUARD_RE.match(name):
        return True
    return False


def _is_unnamed_aggregate_field(cc):
    if "(unnamed" in (cc.type.spelling or ""):
        return True
    decl = cc.type.get_declaration()
    return (
        decl is not None
        and decl.kind in (CursorKind.STRUCT_DECL, CursorKind.UNION_DECL)
        and decl.is_anonymous()
    )


def _walk_members(parent_cc, target_norm, comments):
    for child in parent_cc.get_children():
        if not _same_file(child, target_norm):
            continue
        if child.kind == CursorKind.FIELD_DECL and _is_unnamed_aggregate_field(child):
            comments.pop(child.hash, None)
            continue
        if child.kind == CursorKind.ENUM_CONSTANT_DECL and child.spelling:
            if child.spelling in _SEEN_MACROS:
                comments.pop(child.hash, None)
                continue
            _SEEN_MACROS.add(child.spelling)
        if child.kind in (CursorKind.FIELD_DECL, CursorKind.ENUM_CONSTANT_DECL):
            if child.spelling and child.hash not in comments:
                comments[child.hash] = _SyntheticComment(child.location.line)


def _collect_defined_tags(header_children):
    defined_tags = set()
    for cc in header_children:
        if (
            cc.kind in (CursorKind.STRUCT_DECL, CursorKind.UNION_DECL, CursorKind.ENUM_DECL)
            and cc.is_definition()
            and not cc.is_anonymous()
            and cc.spelling
        ):
            defined_tags.add(cc.spelling)
    return defined_tags


def _install_hook():
    orig_extract = hm_parser._comment_extract
    if getattr(orig_extract, "_xent_wrapped", False):
        return

    def wrapped_extract(tu):
        top_comments, comments = orig_extract(tu)
        target_norm = os.path.normcase(os.path.abspath(tu.spelling))
        header_children = [
            cc for cc in tu.cursor.get_children() if _same_file(cc, target_norm)
        ]

        defined_tags = _collect_defined_tags(header_children)

        for cc in header_children:
            if cc.kind not in _SYNTH_TOP_KINDS:
                continue
            if cc.kind == CursorKind.MACRO_DEFINITION:
                if _should_skip_macro(cc) or cc.spelling in _SEEN_MACROS:
                    comments.pop(cc.hash, None)
                    continue
                _SEEN_MACROS.add(cc.spelling)
            elif cc.kind in (CursorKind.STRUCT_DECL, CursorKind.UNION_DECL, CursorKind.ENUM_DECL):
                if not cc.is_definition() or cc.is_anonymous() or not cc.spelling or cc.spelling in _SEEN_TYPES:
                    comments.pop(cc.hash, None)
                    continue
                _SEEN_TYPES.add(cc.spelling)
                _walk_members(cc, target_norm, comments)
            elif cc.kind == CursorKind.TYPEDEF_DECL:
                inner_comment = None
                for sub in cc.get_children():
                    if sub.kind in (CursorKind.STRUCT_DECL, CursorKind.UNION_DECL, CursorKind.ENUM_DECL) and not sub.is_definition():
                        inner_comment = comments.pop(sub.hash, None) or inner_comment
                if (
                    not cc.spelling
                    or cc.spelling.startswith("_")
                    or cc.spelling in defined_tags
                    or cc.spelling in _ALL_DEFINED_TAGS
                    or cc.spelling in _SEEN_TYPES
                ):
                    comments.pop(cc.hash, None)
                    continue
                _SEEN_TYPES.add(cc.spelling)
                if cc.hash not in comments and inner_comment is not None:
                    comments[cc.hash] = inner_comment
            elif cc.kind == CursorKind.FUNCTION_DECL:
                if not cc.spelling or cc.spelling.startswith("_"):
                    comments.pop(cc.hash, None)
                    continue
            elif cc.kind == CursorKind.VAR_DECL:
                if not cc.spelling or cc.spelling.startswith("_"):
                    comments.pop(cc.hash, None)
                    continue

            if cc.hash not in comments:
                comments[cc.hash] = _SyntheticComment(cc.location.line)

        return top_comments, comments

    wrapped_extract._xent_wrapped = True
    hm_parser._comment_extract = wrapped_extract


def setup(app):
    _install_hook()
    app.connect("builder-inited", _reset_build_state)
    return {"parallel_read_safe": False, "parallel_write_safe": True}
