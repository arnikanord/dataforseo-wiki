#!/usr/bin/env python3
"""Linker + index generator for the DataForSEO LLM-wiki.

Idempotent. Re-runnable. Performs, in order:

  1. add_breadcrumbs  - insert/replace an "Up:" breadcrumb block after the
     frontmatter of every concept .md file.
  2. add_child_links  - append/replace a "## Pages in this section" block to
     every overview.md so it links to its children (turns overviews into hubs).
  3. add_sibling_links - append/replace a "## Related methods" block to every
     endpoint method file linking to the other methods of the same endpoint.
  4. write_folder_index - generate <folder>/index.md navigation hubs for every
     folder that contains concept .md files (directly or in subfolders).
  5. write_root_index   - regenerate the root index.md catalog, linking each
     category header to its category/index.md.

Auto-generated content is wrapped in <!-- AUTO:name -->...<!-- /AUTO:name -->
markers so re-runs replace, not duplicate. Folder index.md files are fully
regenerated each run.

Excluded (never treated as concepts): scripts/, root index.md, root log.md,
CLAUDE.md, README_HOW_TO.md, and any index.md (folder navigation).
"""
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent.parent
RESERVED_ROOT = {"index.md", "log.md"}
DOC_FILES = {"CLAUDE.md", "README_HOW_TO.md"}
SCRIPT_DIR = "scripts"

CATEGORY_ORDER = [
    "General",
    "serp",
    "backlinks",
    "keywords_data",
    "dataforseo_labs",
    "dataforseo_trends",
    "domain_analytics",
    "business_data",
    "content_analysis",
    "on_page",
    "app_data",
    "merchant",
    "databases",
    "ai_optimization",
    "appendix",
]

CATEGORY_BLURB = {
    "General": "Top-level orientation pages (overview, auth) for the DataForSEO API.",
    "serp": "Search Engine Results Page APIs: Google, Bing, Yahoo, Baidu, Naver, Seznam, YouTube.",
    "backlinks": "Backlink index, referrers, competitors, intersections, and bulk analytics.",
    "keywords_data": "Keyword search volume, suggestions, performance, and trends across engines.",
    "dataforseo_labs": "DataForSEO Labs aggregate analytics: competitors, intersections, ranked keywords, ideas.",
    "dataforseo_trends": "DataForSEO Trends exploration and demographics.",
    "domain_analytics": "Domain-level analytics: technologies and WHOIS.",
    "business_data": "Business listings, Google my business, hotel, and review APIs (Tripadvisor, Trustpilot, Pinterest).",
    "content_analysis": "Content analysis: summary, sentiment, phrase/category trends, rating distribution.",
    "on_page": "On-page content parsing and Lighthouse APIs.",
    "app_data": "App store data for Apple App Store and Google Play.",
    "merchant": "Merchant APIs: Amazon and Google product/ASIN/seller/review endpoints.",
    "databases": "Supported databases (locations, languages, errors, etc.) for Google, Bing, Amazon, App Store, Google Play.",
    "ai_optimization": "AI-optimized `.ai` responses and LLM scraper/mention endpoints for ChatGPT, Claude, Gemini, Perplexity.",
    "appendix": "Appendix reference material.",
}

METHOD_BASENAMES = {"live.md", "task_get.md", "task_post.md", "tasks_ready.md"}
METHOD_SUBFOLDERS = {"live", "task_get"}


# ---------- frontmatter + marked-section helpers ----------

def split_fm(text: str):
    """Return (frontmatter_block, body). frontmatter_block includes the
    opening and closing '---' lines and trailing newline; empty if none."""
    if not text.startswith("---"):
        return "", text
    m = re.match(r"^---\n.*?\n---\n", text, re.DOTALL)
    if not m:
        return "", text
    return m.group(0), text[m.end():]


def parse_frontmatter(text: str) -> dict:
    fm_block, _ = split_fm(text)
    if not fm_block:
        return {}
    inner = fm_block.strip("-\n")
    fm = {}
    for line in inner.splitlines():
        if ":" not in line:
            continue
        key, _, val = line.partition(":")
        val = val.strip()
        if val.startswith("[") and val.endswith("]"):
            val = val[1:-1]
        fm[key.strip()] = val
    return fm


def set_section(body: str, name: str, content: str, position: str) -> str:
    """Insert or replace a marked section in body. position: 'top' or 'append'."""
    open_m = f"<!-- AUTO:{name} -->"
    close_m = f"<!-- /AUTO:{name} -->"
    block = f"{open_m}\n{content}\n{close_m}"
    pattern = re.compile(
        re.escape(open_m) + r".*?" + re.escape(close_m), re.DOTALL
    )
    if pattern.search(body):
        return pattern.sub(block, body)
    if position == "top":
        return block + "\n\n" + body.lstrip("\n") if body.strip() else block + "\n"
    # append
    body = body.rstrip("\n") + "\n\n"
    return body + block + "\n"


def write_marked_file(path: Path, name: str, content: str, position: str):
    text = path.read_text(encoding="utf-8", errors="replace")
    fm, body = split_fm(text)
    new_body = set_section(body, name, content, position)
    path.write_text(fm + new_body, encoding="utf-8")


# ---------- file classification ----------

def is_concept_file(rel: str) -> bool:
    """A wiki concept .md file (not navigation, not docs, not scripts)."""
    if not rel.endswith(".md"):
        return False
    parts = rel.split("/")
    if parts[0] == SCRIPT_DIR:
        return False
    if rel in RESERVED_ROOT or rel in DOC_FILES:
        return False
    if os.path.basename(rel) == "index.md":
        return False
    return True


def all_concept_files():
    return sorted(
        p.relative_to(ROOT).as_posix()
        for p in ROOT.rglob("*.md")
        if is_concept_file(p.relative_to(ROOT).as_posix())
    )


# ---------- path helpers ----------

def rel_link(from_file: str, to_file: str) -> str:
    """Relative markdown link target from a file to another file (both repo-relative)."""
    start = str(PurePosixPath(from_file).parent)
    rel = os.path.relpath(to_file, start) if start != "." else to_file
    return rel.replace(os.sep, "/")


def pretty_name(s: str) -> str:
    return s.replace("_", " ").replace("-", " ")


# ---------- 1. breadcrumbs ----------

def breadcrumb_content(rel: str) -> str:
    parts = rel.split("/")
    crumbs = []
    # walk up ancestor directories looking for overview.md
    # parts[:-1] is the dir hierarchy of the file
    depth = len(parts) - 1
    for i in range(depth, 0, -1):
        # ancestor folder = parts[:i], look for overview.md there
        anc_overview = "/".join(parts[:i]) + "/overview.md"
        if (ROOT / anc_overview).exists() and anc_overview != rel:
            label = f"{pretty_name(parts[i - 1])} overview"
            link = rel_link(rel, anc_overview)
            crumbs.append(f"[{label}]({link})")
    # root index
    root_index_link = rel_link(rel, "index.md")
    crumbs.append(f"[index]({root_index_link})")
    return "Up: " + " · ".join(crumbs)


def add_breadcrumbs():
    n = 0
    for rel in all_concept_files():
        write_marked_file(ROOT / rel, "breadcrumbs", breadcrumb_content(rel), "top")
        n += 1
    return n


# ---------- 2. overview child-links ----------

def overview_children(rel: str):
    """(direct_files, subfolders) for the folder containing this overview.md."""
    folder = ROOT / PurePosixPath(rel).parent
    direct = []
    subfolders = []
    for child in sorted(folder.iterdir()):
        if child.name.startswith("."):
            continue
        if child.is_file() and child.suffix == ".md":
            if child.name in ("index.md", "overview.md"):
                continue  # skip navigation and self
            if is_concept_file(child.relative_to(ROOT).as_posix()):
                direct.append(child.name)
        elif child.is_dir():
            # skip scripts and folders with no concept content
            crel = child.relative_to(ROOT).as_posix()
            if crel == SCRIPT_DIR or crel.split("/")[0] == SCRIPT_DIR:
                continue
            if not folder_has_content(child):
                continue
            subfolders.append(child.name)
    return direct, subfolders


def child_links_content(rel: str) -> str:
    direct, subfolders = overview_children(rel)
    lines = ["## Pages in this section", ""]
    if not direct and not subfolders:
        lines.append("_No child pages recorded._")
        return "\n".join(lines)
    for name in direct:
        target = str(PurePosixPath(rel).parent / name)
        lines.append(f"- [{pretty_name(Path(name).stem)}]({rel_link(rel, target)})")
    for sub in subfolders:
        sub_overview = str(PurePosixPath(rel).parent / sub / "overview.md")
        sub_index = str(PurePosixPath(rel).parent / sub / "index.md")
        if (ROOT / sub_overview).exists():
            target = sub_overview
        else:
            target = sub_index
        lines.append(f"- [{pretty_name(sub)}]({rel_link(rel, target)})")
    return "\n".join(lines)


def add_child_links():
    n = 0
    for rel in all_concept_files():
        if os.path.basename(rel) != "overview.md":
            continue
        write_marked_file(ROOT / rel, "child-links", child_links_content(rel), "append")
        n += 1
    return n


# ---------- 3. sibling links for endpoint method files ----------

def is_method_file(rel: str) -> bool:
    base = os.path.basename(rel)
    if base in METHOD_BASENAMES:
        return True
    parts = rel.split("/")
    if len(parts) >= 2 and parts[-2] in METHOD_SUBFOLDERS:
        return True
    return False


def endpoint_dir(rel: str) -> PurePosixPath:
    parts = rel.split("/")
    if len(parts) >= 2 and parts[-2] in METHOD_SUBFOLDERS:
        # file lives in live/ or task_get/ -> endpoint dir is two levels up
        return PurePosixPath("/".join(parts[:-2]))
    return PurePosixPath("/".join(parts[:-1]))


def collect_endpoint_methods(endpoint: PurePosixPath):
    """All method .md files under the endpoint dir (direct + in live/ + task_get/)."""
    base = ROOT / endpoint
    methods = []
    if not base.is_dir():
        return methods
    for child in sorted(base.iterdir()):
        if child.is_file() and child.suffix == ".md" and child.name in METHOD_BASENAMES:
            methods.append(child.relative_to(ROOT).as_posix())
        elif child.is_dir() and child.name in METHOD_SUBFOLDERS:
            for sub in sorted(child.iterdir()):
                if sub.is_file() and sub.suffix == ".md" and sub.name != "index.md":
                    methods.append(sub.relative_to(ROOT).as_posix())
    return methods


def sibling_links_content(rel: str) -> str:
    endpoint = endpoint_dir(rel)
    methods = [m for m in collect_endpoint_methods(endpoint) if m != rel]
    overview = str(endpoint / "overview.md")
    lines = ["## Related methods", ""]
    if (ROOT / overview).exists():
        lines.append(f"- [overview]({rel_link(rel, overview)})")
    for m in methods:
        label = pretty_name(Path(m).stem)
        # distinguish live/ vs task_get/ variants
        if "/live/" in m:
            label = f"live · {label}"
        elif "/task_get/" in m:
            label = f"task get · {label}"
        lines.append(f"- [{label}]({rel_link(rel, m)})")
    if len(lines) == 2:
        lines.append("_No related methods._")
    return "\n".join(lines)


def add_sibling_links():
    n = 0
    for rel in all_concept_files():
        if not is_method_file(rel):
            continue
        write_marked_file(ROOT / rel, "sibling-links", sibling_links_content(rel), "append")
        n += 1
    return n


# ---------- 4. per-folder index.md ----------

def folder_has_content(folder: Path) -> bool:
    """True if folder or any descendant contains a concept .md file."""
    for p in folder.rglob("*.md"):
        if is_concept_file(p.relative_to(ROOT).as_posix()):
            return True
    return False


def folder_index_content(folder: Path) -> str:
    rel_folder = folder.relative_to(ROOT).as_posix()
    parts = rel_folder.split("/")
    title = " - ".join(pretty_name(p) for p in parts) + " - Index"
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"

    direct_files = []
    subfolders = []
    for child in sorted(folder.iterdir()):
        if child.name.startswith("."):
            continue
        if child.is_file() and child.suffix == ".md":
            if child.name == "index.md":
                continue
            if is_concept_file(child.relative_to(ROOT).as_posix()):
                direct_files.append(child.name)
        elif child.is_dir() and folder_has_content(child):
            subfolders.append(child.name)

    # Up link to parent index (or root index)
    parent_index = "/".join(parts[:-1] + ["index.md"]) if len(parts) > 1 else "index.md"
    up_link = rel_link(rel_folder + "/_index.md", parent_index) if parts else None
    # rel_link expects a file path; compute manually
    if len(parts) > 1:
        up_link = "../index.md"
    else:
        up_link = "../index.md"  # top-level category -> root index

    out = []
    out.append("---")
    out.append("type: Index")
    out.append(f"title: {title}")
    out.append(f"description: Navigation index for the {pretty_name(rel_folder)} section of the DataForSEO API wiki.")
    out.append("resource: https://docs.dataforseo.com/v3")
    out.append(f"tags: [index, {parts[0]}]")
    out.append(f"timestamp: {now}")
    out.append("---")
    out.append("")
    out.append(f"# {title}")
    out.append("")
    out.append(f"Up: [parent index]({up_link})")
    out.append("")
    if direct_files:
        out.append("## Pages")
        out.append("")
        for name in direct_files:
            target = str(PurePosixPath(rel_folder) / name)
            label = pretty_name(Path(name).stem)
            out.append(f"- [{label}]({name})")
        out.append("")
    if subfolders:
        out.append("## Subsections")
        out.append("")
        for sub in subfolders:
            sub_overview = str(PurePosixPath(rel_folder) / sub / "overview.md")
            sub_index = str(PurePosixPath(rel_folder) / sub / "index.md")
            target = "overview.md" if (ROOT / sub_overview).exists() else "index.md"
            out.append(f"- [{pretty_name(sub)}]({sub}/{target})")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def write_folder_indexes():
    n = 0
    for folder in sorted(ROOT.rglob("*")):
        if not folder.is_dir():
            continue
        rel = folder.relative_to(ROOT).as_posix()
        if rel == "." or rel == SCRIPT_DIR or rel.split("/")[0] == SCRIPT_DIR:
            continue
        if not folder_has_content(folder):
            continue
        (folder / "index.md").write_text(folder_index_content(folder), encoding="utf-8")
        n += 1
    return n


# ---------- 5. root index.md ----------

def build_root_index(concepts) -> str:
    by_cat = {}
    for rel, title, desc in concepts:
        cat = rel.split("/", 1)[0] if "/" in rel else "General"
        by_cat.setdefault(cat, []).append((rel, title, desc))

    cats = sorted(
        by_cat.keys(),
        key=lambda c: (CATEGORY_ORDER.index(c) if c in CATEGORY_ORDER else 100, c),
    )

    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
    out = []
    out.append("---")
    out.append("type: Index")
    out.append("title: DataForSEO API Wiki - Index")
    out.append("description: Navigation catalog of every concept page in the DataForSEO API wiki, grouped by category.")
    out.append("resource: https://docs.dataforseo.com/v3")
    out.append("tags: [index, navigation]")
    out.append(f"timestamp: {now}")
    out.append("---")
    out.append("")
    out.append("# DataForSEO API Wiki - Index")
    out.append("")
    out.append(
        "Content-oriented navigation catalog. Each entry links to a concept "
        "page with a one-line summary. Read this first to find relevant pages, "
        "then drill in. Category headers link to a per-category `index.md` hub "
        "for progressive disclosure."
    )
    out.append("")
    out.append(f"Total concept pages: **{len(concepts)}** across **{len(cats)}** categories.")
    out.append("")

    for cat in cats:
        items = by_cat[cat]
        if cat != "General":
            header = f"## [{cat}]({cat}/index.md)"
        else:
            header = "## General"
        out.append(header)
        out.append("")
        blurb = CATEGORY_BLURB.get(cat, "")
        if blurb:
            out.append(f"_{blurb}_")
            out.append("")

        has_subdirs = any("/" in rel for rel, _, _ in items)
        if has_subdirs and cat != "General":
            sub = {}
            root_items = []
            for rel, title, desc in items:
                rest = rel.split("/", 1)[1]
                if "/" in rest:
                    seg = rest.split("/", 1)[0]
                    sub.setdefault(seg, []).append((rel, title, desc))
                else:
                    root_items.append((rel, title, desc))
            for rel, title, desc in root_items:
                out.append(f"- [{title}]({rel})" + (f" - {desc}" if desc else ""))
            for seg in sorted(sub.keys()):
                out.append("")
                out.append(f"### [{cat}/{seg}]({cat}/{seg}/index.md)")
                for rel, title, desc in sub[seg]:
                    out.append(f"- [{title}]({rel})" + (f" - {desc}" if desc else ""))
        else:
            for rel, title, desc in items:
                out.append(f"- [{title}]({rel})" + (f" - {desc}" if desc else ""))
        out.append("")

    return "\n".join(out).rstrip() + "\n"


def write_root_index():
    concepts = []
    for rel in all_concept_files():
        fm = parse_frontmatter((ROOT / rel).read_text(encoding="utf-8", errors="replace"))
        title = fm.get("title") or Path(rel).stem
        desc = fm.get("description") or ""
        desc = desc.split("\n", 1)[0].strip()
        if desc.lower().startswith("documentation for ") and desc[len("documentation for "):].lower() == title.lower():
            desc = ""
        concepts.append((rel, title, desc))
    (ROOT / "index.md").write_text(build_root_index(concepts), encoding="utf-8")
    return len(concepts)


# ---------- main ----------

def main():
    bc = add_breadcrumbs()
    cl = add_child_links()
    sl = add_sibling_links()
    fi = write_folder_indexes()
    ri = write_root_index()
    print(
        f"breadcrumbs={bc} child_links={cl} sibling_links={sl} "
        f"folder_indexes={fi} root_concepts={ri}",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
