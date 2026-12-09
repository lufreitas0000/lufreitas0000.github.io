"""SEO, JSON-LD Person schema, RSS 2.0 XML, robots.txt, and sitemap.xml generators."""

from __future__ import annotations

from email.utils import format_datetime
import datetime as dt
import hashlib
import html
import json
import re
import xml.etree.ElementTree as ET
from typing import Any, Iterable

from ..domain.models import FeedNode, NotePost, SiteGraph

_MAIN_RE = re.compile(r"<main\b[^>]*>(.*)</main>", re.DOTALL | re.IGNORECASE)


def render_json_ld_person(profile: dict[str, Any], base_url: str) -> str:
    schema = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": profile.get("display_name", "Lu Freitas"),
        "alternateName": profile.get(
            "Earlier_publication_names",
            ["Lucas R. D. Freitas", "L. R. D. Freitas", "Lucas Rodrigues Delgado de Freitas", "Lucas Freitas"],
        ),
        "jobTitle": "Theoretical Quantum-Matter Physicist",
        "url": f"{base_url.rstrip('/')}/",
        "alumniOf": [
            {
                "@type": "CollegeOrUniversity",
                "name": "Universidade Federal do Rio Grande do Norte (UFRN)",
                "sameAs": "https://www.ufrn.br",
            },
            {
                "@type": "CollegeOrUniversity",
                "name": "Heinrich-Heine-Universität Düsseldorf",
                "sameAs": "https://www.hhu.de",
            },
        ],
        "sameAs": [
            profile["identifiers"]["orcid"]["url"],
            profile["identifiers"]["github"]["url"],
            profile["identifiers"]["google_scholar"]["url"],
            "https://www.instagram.com/lu.scientist/",
            "https://www.instagram.com/luescaladora/",
        ],
    }
    return f'<script type="application/ld+json">\n{json.dumps(schema, ensure_ascii=False, indent=2)}\n</script>'


def _iso_to_rfc2822(date_str: str) -> tuple[dt.datetime, str]:
    clean = (date_str or "").strip()
    parsed: dt.datetime | None = None
    for fmt in ("%Y-%m-%d", "%Y-%m"):
        try:
            parsed = dt.datetime.strptime(clean, fmt).replace(tzinfo=dt.timezone.utc)
            break
        except ValueError:
            continue
    if parsed is None:
        parsed = dt.datetime(2026, 11, 11, 0, 0, tzinfo=dt.timezone.utc)
    return parsed, format_datetime(parsed)


def render_rss_xml(
    notes: Iterable[NotePost],
    base_url: str,
    *,
    feed_nodes: Iterable[FeedNode] = (),
) -> str:
    base = base_url.rstrip("/")
    rss = ET.Element("rss", version="2.0")
    channel = ET.SubElement(rss, "channel")
    ET.SubElement(channel, "title").text = "Lu Freitas — Research Notes & Feed"
    ET.SubElement(channel, "link").text = f"{base}/notes/index.html"
    ET.SubElement(channel, "description").text = (
        "Unified feed of research notes, concept wiki entries, project hubs, and research logs by Lu Freitas."
    )
    ET.SubElement(channel, "language").text = "en"

    entries: list[tuple[dt.datetime, str, str, str, str, str]] = []
    for fn in feed_nodes:
        if not fn.visible or fn.from_private_vault or fn.target_href:
            continue
        pub_dt, pub_rfc = _iso_to_rfc2822(fn.event_date or fn.date)
        url = f"{base}/notes/feed/{fn.node_id}.html"
        desc = fn.summary.strip() or fn.subtitle.strip() or fn.title
        entries.append((pub_dt, fn.title, url, f"({fn.kind} · {fn.evidence_status}) {desc}", pub_rfc, fn.node_id))

    for post in notes:
        lang_label = "PT-BR" if post.lang.lower().startswith("pt") else "EN"
        pub_dt, pub_rfc = _iso_to_rfc2822(post.date)
        url = f"{base}/notes/posts/{post.slug}.html"
        entries.append(
            (
                pub_dt,
                f"[{lang_label}] {post.title}",
                url,
                f"({post.article_type} · {post.evidence_status}) {post.subtitle}",
                pub_rfc,
                post.slug,
            )
        )

    entries.sort(key=lambda e: (e[0], e[5]), reverse=True)
    last_build = entries[0][4] if entries else format_datetime(dt.datetime(2026, 12, 9, 0, 0, tzinfo=dt.timezone.utc))
    ET.SubElement(channel, "lastBuildDate").text = last_build

    for _dt, title, link, desc, pub_rfc, _key in entries:
        item = ET.SubElement(channel, "item")
        ET.SubElement(item, "title").text = title
        ET.SubElement(item, "link").text = link
        ET.SubElement(item, "guid", isPermaLink="true").text = link
        ET.SubElement(item, "description").text = desc
        ET.SubElement(item, "pubDate").text = pub_rfc

    return ET.tostring(rss, encoding="utf-8", xml_declaration=True).decode("utf-8")


def render_sitemap_xml(site_graph: SiteGraph, base_url: str) -> str:
    base_clean = base_url.rstrip("/")
    urls = []
    for s_node in site_graph.nodes.values():
        if not s_node.visible:
            continue
        loc = f"{base_clean}/" if s_node.rel_href == "index.html" else f"{base_clean}/{s_node.rel_href}"
        urls.append(f"  <url><loc>{html.escape(loc)}</loc></url>")
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )


def render_robots_txt(base_url: str) -> str:
    return f"User-agent: *\nAllow: /\nSitemap: {base_url.rstrip('/')}/sitemap.xml\n"


def render_pwa_manifest_json() -> str:
    """Emit standard iPhone/iPad standalone PWA Web App Manifest on Warm Vellum."""
    manifest = {
        "name": "Lu Freitas — Physics Research & Notes",
        "short_name": "Lu Physics",
        "start_url": "/notes/index.html",
        "scope": "/",
        "display": "standalone",
        "background_color": "#F4EFE3",
        "theme_color": "#F4EFE3",
        "icons": [
            {"src": "/assets/img/icons/icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "/assets/img/icons/icon-512.png", "sizes": "512x512", "type": "image/png"},
            {
                "src": "/assets/img/icons/icon-maskable-512.png",
                "sizes": "512x512",
                "type": "image/png",
                "purpose": "maskable",
            },
        ],
    }
    return json.dumps(manifest, indent=2) + "\n"


def extract_main_inner_html(full_html: str) -> str:
    """Extract inner HTML of `<main>` so template chrome edits do not perturb content hashes."""
    match = _MAIN_RE.search(full_html)
    return match.group(1).strip() if match else full_html.strip()


def compute_main_content_sha256(full_html: str) -> str:
    """Compute SHA-256 hex digest of rendered `<main>` HTML content."""
    inner = extract_main_inner_html(full_html)
    return hashlib.sha256(inner.encode("utf-8")).hexdigest()


def render_updates_json(
    items: list[dict[str, Any]],
    *,
    generated_at: str,
    build_id: str,
) -> str:
    """Render build-generated public course/note change manifest for standalone PWA diffing."""
    payload = {
        "schema_version": 1,
        "build_id": build_id,
        "generated_at": generated_at,
        "items": items,
    }
    return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
