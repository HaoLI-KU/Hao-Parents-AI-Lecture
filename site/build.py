"""Build the family course site (Chinese at /, English at /en/) from topic Markdown."""
from html import escape, unescape
import hashlib
import json
from pathlib import Path
from shutil import copyfile, rmtree
import re
from urllib.parse import quote

from markdown import markdown

from i18n import DEFAULT_LANG, JS_KEYS, LANGS, MONTHS_EN, STRINGS

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
TOPICS_DIR = ROOT / "course/topics"
GALLERY_DIR = ROOT / "course/gallery"
SITE_URL = "https://haoli-ku.github.io/Hao-Parents-AI-Lecture/"
ROUTES = ("dad", "mom")
AUDIENCES = ("dad", "mom", "both")
ROUTE_CLASS = {"dad": "route-dad", "mom": "route-mom", "both": "route-both"}
NAV_ITEMS = (
    ("home", "nav_home", "index.html"),
    ("topics", "nav_topics", "topics/index.html"),
    ("dad", "nav_dad", "dad/index.html"),
    ("mom", "nav_mom", "mom/index.html"),
    ("gallery", "nav_gallery", "gallery/index.html"),
)
# 英文 frontmatter 只写这些字段，其余从中文文件读取（见 guidelines/translation.md）。
EN_TOPIC_FIELDS = ("title", "subtitle", "summary")
EN_SESSION_FIELDS = ("title", "summary")
EN_GALLERY_FIELDS = ("title", "summary", "alt", "original_alt", "image_credit",
                     "credit", "relation", "location", "medium")

LANG = DEFAULT_LANG
S = STRINGS[DEFAULT_LANG]


def set_lang(lang):
    global LANG, S
    LANG = lang
    S = STRINGS[lang]


def t(key, **values):
    text = S[key]
    return text.format(**values) if values else text


def count(key, n):
    forms = S[key].split("|")
    form = forms[0] if n == 1 or len(forms) == 1 else forms[1]
    return form.format(n=n)


def lang_up():
    """From a page's language root back to docs/ (where assets/ lives)."""
    return "../" * len(Path(LANGS[LANG]["dir"]).parts)


def compute_asset_version():
    digest = hashlib.sha1()
    sources = [ROOT / "site" / name for name in ("style.css", "ui.js", "search.js", "i18n.py")]
    sources.append(ROOT / "README.md")
    research = ROOT / "course" / "research"
    sources.extend(path for path in sorted((ROOT / "course").rglob("*.md")) if research not in path.parents)
    for path in sources:
        if path.is_file():
            digest.update(path.read_bytes())
    return digest.hexdigest()[:10]


ASSET_VERSION = compute_asset_version()


UNTRANSLATED_FIELDS = ("order", "audience", "status", "optional", "ai")


def source_hash(path):
    """Fingerprint of a Chinese source file, stored as zh_hash in its .en.md.

    Frontmatter fields that exist only in the Chinese file (UNTRANSLATED_FIELDS)
    are left out, so changing them does not mark the English version as stale.
    """
    text = Path(path).read_text(encoding="utf-8")
    match = re.match(r"(?s)^(---\s*\n)(.*?)(\n---)", text)
    if match:
        kept = [
            line for line in match.group(2).split("\n")
            if not re.match(rf"^({'|'.join(UNTRANSLATED_FIELDS)}):", line)
        ]
        text = match.group(1) + "\n".join(kept) + match.group(3) + text[match.end():]
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:10]


def english_path(path):
    path = Path(path)
    return path.with_name(path.stem + ".en.md")


def rel_prefix(path):
    """From a language-relative page path back to that language's root."""
    return "../" * (len(Path(path).parts) - 1)


def brand(prefix):
    return (
        f'<a class="brand" href="{prefix}index.html">'
        '<span class="brand-mark" aria-hidden="true">AI</span>'
        f'<span class="brand-text"><span class="brand-name">{t("site_name")}</span>'
        f'<span class="brand-role">{t("brand_role")}</span></span></a>'
    )


def parse_frontmatter(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"(?s)^---\s*\n(.*?)\n---\s*\n?(.*)$", text)
    if not match:
        raise SystemExit(f"{path} 缺少 frontmatter")
    metadata = {}
    for line in match.group(1).splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        key, separator, value = line.partition(":")
        if not separator:
            raise SystemExit(f"{path} 的 frontmatter 行无法解析：{line}")
        metadata[key.strip()] = value.strip().strip('"').strip("'")
    return metadata, match.group(2).strip()


def status_key(value):
    value = (value or "").strip()
    if value in ("active", "followup", "draft"):
        return value
    return "active"


def overlay_english(record, source, fields, body_key):
    """Replace translatable fields with the .en.md version when building English."""
    record["en_file"] = english_path(source)
    record["translated"] = record["en_file"].is_file()
    if LANG != "en" or not record["translated"]:
        return
    meta, body = parse_frontmatter(record["en_file"])
    for field in fields:
        if meta.get(field):
            record[field] = meta[field]
    if body_key:
        record[body_key] = body


def load_topics():
    topics = []
    if not TOPICS_DIR.is_dir():
        raise SystemExit("找不到 course/topics/")
    for directory in sorted(TOPICS_DIR.iterdir()):
        if not directory.is_dir():
            continue
        topic_file = directory / "topic.md"
        if not topic_file.is_file():
            raise SystemExit(f"专题目录缺少 topic.md：{directory}")
        meta, intro = parse_frontmatter(topic_file)
        for field in ("title", "subtitle", "summary", "order"):
            if not meta.get(field):
                raise SystemExit(f"{topic_file} 缺少 {field}")
        ai_value = (meta.get("ai") or "").strip()
        if ai_value not in ("", "practice"):
            raise SystemExit(f"{topic_file} 的 ai 只能是 practice")
        topic = {
            "slug": directory.name,
            "file": topic_file,
            "title": meta["title"],
            "subtitle": meta["subtitle"],
            "summary": meta["summary"],
            "order": int(meta["order"]),
            "optional": meta.get("optional", "false").lower() == "true",
            "ai": ai_value == "practice",
            "intro": intro,
        }
        overlay_english(topic, topic_file, EN_TOPIC_FIELDS, "intro")
        sessions = []
        for path in sorted(directory.glob("*.md")):
            if path.name == "topic.md" or path.name.endswith(".en.md"):
                continue
            number_match = re.match(r"(\d{2})-(.+)\.md$", path.name)
            if not number_match:
                raise SystemExit(f"讲次文件名要以 NN-slug.md 命名：{path}")
            session_meta, body = parse_frontmatter(path)
            audience = session_meta.get("audience", "")
            if audience not in AUDIENCES:
                raise SystemExit(f"{path} 的 audience 必须是 dad/mom/both")
            for field in ("title", "summary"):
                if not session_meta.get(field):
                    raise SystemExit(f"{path} 缺少 {field}")
            session = {
                "topic_slug": directory.name,
                "slug": path.stem,
                "file": path,
                "number": int(number_match.group(1)),
                "title": session_meta["title"],
                "audience": audience,
                "status": status_key(session_meta.get("status")),
                "summary": session_meta["summary"],
                "body": body,
            }
            overlay_english(session, path, EN_SESSION_FIELDS, "body")
            session["topic"] = topic["title"]
            sessions.append(session)
        if not sessions:
            raise SystemExit(f"{directory} 里没有讲次文件")
        numbers = [item["number"] for item in sessions]
        if len(numbers) != len(set(numbers)):
            raise SystemExit(f"{directory} 讲次编号重复：{numbers}")
        sessions.sort(key=lambda item: item["number"])
        topic["sessions"] = sessions
        topic["audiences"] = sorted({item["audience"] for item in sessions})
        topics.append(topic)
    orders = [topic["order"] for topic in topics]
    if len(orders) != len(set(orders)):
        raise SystemExit(f"专题 order 重复：{orders}")
    topics.sort(key=lambda topic: topic["order"])
    return topics


def audience_name(audience):
    return t(f"audience_{audience}")


def topic_audience_label(topic):
    audiences = set(topic["audiences"])
    if audiences == {"both"}:
        return audience_name("both")
    if audiences == {"dad", "mom"}:
        return t("audience_dad_mom")
    return audience_name(topic["audiences"][0])


def ai_suffix(topic):
    return f' · <span class="topic-ai">{escape(t("ai_label"))}</span>' if topic["ai"] else ""


def session_path(session):
    return f"topics/{session['topic_slug']}/{session['slug']}.html"


def topic_path(topic):
    return f"topics/{topic['slug']}/index.html"


def audience_matches(session, route):
    return session["audience"] == "both" or session["audience"] == route


def sessions_for(topics, route):
    return [
        (topic, [item for item in topic["sessions"] if audience_matches(item, route)])
        for topic in topics
        if any(audience_matches(item, route) for item in topic["sessions"])
    ]


def language_switch(path, prefix):
    to_docs = prefix + lang_up()
    links = []
    for code, info in LANGS.items():
        current = ' aria-current="true"' if code == LANG else ""
        links.append(
            f'<a href="{to_docs}{info["dir"]}{path}" hreflang="{info["html"]}" lang="{info["html"]}"'
            f' title="{info["name"]}"{current}>{info["label"]}</a>'
        )
    return f'<nav class="lang-switch" aria-label="{t("lang_switch")}">{"".join(links)}</nav>'


def write_page(path, title, description, body, active, route=None,
               page_type="page", scripts=()):
    output = DOCS / LANGS[LANG]["dir"] / path
    output.parent.mkdir(parents=True, exist_ok=True)
    prefix = rel_prefix(path)
    assets = prefix + lang_up()
    relative = output.relative_to(DOCS)
    parent = relative.parent.as_posix()
    page_dir = "" if parent == "." else parent + "/"
    page_url = SITE_URL + relative.as_posix()
    nav = []
    for key, label, href in NAV_ITEMS:
        attributes = f' href="{prefix}{href}"'
        if active == key:
            attributes += ' class="is-active"'
            attributes += ' aria-current="page"' if page_type in ("home", "topics", "path", "gallery") else ' aria-current="true"'
        nav.append(f"<a{attributes}>{t(label)}</a>")
    footer_nav = "".join(
        f'<a href="{prefix}{href}">{t(label)}</a>'
        for _, label, href in NAV_ITEMS + (("search", "nav_search", "search.html"),)
    )
    footer_nav += f'<a href="{page_url}" target="_blank" rel="noopener">{t("open_in_browser")}</a>'
    alternates = "\n".join(
        f'<link rel="alternate" hreflang="{info["html"]}" href="{SITE_URL}{info["dir"]}{path}">'
        for info in LANGS.values()
    )
    alternates += f'\n<link rel="alternate" hreflang="x-default" href="{SITE_URL}{path}">'
    js_strings = json.dumps({key: S[key] for key in JS_KEYS}, ensure_ascii=False)
    embed = f'''<script data-embed-nav>
(function () {{
  var site = "{SITE_URL}";
  var dir = "{page_dir}";
  var embedded = false;
  try {{ embedded = window.top !== window.self; }} catch (error) {{ embedded = true; }}
  if (!embedded) return;
  var base = document.createElement("base");
  base.href = site + dir;
  document.head.appendChild(base);
  document.addEventListener("click", function (event) {{
    if (event.button !== 0 || event.defaultPrevented || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    var link = event.target && event.target.closest ? event.target.closest("a[href]") : null;
    if (!link || link.hasAttribute("download")) return;
    if (link.target && link.target !== "_self") return;
    var href = link.getAttribute("href");
    if (!href || href.charAt(0) === "#" || /^(?:[a-z][a-z0-9+.-]*:|\\/\\/)/i.test(href)) return;
    event.preventDefault();
    window.location.assign(new URL(href, site + dir).href);
  }}, true);
}})();
</script>'''
    body_class = f"page-{page_type}"
    if route:
        body_class += f" route-{route}"
    site_full = t("site_full")
    document_title = title if title == site_full else f"{title} · {site_full}"
    script_tags = "".join(
        f'<script defer src="{assets}assets/{name}?v={ASSET_VERSION}"></script>' for name in ("ui.js",) + tuple(scripts)
    )
    html_lang = LANGS[LANG]["html"]
    output.write_text(
        f'''<!doctype html>
<html lang="{html_lang}" data-page-dir="{page_dir}" data-page-path="{relative.as_posix()}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(document_title)}</title>
<meta name="description" content="{escape(description)}">
<meta name="theme-color" content="#f7f6f2">
{alternates}
{embed}
<script>window.courseStrings = {js_strings};</script>
<link rel="icon" href="{assets}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{assets}assets/style.css?v={ASSET_VERSION}">
</head>
<body class="{body_class}">
<a class="skip-link" href="#main">{t("skip")}</a>
<header class="site-header" data-site-header>
<div class="wrap header-inner">
{brand(prefix)}
<nav class="site-nav" id="siteNav" aria-label="{t("main_nav")}">{''.join(nav)}</nav>
<form class="header-search" action="{prefix}search.html" method="get" role="search">
<label class="sr-only" for="header-q">{t("search_label")}</label>
<input id="header-q" name="q" type="search" placeholder="{t("search_label")}" autocomplete="off">
<button type="submit">{t("search_button")}</button>
</form>
{language_switch(path, prefix)}
<button class="menu-toggle" type="button" aria-label="{t("menu_open")}" aria-expanded="false" aria-controls="siteNav"><span class="menu-icon" aria-hidden="true"></span></button>
</div>
</header>
<main id="main">{body}</main>
<footer class="site-footer"><div class="wrap footer-inner">
<div class="footer-brand"><span class="brand-mark" aria-hidden="true">AI</span><span><strong>{site_full}</strong><small>{t("tagline")}</small></span></div>
<nav class="footer-nav" aria-label="{t("footer_nav")}">{footer_nav}</nav>
<p class="footer-copy" lang="{html_lang}">© 2026 Hao Li · <a href="mailto:hli@sdu.dk">hli@sdu.dk</a> · {t("footer_content")} <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a> · {t("footer_code")} <a href="https://github.com/HaoLI-KU/Hao-Parents-AI-Lecture/blob/main/LICENSE" target="_blank" rel="noopener">MIT</a></p>
</div></footer>
{script_tags}
</body>
</html>
''',
        encoding="utf-8",
    )


def markdown_html(text):
    return markdown(text, extensions=["tables", "fenced_code", "sane_lists"])


def plain(text):
    html = markdown_html(text)
    html = re.sub(r"<[^>]+>", " ", html)
    return " ".join(unescape(html).split())


def prompt_block(match):
    return (
        '<div class="prompt"><div class="prompt-head">'
        f'<span class="prompt-label">{t("prompt_label")}</span>'
        f'<button class="prompt-copy" type="button" aria-label="{t("copy_aria")}">{t("copy")}</button>'
        f'</div><pre><code class="language-text">{match.group(1)}</code></pre></div>'
    )


def render_body(source, level, route, prefix, source_path):
    html = markdown_html(source)
    html = resolve_links(html, route, prefix, source_path)
    counter = iter(range(1, 1000))
    tag = "h3" if level == 3 else "h2"
    html = re.sub(
        rf"<{tag}>(.*?)</{tag}>",
        lambda match: f'<h2 id="step-{next(counter)}">{match.group(1)}</h2>',
        html,
        flags=re.S,
    )
    html = re.sub(r"(<table>.*?</table>)", r'<div class="table-wrap">\1</div>', html, flags=re.S)
    html = re.sub(
        r"<li>\[ \]\s*(.*?)</li>",
        r'<li class="task"><span class="task-box" aria-hidden="true"></span><span class="task-text">\1</span></li>',
        html,
        flags=re.S,
    )
    html = re.sub(
        r"<li>\[[xX]\]\s*(.*?)</li>",
        r'<li class="task is-done"><span class="task-box" aria-hidden="true"></span><span class="task-text">\1</span></li>',
        html,
        flags=re.S,
    )
    html = re.sub(
        r'<pre><code class="language-text">(.*?)</code></pre>',
        prompt_block,
        html,
        flags=re.S,
    )
    html = re.sub(
        r'<a href="(https?://[^"]+)"',
        r'<a href="\1" target="_blank" rel="noopener"',
        html,
    )
    return html


def toc_label(label):
    return re.sub(r"^[0-9]+[.、]\s*", "", label)


def toc_html(headings):
    return "".join(
        f'<a href="#step-{position}"><span class="toc-num">{position:02}</span><span>{escape(toc_label(label))}</span></a>'
        for position, label in enumerate(headings, 1)
    )


def display_gallery_date(value):
    match = re.fullmatch(r"(\d{4})-(\d{2})(?:-(\d{2}))?", value.strip())
    if match:
        month = int(match.group(2))
        return t("date_month", year=match.group(1), month=month, month_name=MONTHS_EN[month - 1])
    return value.strip()


def gallery_asset(value):
    """Gallery frontmatter uses source paths; assets/site/* is published at assets/*."""
    value = value.strip()
    if value.startswith("assets/site/"):
        return "assets/" + value[len("assets/site/"):]
    return value


def parse_gallery():
    items = []
    if not GALLERY_DIR.is_dir():
        return items
    required = ("title", "date", "summary", "image", "alt", "credit")
    for path in sorted(GALLERY_DIR.glob("*.md")):
        if path.name.endswith(".en.md"):
            continue
        metadata, body = parse_frontmatter(path)
        missing = [key for key in required if not metadata.get(key)]
        if missing:
            raise SystemExit(f"{path} 缺少 frontmatter 字段：{', '.join(missing)}")
        for key in ("image", "original_image", "peek_image"):
            if metadata.get(key):
                source = ROOT / metadata[key]
                if not source.is_file():
                    raise SystemExit(f"{path} 的 {key} 不存在：{metadata[key]}")
                metadata[key] = gallery_asset(metadata[key])
        item = dict(metadata)
        item["slug"] = path.stem
        item["file"] = path
        item["body"] = body
        overlay_english(item, path, EN_GALLERY_FIELDS, "body")
        item["date_label"] = display_gallery_date(item["date"])
        items.append(item)
    items.sort(key=lambda item: item["date"], reverse=True)
    return items


def gallery_credit(item):
    relation = item.get("relation", "").strip()
    credit = item.get("credit", "").strip()
    return f"{relation}{t('credit_join')}{credit}" if relation else credit


def gallery_details(item):
    fields = ("affiliation",) if LANG == "en" else ("credit_en", "affiliation")
    return [item[key] for key in fields if item.get(key)]


def gallery_credit_line(item):
    details = gallery_details(item)
    credit = gallery_credit(item)
    return credit + (t("detail_wrap", items=t("detail_join").join(details)) if details else "")


def image_credit(item):
    return item.get("image_credit") or t("image_credit_default")


def gallery_index(items):
    cards = []
    for item in items:
        image = "../" + lang_up() + item["image"]
        cards.append(f'''<a class="gallery-card" href="{item['slug']}.html">
<figure class="gallery-card-art"><img src="{escape(image)}" alt="{escape(item['alt'])}" loading="lazy"></figure>
<div class="gallery-card-copy">
<p class="eyebrow">{t("gallery")} · {escape(item['date_label'])}</p>
<h2>{escape(item['title'])}</h2>
<p>{escape(item['summary'])}</p>
<p class="gallery-credit">{escape(t("gallery_credit_line", credit=gallery_credit(item), image_credit=image_credit(item)))}</p>
<span class="route-enter">{t("see_drawing")} <span aria-hidden="true">→</span></span>
</div>
</a>''')
    empty = ""
    if not cards:
        empty = f'<p class="empty-state">{t("gallery_empty")}</p>'
    body = f'''<section class="hero hero-route"><div class="wrap">
<p class="eyebrow">{t("gallery")}</p>
<h1>{t("gallery")}</h1>
<p class="lead">{t("gallery_lead")}</p>
</div></section>
<section class="wrap lesson-section">
<div class="gallery-grid{' is-single' if len(items) == 1 else ''}">{''.join(cards)}</div>
{empty}
</section>'''
    write_page("gallery/index.html", t("gallery"), t("gallery_description"),
               body, "gallery", page_type="gallery")


def gallery_pager(items, item):
    position = items.index(item)
    previous = items[position - 1] if position > 0 else None
    following = items[position + 1] if position + 1 < len(items) else None

    def pager_link(target, label):
        if target is None:
            return '<span class="pager-link is-empty" aria-hidden="true"></span>'
        return (
            f'<a class="pager-link" href="{target["slug"]}.html">'
            f'<span class="pager-label">{label}</span>'
            f'<span class="pager-title">{escape(target["title"])}</span></a>'
        )

    return f'''<nav class="lesson-pager" aria-label="{t("gallery_nav")}">
{pager_link(previous, t("previous_item"))}
<a class="pager-link pager-home" href="index.html"><span class="pager-label">{t("gallery")}</span><span class="pager-title">{t("back_to_gallery")}</span></a>
{pager_link(following, t("next_item"))}
</nav>'''


def gallery_page(item, items):
    credit = gallery_credit(item)
    lineart_credit = image_credit(item)
    email = item.get("email", "").strip()
    email_html = f'<a href="mailto:{escape(email)}">{escape(email)}</a>' if email else ""
    details = gallery_details(item)
    ack_detail = t("detail_wrap", items=t("detail_join").join(details)) if details else ""
    up = "../" + lang_up()
    image = up + item["image"]
    original_image = up + item["original_image"] if item.get("original_image") else ""
    original_alt = item.get("original_alt") or t("original_alt_default")
    peek_source = item.get("peek_image") or item.get("original_image")
    peek_image = up + peek_source if peek_source else ""
    vector_caption = t("vector_caption", image_credit=lineart_credit)
    original_caption = t("original_caption", credit=item["credit"])
    meta_rows = []
    for label, value in (
        (t("meta_original"), escape(t("meta_original_value", credit=credit))),
        (t("meta_lineart"), escape(lineart_credit)),
        (t("meta_date"), escape(item["date_label"])),
        (t("meta_location"), escape(item.get("location", ""))),
        (t("meta_medium"), escape(item.get("medium", ""))),
        (t("meta_contact"), email_html),
    ):
        if value:
            meta_rows.append(f"<div><dt>{label}</dt><dd>{value}</dd></div>")

    if original_image:
        art = f'''<figure class="gallery-art is-original">
<span class="gallery-peek gallery-peek-vector" aria-hidden="true"><img src="{escape(image)}" alt=""></span>
<span class="gallery-peek gallery-peek-original" aria-hidden="true"><img src="{escape(peek_image)}" alt="" loading="lazy" decoding="async"></span>
<button class="gallery-switch is-original" type="button" aria-pressed="true" aria-label="{t("gallery_switch")}"
        data-gallery-switch
        data-vector-caption="{escape(vector_caption)}"
        data-original-caption="{escape(original_caption)}">
<span class="gallery-stack">
<img class="gallery-layer gallery-layer-vector" src="{escape(image)}" alt="{escape(item['alt'])}">
<img class="gallery-layer gallery-layer-original" src="{escape(original_image)}" alt="{escape(original_alt)}" loading="lazy" decoding="async">
</span>
<span class="gallery-caption"><span data-gallery-caption aria-live="polite">{escape(original_caption)}</span><span class="gallery-hint">{t("click_to_switch")}</span></span>
</button>
</figure>'''
    else:
        art = f'''<figure class="gallery-art">
<img src="{escape(image)}" alt="{escape(item['alt'])}">
<figcaption>{escape(vector_caption)}</figcaption>
</figure>'''

    body_html = markdown_html(item["body"]) if item.get("body") else ""
    copy_html = f'<div class="gallery-copy">{body_html}</div>' if body_html else ""
    body = f'''<article class="gallery-page" id="gallery"><div class="wrap">
<nav class="breadcrumb" aria-label="{t("breadcrumb")}"><a href="../index.html">{t("nav_home")}</a><span aria-hidden="true">/</span><a href="index.html">{t("gallery")}</a><span aria-hidden="true">/</span><span>{escape(item['title'])}</span></nav>
<header class="gallery-hero">
<p class="eyebrow">{t("gallery")} · {escape(item['date_label'])}</p>
<h1>{escape(item['title'])}</h1>
<p class="lead">{escape(item['summary'])}</p>
</header>
<div class="gallery-layout">
{art}
<div class="gallery-side">
<div class="acknowledgement">
<p class="eyebrow">{t("thanks")}</p>
<p>{t("ack_drawing", credit=escape(credit), detail=escape(ack_detail), date=escape(item['date_label']))}</p>
<p>{t("ack_lineart")}</p>
</div>
<dl class="gallery-meta">{''.join(meta_rows)}</dl>
{copy_html}
</div>
</div>
{gallery_pager(items, item)}
</div></article>'''
    write_page(f"gallery/{item['slug']}.html", item['title'], item['summary'], body,
               "gallery", page_type="gallery")
    return {
        "title": item['title'],
        "heading": t("gallery"),
        "text": " ".join(value for value in (
            plain(item['body']), gallery_credit_line(item), item.get('image_credit', ''),
            item.get('affiliation', ''), item.get('email', ''), item.get('location', ''),
            item.get('medium', ''),
        ) if value),
        "url": f"gallery/{item['slug']}.html#gallery",
        "route": "gallery",
        "routeName": t("gallery"),
        "status": "active",
    }


def split_sections(body, level):
    pattern = r"(?m)^%s (.+)$" % ("#" * level)
    parts = re.split(pattern, body.strip())
    intro = parts[0].strip()
    headings = parts[1::2]
    bodies = parts[2::2]
    return intro, list(zip(headings, bodies))


def copy_asset(url, source_path):
    asset = (source_path.parent / url).resolve()
    try:
        relative = asset.relative_to(ROOT / "assets")
    except ValueError:
        raise SystemExit(f"练习素材不在 assets/ 下：{url}")
    if not asset.is_file():
        raise SystemExit(f"课稿引用的练习素材不存在：{asset}")
    destination = DOCS / "assets" / relative
    destination.parent.mkdir(parents=True, exist_ok=True)
    copyfile(asset, destination)
    return relative.as_posix()


def resolve_links(html, route, prefix, source_path):
    assets = prefix + lang_up()

    def repl(match):
        attribute, url = match.group(1), unescape(match.group(2))
        if "/assets/topics/" in url:
            relative = copy_asset(url, source_path)
            if attribute == "src":
                return f'src="{assets}assets/{relative}"'
            suffix = "" if relative.lower().endswith((".html", ".htm")) else " download"
            return f'href="{assets}assets/{relative}"{suffix}'
        if "://" in url or url.startswith("mailto:"):
            return match.group(0)
        if ".md" in url and attribute == "href":
            path_part, _, fragment = url.partition("#")
            target = (source_path.parent / path_part).resolve()
            try:
                relative = target.relative_to(ROOT / "course")
            except ValueError:
                raise SystemExit(f"课稿里的 Markdown 链接跳出 course/：{url}")
            parts = relative.parts
            stem = Path(parts[-1]).name.removesuffix(".en.md").removesuffix(".md")
            if parts[0] == "topics" and len(parts) >= 3:
                new = f"topics/{parts[1]}/{'index' if stem == 'topic' else stem}.html"
            elif parts[0] == "gallery":
                new = f"gallery/{stem}.html"
            else:
                raise SystemExit(f"无法解析的 Markdown 链接：{url}")
            if fragment:
                new += f"#{fragment}"
            return f'href="{prefix}{new}"'
        return match.group(0)

    return re.sub(r'(href|src)="([^"]+)"', repl, html)


def session_label(session):
    return t("lesson_n", n=session["number"])


def status_chip(session):
    if session["status"] in ("followup", "draft"):
        return f'<span class="chip chip-status">{t("status_" + session["status"])}</span>'
    return ""


def audience_chip(session):
    return f'<span class="chip audience-chip audience-{session["audience"]}">{audience_name(session["audience"])}</span>'


def topic_eyebrow(topic, n=None):
    n = len(topic["sessions"]) if n is None else n
    return t("topic_eyebrow", count=count("lessons_count", n), audience=topic_audience_label(topic)) + ai_suffix(topic)


def topic_card(topic, prefix="", href=None):
    optional = f'<span class="chip chip-optional">{t("optional")}</span>' if topic["optional"] else ""
    target = href or f"{prefix}{topic_path(topic)}"
    return f'''<a class="topic-card" href="{target}">
<span class="topic-index" aria-hidden="true">{topic['order']:02d}</span>
<p class="eyebrow">{topic_eyebrow(topic)}</p>
<h2>{escape(topic['title'])}</h2>
<p class="topic-subtitle">{escape(topic['subtitle'])}</p>
<p class="topic-summary">{escape(topic['summary'])}</p>
<p class="topic-tags">{optional}</p>
<span class="route-enter">{t("open_topic")} <span aria-hidden="true">→</span></span>
</a>'''


def session_row(session, prefix, local=False):
    target = f"{session['slug']}.html" if local else f"{prefix}{session_path(session)}"
    return (
        f'<a class="lesson-row" href="{target}">'
        f'<span class="lesson-num">{session_label(session)}</span>'
        f'<span class="lesson-main"><span class="lesson-title">{escape(session["title"])}</span>'
        f'<span class="lesson-tags">{audience_chip(session)}{status_chip(session)}</span></span>'
        f'<span class="lesson-arrow" aria-hidden="true">→</span></a>'
    )


def total_sessions(topics):
    return sum(len(topic["sessions"]) for topic in topics)


def topic_index(topics):
    cards = "".join(topic_card(topic, href=f"{topic['slug']}/index.html") for topic in topics)
    routes = S["routes"]
    body = f'''<section class="hero hero-route"><div class="wrap">
<p class="eyebrow">{t("topics_eyebrow")}</p>
<h1>{t("topics_title")}</h1>
<p class="lead">{t("topics_lead")}</p>
<p class="hero-meta"><span class="chip">{count("topics_count", len(topics))}</span><span class="chip">{count("lessons_count", total_sessions(topics))}</span></p>
</div></section>
<section class="wrap lesson-section"><div class="topic-grid">{cards}</div></section>
<section class="wrap lesson-section"><div class="section-head"><div class="section-title"><p class="eyebrow">{t("learning_path")}</p><h2>{t("by_person")}</h2></div></div>
<div class="path-grid">
<a class="path-card route-dad" href="../dad/index.html"><p class="eyebrow">{t("audience_dad")}</p><h2>{routes["dad"]["title"]}</h2><p>{t("path_card_dad")}</p><span class="route-enter">{t("open_path")} →</span></a>
<a class="path-card route-mom" href="../mom/index.html"><p class="eyebrow">{t("audience_mom")}</p><h2>{routes["mom"]["title"]}</h2><p>{t("path_card_mom")}</p><span class="route-enter">{t("open_path")} →</span></a>
</div></section>'''
    write_page("topics/index.html", t("topics_title"), t("topics_description"),
               body, "topics", page_type="topics")


def topic_page(topic):
    rows = "".join(session_row(item, "", local=True) for item in topic["sessions"])
    optional = f'<span class="chip chip-optional">{t("optional_topic")}</span>' if topic["optional"] else ""
    intro = render_body(topic["intro"], 2, "topics", "../../", topic["file"]) if topic["intro"] else ""
    lessons = count("lessons_count", len(topic["sessions"]))
    body = f'''<section class="hero hero-route route-{topic['audiences'][0] if len(topic['audiences']) == 1 else 'both'}"><div class="wrap">
<nav class="breadcrumb" aria-label="{t("breadcrumb")}"><a href="../../index.html">{t("nav_home")}</a><span aria-hidden="true">/</span><a href="../index.html">{t("nav_topics")}</a><span aria-hidden="true">/</span><span>{escape(topic['title'])}</span></nav>
<p class="eyebrow">{topic_eyebrow(topic)}</p>
<h1>{escape(topic['title'])}</h1>
<p class="lead">{escape(topic['subtitle'])}</p>
<p>{escape(topic['summary'])}</p>
<p class="hero-meta"><span class="chip">{lessons}</span>{optional}</p>
</div></section>
<section class="wrap lesson-section"><div class="section-head"><div class="section-title"><p class="eyebrow">{t("lessons")}</p><h2>{t("in_order")}</h2></div><span class="section-note">{lessons}</span></div>
<div class="lesson-list">{rows}</div>
</section>{(f'<section class="wrap lesson-section topic-intro"><div class="section-title"><h2>{t("topic_about")}</h2></div>' + intro + '</section>') if intro else ''}'''
    write_page(f"topics/{topic['slug']}/index.html", topic["title"], topic["summary"],
               body, "topics", page_type="topics")


def path_page(route, topics):
    meta = S["routes"][route]
    groups = sessions_for(topics, route)
    sections = []
    for topic, items in groups:
        rows = "".join(session_row(item, "../") for item in items)
        optional = f'<span class="chip chip-optional">{t("optional")}</span>' if topic["optional"] else ""
        sections.append(f'''<section class="wrap lesson-section path-section">
<div class="section-head"><div class="section-title"><p class="eyebrow">{t("topic")} · {count("lessons_count", len(items))}{ai_suffix(topic)}</p>
<h2><a href="../{topic_path(topic)}">{escape(topic['title'])}</a></h2><p class="section-intro">{escape(topic['subtitle'])}</p></div><span class="section-note">{optional}</span></div>
<div class="lesson-list">{rows}</div></section>''')
    total = len({item["slug"] for _, items in groups for item in items})
    optional_count = sum(1 for topic, items in groups if topic["optional"] for _ in items)
    optional_chip = f'<span class="chip chip-optional">{count("optional_lessons_count", optional_count)}</span>' if optional_count else ""
    body = f'''<section class="hero hero-route route-{route}"><div class="wrap">
<p class="eyebrow">{escape(t("path_eyebrow", focus=meta['focus']))}</p>
<h1>{meta['title']}</h1>
<p class="lead">{meta['blurb']}</p>
<p class="hero-meta"><span class="chip">{count("lessons_count", total)}</span><span class="chip">{count("topics_count", len(groups))}</span>{optional_chip}</p>
</div></section>
{''.join(sections)}
<section class="wrap lesson-section"><div class="section-head"><div class="section-title"><p class="eyebrow">{t("all")}</p><h2>{t("browse_by_topic")}</h2></div></div>
<a class="overview-card" href="../topics/index.html"><p class="eyebrow">{t("topic")}</p><h2>{count("topics_count", len(topics))}</h2><p>{t("overview_text")}</p><span class="route-enter">{t("open_overview")} →</span></a>
</section>'''
    write_page(f"{route}/index.html", meta["title"], meta["blurb"], body, route, page_type="path")


def session_pager(topic, session):
    items = topic["sessions"]
    position = items.index(session)
    previous = items[position - 1] if position > 0 else None
    following = items[position + 1] if position + 1 < len(items) else None

    def link(target, label):
        if target is None:
            return '<span class="pager-link is-empty" aria-hidden="true"></span>'
        return (
            f'<a class="pager-link" href="{target["slug"]}.html">'
            f'<span class="pager-label">{label}</span>'
            f'<span class="pager-title">{session_label(target)} · {escape(target["title"])}</span></a>'
        )

    return f'''<nav class="lesson-pager" aria-label="{t("lesson_nav")}">
{link(previous, t("previous_lesson"))}
<a class="pager-link pager-home" href="index.html"><span class="pager-label">{t("topic")}</span><span class="pager-title">{escape(t("back_to", title=topic['title']))}</span></a>
{link(following, t("next_lesson"))}
</nav>'''


def session_page(topic, session):
    intro, sections = split_sections(session["body"], 3)
    headings = [heading for heading, _ in sections]
    content = render_body(session["body"], 3, session["audience"], "../../", session["file"])
    toc_block = ""
    layout_class = "lesson-layout no-toc"
    if headings:
        layout_class = "lesson-layout"
        toc_block = f'<aside class="toc" aria-label="{t("steps_in_lesson")}"><p class="toc-title">{t("steps_in_lesson")}</p><nav class="toc-nav">{toc_html(headings)}</nav></aside>'
    audience = audience_name(session["audience"])
    eyebrow = t("lesson_eyebrow", topic=escape(topic['title']), lesson=session_label(session), audience=audience)
    body = f'''<article class="lesson-page {ROUTE_CLASS[session["audience"]]}"><div class="wrap">
<nav class="breadcrumb" aria-label="{t("breadcrumb")}"><a href="../../index.html">{t("nav_home")}</a><span aria-hidden="true">/</span><a href="../index.html">{t("nav_topics")}</a><span aria-hidden="true">/</span><a href="index.html">{escape(topic['title'])}</a><span aria-hidden="true">/</span><span>{session_label(session)}</span></nav>
<header class="lesson-hero">
<p class="eyebrow">{eyebrow}{status_chip(session)}</p>
<h1>{escape(session['title'])}</h1>
<p class="lesson-summary">{escape(session['summary'])}</p>
</header>
<div class="{layout_class}">
{toc_block}
<div class="lesson-body" id="session">{content}</div>
</div>
{session_pager(topic, session)}
</div></article>'''
    write_page(f"topics/{topic['slug']}/{session['slug']}.html", session["title"],
               session["summary"], body, "topics", route=session["audience"],
               page_type="session")


def search_entries_for_session(topic, session):
    intro, sections = split_sections(session["body"], 3)
    entries = []
    for index, (heading, text) in enumerate(sections, start=1):
        entries.append({
            "topic": topic["slug"],
            "topicName": topic["title"],
            "audience": session["audience"],
            "audienceName": audience_name(session["audience"]),
            "number": session["number"],
            "title": session["title"],
            "step": heading,
            "text": plain(f"{intro} {text}")[:1200],
            "url": f"topics/{topic['slug']}/{session['slug']}.html#step-{index}",
            "status": session["status"],
        })
    return entries


def home(topics, gallery):
    assets = lang_up()
    route_cards = []
    for route in ROUTES:
        meta = S["routes"][route]
        n = len({item['slug'] for _, items in sessions_for(topics, route) for item in items})
        route_cards.append(
            f'''<a class="route-card route-{route}" href="{route}/index.html">
<figure class="route-portrait"><img src="{assets}assets/{route}.svg" alt="{escape(t("route_alt", name=audience_name(route)))}" width="300" height="220"></figure>
<div class="route-copy"><p class="eyebrow">{t("learning_path")}</p><h2>{meta['title']}</h2><p>{meta['blurb']}</p>
<p class="route-meta"><span class="chip">{count("lessons_count", n)}</span><span class="chip">{meta['focus']}</span></p>
<span class="route-enter">{t("open_path")} <span aria-hidden="true">→</span></span></div></a>'''
        )
    gallery_section = ""
    if gallery:
        feature = gallery[0]
        gallery_section = f'''<section class="wrap home-section" aria-label="{t("gallery")}">
<div class="section-head"><div class="section-title"><p class="eyebrow">{t("gallery")}</p><h2>{t("gallery_teaser")}</h2></div><a class="section-link" href="gallery/index.html">{t("all")} <span aria-hidden="true">→</span></a></div>
<a class="gallery-feature" href="gallery/{feature['slug']}.html">
<figure class="gallery-feature-art"><img src="{assets}{feature['image']}" alt="{escape(feature['alt'])}" loading="lazy"></figure>
<div class="gallery-feature-copy"><p class="eyebrow">{t("gallery")} · {escape(feature['date_label'])}</p><h3>{escape(feature['title'])}</h3><p>{escape(feature['summary'])}</p><p class="gallery-credit">{escape(t("gallery_credit_line", credit=gallery_credit(feature), image_credit=image_credit(feature)))}</p><span class="route-enter">{t("see_drawing")} <span aria-hidden="true">→</span></span></div>
</a>
</section>'''
    examples = "".join(
        f'<a class="chip" href="search.html?q={quote(word)}">{escape(word)}</a>'
        for word in S["search_examples"]
    )
    body = f'''<section class="hero home-hero"><div class="hero-sketch" aria-hidden="true"><img src="{assets}assets/whiteboard-lineart.svg" alt=""></div><div class="wrap">
<p class="eyebrow">{t("tagline")}</p>
<h1>{t("home_title_html")}</h1>
<p class="lead">{t("home_lead")}</p>
<form class="hero-search" action="search.html" method="get" role="search">
<label class="sr-only" for="home-q">{t("search_label")}</label>
<input id="home-q" name="q" type="search" placeholder="{t("home_search_placeholder")}" autocomplete="off">
<button type="submit">{t("search_button")}</button>
</form>
<p class="hero-examples">{t("try")}{examples}</p>
</div></section>
<section class="wrap stats" aria-label="{t("stats")}">
<div class="stat"><span class="stat-value">{len(topics)}</span><span class="stat-label">{t("stat_topics")}</span></div>
<div class="stat"><span class="stat-value">{total_sessions(topics)}</span><span class="stat-label">{t("stat_lessons")}</span></div>
<div class="stat"><span class="stat-value">{len(ROUTES)}</span><span class="stat-label">{t("stat_paths")}</span></div>
<div class="stat"><span class="stat-value">{len(gallery)}</span><span class="stat-label">{t("stat_gallery")}</span></div>
</section>
<section class="wrap home-section"><div class="section-head"><div class="section-title"><p class="eyebrow">{t("topic")}</p><h2>{t("learn_by_topic")}</h2></div><a class="section-link" href="topics/index.html">{t("all")} <span aria-hidden="true">→</span></a></div>
<div class="topic-grid">{''.join(topic_card(topic) for topic in topics)}</div></section>
<section class="wrap route-grid" aria-label="{t("choose_path")}">{''.join(route_cards)}</section>
{gallery_section}
<section class="wrap home-section"><div class="section-head"><div class="section-title"><p class="eyebrow">{t("how_eyebrow")}</p><h2>{t("how_title")}</h2></div></div>
<div class="card-grid">
<article class="card"><span class="card-kicker">01</span><h3>{t("how_1_title")}</h3><p>{t("how_1_text")}</p></article>
<article class="card"><span class="card-kicker">02</span><h3>{t("how_2_title")}</h3><p>{t("how_2_text")}</p></article>
<article class="card"><span class="card-kicker">03</span><h3>{t("how_3_title")}</h3><p>{t("how_3_text")}</p></article>
</div></section>'''
    write_page("index.html", t("site_full"), t("home_description"),
               body, "home", page_type="home")


def search_index_name():
    return "search-index.js" if LANG == DEFAULT_LANG else f"search-index.{LANG}.js"


def search_page(topics, gallery):
    filters = [f'<button type="button" class="chip is-active" data-topic="all">{t("all")}</button>']
    for topic in topics:
        filters.append(
            f'<button type="button" class="chip" data-topic="{topic["slug"]}">{escape(topic["title"])}'
            f'<span class="chip-count">{len(topic["sessions"])}</span></button>'
        )
    filters.append(f'<button type="button" class="chip" data-topic="gallery">{t("gallery")}<span class="chip-count">{len(gallery)}</span></button>')
    hints = "".join(
        f'<button type="button" class="link-chip" data-query="{escape(word)}">{escape(word)}</button>'
        for word in S["search_examples"]
    )
    body = f'''<section class="hero hero-search-page"><div class="wrap">
<p class="eyebrow">{t("search_eyebrow")}</p>
<h1>{t("search_title")}</h1>
<p class="lead">{t("search_lead")}</p>
<form class="search-form" id="search-form" action="search.html" method="get" role="search">
<label class="sr-only" for="course-query">{t("search_keywords")}</label>
<input id="course-query" name="q" type="search" placeholder="{t("search_placeholder")}" autocomplete="off">
<button type="submit">{t("search_button")}</button>
</form>
<div class="search-filters" role="group" aria-label="{t("search_filter")}">{''.join(filters)}</div>
<p class="search-hints">{t("search_hints")}{hints}</p>
<p id="search-status" class="search-status" role="status" aria-live="polite"></p>
<ol id="search-results" class="search-results"></ol>
<div id="search-empty" class="empty-state" hidden><strong>{t("search_empty_title")}</strong><p>{t("search_empty_text")}</p></div>
<noscript><p class="notice">{t("search_noscript")}</p></noscript>
</div></section>'''
    write_page("search.html", t("search_title"), t("search_description"),
               body, "search", page_type="search", scripts=(search_index_name(), "search.js"))


def clean_docs():
    """docs/ is entirely generated: start from an empty folder every build."""
    if DOCS.exists():
        rmtree(DOCS)
    (DOCS / "assets").mkdir(parents=True)


def copy_static():
    for name in ("style.css", "ui.js", "search.js"):
        copyfile(ROOT / "site" / name, DOCS / "assets" / name)
    copyfile(ROOT / "assets/site/favicon.svg", DOCS / "assets/favicon.svg")
    copyfile(ROOT / "assets/site/whiteboard-lineart.svg", DOCS / "assets/whiteboard-lineart.svg")
    for route in ROUTES:
        copyfile(ROOT / f"assets/site/{route}.svg", DOCS / f"assets/{route}.svg")
    gallery_assets = ROOT / "assets/gallery"
    if gallery_assets.is_dir():
        for asset in gallery_assets.rglob("*"):
            if not asset.is_file():
                continue
            destination = DOCS / "assets/gallery" / asset.relative_to(gallery_assets)
            destination.parent.mkdir(parents=True, exist_ok=True)
            copyfile(asset, destination)
    fonts = ROOT / "site/fonts"
    if fonts.is_dir():
        destination = DOCS / "assets/fonts"
        destination.mkdir(parents=True, exist_ok=True)
        for font in fonts.glob("*.woff2"):
            copyfile(font, destination / font.name)


def build_language(lang):
    set_lang(lang)
    topics = load_topics()
    gallery = parse_gallery()
    home(topics, gallery)
    topic_index(topics)
    entries = []
    for topic in topics:
        topic_page(topic)
        entries.append({
            "topic": topic["slug"],
            "topicName": topic["title"],
            "audience": "both" if len(topic["audiences"]) > 1 else topic["audiences"][0],
            "audienceName": topic_audience_label(topic),
            "number": 0,
            "title": topic["title"],
            "step": t("topic_intro_step"),
            "text": f"{topic['subtitle']} {topic['summary']} {plain(topic['intro'])}"[:1200],
            "url": f"topics/{topic['slug']}/index.html",
            "status": "active",
        })
        for session in topic["sessions"]:
            session_page(topic, session)
            entries.extend(search_entries_for_session(topic, session))
    for route in ROUTES:
        path_page(route, topics)
    gallery_index(gallery)
    for item in gallery:
        entries.append(gallery_page(item, gallery))
    search_page(topics, gallery)
    (DOCS / "assets" / search_index_name()).write_text(
        "window.courseSearchIndex = " + json.dumps(entries, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )
    untranslated = [record["file"] for topic in topics for record in [topic, *topic["sessions"]] if not record["translated"]]
    untranslated += [item["file"] for item in gallery if not item["translated"]]
    return topics, gallery, entries, untranslated


def main():
    if not (ROOT / "README.md").is_file():
        raise SystemExit("找不到 README.md")
    clean_docs()
    copy_static()
    for lang in LANGS:
        topics, gallery, entries, untranslated = build_language(lang)
        note = f"; {len(untranslated)} pages fall back to Chinese" if lang != DEFAULT_LANG and untranslated else ""
        print(f"[{lang}] Built {len(entries)} search entries, {sum(len(t['sessions']) for t in topics)} sessions, "
              f"{len(topics)} topics, {len(gallery)} gallery pages{note}.")
    set_lang(DEFAULT_LANG)
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")


if __name__ == "__main__":
    main()
