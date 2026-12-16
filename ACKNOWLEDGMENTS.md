# Acknowledgments, Intellectual Lineage, and Clean-Room Provenance

`anti-defensive-writing` was built on top of intense real-world bilingual editing practice across academic journals, grant proposals, technical documentation, essays, and fiction, while standing on the shoulders of open-source pioneers, community writing discussions on GitHub and X, and decades of linguistics and LLM alignment research.

We gratefully acknowledge every source of inspiration below and document our strict **MIT Clean-Room Provenance** boundary.

---

## 1. Open-Source Projects & Community Inspirations

- **[Kiterlin/anti-defensive-writing](https://github.com/Kiterlin/anti-defensive-writing)** (MIT License): Pioneered the agent-skill framing of anti-defensive writing, positive scope positioning, and the press-conference mental model for scholarly and technical communication. Our project directly credits Kiterlin for popularizing the `anti-defensive-writing` concept in the Agent Skills ecosystem.
- **[Simon-Chng/anti-defensive-writing](https://github.com/Simon-Chng/anti-defensive-writing)**: Demonstrated clear functional separation between unnecessary defensive framing and reader-essential methodological context in English academic manuscripts and rebuttals.
- **[blader/humanizer](https://github.com/blader/humanizer)** and **[Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)**: Established the widely referenced community catalog of surface LLM patterns, inflated symbolism, and editorial voice awareness.
- **[hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop)**: Contributed sharp structural pattern taxonomy targeting throat-clearing openers, binary contrasts, and predictable rhetorical crutches.
- **[larashero3-dotcom/lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone)**: Contributed an important empirical methodology insight for Chinese prose: many widely repeated folk claims about AI writing collapse under controlled corpus testing, reminding practitioners to guard against measurement artifacts and denominator traps.
- **[Lauren Tan (`@poteto`) & cursor/plugins/pstack](https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md)** (`reframe`, `be-delusional`, `sharpen`, and [correct](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md)): Inspired our three-stage diagnostic compilation method, progressive-loading skill architecture, Chesterton's Fence subtraction discipline, non-vacuous external proof bars, and the Trust Inverted Pyramid.
- **Community practitioners on GitHub and X**: Countless researchers, engineers, and editors sharing real failure cases of RLHF hedging, de-AI overcorrection, and prompt-only rule decay directly shaped the failure modes documented in our four-quadrant benchmark.

---

## 2. Linguistics, Rhetoric & LLM Alignment Foundations

Every core editing distinction in this repository is anchored in verified primary scholarship:

1. **Metadiscourse, Hedges, and Boosters**: Ken Hyland (1998, *Text*, [DOI: 10.1515/text.1.1998.18.3.349](https://doi.org/10.1515/text.1.1998.18.3.349); 2005, *Metadiscourse*, Continuum/Bloomsbury).
2. **Politeness Theory & Face-Threatening Acts**: Penelope Brown & Stephen C. Levinson (1987, *Politeness: Some Universals in Language Usage*, Cambridge University Press, [Crossref Record](https://api.crossref.org/works/10.1017/CBO9780511813085)).
3. **Cooperative Principle & Conversational Maxims**: H. P. Grice (1975, *Logic and Conversation*, [Crossref Record](https://api.crossref.org/works/10.1163/9789004368811_003)).
4. **Argumentation Layout (Warrant, Qualifier, Rebuttal)**: Stephen E. Toulmin (1958/2003, *The Uses of Argument*, Cambridge University Press, [DOI: 10.1017/CBO9780511840005](https://doi.org/10.1017/CBO9780511840005)).
5. **Rhetorical Structure Theory**: William C. Mann & Sandra A. Thompson (1988, *Text*, [DOI: 10.1515/text.1.1988.8.3.243](https://doi.org/10.1515/text.1.1988.8.3.243)).
6. **Systemic Functional Linguistics, Grammatical Metaphor & Nominalization**: M. A. K. Halliday & J. R. Martin (1993, *Writing Science: Literacy and Discursive Power*, [Routledge Catalog](https://www.routledge.com/Writing-Science-Literacy-and-Discursive-Power/Halliday-Martin/p/book/9780750700450)).
7. **Information Structure, Topic/Stress Position & QUD**: George D. Gopen & Judith A. Swan (1990, *The Science of Scientific Writing*, *American Scientist*, [JSTOR](https://www.jstor.org/stable/29774235)); Manfred Krifka (2008, *Basic Notions of Information Structure*, [PDF](https://real.mtak.hu/55105/1/aling.55.2008.3-4.2.pdf)).
8. **LLM Post-Training Alignment, Sycophancy, Excess Vocabulary & Evaluation Pitfalls**:
   - Mrinank Sharma et al. (ICLR 2024, *Towards Understanding Sycophancy in Language Models*, [arXiv:2310.13548](https://arxiv.org/abs/2310.13548); [Anthropic Research](https://www.anthropic.com/research/towards-understanding-sycophancy-in-language-models)).
   - Robert Kirk et al. (ICLR 2024, *Understanding the Effects of RLHF on LLM Generalisation and Diversity*, [arXiv:2310.06452](https://arxiv.org/abs/2310.06452)).
   - Tuhin Chakrabarty et al. (CHI 2024, *Art or Artifice? Large Language Models and the False Promise of Creativity*, [arXiv:2309.14556](https://arxiv.org/abs/2309.14556)).
   - Dmitry Kobak et al. (2025, *Delving into LLM-assisted writing in biomedical publications through excess vocabulary*, *Science Advances* 11(27), [arXiv:2406.07016](https://arxiv.org/abs/2406.07016)).
   - Verbalized Sampling & Mode Collapse Recovery (2025, [arXiv:2510.01171](https://arxiv.org/abs/2510.01171)).
   - Anthropic Scaling Monosemanticity (2024, [Transformer Circuits](https://transformer-circuits.pub/2024/scaling-monosemanticity/)).

---

## 3. Clean-Room MIT License Provenance Statement

To guarantee unambiguous commercial and non-commercial usability under the **MIT License**:

1. Every Markdown specification, linguistic reference, Python linter script, hook template, and bilingual test fixture in this repository was authored **100% from scratch** by **木易Muyiz**.
2. Zero prose, code, regex definitions, or third-party proprietary corpus statistics were copied from any `CC BY-NC 4.0` or non-commercial repository.
3. All benchmark examples in `tests/fixtures/` are original synthetic bilingual constructions crafted specifically for public reproducible evaluation, containing zero private manuscripts, personal identifiers, or proprietary corpus excerpts.
4. Automated release hygiene checks (`scripts/audit_release_hygiene.py`) verify clean provenance, zero local-path leaks, and zero restricted-license remnants prior to publication.
