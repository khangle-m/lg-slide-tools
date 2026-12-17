---
name: lg-business-slides
description: Create, edit, or review LG-style business slides on any work topic, using a supplied template or the reference visual system. Use for LG/HQ presentations, business reviews, research, proposals, strategy, roadmaps, processes, technical explanations, product comparisons, training, issue analysis, and eCRM. Also matches slide LG, format HQ, and trình bày theo style LG. Adapt the layout to the communication task while preserving the requested scope and evidence.
---

# LG business slides

Apply a consistent visual identity to the user's topic and choose the structure that makes that topic understandable. The original reference family is LG eCRM reporting. The shared style works independently of that subject. This is an independent workflow, not an official LG-wide brand standard.

Installation does not connect to the publisher's accounts or storage. Work with source material supplied or authorized for the current task. No access to the publisher's GitHub is required.

Use the presentation tools available in Claude chat, Cowork, or Claude Code. The optional PPTX inspector uses Python 3 with no additional packages.

## Understand the communication task

Infer the audience, intended decision or understanding, language, source material, period if relevant, and requested output/count. Ask only when a missing choice materially changes the result. A request can concern qualitative or technical content without KPIs or commercial recommendations.

Identify the role of each supplied deck: exact template, visual inspiration, source content, or data. The current brief and required template take precedence. For a focused edit, preserve unrelated wording, objects, slide order, notes, and layout.

## Keep identity shared and structure adaptable

Read [visual-style.md](references/visual-style.md) for visual work. It separates fixed reference properties from adaptable typography, density, and layout. The [style tokens](references/style-tokens.json) are measured/default values, not a replacement for a supplied master.

Read [patterns.md](references/patterns.md) to choose an appropriate structure. Match the task to a communication purpose, not just a familiar keyword. A medical training topic may use a process or explanation layout, while a service proposal may use options and a recommendation. Both can keep the same visual system.

For unfamiliar topics or mixed decks, read [domain-adaptation.md](references/domain-adaptation.md). Construct a suitable layout when the catalog has no exact match. Do not force a topic into a monthly report or insert irrelevant metrics, lessons, or next-month plans.

Read [writing-and-analysis.md](references/writing-and-analysis.md) for audience-facing wording and evidence. Read [ecrm-reporting.md](references/ecrm-reporting.md) only when the topic actually involves eCRM, email journeys, or their measures.

## Compose for the content

Give each slide a clear job. It can present a finding, a question, an explanation, a decision, an instruction, a creative idea, or a reference. Use evidence and implications when relevant. A factual explanation can end with the answer and a training slide can end with a worked example.

Choose an exhibit that reveals the relationship: chart for change or distribution, table for exact comparisons, timeline for dates, diagram for mechanisms, annotated image for visual evidence, and prose for a short argument. Use one dominant exhibit when it answers the question. Follow an explicitly requested multi-section template when applicable.

Preserve requested topic allocation and slide count. For a whole deck, plan the story and variety of layouts before building. Use a simple cover or section divider only when appropriate to the requested deck. Do not add a cover to a standalone slide or silently increase a fixed count.

Default to concise corporate English when the audience and reference use English, while discussing the work in the user's language. Follow any explicit language instruction.

## Create editable work

Use the host's supported presentation workflow. This skill supplies the visual and editorial guidance, not an authoring engine or access to the user's data. Reuse authorized template layouts and editable objects when a matching template is supplied.

Keep requested text, tables, charts, and diagrams editable. Use supplied or verified pictures for named products. Retain image proportions and the meaningful source crop. Do not flatten a whole slide to imitate its design.

[layout-examples.pptx](assets/layout-examples.pptx) contains original editable examples across work topics, using Arial and explicitly synthetic data. It is a layout library, not a completed report, official LG template, or substitute for the user's source. View [layout-index.md](references/layout-index.md) to select the relevant example. The examples demonstrate different content structures rather than exact pixel matching to the dense monthly reference.

For PPTX metadata inspection, run:

```text
python3 <skill-directory>/scripts/inspect_pptx.py <reference.pptx>
```

Add `--include-text` only when needed. The helper does not render or prove fit. If tools, fonts, evidence, or assets limit the result, state the material limitation.

## Verify and deliver

Read [quality-check.md](references/quality-check.md). Check evidence and rendered layout separately. Render every changed slide when possible and inspect at readable scale. Check the saved file's count and expected editable content. Match the selected pattern to the audience's question, including for qualitative or unfamiliar topics.

Deliver the requested artifact and requested preview. Describe unresolved material limitations honestly. Claim Claude, PowerPoint, or rendering verification only when it actually happened.
