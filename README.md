# Taby Clear Support

A dataset experiment for clear app support in a Nigerian mobile wellness context.

## Current status

The original synthetic dataset and evaluation tools are ready. Adaption processing has not yet run. There is no adapted dataset, measured platform improvement or completed competition submission yet. The results files preserve this distinction.

## Problem and intended users

A person using a wellness app on a shared phone or unstable connection needs a clear next step. Technical support language can hide important distinctions, such as a pending note versus a confirmed save. This project tests whether Adaption can improve clarity while preserving the facts and limits in each supplied brief.

The intended domain is plain English support for mobile wellness apps in Nigeria. This is a small exploratory corpus. It does not establish that all Nigerian users share the same language needs.

## Data and licence

There are 36 original synthetic records across 12 support categories and three question variants. The records contain an instruction, a fictional reference brief and a terse seed response. The variants cover standard questions, limited mobile data and requests for simple wording. Variants share a scenario and are not independent samples.

All examples were authored for this challenge with AI assistance. No customer conversations, health records, credentials or private company records were used. The fictional briefs are the source of truth for the experiment. They do not assert that these are existing Taby features or policies.

The synthetic data is released under CC0 1.0. Code is released under the MIT licence. No external text corpus was copied.

## Reproduce the local checks

Run `python3 evaluate.py` from this folder. This checks the original data and writes `results/local_checks.json`.

After downloading actual Adaption output, preserve it unchanged under `data/adapted.csv` or `data/adapted.jsonl`. Run `python3 evaluate.py data/adapted.csv` and supply `--column` if Adaption uses a different response column name. No output is silently invented or substituted for a missing file.

Open `demo.html` in a browser to explore the seed records and evaluation method. Select the JSON files using its file inputs. It works locally and makes no network requests.

## Planned Adaption method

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

Adaption platform quality scores will be labelled as platform assessments, with their exact run evidence. They are not clinical validation. We do not train or evaluate a downstream model in this experiment. A dataset quality change is not evidence of improved deployed assistant performance.

The seed deliberately contains terse technical responses. This makes it a controlled editing experiment rather than a representative sample of real support traffic. There is no claim of generalisation from 36 related records. Independent reviewers and real user comprehension studies remain future work.

## Submission checklist

Registration complete. Adaption account and challenge access pending. Platform transformation pending. Before and after results pending. Demo recording pending. Public submission link pending.
