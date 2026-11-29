"""Pure Markdown and LaTeX math delimiter preprocessing."""

from __future__ import annotations

import html
import re
import markdown


def _escape_math_html(expr: str) -> str:
    """Escape HTML-significant characters (<, >, &) inside TeX math without double-escaping."""
    return html.escape(html.unescape(expr), quote=False)


def _enhance_tables_for_a11y_and_mobile(rendered_html: str) -> str:
    """Ensure <thead> <th> cells carry scope='col' and wrap bare tables for narrow mobile viewports."""

    def _add_scope_in_thead(match: re.Match[str]) -> str:
        thead_html = match.group(0)
        return re.sub(
            r"<th(?![^>]*\bscope=)(\s[^>]*)?>",
            lambda m: f'<th scope="col"{m.group(1) or ""}>',
            thead_html,
        )

    out = re.sub(r"<thead\b[^>]*>.*?</thead>", _add_scope_in_thead, rendered_html, flags=re.DOTALL)

    def _wrap_table(match: re.Match[str]) -> str:
        prefix = out[max(0, match.start() - 60) : match.start()]
        if 'class="table-wrapper"' in prefix:
            return match.group(0)
        return f'<div class="table-wrapper">\n{match.group(0)}\n</div>'

    return re.sub(r"<table\b[^>]*>.*?</table>", _wrap_table, out, flags=re.DOTALL)


def convert_markdown_preserving_math(md_text: str) -> str:
    """Converts Markdown to HTML while preserving LaTeX display (`$$...$$`) and inline (`$...$`) math."""
    display_tokens: list[tuple[str, str]] = []
    inline_tokens: list[tuple[str, str]] = []

    def _stash_display(match: re.Match[str]) -> str:
        token = f"@@MATH_DISPLAY_{len(display_tokens)}@@"
        expr = _escape_math_html(match.group(1).strip())
        display_tokens.append((token, f'<div class="math-scroll">\n$${expr}$$\n</div>'))
        return token

    def _stash_inline(match: re.Match[str]) -> str:
        token = f"@@MATH_INLINE_{len(inline_tokens)}@@"
        expr = _escape_math_html(match.group(1).strip())
        inline_tokens.append((token, f"\\({expr}\\)"))
        return token

    staged = re.sub(r"\$\$(.*?)\$\$", _stash_display, md_text, flags=re.DOTALL)
    staged = re.sub(r"(?<!\$)\$(?!\$)([^\$\n]+?)\$(?!\$)", _stash_inline, staged)

    rendered = markdown.markdown(staged, extensions=["extra", "sane_lists"])
    rendered = _enhance_tables_for_a11y_and_mobile(rendered)

    for token, replacement in display_tokens:
        # Unwrap <p>@@MATH_DISPLAY_i@@</p> to avoid invalid HTML5 <p><div> nesting.
        rendered = re.sub(rf"<p>\s*{re.escape(token)}\s*</p>", lambda _m, r=replacement: r, rendered)
        rendered = rendered.replace(token, replacement)
    for token, replacement in inline_tokens:
        rendered = rendered.replace(token, replacement)
    return rendered


def format_inline_tex_and_amp(text: str) -> str:
    """Escapes bare ampersands and converts `$...$` to MathJax `\\(...\\)` delimiters."""
    text = re.sub(r"&(?!(?:[a-zA-Z0-9]+|#\d+|#x[0-9a-fA-F]+);)", "&amp;", text)
    text = re.sub(
        r"(?<!\$)\$(?!\$)([^\$\n]+?)\$(?!\$)",
        lambda m: f"\\({_escape_math_html(m.group(1))}\\)",
        text,
    )
    return text


def format_escaped_tex(text: str) -> str:
    """HTML-escapes plain text and converts inline `$...$` into MathJax delimiters."""
    return re.sub(r"(?<!\$)\$(?!\$)([^\$\n]+?)\$(?!\$)", lambda m: f"\\({m.group(1)}\\)", html.escape(text))
