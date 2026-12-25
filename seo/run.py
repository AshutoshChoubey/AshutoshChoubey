#!/usr/bin/env python3
"""World Gyan deterministic SEO, discoverability & accessibility audit for GitHub Profile repo."""
import argparse
import datetime
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
CFG = json.loads((ROOT / "site.config.json").read_text())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    rows = []

    def add(check, status, evidence):
        rows.append({"check": check, "status": status, "evidence": evidence})

    readme = (REPO / "README.md").read_text(encoding="utf-8", errors="replace")
    cfg = json.loads((REPO / "profile.config.json").read_text(encoding="utf-8"))
    name = cfg["identity"]["name"]
    headline = cfg["identity"]["headline"]

    add("readme-identity-text", "PASS" if name in readme and headline in readme else "FAIL",
        f"Plain-text identity '{name}' and headline '{headline}' present in README")
    imgs = re.findall(r"<img\b[^>]*>", readme, re.I)
    decorative_in_labeled_link = 0
    unlabeled = []
    for anchor in re.findall(r"<a\b[^>]*>([\s\S]*?)</a>", readme, re.I):
        a_imgs = re.findall(r"<img\b[^>]*>", anchor, re.I)
        has_label = any(re.search(r'alt\s*=\s*["\'][^"\']+["\']', i, re.I) for i in a_imgs)
        if has_label:
            decorative_in_labeled_link += sum(1 for i in a_imgs if re.search(r'alt\s*=\s*["\']\s*["\']', i, re.I))
    for i in imgs:
        has_alt_attr = re.search(r"\balt\s*=", i, re.I)
        non_empty = re.search(r'alt\s*=\s*["\'][^"\']+["\']', i, re.I)
        if not has_alt_attr:
            unlabeled.append(i)
        elif not non_empty and decorative_in_labeled_link == 0:
            unlabeled.append(i)
    md_imgs = re.findall(r"!\[([^\]]*)\]\([^)]+\)", readme)
    missing_md_alt = [m for m in md_imgs if not m.strip()]
    add("readme-image-alt", "PASS" if not unlabeled and not missing_md_alt else "FAIL",
        f"{len(imgs)} HTML img ({len(unlabeled)} missing alt, {decorative_in_labeled_link} decorative in labeled link), {len(md_imgs)} MD img ({len(missing_md_alt)} missing alt)")

    # Check local relative links in README resolve
    rel_links = re.findall(r'(?:src|href)=["\'](?!https?://|mailto:|#)([^"\']+)["\']', readme, re.I)
    md_links = re.findall(r'\]\((?!https?://|mailto:|#)([^)#]+)(?:#[^)]*)?\)', readme)
    broken = [lk for lk in set(rel_links + md_links) if not (REPO / lk.split("?")[0]).exists()]
    add("readme-local-links", "PASS" if not broken else "FAIL",
        f"{len(set(rel_links + md_links))} local refs; broken={broken[:5]}")

    # Check active/unsafe HTML tags
    unsafe = bool(re.search(r"<(?:script|iframe|object|embed)\b|javascript:|data:image/", readme, re.I))
    add("readme-no-active-embeds", "PASS" if not unsafe else "FAIL", "No script/iframe/object/embed/javascript URIs")

    # Check brand spelling & official domains
    has_typo = "worldgyaan" in readme.lower()
    add("brand-spelling", "PASS" if not has_typo else "FAIL", "No 'worldgyaan' spelling mismatch")

    canonical_refs = ("https://me.worldgyan.com/", "https://worldgyan.com/", "https://github.com/AshutoshChoubey")
    missing_refs = [u for u in canonical_refs if u not in readme]
    add("entity-cross-links", "PASS" if not missing_refs else "FAIL",
        f"Missing canonical entity links: {missing_refs}" if missing_refs else "All canonical entity cross-links present")

    # Check README semantic H1 heading (Markdown # or HTML <h1>)
    has_h1 = bool(re.search(r"^#\s+\S+", readme, re.M) or re.search(r"<h1\b[^>]*>[\s\S]*?(?:alt=[\"'][^\"']+|\w)", readme, re.I))
    add("readme-semantic-heading", "PASS" if has_h1 else "FAIL",
        "Semantic H1 heading present before H2 sections" if has_h1 else "No H1 heading in README")

    # Check SVG assets carry <title> or role/aria-label
    svgs = sorted((REPO / "assets").glob("*.svg")) if (REPO / "assets").is_dir() else []
    svg_missing_title = []
    for s in svgs:
        txt = s.read_text(encoding="utf-8", errors="replace")
        if "<title" not in txt.lower() and "aria-label" not in txt.lower():
            svg_missing_title.append(s.name)
    add("svg-accessibility-titles", "PASS" if not svg_missing_title else "FAIL",
        f"{len(svgs)} SVGs checked; missing <title>/aria-label: {len(svg_missing_title)} ({', '.join(svg_missing_title[:5])})")

    # Check docs internal markdown links
    docs_broken = []
    for md in (REPO / "docs").glob("*.md") if (REPO / "docs").is_dir() else []:
        t = md.read_text(encoding="utf-8", errors="replace")
        for target in re.findall(r'\]\((?!https?://|mailto:|#)([^)#]+)(?:#[^)]*)?\)', t):
            resolved = (md.parent / target.split("?")[0]).resolve()
            if not resolved.exists():
                docs_broken.append(f"{md.name}->{target}")
    add("docs-internal-links", "PASS" if not docs_broken else "FAIL",
        f"{len(docs_broken)} broken docs links: {docs_broken[:5]}")

    add("html-website-build", "N/A", "GitHub Profile README repository; no standalone web server/robots/sitemap")
    add("unlighthouse-lab", "N/A", "No standalone website build (portfolio website lives in ashutosh-kumar-choubey / me.worldgyan.com)")

    counts = {}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    report = {
        "schema": 2,
        "repo": CFG["repo_name"],
        "mode": "profile-offline",
        "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "summary": counts,
        "checks": rows,
    }
    output = json.dumps(report, indent=2) + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(output)
        if args.report.suffix == ".json":
            cells = "".join("<tr>" + "".join("<td>" + html.escape(str(r[k])) + "</td>" for k in ("check", "status", "evidence")) + "</tr>" for r in rows)
            args.report.with_suffix(".html").write_text(
                f'<!doctype html><html lang="en"><meta charset="utf-8"><title>SEO Profile Audit</title>'
                f'<h1>SEO Profile Audit: {html.escape(CFG["repo_name"])}</h1><p>{html.escape(json.dumps(counts))}</p>'
                f'<table><thead><tr><th>Check</th><th>Status</th><th>Evidence</th></tr></thead><tbody>{cells}</tbody></table></html>'
            )
    sys.stdout.write(output)
    return int(any(r["status"] in {"FAIL", "BLOCKED"} for r in rows))


if __name__ == "__main__":
    sys.exit(main())
