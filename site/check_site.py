"""Check generated pages (both languages), links, anchors, search coverage and the maintenance docs."""
from html import unescape
import itertools
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
sys.path.insert(0, str(ROOT / "site"))
import build  # noqa: E402
from i18n import DEFAULT_LANG, LANGS, STRINGS  # noqa: E402

errors = []
warnings = []
links_checked = 0


def fail(message):
    errors.append(message)


def warn(message):
    warnings.append(message)


def page_ids(html):
    return re.findall(r'id="([^"]+)"', html)


def check_link(page, raw_href):
    global links_checked
    href = unescape(raw_href).strip()
    if not href or href.startswith(("http://", "https://", "mailto:", "tel:", "#", "javascript:", "data:")):
        return
    links_checked += 1
    path, _, fragment = href.partition("#")
    path = path.split("?", 1)[0]
    target = (page.parent / path).resolve() if path else page
    try:
        target.relative_to(DOCS)
    except ValueError:
        fail(f"{page}: 链接跳出 docs/：{href}")
        return
    if path.endswith(".md"):
        if target.is_file() and "assets" in target.relative_to(DOCS).parts:
            return
        fail(f"{page}: 生成页里仍有 Markdown 链接 {href}")
        return
    if not target.is_file():
        fail(f"{page}: 链接目标不存在 {href}")
        return
    if fragment:
        fragment = unquote(fragment)
        if f'id="{fragment}"' not in target.read_text(encoding="utf-8"):
            fail(f"{page}: 锚点不存在 {href}")


def page_language(page):
    relative = page.relative_to(DOCS).as_posix()
    for code, info in LANGS.items():
        if info["dir"] and relative.startswith(info["dir"]):
            return code, relative[len(info["dir"]):]
    return DEFAULT_LANG, relative


def check_page(page):
    html = page.read_text(encoding="utf-8")
    relative = page.relative_to(DOCS).as_posix()
    lang, path = page_language(page)
    html_lang = LANGS[lang]["html"]
    if f'<html lang="{html_lang}"' not in html:
        fail(f"{relative}: 缺少 lang=\"{html_lang}\"")
    if len(re.findall(r"<h1[ >]", html)) != 1:
        fail(f"{relative}: 应恰好有一个 h1")
    if '<a class="skip-link" href="#main">' not in html:
        fail(f"{relative}: 缺少跳到正文链接")
    if 'data-page-dir="' not in html or 'data-page-path="' not in html:
        fail(f"{relative}: 缺少 data-page-dir / data-page-path")
    if 'data-embed-nav' not in html:
        fail(f"{relative}: 缺少嵌入式导航脚本")
    if STRINGS[lang]["open_in_browser"] not in html:
        fail(f"{relative}: 缺少“在浏览器打开”外链")
    if 'class="lang-switch"' not in html:
        fail(f"{relative}: 缺少语言切换")
    for code, info in LANGS.items():
        counterpart = DOCS / info["dir"] / path
        if not counterpart.is_file():
            fail(f"{relative}: 缺少 {code} 对应页 {info['dir']}{path}")
        if f'hreflang="{info["html"]}" href="{build.SITE_URL}{info["dir"]}{path}"' not in html:
            fail(f"{relative}: 缺少指向 {code} 的 hreflang")
    ids = page_ids(html)
    duplicates = sorted({value for value in ids if ids.count(value) > 1})
    if duplicates:
        fail(f"{relative}: 重复 id：{', '.join(duplicates)}")
    for match in re.finditer(r'(?:href|src)="([^"]*)"', html):
        check_link(page, match.group(1))



CURRICULUM = ROOT / "course/curriculum.md"
AUDIENCE_MAP = {"爸爸": "dad", "妈妈": "mom", "共同": "both"}
CURRICULUM_FIELDS = ("讲", "文件", "标题", "受众", "状态", "前置", "学完能做到", "产出 / 验收", "覆盖点", "视觉")
GENERIC_STEPS = {
    "准备", "收尾", "检查清单", "妈妈清单", "小结", "总结", "下一步",
    "检查", "练习", "备注", "备用", "备查", "验收清单",
}


def curriculum_text() -> str:
    return CURRICULUM.read_text(encoding="utf-8") if CURRICULUM.is_file() else ""


def split_table_cells(line):
    return [cell.strip().strip("`") for cell in line.strip().strip("|").split("|")]


def parse_curriculum():
    text = curriculum_text()
    sections = {}
    current = None
    lines = text.splitlines()
    for index, line in enumerate(lines):
        match = re.match(r"^## 专题：([a-z0-9-]+)｜(.+?)\s*$", line)
        if match:
            slug, title = match.groups()
            if slug in sections:
                fail(f"课程地图重复专题：{slug}")
            current = {"slug": slug, "title": title.strip(), "rows": []}
            sections[slug] = current
            continue
        if current is None or not line.startswith("|"):
            continue
        cells = split_table_cells(line)
        if "讲" not in cells or "文件" not in cells:
            continue
        if index + 1 >= len(lines):
            continue
        header = cells
        rows = []
        for row_line in lines[index + 2:]:
            if not row_line.startswith("|"):
                break
            values = split_table_cells(row_line)
            if not any(values):
                continue
            if len(values) != len(header):
                fail(f"课程地图表格列数不一致：{row_line}")
                continue
            rows.append(dict(zip(header, values)))
        current["rows"] = rows
    return sections


def normalise_text(value):
    return re.sub(r"\s+", "", str(value or "")).lower()


def text_tokens(value):
    text = normalise_text(value)
    tokens = set(re.findall(r"[a-z0-9_]+", text))
    for run in re.findall(r"[\u4e00-\u9fff]+", text):
        tokens.update(run[i:i + 2] for i in range(len(run) - 1))
    return tokens


def text_similarity(left, right):
    a, b = text_tokens(left), text_tokens(right)
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)



HEADING = re.compile(r"(?m)^###\s+")


def check_english(topics, gallery):
    """Every Chinese source has an up-to-date .en.md with the same steps (guidelines/translation.md)."""
    records = []
    for topic in topics:
        records.append((topic["file"], build.EN_TOPIC_FIELDS))
        records.extend((session["file"], build.EN_SESSION_FIELDS) for session in topic["sessions"])
    records.extend((item["file"], ("title", "summary", "alt")) for item in gallery)
    expected = set()
    for source, fields in records:
        english = build.english_path(source)
        expected.add(english)
        name = english.relative_to(ROOT)
        if not english.is_file():
            fail(f"缺少英文版：{name}")
            continue
        meta, body = build.parse_frontmatter(english)
        _, chinese_body = build.parse_frontmatter(source)
        for field in fields:
            if not meta.get(field):
                fail(f"{name} 缺少 {field}")
        extra = set(meta) - set(fields) - {"zh_hash"} - set(build.EN_GALLERY_FIELDS)
        if extra:
            fail(f"{name} 有只应写在中文文件里的字段：{', '.join(sorted(extra))}")
        if re.search(r"[\u4e00-\u9fff]", meta.get("title", "")):
            fail(f"{name} 的 title 仍是中文")
        if len(HEADING.findall(body)) != len(HEADING.findall(chinese_body)):
            fail(f"{name} 的 ### 步骤数和中文不一致")
        stamp = meta.get("zh_hash", "")
        if not stamp or stamp == "pending":
            fail(f"{name} 没有写入 zh_hash，运行 make stamp FILE={name}")
        elif stamp != build.source_hash(source):
            warn(f"英文版过期：{name}（中文改过，更新英文后运行 make stamp FILE={name}）")
    for english in (ROOT / "course").rglob("*.en.md"):
        if english not in expected:
            fail(f"英文文件没有对应的中文：{english.relative_to(ROOT)}")


DOC_FILES = ("README.md", "AGENTS.md", "LICENSE-CONTENT.md", "assets/README.md")
DOC_DIRS = ("guidelines", "skills", "workflows", "course/research")


def doc_markdown_files():
    files = [ROOT / name for name in DOC_FILES]
    for folder in DOC_DIRS:
        files.extend(sorted((ROOT / folder).rglob("*.md")))
    files.extend(sorted((ROOT / "course").glob("*.md")))
    return [path for path in files if path.is_file()]


def check_doc_links():
    """Relative links in the maintenance docs must point at files that exist."""
    for path in doc_markdown_files():
        text = re.sub(r"(?s)```.*?```", "", path.read_text(encoding="utf-8"))
        text = re.sub(r"`[^`\n]*`", "", text)
        for target in re.findall(r"\]\(([^)\s]+)\)", text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            file_part = unquote(target.split("#", 1)[0])
            if not (path.parent / file_part).exists():
                fail(f"{path.relative_to(ROOT)}: 链接目标不存在 {target}")


GATE_LINE = re.compile(r"^\s*>\s*\*\*GATE｜(.+?)\*\*\s*$")
GATE_FIELDS = ("交给维护者看：", "维护者确认：", "确认之前不做：")


def gates_in(path):
    """Return the GATE names in a workflow or skill; report malformed blocks."""
    names = []
    lines = re.sub(r"(?s)```.*?```", "", path.read_text(encoding="utf-8")).splitlines()
    for number, line in enumerate(lines):
        match = GATE_LINE.match(line)
        if not match:
            continue
        names.append(match.group(1).strip())
        body = [re.sub(r"^\s*>\s*-\s*", "", item) for item in lines[number + 1:number + 4]]
        for field, item in zip(GATE_FIELDS, body + [""] * 3):
            if not item.startswith(field) or not item[len(field):].strip():
                fail(f"{path.relative_to(ROOT)}: GATE「{match.group(1)}」缺少「{field}」一行")
    return names


def check_gates():
    """Every GATE block has its three lines, and the workflow index lists each workflow's GATEs."""
    for skill_file in sorted((ROOT / "skills").glob("*/SKILL.md")):
        gates_in(skill_file)
    index = (ROOT / "workflows/README.md").read_text(encoding="utf-8")
    listed = {}
    for row in re.finditer(r"^\|[^|\n]*\|\s*\[([\w-]+)\]\(\1\.md\)\s*\|([^|\n]*)\|", index, re.M):
        cell = row.group(2).strip()
        listed[row.group(1)] = sorted(filter(None, (n.strip() for n in re.split(r"[、,，]", cell) if n.strip() != "—")))
    for workflow in sorted((ROOT / "workflows").glob("*.md")):
        if workflow.name == "README.md":
            continue
        found = sorted(gates_in(workflow))
        if workflow.stem in listed and listed[workflow.stem] != found:
            fail(f"workflows/README.md 的 GATE 列和 {workflow.name} 不一致：表里 {listed[workflow.stem] or '—'}，文件里 {found or '—'}")


def check_skills_and_workflows():
    skills = {}
    for skill_file in sorted((ROOT / "skills").glob("*/SKILL.md")):
        meta, _ = build.parse_frontmatter(skill_file)
        folder = skill_file.parent.name
        if meta.get("name") != folder:
            fail(f"{skill_file.relative_to(ROOT)}: name 应为 {folder}")
        if not meta.get("description"):
            fail(f"{skill_file.relative_to(ROOT)}: 缺少 description")
        skills[folder] = skill_file
    for folder in (ROOT / "skills").iterdir():
        if folder.is_dir() and folder.name not in skills:
            fail(f"skills/{folder.name}/ 缺少 SKILL.md")
    index = (ROOT / "skills/README.md").read_text(encoding="utf-8")
    for name in skills:
        if f"]({name}/SKILL.md)" not in index:
            fail(f"skills/README.md 没有列出技能 {name}")
    workflow_index = (ROOT / "workflows/README.md").read_text(encoding="utf-8")
    for workflow in sorted((ROOT / "workflows").glob("*.md")):
        if workflow.name == "README.md":
            continue
        meta, _ = build.parse_frontmatter(workflow)
        name = workflow.relative_to(ROOT)
        if meta.get("name") != workflow.stem:
            fail(f"{name}: name 应为 {workflow.stem}")
        if not meta.get("when"):
            fail(f"{name}: 缺少 when")
        for skill in filter(None, (value.strip() for value in meta.get("skills", "").split(","))):
            if skill not in skills:
                fail(f"{name}: 引用了不存在的技能 {skill}")
        if f"]({workflow.name})" not in workflow_index:
            fail(f"workflows/README.md 没有列出工作流 {workflow.stem}")


def check_readme_counts(topics):
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    total = sum(len(topic["sessions"]) for topic in topics)
    summary = re.search(r"\*\*(\d+) 个专题 / (\d+) 讲\*\*", readme)
    if not summary:
        fail("README.md 缺少「N 个专题 / M 讲」")
    elif (int(summary.group(1)), int(summary.group(2))) != (len(topics), total):
        fail(f"README.md 计数应为 {len(topics)} 个专题 / {total} 讲")
    for topic in topics:
        row = re.search(rf"^\|[^\n]*\(course/topics/{re.escape(topic['slug'])}/topic\.md\)[^\n]*$", readme, re.M)
        if not row:
            fail(f"README.md 课程一览缺少专题 {topic['slug']}")
            continue
        cells = [cell.strip() for cell in row.group(0).strip("|").split("|")]
        if str(len(topic["sessions"])) not in cells:
            fail(f"README.md 课程一览 {topic['slug']} 的讲数应为 {len(topic['sessions'])}")


def check_source_images(topics):
    for topic in topics:
        for session in topic["sessions"]:
            source = session["file"]
            body = session["body"]
            images = re.findall(r"<img\b[^>]*>", body, re.I)
            figures = re.findall(r"<figure\b.*?</figure>", body, re.I | re.S)
            if len(images) > 3:
                fail(f"{source.relative_to(ROOT)} 图片超过 3 张")
            for image in images:
                if not re.search(r'\balt="([^"]*)"', image) or not re.search(r'\balt="([^"]*)"', image).group(1).strip():
                    fail(f"{source.relative_to(ROOT)} 图片缺少非空 alt")
                src_match = re.search(r'\bsrc="([^"]+)"', image)
                if not src_match:
                    fail(f"{source.relative_to(ROOT)} 图片缺少 src")
                    continue
                src = src_match.group(1)
                target = (source.parent / src).resolve()
                try:
                    target.relative_to((ROOT / "assets" / "topics").resolve())
                except ValueError:
                    fail(f"{source.relative_to(ROOT)} 图片不在 assets/topics/ 下：{src}")
                    continue
                if not target.is_file():
                    fail(f"{source.relative_to(ROOT)} 图片不存在：{src}")
            for figure in figures:
                if not re.search(r"<figcaption\b[^>]*>\s*\S", figure, re.I | re.S):
                    fail(f"{source.relative_to(ROOT)} figure 缺少非空 figcaption")
            if len(images) != len(figures):
                fail(f"{source.relative_to(ROOT)} 存在未包在 figure 中的图片")


def check_curriculum(topics):
    if not CURRICULUM.is_file():
        fail("缺少课程地图：course/curriculum.md")
        return
    sections = parse_curriculum()
    topic_by_slug = {topic["slug"]: topic for topic in topics}
    listed_slugs = []
    sessions = {}
    for slug, section in sections.items():
        listed_slugs.append(slug)
        topic = topic_by_slug.get(slug)
        if topic is None:
            fail(f"课程地图有未知专题：{slug}")
            continue
        if section["title"] != topic["title"]:
            fail(f"课程地图专题标题不一致：{slug}「{section['title']}」≠「{topic['title']}」")
        if not section["rows"]:
            fail(f"课程地图专题没有讲次：{slug}")
            continue
        for row in section["rows"]:
            missing = [field for field in CURRICULUM_FIELDS if not row.get(field)]
            if missing:
                fail(f"课程地图行缺少字段（{', '.join(missing)}）：{row.get('文件', slug)}")
                continue
            file_value = row["文件"].strip()
            file_path = (ROOT / "course" / file_value).resolve()
            try:
                relative = file_path.relative_to(ROOT)
            except ValueError:
                fail(f"课程地图文件路径跳出仓库：{file_value}")
                continue
            matches = [session for session in topic["sessions"] if session["file"].resolve() == file_path]
            if not matches:
                fail(f"课程地图文件不存在于专题：{file_value}")
                continue
            if len(matches) > 1:
                fail(f"课程地图文件重复：{file_value}")
                continue
            session = matches[0]
            session_key = session["file"].relative_to(ROOT).as_posix()
            if session_key in sessions:
                fail(f"课程地图重复列出课稿：{file_value}")
            sessions[session_key] = (section, row, session)
            if row["讲"] != f"{session['number']:02d}":
                fail(f"课程地图讲次编号不一致：{file_value}「{row['讲']}」≠「{session['number']:02d}」")
            if row["标题"] != session["title"]:
                fail(f"课程地图标题不一致：{file_value}「{row['标题']}」≠「{session['title']}」")
            if AUDIENCE_MAP.get(row["受众"]) != session["audience"]:
                fail(f"课程地图受众不一致：{file_value}「{row['受众']}」≠「{session['audience']}」")
            if row["状态"] != session["status"]:
                fail(f"课程地图状态不一致：{file_value}「{row['状态']}」≠「{session['status']}」")
            if not re.fullmatch(r"(—|概念图|截图|结果图|对照)( ×[1-3])?", row["视觉"]):
                warn(f"课程地图视觉类型未知：{file_value}「{row['视觉']}」")

    actual_slugs = [topic["slug"] for topic in topics]
    if listed_slugs != actual_slugs:
        fail("课程地图专题顺序与 topic.md 的 order 不一致")
    first_optional = next((topic for topic in topics if topic["optional"]), None)
    for topic in topics:
        if first_optional and not topic["optional"] and topic["order"] > first_optional["order"]:
            fail(f"主路径专题 {topic['slug']} 排在按需专题 {first_optional['slug']} 后面；主路径专题的 order 要在所有按需专题前面（见内容规范）")
    for topic in topics:
        for session in topic["sessions"]:
            session_key = session["file"].relative_to(ROOT).as_posix()
            if session_key not in sessions:
                fail(f"课程地图漏掉讲次：{session['file'].relative_to(ROOT)}")
    covers = {}
    for session in sessions.values():
        _, row, source = session
        for tag in re.split(r"[,，]", row["覆盖点"]):
            tag = tag.strip()
            if not tag:
                continue
            covers.setdefault(tag, []).append(source)
    for tag, sources in sorted(covers.items()):
        if len(sources) > 1:
            names = "、".join(source["file"].relative_to(ROOT).as_posix() for source in sources)
            warn(f"重复覆盖点「{tag}」：{names}")

    all_sessions = [session for topic in topics for session in topic["sessions"]]
    for left, right in itertools.combinations(all_sessions, 2):
        score = text_similarity(left["title"] + " " + left["summary"], right["title"] + " " + right["summary"])
        if normalise_text(left["title"]) == normalise_text(right["title"]):
            warn(f"标题重复：{left['file'].relative_to(ROOT)} 与 {right['file'].relative_to(ROOT)}")
        elif score >= 0.55:
            warn(f"标题/摘要相似度 {score:.2f}：{left['file'].relative_to(ROOT)} 与 {right['file'].relative_to(ROOT)}，请人工确认是否重复")

    headings = {}
    for session in all_sessions:
        source = session["file"].relative_to(ROOT).as_posix()
        for heading in re.findall(r"^###\s+(.+?)\s*$", session["body"], re.M):
            normalized = re.sub(r"^\d+\.\s*", "", heading).strip()
            if not normalized or normalized in GENERIC_STEPS:
                continue
            headings.setdefault(normalized, []).append(source)
    for heading, sources in sorted(headings.items()):
        if len(sources) > 1:
            warn(f"步骤标题重复「{heading}」：{'、'.join(sources)}")


def main():
    topics = build.load_topics()
    gallery = build.parse_gallery()
    pages = sorted(
        path for path in DOCS.rglob("*.html")
        if "assets" not in path.relative_to(DOCS).parts
    )
    if not pages:
        fail("docs/ 里没有生成任何网页")
        return report()

    for page in pages:
        check_page(page)
    check_curriculum(topics)
    check_source_images(topics)
    check_english(topics, gallery)
    check_doc_links()
    check_skills_and_workflows()
    check_gates()
    check_readme_counts(topics)

    if not (DOCS / ".nojekyll").is_file():
        fail("缺少 docs/.nojekyll")
    if (ROOT / "course/lessons").exists() or (ROOT / "course/practices").exists():
        fail("源码树仍有 course/lessons 或 course/practices")
    for path in (ROOT / "course/topics").glob("*/**/*.md"):
        if path.name in ("topic.md", "topic.en.md"):
            continue
        if not re.match(r"\d{2}-[^.]+(\.en)?\.md$", path.name):
            fail(f"课稿命名不合规则：{path}")

    entries = []
    entry_pages = set()
    for code, info in LANGS.items():
        prefix = info["dir"]
        index_name = "search-index.js" if code == DEFAULT_LANG else f"search-index.{code}.js"
        search = DOCS / prefix / "search.html"
        if not search.is_file():
            fail(f"缺少 docs/{prefix}search.html")
        else:
            search_html = search.read_text(encoding="utf-8")
            for needle in ('id="course-query"', "assets/search.js", f"assets/{index_name}"):
                if needle not in search_html:
                    fail(f"{prefix}search.html 缺少 {needle}")
        index_file = DOCS / "assets" / index_name
        lang_entries = []
        if not index_file.is_file():
            fail(f"缺少 docs/assets/{index_name}")
        else:
            raw = index_file.read_text(encoding="utf-8").strip()
            try:
                lang_entries = json.loads(raw.split("=", 1)[1].rstrip().rstrip(";"))
            except (IndexError, json.JSONDecodeError) as error:
                fail(f"{index_name} 解析失败：{error}")
        entries.extend(lang_entries)
        pages_in_index = {entry.get("url", "").split("#", 1)[0] for entry in lang_entries}
        entry_pages.update(prefix + page for page in pages_in_index)
        for entry in lang_entries:
            url = entry.get("url", "")
            path, _, fragment = url.partition("#")
            target = (DOCS / prefix / path).resolve()
            if not target.is_file():
                fail(f"{index_name} 指向不存在的页面：{url}")
            elif fragment and f'id="{fragment}"' not in target.read_text(encoding="utf-8"):
                fail(f"{index_name} 指向不存在的锚点：{url}")

    expected = set()
    for code, info in LANGS.items():
        prefix = info["dir"]
        expected.update(prefix + page for page in ("index.html", "search.html", "topics/index.html",
                                                   "dad/index.html", "mom/index.html", "gallery/index.html"))
        for topic in topics:
            page = prefix + f"topics/{topic['slug']}/index.html"
            expected.add(page)
            if page not in entry_pages:
                fail(f"搜索索引没有覆盖专题页：{page}")
            for session in topic["sessions"]:
                page = prefix + build.session_path(session)
                expected.add(page)
                if page not in entry_pages:
                    fail(f"搜索索引没有覆盖课页：{page}")
        for slug in [item["slug"] for item in gallery]:
            page = prefix + f"gallery/{slug}.html"
            expected.add(page)
            if page not in entry_pages:
                fail(f"搜索索引没有覆盖拾趣页：{page}")
    for page in sorted(expected):
        if not (DOCS / page).is_file():
            fail(f"缺少页面：{page}")

    for folder in (ROOT / "course/topics", ROOT / "course/gallery", DOCS):
        for path in folder.rglob("*"):
            if path.is_file() and path.suffix in {".md", ".html"}:
                text = path.read_text(encoding="utf-8")
                if any(word in text for word in ("养花小站", "我的养花笔记", "plant-notes", "plants.json")):
                    fail(f"仍残留养花草稿：{path.relative_to(ROOT)}")
    for path in doc_markdown_files():
        if path.name == "skill-map.md":
            continue  # 妈妈的长期技能里保留养花目标
        name = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")
        if any(word in text for word in ("养花小站", "我的养花笔记", "plant-notes", "plants.json")):
            fail(f"规则文件仍残留养花草稿：{name}")

    for page in [*DOCS.glob("topics/*/*.html"), *DOCS.glob("en/topics/*/*.html")]:
        eyebrow = re.search(r'<p class="eyebrow">(.*?)</p>', page.read_text(encoding="utf-8"), re.S)
        if eyebrow and ("腾讯会议" in eyebrow.group(1) or "上海家中" in eyebrow.group(1)):
            fail(f"{page.relative_to(DOCS)} 的 eyebrow 仍有排课方式")

    shortcuts = {
        "topics/mac/01-new-mac.html": ("⌘C", "⌘V", "⌘S"),
        "topics/mac/03-shortcuts-and-sharing.html": ("⌘C", "⌘V", "⌘S", "⌘W", "⌘Q", "⇧⌘4"),
    }
    for page, needles in shortcuts.items():
        for info in LANGS.values():
            html = (DOCS / info["dir"] / page).read_text(encoding="utf-8")
            for needle in needles:
                if needle not in html:
                    fail(f"{info['dir']}{page}: 快捷键 {needle} 没有保留")

    if len(entries) < len(expected):
        warn("搜索条目少于页面数量，请确认每讲都有可搜索正文")
    print(f"页面 {len(pages)} 个；内部链接/资源 {links_checked} 个；搜索条目 {len(entries)} 条。")
    report()


def report():
    for message in warnings:
        print(f"提醒：{message}")
    if errors:
        for message in errors:
            print(f"错误：{message}")
        print(f"检查失败：{len(errors)} 项。")
        sys.exit(1)
    print("检查通过。")


if __name__ == "__main__":
    main()
