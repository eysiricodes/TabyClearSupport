# Taby Clear Support

A dataset experiment for clear app support in a Nigerian mobile wellness context.

## Current status

Adaption processing completed on 14 December 2026. The platform scored the source at 5.0 out of 10 and the adapted data at 8.4 out of 10, reporting 68.0% relative improvement. All 36 enhanced completions are preserved. Challenge registration and account verification are complete. Final project submission is still pending.

The platform download button returned an authorization error. We preserved all enhanced completions from its authenticated View table instead. Each response matches a checksum calculated directly from that table. `data/adapted.jsonl` joins those exact responses to the original seed IDs, instructions and briefs using the unique user question. It is not a full native export of transformed prompts or hidden metadata.

## Problem and intended users

A person using a wellness app on a shared phone or unstable connection needs a clear next step. Technical support language can hide important distinctions, such as a pending note versus a confirmed save. This project tests whether Adaption can improve clarity while preserving the facts and limits in each supplied brief.

The intended domain is plain English support for mobile wellness apps in Nigeria. This is a small exploratory corpus. It does not establish that all Nigerian users share the same language needs.

## Data and licence

There are 36 original synthetic records across 12 support categories and three question variants. The records contain an instruction, a fictional reference brief and a terse seed response. The variants cover standard questions, limited mobile data and requests for simple wording. Variants share a scenario and are not independent samples.

All examples were authored for this challenge with AI assistance. No customer conversations, health records, credentials or private company records were used. The fictional briefs are the source of truth for the experiment. They do not assert that these are existing Taby features or policies.

The synthetic data is released under CC0 1.0. Code is released under the MIT licence. No external text corpus was copied.

## Reproduce the local checks

Run `python3 evaluate.py` from this folder. This checks the original data and writes `results/local_checks.json`.

The preserved actual responses are in `data/adapted.jsonl`. Run `python3 evaluate.py data/adapted.csv` and supply `--column` if Adaption uses a different response column name. No output is silently invented or substituted for a missing file.

Open `demo.html` in a browser to explore all original and adapted responses. The actual data is embedded for offline use. Optional file inputs allow other JSONL files to be inspected. It works locally and makes no network requests.

## Adaption method used

1. Upload `data/seed.csv` to Adaptive Data.
2. Map instruction to prompt, response to completion and context to context. Preserve the scenario brief.
3. Request a small bounded adaptation run using only challenge credits. Review its estimate before starting.
4. Preserve the platform run identifier, configuration, credit estimate, output and evaluation export in `evidence`.
5. Download the output without manually editing the responses. Run the same local checks before and after.
6. Review the original and adapted responses in shuffled order using the frozen rubric in `rubric.json`.
7. Report negative results and factual regressions alongside any clarity changes.

The official platform workflow and API are documented at https://docs.adaptionlabs.ai/adaptive-data-quickstart/ and https://docs.adaptionlabs.ai/adaptive-data/evaluate-dataset-quality/ .

## Evaluation and limitations

Descriptive checks count words, dash characters and a fixed list of jargon. They are transparent proxies and can be gamed. A response can pass them and still be wrong or unhelpful. The human rubric separately checks faithfulness, useful next steps, privacy and clear language.

Adaption platform quality scores are labelled as platform assessments. The UI observations and response checksums are in `evidence`. They are not clinical validation. We do not train or evaluate a downstream model in this experiment. A dataset quality change is not evidence of improved deployed assistant performance.

The seed deliberately contains terse technical responses. This makes it a controlled editing experiment rather than a representative sample of real support traffic. There is no claim of generalisation from 36 related records. Independent reviewers and real user comprehension studies remain future work.

## Observed results

| Check | Original | Adaption output |
| --- | --- | --- |
| Records | 36 | 36 |
| Platform quality score | 5.0 / 10 | 8.4 / 10 |
| Fixed jargon occurrences | 42 | 0 |
| Mean response words | 14.25 | 68.92 |
| At most 90 words | 36 / 36 | 35 / 36 |
| No dash characters | 36 / 36 | 36 / 36 |

A longer answer is not automatically better. The platform score is an automated assessment, not measured user understanding. One response exceeded the word limit. `results/review_notes.json` documents unsupported statements and a problematic screenshot privacy instruction in the raw outputs. These are preserved without rewriting. Review was conducted by the same AI assistant, with no blind or independent human reviewer. No aggregate correctness rate is claimed.

## Submission checklist

Registration complete. Adaption account verified. Account verification form submitted. Platform transformation complete. Before and after comparison complete. Final project submission pending.

## Demo and report

[Data walkthrough video](TabyClearSupportDemo.mp4)

[Results report](results/Report.pdf)

To regenerate the walkthrough, install Pillow and use `python3 render_walkthrough.py`. FFmpeg is required. The video is a data walkthrough generated from the actual records and results, not a recording of the Adaption interface.

The interactive demo includes a local question lookup that retrieves the closest existing synthetic example using word overlap. It generates no new answers, runs no trained model and declines queries with no close match. It is a dataset demonstration rather than a production support assistant.
