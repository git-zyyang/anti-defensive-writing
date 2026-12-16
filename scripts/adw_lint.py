import argparse
import json
import re
from bisect import bisect_right
from collections import Counter, defaultdict
from dataclasses import dataclass
from difflib import SequenceMatcher
from pathlib import Path


GENRES = ("general", "academic_empirical", "academic_theory", "grants_policy",
          "tech_lay", "essays_media", "narrative")
CJK = re.compile(r"[\u3400-\u9fff]")
WORD = re.compile(r"[A-Za-z]+(?:['’-][A-Za-z]+)*")
FENCE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})")
HEADING = re.compile(r"^ {0,3}#{1,6}(?:\s|$)")
LINK_TARGET = r'(?<=\])\((?:[^()\n\\]|\\.|\([^()\n]*\))*\)'
INLINE = re.compile(
    r"<!--[\s\S]*?(?:-->|\Z)"
    r"|(?<!\x60)(?P<ticks>\x60+)(?!\x60)[\s\S]*?(?<!\x60)(?P=ticks)(?!\x60)"
    r"|(?<!\\)\$\$[\s\S]*?(?<!\\)\$\$|(?<![\\$])\$(?![\s$])[^\n$]*?(?<!\\)\$"
    r"""|</?[a-zA-Z][\w:-]*(?:\s+(?:"[^"]*"|'[^']*'|[^'"<>])*)?\s*/?>"""
    r"|" + LINK_TARGET +
    r"""|https?://[^\s<>"“”「」。，！？]+""", re.I)
QUOTED = re.compile(r'“([^”]+)”|「([^」]+)」|(?<!\\)"((?:[^"\\]|\\.)+)"')
PLACEHOLDER = re.compile(
    r"\[(?:TBD|TODO|CITATION\s+NEEDED|Insert\b[^\]\n]*|待[^\]\n]*)\]|【待[^】\n]*】", re.I)
LOCAL = re.compile(r"(?:/(?:Users|home)/[^/\s]+(?:/|$)|[a-z]:[\\/]Users[\\/]"
                   r"|\.agents[\\/](?:skills|rules)[\\/])", re.I)


def blank(match):
    # 保留换行和字符位置，诊断可以直接映射到原稿。
    return re.sub(r"[^\n]", " ", match.group())


def mask_blocks(lines, keep_links=False):
    fence = None
    block_quotes = []
    masked = []
    for number, line in enumerate(lines, 1):
        if fence:
            if fence.fullmatch(line):
                fence = None
        elif FENCE.match(line):
            marks = FENCE.match(line)[1]
            fence = re.compile(r" {0,3}" + marks[0] + "{%d,}" % len(marks) + r"\s*")
        elif not keep_links and re.match(r"^ {0,3}>", line):
            block_quotes.append((number, re.sub(r"^ {0,3}>\s?", "", line)))
        else:
            masked.append(line)
            continue
        masked.append(" " * len(line))
    return "\n".join(masked), block_quotes


def normalize(text):
    return " ".join(text.split())


@dataclass
class Paragraph:
    line: int
    text: str

    def locate(self, offset):
        return self.line + self.text.count("\n", 0, offset)


class Document:
    def __init__(self, raw):
        self.lines = raw.splitlines()
        blocks, quotes = mask_blocks(self.lines)
        visible = INLINE.sub(blank, blocks)
        offsets = [0] + [m.end() for m in re.finditer("\n", visible)]
        self.quotes = quotes
        for match in QUOTED.finditer(visible):
            self.quotes.append((bisect_right(offsets, match.start()), match[match.lastindex]))
        self.text = QUOTED.sub(blank, visible)
        self.paragraphs = []
        self.sections = []
        self.index = {}
        pending = []
        for line, text in enumerate(self.text.split("\n") + [""], 1):
            heading = HEADING.match(text)
            if pending and (heading or not text.strip()):
                start = line - len(pending)
                self.paragraphs.append(Paragraph(start, "\n".join(pending)))
                for n in range(start, line):
                    self.index[n] = len(self.paragraphs)
                if self.sections:
                    self.sections[-1][1] += 1
                pending = []
            if heading:
                self.sections.append([line, 0])
            elif text.strip():
                pending.append(text)
        self.prose = "\n".join(p.text for p in self.paragraphs)

    def finding(self, rule, line, guidance, category=None, **extra):
        track = rule[0]
        return dict(rule_id=rule, line=line, paragraph=self.index.get(line, 0),
                    category=category or rule[2:].lower(), track=track,
                    severity="error" if track == "A" else "warning",
                    excerpt=self.lines[line-1].strip()[:180] if self.lines else "",
                    guidance=guidance, **extra)


def languages(text, lang):
    if lang != "auto":
        return {lang}
    han = len(CJK.findall(text))
    latin = sum(map(len, WORD.findall(text)))
    ratio = han / max(1, han + latin)
    if 0 < ratio < 1:
        return {"zh", "en"}
    return {"zh"} if ratio else {"en"}


# 每项依次列出文体、英语信号、中文信号和复核建议。
RULES = {
    "B_OVERT_DEFENSIVE": (
        GENRES,
        r"\b(?:this paper does not claim|we do not (?:claim|attempt to)|this is not to say|"
        r"should not be taken to mean|we make no claim|does not purport to|while no study is perfect|"
        r"cannot be taken as proof|does not necessarily (?:mean|imply)|"
        r"insufficient to (?:prove|confirm|establish))\b|\bmore accurately,",
        r"本文(?:并不|无意|不试图)|这?并不是说|(?:不可|不能|不宜|无法)据此|"
        r"(?:尚|并|仍)?(?:不能|无法)(?:仅凭|仅靠|只看|只凭|仅看|断言|断定|认定|简单|承诺)|"
        r"不足以(?:证明|说明|确认|断定)|并不(?:意味着|等于|等同于|代表|构成)|只能(?:证明|说明)|更准确地说",
        "Keep limits that change the claim. Cut replies to objections nobody raised."),
    "B_COVERT_STAT_DEFENSIVE": (
        ("general", "academic_empirical"),
        r"\b(?:less precise|imprecisely estimated|statistically indistinguishable from zero|"
        r"(?:reduced|limited) statistical power|only marginally significant|cannot rule out|"
        r"significant at the [15]\s*% level|(?:SE|p)\s*=\s*0?\.\d+)\b",
        r"估计不够?精确|与零无法区分|统计检验力(?:不足|较低)|在\s*[15]\s*%\s*的?水平上显著",
        "Keep the estimate and its uncertainty. Check whether the explanation adds evidence."),
    "B_FACEWORK_OPENER": (
        GENRES,
        r"\b(?:it is worth noting that|it should be noted that|it is important to note that|"
        r"to be clear,|needless to say,)",
        r"需要指出的是|应当指出的是|必须强调的是|值得注意的是|这一结果本身值得注意|这一发现值得关注",
        "Try opening with the observation."),
    "B_STACKED_HEDGE": (
        GENRES,
        r"\b(?:may potentially|might possibly|could perhaps|may suggest that[^,;:.!?\n]*?\bcould|"
        r"seemingly appears to)\b",
        r"可能在一定程度上|或许在某种程度上|也许部分地可能|在一定程度上可能",
        "Retain the qualifier that captures the uncertainty."),
    "B_FALSE_ANTITHESIS": (
        GENRES, r"\b(?:not\s+[^.!?;,\n]+,?\s+but\b|rather than\s+[^.!?;,\n]+,)",
        r"(?:不是|并非)[^。！？；\n]+?而是|要[^。！？；\n]+?而不是|，而不是",
        "Keep the contrast if both alternatives matter to the argument."),
    "B_EM_DASH_APPOSITIVE": (
        GENRES[:-1],
        r"(?<!\d)—(?!\d)[^—\n]+(?<!\d)—(?!\d)|(?<=[A-Za-z])—(?=[A-Za-z])",
        r"——[^—\n]+——|——|(?<=[A-Za-z\s])—(?!\d)[^—\n]+(?<!\d)—(?=[A-Za-z\s.,;!?])|(?<=[A-Za-z])—(?=[A-Za-z])",
        "Check whether the aside interrupts the main action."),
    "B_BUREAUCRATIC_SHELL": (
        GENRES,
        r"\b(?:serves as a testament to|plays a pivotal role in|underscores the importance of|"
        r"a rich tapestry of|delves into the nuances of|navigating the complex landscape of)\b",
        r"涉及[^。\n]{2,30}之间的(?:联系|关系)|需要(?:沿着|结合|围绕)[^。\n]{2,30}来(?:认识|理解|考察)|"
        r"底层逻辑|全方位赋能|是(?:破解|夯实|筑牢)[^。\n]{2,28}的(?:前提|底座|抓手)",
        "Name the actor and describe what changes."),
    "B_SLOGAN_JINGLE": (
        ("general", "grants_policy", "academic_theory"), "",
        r"[\u4e00-\u9fff]得[\u4e00-\u9fff][、，/][\u4e00-\u9fff]得[\u4e00-\u9fff]",
        "Specify how the result will be assessed."),
    "B_JOURNAL_AS_SUBJECT": (
        ("academic_empirical", "academic_theory"),
        r"\b(?:In|Published in|Writing in)\s+(?:The\s+)?(?:[A-Z][A-Za-z& ]{2,55})?"
        r"(?:Journal|Review|Quarterly|Econometrica)\s*,",
        r"《[^》\n]{2,18}(?:研究|杂志|院刊|学报|评论|经济|管理|科学)》(?:指出|揭示|证实|剖析|发现|规范|构建)",
        "Attribute the finding to its authors or study."),
    "B_MINDREADING_COPY": (
        ("essays_media", "general"),
        r"\b(?:you(?:['’]ve| have) probably felt|deep down,? (?:we|you) all know|"
        r"the real answer is surprisingly simple)\b",
        r"这大概是.{0,12}(?:焦虑|困扰|痛点|心声)|答案其实很(?:踏实|简单|清楚)",
        "Describe an observable experience and let readers judge."),
    "B_EXPLANATORY_DEFLATION": (
        ("narrative",),
        r"\b(?:this moment symbolized|in other words, (?:he|she|they) realized|"
        r"which demonstrated (?:his|her|their) inner)\b",
        r"这一幕(?:象征|说明|表明)了|换言之，(?:他|她)的这种反应体现了|从心理机制上看",
        "Check whether the scene already conveys the interpretation."),
}

PARENS = re.compile(r"[(（]([^()（）]+)[)）]")
CITATION = re.compile(
    r"(?:[^;；\d]{1,90}?[,，]?\s*\d{4}[a-z]?(?:[,，]\s*(?:p{1,2}\.\s*)?[\d–-]+)*\s*[;；]?\s*)+"
    r"|(?:Table|Figure|Panel|Eq\.|N\s*=|图|表)\s*[\w., –-]+|[A-Z\d-]+")
BOOSTERS = {
    "en": re.compile(r"\b(?:delve[sd]?|underscores?|pivotal|paramount|testament|tapestry|"
                     r"groundbreaking|seamlessly|profoundly|transformative)\b", re.I),
    "zh": re.compile(r"彰显|筑牢|淬炼|涵养|熔铸|焕发|夯实|锚定|统摄|赋能|彻底|全方位|精准")
}
DISAVOWALS = {
    "en": re.compile(
        r"\b(?:cannot (?:prove|confirm|determine|conclude|guarantee|simply|be taken)|"
        r"does not (?:prove|necessarily (?:mean|imply)|constitute|guarantee|imply|establish)|"
        r"insufficient to (?:prove|confirm|establish)|not necessarily|merely suggests?)\b|\bmore accurately,", re.I),
    "zh": re.compile(
        r"(?:尚|并|仍)?(?:不能|无法)(?:证明|说明|确认|确定|推出|断言|断定|认定|视为|当作|简单|仅凭|仅靠|只看|只凭|仅看|保证|承诺|直接解释)|"
        r"不足以(?:证明|说明|确认|断定)|只能(?:证明|说明)|"
        r"并不?(?:等于|等同于|意味着|代表|构成|保证|必然)|并非|更准确地说"),
}
SENTENCE = re.compile(r"[^。！？!?.\n](?:(?:\.(?=\d)|[^。！？!?.])*)")


def diagnostics(doc, genre, langs, custom):
    patterns = []
    for rule, (genres, en, zh, message) in RULES.items():
        if genre in genres:
            # 中文破折号规则已经涵盖英文形式。
            if rule == "B_EM_DASH_APPOSITIVE" and "zh" in langs:
                en = ""
            for language, pattern in (("en", en), ("zh", zh)):
                if pattern and language in langs:
                    flags = 0 if rule == "B_JOURNAL_AS_SUBJECT" else re.I
                    patterns.append((rule, re.compile(pattern, flags), message))
    for item in custom:
        if (item["lang"] in langs or item["lang"] in ("auto", "both", "*")) and (
                not item["genres"] or genre in item["genres"] or "*" in item["genres"]):
            patterns.append((item["id"], re.compile(item["pattern"], re.I), item["message"]))

    lengths = defaultdict(list)
    boosters = defaultdict(list)
    for p in doc.paragraphs:
        # 跨行短语匹配保留原偏移。
        text = re.sub(r"\s", " ", p.text)
        for rule, pattern, message in patterns:
            for m in pattern.finditer(text):
                yield doc.finding(rule, p.locate(m.start()), message)
        for m in PARENS.finditer(text):
            body = normalize(m[1])
            language = "zh" if CJK.search(body) else "en"
            if language in langs and len(body) > (18 if language == "zh" else 35) and not CITATION.fullmatch(body):
                yield doc.finding("B_PARASITIC_PARENTHETICAL", p.locate(m.start()),
                                  "Consider giving this explanation its own sentence.")
        for language in langs:
            boosters[language].extend(p.locate(m.start()) for m in BOOSTERS[language].finditer(text))
        if genre != "narrative":
            for language in sorted(langs):
                disavowal_hits = list(DISAVOWALS[language].finditer(text))
                if len(disavowal_hits) >= 2:
                    yield doc.finding(
                        "B_NEGATIVE_DISAVOWAL_CLUSTER", p.locate(disavowal_hits[1].start()),
                        "State the positive scope once; cut stacked negative disavowals in the same paragraph.",
                        matches=[m.group() for m in disavowal_hits])
        for m in SENTENCE.finditer(p.text):
            fragment = m.group()
            han, words = len(CJK.findall(fragment)), len(WORD.findall(fragment))
            language = "zh" if han > words else "en"
            size = han if language == "zh" else words
            if size and language in langs:
                start = m.start() + len(fragment) - len(fragment.lstrip())
                lengths[language].append((size, p.locate(start)))

    for language in sorted(langs):
        zh = language == "zh"
        total = len((CJK if zh else WORD).findall(doc.prose))
        hits = boosters[language]
        if genre != "narrative" and len(hits) >= 2 and 1000 * len(hits) > total * (1.5 if zh else 2.5):
            yield doc.finding("B_BOOSTER_INFLATION", hits[1],
                              "Check which intensifiers describe a measurable difference.")
        data = lengths[language]
        n = len(data)
        if n < 4:
            continue
        short = [line for size, line in data if size <= (15 if zh else 8)]
        long = [line for size, line in data if size > (85 if zh else 42)]
        if genre != "narrative" and (len(short) > .6*n or sum(v for v, _ in data) < (16 if zh else 9)*n):
            yield doc.finding("B_TELEGRAPHIC_COLLAPSE", short[0],
                              "Restore missing connections between short sentences.")
        if len(long) > .35*n:
            yield doc.finding("B_SENTENCE_BLOAT", long[0],
                              "Look for sentence boundaries between distinct claims.")
    run = 0
    last = None
    for line, count in doc.sections:
        run = run + 1 if count == last else 1
        last = count
        if count and run == 4:
            yield doc.finding("B_PARAGRAPH_ISOMORPHISM", line,
                              "Check whether each section needs the same number of paragraphs.")


NUMERIC = re.compile(r"(?<![A-Za-z\d])[-+−]?\d+(?:,\d{3})*(?:\.\d+)?(?:[ \t]*(?:[%％倍]|kg\b|km\b|cm\b|mg\b|万元|元))?")
WEAK = re.compile(r"\b(?:associated with|correlated with|suggests?|indicates?|may|might|could)\b"
                  r"|相关|关联|可能|表明存在", re.I)
STRONG = re.compile(r"\b(?:proves?|(?:definitively )?causes?|determines?|guarantees?)\b"
                    r"|证明了|完全导致|直接决定", re.I)
QUALIFIED = re.compile(r"\b(?:not|never|cannot|may|might|could|possibly|potentially|likely|"
                       r"unlikely to|fails? to)\s*$|(?:没有|未|并未|可能|不能|无法|难以)\s*$", re.I)


def similarity(a, b):
    return SequenceMatcher(None, a, b, autojunk=False).ratio()


def semantic_checks(old, new, terms):
    quotes = [(line, normalize(q)) for line, q in new.quotes]
    exact = {q for _, q in quotes}
    for line, original in old.quotes:
        quote = normalize(original)
        if len(quote) < 8 or quote in exact:
            continue
        score, target = max(((similarity(quote, q), n) for n, q in quotes), default=(0, 0))
        if score >= .55:
            yield new.finding("A_QUOTE_ALTERED", target, "Verify the wording against the original quotation.",
                              before_line=line)
        elif line in old.index:
            context = normalize(old.paragraphs[old.index[line]-1].text)
            if any(similarity(context, normalize(p.text)) >= .55 for p in new.paragraphs):
                yield old.finding("A_QUOTE_ALTERED", line, "Restore the missing quotation.", source="before")

    def key(value):
        return value.replace(",", "").replace("％", "%").replace("−", "-").strip().replace(" ", "")

    remaining = {key(m.group()) for m in NUMERIC.finditer(new.text)}
    for paragraph in old.paragraphs:
        numbers = list(NUMERIC.finditer(paragraph.text))
        lost = [m for m in numbers if key(m.group()) not in remaining]
        if lost and (len(lost)*2 >= len(numbers) or any(
                re.search(r"[^\d]|\d{3}", m.group()) for m in lost)):
            yield old.finding("A_NUMERIC_LOSS", paragraph.locate(lost[0].start()),
                              "Verify missing quantities and units against the source.",
                              source="before", missing=[m.group() for m in lost])
    for term in terms:
        if term in old.text and term not in new.text:
            yield old.finding("A_PROTECTED_TERM_ALTERED", old.text.count("\n", 0, old.text.index(term))+1,
                              "Restore the protected term verbatim.", source="before", term=term)

    def claims(doc):
        for p in doc.paragraphs:
            for m in re.finditer(r"[^。！？!?\n.;；]+", p.text):
                if m.group().strip():
                    yield normalize(m.group()), p.locate(m.start())

    previous = list(claims(old))
    current = list(claims(new))
    surviving = Counter(s for s, _ in current)
    removed = []
    for sentence, line in previous:
        if surviving[sentence]:
            surviving[sentence] -= 1
        elif WEAK.search(sentence):
            removed.append((sentence, line))
    if removed:
        for sentence, line in current:
            if not surviving[sentence] or WEAK.search(sentence):
                continue
            nearest, original_line = max(removed, key=lambda pair: similarity(pair[0], sentence))
            for m in STRONG.finditer(sentence):
                if not QUALIFIED.search(sentence[:m.start()]) and m.group().lower() not in nearest.lower():
                    yield new.finding("A_CAUSAL_UPGRADE", line, "Check that evidence supports a causal claim.",
                                      before_line=original_line)
                    break


def relapse(old_hits, new_hits, old, new):
    mapping = {}
    for i, j, size in SequenceMatcher(None, old.lines, new.lines, autojunk=False).get_matching_blocks():
        mapping.update((i+k+1, j+k+1) for k in range(size))
    before = defaultdict(list)
    after = defaultdict(list)
    for hit in old_hits:
        before[hit["rule_id"]].append(hit["line"])
    for hit in new_hits:
        after[hit["rule_id"]].append(hit["line"])
    for rule, lines in after.items():
        a, b = len(before[rule]), len(lines)
        if b > a:
            # 先核销原样保留的行，再按原文相似度匹配同一规则下改写过的行。
            remaining = Counter(lines)
            edited = []
            for source in before[rule]:
                target = mapping.get(source)
                if remaining[target]:
                    remaining[target] -= 1
                else:
                    edited.append(source)
            for source in edited:
                target = max((n for n in remaining if remaining[n]),
                             key=lambda n: similarity(old.lines[source-1], new.lines[n-1]))
                remaining[target] -= 1
            changed = sorted(remaining.elements())
            yield new.finding("B_RELAPSE_DETECTED", changed[0], f"{rule} {a} -> {b}",
                              category=rule, before_count=a, after_count=b, new_lines=changed)


def check_overlay(overlay):
    for field in ("suppress_track_b", "promote_to_track_a", "protected_terms"):
        values = overlay.get(field, [])
        if not isinstance(values, list) or not all(isinstance(v, str) and v for v in values):
            raise ValueError("Expected a list of strings for " + field)
    known = set(RULES) | {"B_BOOSTER_INFLATION", "B_SENTENCE_BLOAT", "B_TELEGRAPHIC_COLLAPSE",
                          "B_PARAGRAPH_ISOMORPHISM", "B_PARASITIC_PARENTHETICAL", "B_RELAPSE_DETECTED",
                          "B_NEGATIVE_DISAVOWAL_CLUSTER"}
    for item in overlay.get("extra_track_b_rules", []):
        if (not isinstance(item, dict) or not isinstance(item.get("genres"), list)
                or not all(isinstance(item.get(k), str) and item[k] for k in ("id", "message", "pattern", "lang"))
                or not item["id"].startswith("B_") or item["id"] in known):
            raise ValueError("Invalid or duplicate overlay rule")
        known.add(item["id"])
        re.compile(item["pattern"], re.I)


def lint(text, lang="auto", genre="general", overlay=None, before=None, allow_empty=False):
    overlay = overlay if overlay is not None else {}
    if not isinstance(overlay, dict):
        raise ValueError("Expected an overlay object")
    check_overlay(overlay)
    doc = Document(text)
    findings = []
    if not doc.paragraphs and not allow_empty:
        findings.append(doc.finding("A_VACUOUS_RUN", 1, "Provide at least one prose paragraph."))
    for rule, pattern, message in (
        ("A_PLACEHOLDER_LEAK", PLACEHOLDER, "Resolve the draft placeholder."),
        ("A_LOCAL_PATH_LEAK", LOCAL, "Remove the machine-specific path."),
    ):
        for m in pattern.finditer(doc.text):
            findings.append(doc.finding(rule, doc.text.count("\n", 0, m.start())+1, message))
    suppressed = set(overlay.get("suppress_track_b", []))
    promoted = set(overlay.get("promote_to_track_a", []))
    warnings = []
    for field, values in overlay.items():
        if field.startswith(("suppress", "disable")) and isinstance(values, list):
            for value in values:
                if isinstance(value, str) and value.startswith("A_"):
                    warnings.append("Cannot disable Track A rule " + value)

    def signals(document):
        langs = languages(document.prose, lang)
        return [hit for hit in diagnostics(document, genre, langs, overlay.get("extra_track_b_rules", []))
                if hit["rule_id"] not in suppressed]

    hits = signals(doc)
    report = []
    if before is not None:
        old = Document(before)
        if not old.paragraphs and not allow_empty:
            findings.append(old.finding("A_VACUOUS_RUN", 1, "Provide the original prose.", source="before"))
        findings.extend(semantic_checks(old, doc, overlay.get("protected_terms", [])))
        if "B_RELAPSE_DETECTED" not in suppressed:
            report = list(relapse(signals(old), hits, old, doc))
    for hit in hits + report:
        if hit["rule_id"] in promoted:
            hit.update(track="A", severity="error")
        findings.append(hit)
    findings.sort(key=lambda h: (h["line"], h["rule_id"]))
    errors = sum(h["track"] == "A" for h in findings)
    return dict(paragraphs_scanned=len(doc.paragraphs), genre=genre, languages=sorted(languages(doc.prose, lang)),
                findings=findings, diff_report=report, overlay_warnings=warnings,
                errors=errors, warnings=len(findings)-errors+len(warnings))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("file", nargs="?", type=Path)
    parser.add_argument("--diff", nargs=2, type=Path, metavar=("BEFORE", "AFTER"))
    parser.add_argument("--lang", choices=["auto", "zh", "en"], default="auto")
    parser.add_argument("--genre", choices=GENRES, default="general")
    parser.add_argument("--overlay", type=Path)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--fail-on-warnings", action="store_true")
    parser.add_argument("--allow-empty", action="store_true")
    args = parser.parse_args()
    if bool(args.file) == bool(args.diff):
        parser.error("Supply one file or --diff BEFORE AFTER")
    try:
        before, after = args.diff or (None, args.file)
        result = lint(after.read_text(encoding="utf-8"), args.lang, args.genre,
                      json.loads(args.overlay.read_text(encoding="utf-8")) if args.overlay else None,
                      before.read_text(encoding="utf-8") if before else None, args.allow_empty)
    except (OSError, ValueError, TypeError, re.error) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(result, ensure_ascii=False))
    else:
        for warning in result["overlay_warnings"]:
            print("warning", warning)
        for hit in result["findings"]:
            print(hit.get("source", "after"), hit["line"], hit["severity"], hit["rule_id"],
                  hit["guidance"], hit.get("new_lines", ""), hit["excerpt"])
        print("Paragraphs", result["paragraphs_scanned"], "Errors", result["errors"], "Warnings", result["warnings"])
    return int(bool(result["errors"] or (args.fail_on_warnings and result["warnings"])))


if __name__ == "__main__":
    raise SystemExit(main())
