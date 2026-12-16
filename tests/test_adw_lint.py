import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from hooks import common_hook_core as hooks
from scripts import adw_lint as adw


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures"
LINTER = ROOT / "scripts" / "adw_lint.py"
AUDIT = ROOT / "scripts" / "audit_release_hygiene.py"
INVARIANTS = {
    "A_VACUOUS_RUN", "A_PLACEHOLDER_LEAK", "A_LOCAL_PATH_LEAK",
    "A_QUOTE_ALTERED", "A_NUMERIC_LOSS", "A_CAUSAL_UPGRADE",
}


def fixture(name):
    return (FIXTURES / (name + ".md")).read_text(encoding="utf-8")


def ids(report):
    return {entry["rule_id"] for entry in report["findings"]}


def invoke(script, *args, stdin=None, cwd=ROOT):
    env = os.environ.copy()
    env.pop("ADW_OVERLAY", None)
    return subprocess.run([sys.executable, "-B", str(script), *map(str, args)],
                          input=stdin, capture_output=True, encoding="utf-8", env=env, cwd=cwd)


class TempCase(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory(dir=ROOT / "tests")
        self.addCleanup(directory.cleanup)
        self.work = Path(directory.name)

    def draft(self, name, text):
        path = self.work / name
        path.write_text(text, encoding="utf-8")
        return path

    def cli(self, *args, status=0):
        proc = invoke(LINTER, *args, "--json")
        self.assertEqual(proc.returncode, status, proc.stderr or proc.stdout)
        return json.loads(proc.stdout)


class MaskTests(unittest.TestCase):
    def assert_clean(self, text):
        result = adw.lint(text)
        self.assertGreater(result["paragraphs_scanned"], 0)
        self.assertEqual(result["findings"], [])
        self.assertEqual((result["errors"], result["warnings"]), (0, 0))

    def test_direct_quotes(self):
        self.assert_clean('The log reads "We do not claim that the tide fell." '
                          '记录写着“不能据此认定因果”和「需要指出的是，样本很小」。')

    def test_block_quotes(self):
        self.assert_clean("A shift supervisor marked the passage.\n\n"
                          "> We do not attempt to resolve [TODO].\n"
                          "  > 这并不是说记录有误。\n> > We make no claim.")

    def test_fences_of_both_kinds_and_lengths(self):
        for mark in ("~", "\x60"):
            with self.subTest(mark=mark):
                self.assert_clean(f"Read the following examples.\n{mark*4}text\n"
                                  f"{mark*3}\n本文并不讨论【待补】。\nWe do not claim [TBD].\n{mark*4}")

    def test_inline_code_and_html(self):
        self.assert_clean('See \x60We make no claim [TBD]\x60 and '
                          '\x60\x60a \x60 本文无意\x60\x60 for examples.\n'
                          '<span title="we do not claim">Read this.</span>\n'
                          '<!-- [TODO]\n需要指出的是，估计不够精确。 -->')

    def test_math(self):
        self.assert_clean("The label is $x + [TODO] + 底层逻辑$.\n"
                          "$$\nWe do not claim [TBD]\n$$\nThe axis gives the distance.")

    def test_urls_and_link_targets(self):
        self.assert_clean("Read [the index](notes/底层逻辑(subset).md) "
                          "or visit https://example.invalid/本文并不/[TBD] for details.")

    def test_link_label_and_visible_html_are_prose(self):
        result = adw.lint("[本文无意解释](page.md)\n\n<span>We do not claim a trend.</span>")
        self.assertEqual([(h["rule_id"], h["line"], h["paragraph"]) for h in result["findings"]],
                         [("B_OVERT_DEFENSIVE", 1, 1), ("B_OVERT_DEFENSIVE", 3, 2)])

    def test_line_numbers_survive_multiline_masking(self):
        result = adw.lint("# Title\nFirst entry.\n\n~~~\n[TBD]\n~~~\n"
                          "Second entry.\nWe do not claim a change.\n\n【待核实】")
        self.assertEqual(result["paragraphs_scanned"], 3)
        self.assertEqual([(h["line"], h["paragraph"], h["track"], h["severity"])
                          for h in result["findings"]], [(8, 2, "B", "warning"), (10, 3, "A", "error")])
        for hit in result["findings"]:
            for key in ("category", "rule_id", "excerpt", "guidance"):
                self.assertTrue(hit[key])


class HardGateTests(TempCase):
    def test_empty_or_code_only_fails_unless_explicitly_allowed(self):
        for text in ("", "\n \t\n", "~~~\n[TBD]\n~~~", "> Quoted material only."):
            with self.subTest(text=text):
                self.assertEqual(ids(adw.lint(text)), {"A_VACUOUS_RUN"})
        empty = self.draft("blank.md", "")
        self.assertEqual(self.cli(empty, status=1)["errors"], 1)
        self.assertEqual(self.cli(empty, "--allow-empty")["paragraphs_scanned"], 0)

    def test_placeholder_forms(self):
        for marker in ("[TBD]", "[TODO]", "[CITATION NEEDED]", "[Insert chart]", "【待核实】", "[待补]"):
            with self.subTest(marker=marker):
                report = adw.lint("The ledger records " + marker)
                self.assertEqual(ids(report), {"A_PLACEHOLDER_LEAK"})
                self.assertEqual(report["errors"], 1)

    def test_private_paths(self):
        for path in ("/" + "Users/" + "sample/draft", "/" + "home/" + "sample/draft",
                     "C:" + "\\Users\\" + "sample\\draft", ".agents/skills/sample", ".agents/rules/sample"):
            with self.subTest(path=path):
                self.assertEqual(ids(adw.lint("See " + path)), {"A_LOCAL_PATH_LEAK"})

    def test_cli_overediting(self):
        report = self.cli("--diff", FIXTURES / "q2_over_edited_before_en.md",
                          FIXTURES / "q2_over_edited_after_en.md", status=1)
        self.assertTrue({"A_QUOTE_ALTERED", "A_NUMERIC_LOSS", "A_CAUSAL_UPGRADE",
                         "B_TELEGRAPHIC_COLLAPSE"} <= ids(report))
        self.assertEqual({h["track"] for h in report["findings"] if h["severity"] == "error"}, {"A"})

    def test_altered_quote_in_both_languages(self):
        for before, after in [('Log: "First train at six."', 'Log: "Last train at six."'),
                              ("记录写道「东岸渡口清晨六点开门」。", "记录写道「西岸渡口清晨六点开门」。")]:
            with self.subTest(before=before):
                self.assertEqual(ids(adw.lint(after, before=before)), {"A_QUOTE_ALTERED"})

    def test_dropped_quote_in_retained_paragraph(self):
        original = 'The dispatch sheet records "Closed for the night."'
        self.assertIn("A_QUOTE_ALTERED", ids(adw.lint("The dispatch sheet records.", before=original)))
        separate = original + "\n\nThe bridge opened."
        self.assertFalse(adw.lint("The bridge opened.", before=separate)["findings"])

    def test_exact_quote_after_reflow_beats_fuzzy_match(self):
        before = 'Note: "Only one gate opened."'
        after = 'Note: "Only one gate closed." The original says “Only one\n gate opened.”'
        self.assertNotIn("A_QUOTE_ALTERED", ids(adw.lint(after, before=before)))

    def test_numeric_anchors_and_units(self):
        for value in ("0.15", "2.36%", "10%", "5,024", "1990", "2024", "3.5倍", "6.4%", "18,000"):
            with self.subTest(value=value):
                result = adw.lint("The ledger lists a change.", before="The ledger lists " + value)
                self.assertEqual(ids(result), {"A_NUMERIC_LOSS"})
                self.assertEqual(result["findings"][0]["missing"], [value])

    def test_preserved_numbers_and_code_exclusion(self):
        before = "The meter read 5,024 in 2024.\n~~~\nvalue = 71\n~~~"
        after = "In 2024 the meter read 5024."
        self.assertEqual(adw.lint(after, before=before)["findings"], [])

    def test_causal_upgrade_in_both_languages(self):
        for before, after in [
                ("Shade is correlated with growth.", "Shade definitively causes growth."),
                ("The screen may reduce glare.", "The screen guarantees lower glare."),
                ("温差与发芽率相关。", "温差直接决定发芽率。"),
                ("记录表明存在差异。", "记录证明了差异。")]:
            with self.subTest(before=before):
                self.assertEqual(ids(adw.lint(after, before=before)), {"A_CAUSAL_UPGRADE"})
                self.assertNotIn("A_CAUSAL_UPGRADE", ids(adw.lint(after)))

    def test_no_upgrade_when_caution_survives(self):
        for changed in ("Heat may cause cracks.", "Heat does not cause cracks.", "Heat suggests a risk."):
            self.assertFalse(adw.lint(changed, before="Heat is associated with cracks.")["errors"])


class DiagnosticTests(TempCase):
    def test_q1_patterns_in_both_languages(self):
        required = {"B_OVERT_DEFENSIVE", "B_COVERT_STAT_DEFENSIVE", "B_FACEWORK_OPENER",
                    "B_STACKED_HEDGE", "B_FALSE_ANTITHESIS", "B_BUREAUCRATIC_SHELL",
                    "B_MINDREADING_COPY", "B_PARAGRAPH_ISOMORPHISM", "B_BOOSTER_INFLATION"}
        for lang in ("en", "zh"):
            result = adw.lint(fixture("q1_true_positives_" + lang))
            self.assertEqual(result["paragraphs_scanned"], 12)
            self.assertEqual(result["errors"], 0)
            self.assertEqual(ids(result), required | ({"B_SLOGAN_JINGLE"} if lang == "zh" else set()))

    def test_cli_advisory_status(self):
        draft = FIXTURES / "q1_true_positives_en.md"
        normal = self.cli(draft, "--lang", "en")
        self.assertGreater(normal["warnings"], 0)
        self.assertEqual(self.cli(draft, "--fail-on-warnings", status=1), normal)

    def test_auto_mixed_and_explicit_languages(self):
        text = "本文并不讨论流量。\n\nIt is worth noting that the river rose."
        self.assertEqual(ids(adw.lint(text)), {"B_OVERT_DEFENSIVE", "B_FACEWORK_OPENER"})
        self.assertEqual(ids(adw.lint(text, lang="zh")), {"B_OVERT_DEFENSIVE"})
        self.assertEqual(ids(adw.lint(text, lang="en")), {"B_FACEWORK_OPENER"})

    def test_genre_routing_for_statistics_and_journals(self):
        for genre in adw.GENRES:
            for text in ("Writing in Coastal Review, the team reported limited statistical power.",
                         "《潮汐研究》指出，统计检验力不足。"):
                with self.subTest(genre=genre, text=text):
                    found = ids(adw.lint(text, genre=genre))
                    self.assertEqual("B_COVERT_STAT_DEFENSIVE" in found, genre in ("academic_empirical", "general"))
                    self.assertEqual("B_JOURNAL_AS_SUBJECT" in found, genre in ("academic_empirical", "academic_theory"))

    def test_statistical_detail(self):
        for phrase in ("significant at the 1% level", "significant at the 5% level",
                       "(SE = 0.024)", "p = 0.0431", "在1%的水平上显著", "在5%水平上显著", "与零无法区分"):
            with self.subTest(phrase=phrase):
                self.assertIn("B_COVERT_STAT_DEFENSIVE", ids(adw.lint(phrase, genre="academic_empirical")))

    def test_policy_slogans(self):
        for genre in ("grants_policy", "academic_theory", "general"):
            self.assertEqual(ids(adw.lint("各站都要测得准、查得清。", genre=genre)), {"B_SLOGAN_JINGLE"})

    def test_media_reader_assumptions(self):
        for text in ("Deep down, we all know the answer.", "这大概是每位旅客的心声。"):
            self.assertEqual(ids(adw.lint(text, genre="essays_media")), {"B_MINDREADING_COPY"})
            self.assertFalse(adw.lint(text, genre="tech_lay")["warnings"])

    def test_hedges_in_one_clause(self):
        for text in ("The logs may suggest that rain could delay repairs.", "风力在一定程度上可能影响航速。"):
            self.assertIn("B_STACKED_HEDGE", ids(adw.lint(text, genre="tech_lay")))
        for text in ("Wind may slow the boat in shallow water.", "风力可能影响浅水区的航速。"):
            self.assertFalse(adw.lint(text)["warnings"])

    def test_parenthetical_length_and_exemptions(self):
        for body, limit in (("a", 35), ("说", 18)):
            prefix = "Read " if body == "a" else "请看"
            self.assertFalse(adw.lint(prefix + "(" + body*limit + ")")["warnings"])
            self.assertEqual(ids(adw.lint(prefix + "（" + body*(limit+1) + "）")), {"B_PARASITIC_PARENTHETICAL"})
        citations = ("(Field Archive et al., 2020; Survey Unit & Port Office, 2024) "
                     "(Table 1) (Figure 2) (Panel A) (Eq. 1) (N = 500) (GDP)")
        self.assertFalse(adw.lint("The report gives the count " + citations)["warnings"])

    def test_dash_asides(self):
        for text in ("The latch—still wet—slipped.", "船员——昨晚值班的人——推开了门。"):
            hit, = adw.lint(text)["findings"]
            self.assertEqual(hit["rule_id"], "B_EM_DASH_APPOSITIVE")
            self.assertEqual(adw.lint(text, genre="narrative")["warnings"], 0)

    def test_chinese_date_ranges_and_compound_links_not_flagged_as_dash_asides(self):
        clean_samples = (
            "基于2019—2024年面板与2023—2025年行动计划，建立学校—基层卫生院转介与工作—生活平衡机制。",
            "Policy records from 2019—2024 and 2023—2025 track county clinic referrals.",
        )
        for text in clean_samples:
            with self.subTest(text=text):
                self.assertNotIn("B_EM_DASH_APPOSITIVE", ids(adw.lint(text)))

    def test_booster_density_needs_repetition_and_concentration(self):
        for token, filler in (("pivotal ", "sample "), ("彰显", "潮")):
            self.assertFalse(adw.lint(token)["warnings"])
            self.assertEqual(ids(adw.lint(token*2)), {"B_BOOSTER_INFLATION"})
            self.assertFalse(adw.lint(token*2 + filler*1500)["warnings"])

    def test_short_sentences_need_four(self):
        for sentence in ("It ran. ", "开船了。"):
            self.assertFalse(adw.lint(sentence*3)["warnings"])
            self.assertEqual(ids(adw.lint(sentence*4)), {"B_TELEGRAPHIC_COLLAPSE"})
        self.assertEqual(ids(adw.lint(fixture("q2_over_edited_telegraphic_zh"))), {"B_TELEGRAPHIC_COLLAPSE"})

    def test_sentence_bloat_boundaries(self):
        for word, stop, limit in (("wave ", ".", 42), ("水", "。", 85)):
            short, long = word*limit + stop, word*(limit+1) + stop
            self.assertFalse(adw.lint(short*3 + long)["warnings"])
            self.assertEqual(ids(adw.lint(short*2 + long*2)), {"B_SENTENCE_BLOAT"})

    def test_four_consecutive_three_paragraph_sections(self):
        section = "## Tide\nFirst entry.\n\nSecond entry.\n\nThird entry.\n\n"
        self.assertIn("B_PARAGRAPH_ISOMORPHISM", ids(adw.lint(section*4)))
        self.assertNotIn("B_PARAGRAPH_ISOMORPHISM", ids(adw.lint(section*2 + "Extra.\n\n" + section*2)))

    def test_narrative_inversion(self):
        for text in ("One. Two. Three. Four. Pivotal—paramount. Less precise.",
                     "灯灭了。风停了。门开了。船走了。精准——赋能。估计不精确。"):
            self.assertTrue({"B_BOOSTER_INFLATION", "B_TELEGRAPHIC_COLLAPSE",
                             "B_EM_DASH_APPOSITIVE", "B_COVERT_STAT_DEFENSIVE"} <= ids(adw.lint(text)))
            self.assertFalse(adw.lint(text, genre="narrative")["findings"])

    def test_narrative_explanatory_deflation(self):
        for text in ("This moment symbolized her courage.", "这一幕象征了他的勇气。"):
            self.assertEqual(ids(adw.lint(text, genre="narrative")), {"B_EXPLANATORY_DEFLATION"})
            self.assertFalse(adw.lint(text, genre="general")["findings"])

    def test_q4_healthy_academic_and_narrative(self):
        for lang in ("zh", "en"):
            for prefix, genre in (("", "academic_empirical"), ("narrative_", "narrative")):
                with self.subTest(lang=lang, genre=genre):
                    text = fixture("q4_keep_as_is_" + prefix + lang)
                    report = adw.lint(text, genre=genre, before=text)
                    self.assertGreater(report["paragraphs_scanned"], 0)
                    self.assertEqual(report["findings"], [])
                    self.assertEqual(report["diff_report"], [])

    def test_mixed_file_counts_each_dash_aside_once(self):
        text = "The latch—still wet—slipped.\n\n门外的雨停了。"
        hits = adw.lint(text)["findings"]
        self.assertEqual([(h["rule_id"], h["line"]) for h in hits], [("B_EM_DASH_APPOSITIVE", 1)])

    def test_overt_defensive_extended_disavowals(self):
        for phrase in ("cannot be taken as proof", "does not necessarily imply",
                       "insufficient to establish", "More accurately, the shift was small.",
                       "不能仅凭这一指标下结论。", "现有数据不足以说明机制。", "该结果只能说明短期波动。",
                       "更准确地说，这是样本差异。"):
            with self.subTest(phrase=phrase):
                self.assertIn("B_OVERT_DEFENSIVE", ids(adw.lint(phrase)))

    def test_negative_disavowal_cluster_density_and_legitimate_single_negation(self):
        for single in (
            "A worker timeout does not prove your service skipped the work.",
            "由于数据为非实验面板，上述发现不能直接解释为因果效应。",
            "该政策并非适用于全部沿海港口。",
        ):
            with self.subTest(single=single):
                self.assertEqual(adw.lint(single)["findings"], [])

        for clustered, lang in (
            ("该指标并非决定因素，不代表长期趋势，也不能证明政策有效。", "zh"),
            ("This ratio does not prove causality, does not constitute proof, and cannot guarantee stability.", "en"),
        ):
            with self.subTest(lang=lang):
                report = adw.lint(clustered, lang=lang)
                hits = [h for h in report["findings"] if h["rule_id"] == "B_NEGATIVE_DISAVOWAL_CLUSTER"]
                self.assertEqual(len(hits), 1)
                self.assertGreaterEqual(len(hits[0]["matches"]), 2)

    def test_negative_disavowal_cluster_respects_quotes_and_narrative_inversion(self):
        quoted = '记录原文称“这并非定论，不代表全部样本，也不能证明因果”。'
        self.assertEqual(adw.lint(quoted)["findings"], [])
        narrative = "他并非畏惧这一剑，也不代表愿意认输，更不能证明师门规矩有错。"
        self.assertNotIn("B_NEGATIVE_DISAVOWAL_CLUSTER", ids(adw.lint(narrative, genre="narrative")))

    def test_negative_disavowal_cluster_overlay_control(self):
        text = "该指标并非决定因素，不代表长期趋势，也不能证明政策有效。"
        suppressed = adw.lint(text, overlay={"suppress_track_b": ["B_NEGATIVE_DISAVOWAL_CLUSTER"]})
        self.assertNotIn("B_NEGATIVE_DISAVOWAL_CLUSTER", ids(suppressed))
        promoted = adw.lint(text, overlay={"promote_to_track_a": ["B_NEGATIVE_DISAVOWAL_CLUSTER"]})
        hit, = [h for h in promoted["findings"] if h["rule_id"] == "B_NEGATIVE_DISAVOWAL_CLUSTER"]
        self.assertEqual((hit["track"], hit["severity"]), ("A", "error"))


class DiffAndOverlayTests(TempCase):
    def test_relapse_counts_and_lines_in_both_languages(self):
        for lang in ("en", "zh"):
            with self.subTest(lang=lang):
                old = FIXTURES / f"q3_relapse_before_{lang}.md"
                new = FIXTURES / f"q3_relapse_after_{lang}.md"
                result = self.cli("--diff", old, new)
                self.assertEqual(result["errors"], 0)
                rows = {r["category"]: r for r in result["diff_report"]}
                for category, line in (("B_FACEWORK_OPENER", 3), ("B_OVERT_DEFENSIVE", 5),
                                       ("B_COVERT_STAT_DEFENSIVE", 5), ("B_BUREAUCRATIC_SHELL", 7)):
                    row = rows[category]
                    self.assertEqual(row["rule_id"], "B_RELAPSE_DETECTED")
                    self.assertEqual((row["before_count"], row["after_count"]), (0, 1))
                    self.assertEqual(row["new_lines"], [line])
                    self.assertIn("0 -> 1", row["guidance"])
                self.assertFalse(self.cli("--diff", new, old)["diff_report"])

    def test_moved_existing_warning_is_not_a_new_warning(self):
        original = "We do not claim a change."
        edited = "One more entry.\n\n" + original + "\n\nWe make no claim about tides."
        row, = adw.lint(edited, before=original)["diff_report"]
        self.assertEqual((row["before_count"], row["after_count"], row["new_lines"]), (1, 2, [5]))

    def test_edited_existing_warning_is_not_a_new_warning(self):
        original = "We do not claim a change."
        edited = "We do not claim a large change.\n\nWe make no claim about tides."
        row, = adw.lint(edited, before=original)["diff_report"]
        self.assertEqual(row["new_lines"], [3])

    def test_custom_overlay_rule_language_and_genre(self):
        overlay = self.draft("overlay.json", json.dumps({"extra_track_b_rules": [{
            "id": "B_CHECK_PERIOD", "lang": "en", "genres": ["tech_lay"],
            "pattern": r"\bsoon\b", "message": "Give a time interval."
        }]}))
        draft = self.draft("notes.md", "The dial settles soon.")
        report = self.cli(draft, "--overlay", overlay, "--genre", "tech_lay")
        hit, = report["findings"]
        self.assertEqual((hit["track"], hit["rule_id"], hit["guidance"]),
                         ("B", "B_CHECK_PERIOD", "Give a time interval."))
        self.assertFalse(self.cli(draft, "--overlay", overlay)["findings"])
        self.assertFalse(self.cli(draft, "--overlay", overlay, "--genre", "tech_lay", "--lang", "zh")["findings"])

    def test_overlay_promotes_and_suppresses(self):
        overlay = self.draft("house.json", json.dumps({
            "promote_to_track_a": ["B_FALSE_ANTITHESIS"],
            "suppress_track_b": ["B_FACEWORK_OPENER"],
        }))
        draft = self.draft("claim.md", "To be clear, the delay affected not trains, but buses.")
        self.assertEqual(self.cli(draft)["warnings"], 2)
        hit, = self.cli(draft, "--overlay", overlay, status=1)["findings"]
        self.assertEqual((hit["rule_id"], hit["severity"], hit["track"]), ("B_FALSE_ANTITHESIS", "error", "A"))

    def test_overlay_cannot_disable_any_core_gate(self):
        overlay = self.draft("overlay.json", json.dumps({"suppress_track_b": sorted(INVARIANTS)}))
        old = FIXTURES / "q2_over_edited_before_en.md"
        new = FIXTURES / "q2_over_edited_after_en.md"
        empty = self.draft("blank.md", "")
        draft = self.draft("incomplete.md", "[Insert date] .agents/rules/example")
        reports = [self.cli(*args, "--overlay", overlay, status=1)
                   for args in [(empty,), (draft,), ("--diff", old, new)]]
        self.assertTrue(INVARIANTS <= set().union(*(ids(report) for report in reports)))
        for result in reports:
            messages = "\n".join(result["overlay_warnings"])
            for rule in INVARIANTS:
                self.assertIn(rule, messages)

    def test_protected_term_must_survive_verbatim(self):
        rules = {"protected_terms": ["tidal prism"]}
        original = "The team measured the tidal prism."
        self.assertEqual(ids(adw.lint("The team measured the tide.", before=original, overlay=rules)),
                         {"A_PROTECTED_TERM_ALTERED"})
        self.assertFalse(adw.lint("The tidal prism fell.", before=original, overlay=rules)["errors"])


class HookTests(TempCase):
    def test_context_truncation_is_exact(self):
        overlay = ROOT / "hooks" / "preference_ledger.template.json"
        full = hooks.load_core_context(ROOT, "narrative", overlay, max_chars=100000)
        self.assertIn("sampling interval", full)
        self.assertIn((ROOT / "references" / "06_narrative_and_fiction.md").read_text(encoding="utf-8"), full)
        self.assertGreater(len(full), 8000)
        for limit in (-1, 0, 1, 53, 7999, 8000, len(full), len(full)+1):
            with self.subTest(limit=limit):
                self.assertEqual(hooks.load_core_context(ROOT, "narrative", overlay, limit), full[:max(limit, 0)])

    def test_genre_from_prompt_or_filename(self):
        for prompt, name, genre in [
                ("请润色小说", "", "narrative"), ("", "regression.md", "academic_empirical"),
                ("Revise the theory", "", "academic_theory"), ("政策建议", "", "grants_policy"),
                ("", "guide.md", "tech_lay"), ("Revise the essay", "", "essays_media"),
                ("", "draft.md", "general")]:
            with self.subTest(genre=genre):
                self.assertEqual(hooks.detect_genre(prompt, name), genre)

    def test_prompt_adapters_leave_no_plaintext(self):
        prompt = "Revise the story " + os.urandom(12).hex() + " 雨声"
        digest = hashlib.sha256(prompt.encode("utf-8")).hexdigest()
        self.assertEqual(hooks.hash_text(prompt), digest)
        folder = ROOT / "hooks"
        for client, event in [("claude-code", "UserPromptSubmit"), ("codex", "UserPromptSubmit"),
                              ("antigravity", "prompt")]:
            with self.subTest(client=client):
                adapter = folder / client / "adw_hook.py"
                data = {"hook_event_name": event, "prompt": prompt}
                initial = invoke(adapter, stdin=json.dumps(data), cwd=self.work)
                self.assertEqual(initial.returncode, 0, initial.stderr)
                self.assertNotIn(prompt, initial.stdout + initial.stderr)
                payload = json.loads(initial.stdout)
                if client == "antigravity":
                    self.assertEqual(payload["prompt_hash"], digest)
                    context = payload["context"]
                else:
                    context = payload["hookSpecificOutput"]["additionalContext"]
                self.assertEqual(context, hooks.load_core_context(ROOT, "narrative"))
                data["previous_hash"] = digest
                duplicate = invoke(adapter, stdin=json.dumps(data), cwd=self.work)
                self.assertEqual(json.loads(duplicate.stdout), {})
                self.assertEqual(list(self.work.iterdir()), [])
        for item in folder.rglob("*"):
            if item.is_file():
                self.assertNotIn(prompt.encode("utf-8"), item.read_bytes())

    def test_post_edit_returns_hard_errors_and_overlay(self):
        draft = self.draft("guide.md", "Read after a while. [TODO]")
        overlay = ROOT / "hooks" / "preference_ledger.template.json"
        result = hooks.run_post_edit_lint(ROOT, draft, overlay_path=overlay)
        self.assertEqual(result["genre"], "tech_lay")
        self.assertEqual(ids(result), {"A_PLACEHOLDER_LEAK", "B_METER_TIMING"})

    def test_session_and_post_edit_dispatch(self):
        draft = self.draft("report.md", "The next reading is [TBD].")
        for client in ("codex", "claude-code"):
            script = ROOT / "hooks" / client / "adw_hook.py"
            start = invoke(script, stdin=json.dumps({"hook_event_name": "SessionStart"}))
            output = json.loads(start.stdout)["hookSpecificOutput"]
            self.assertEqual(output["hookEventName"], "SessionStart")
            self.assertEqual(output["additionalContext"], hooks.load_core_context(ROOT, "general"))
            event = {"hook_event_name": "PostToolUse", "tool_name": "Edit",
                     "cwd": str(self.work), "tool_input": {"file_path": draft.name}}
            result = invoke(script, stdin=json.dumps(event))
            context = json.loads(result.stdout)["hookSpecificOutput"]["additionalContext"]
            self.assertIn("A_PLACEHOLDER_LEAK", context)
        script = ROOT / "hooks" / "antigravity" / "adw_hook.py"
        for event in ("start", "check", "report"):
            payload = json.dumps({"event": event, "file_path": str(draft)})
            result = json.loads(invoke(script, stdin=payload).stdout)
            if event == "start":
                self.assertEqual(result["context"], hooks.load_core_context(ROOT, "general"))
            else:
                self.assertEqual(ids(result), {"A_PLACEHOLDER_LEAK"})


class ReleaseTests(TempCase):
    def audit(self, root, status):
        result = invoke(AUDIT, root, "--json")
        self.assertEqual(result.returncode, status, result.stderr or result.stdout)
        report = json.loads(result.stdout)
        self.assertEqual(report["ok"], status == 0)
        return report

    def project(self):
        self.draft("LICENSE", "MIT License\n")
        self.draft("SKILL.md", "---\nname: sample\ndescription: Check prose\n---\n\nRead the draft.")

    def test_repo_passes_nonvacuous_audit(self):
        report = self.audit(ROOT, 0)
        self.assertGreater(report["files_scanned"], 0)
        self.assertEqual(report["problems"], [])
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertEqual(report["skill"]["chars"], len(text))
        self.assertEqual(report["skill"]["words"], len(text.split()))
        self.assertLessEqual(report["skill"]["est_tokens"], 1100)

    def test_empty_repository_fails(self):
        report = self.audit(self.work, 1)
        self.assertEqual(report["files_scanned"], 0)
        self.assertIn("No files scanned", report["problems"])

    def test_synthetic_local_leak(self):
        self.project()
        self.audit(self.work, 0)
        self.draft("notes.md", "/home/sample/draft.md")  # synthetic-leak-fixture
        problems = self.audit(self.work, 1)["problems"]
        self.assertEqual(len(problems), 1)
        self.assertIn("notes.md:1", problems[0])

    def test_broken_link_and_invalid_frontmatter(self):
        self.project()
        self.draft("SKILL.md", "---\nname: sample\n---\n\n[Notes](missing.md)")
        problems = self.audit(self.work, 1)["problems"]
        self.assertTrue(any("description" in p for p in problems))
        self.assertTrue(any("missing.md" in p for p in problems))

    def test_restricted_license_and_prompt_storage(self):
        self.project()
        self.draft("LICENSE", "MIT License\nCC BY-NC 4.0\n")
        (self.work / "hooks").mkdir()
        self.draft("hooks/notes.txt", "last-prompt.txt")
        problems = self.audit(self.work, 1)["problems"]
        self.assertTrue(any("restricted license" in p for p in problems))
        self.assertTrue(any("prompt storage" in p for p in problems))


if __name__ == "__main__":
    unittest.main()
