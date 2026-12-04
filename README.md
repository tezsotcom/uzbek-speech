# uzbek-speech

Open-source Python infrastructure for Uzbek speech-to-text (STT) and text-to-speech (TTS).

## Our mission

We believe the future of human-computer interaction is voice. People should be able to speak to technology naturally instead of being limited to a keyboard, especially in their own language.

Uzbek deserves a strong place in that future. We are building an open, Uzbek-first foundation for speech technology, supporting both Uzbek Latin and Uzbek Cyrillic. The project will publish transparent tools, responsible data practices, evaluation methods, and documentation so that more people can learn, test, and contribute.

## Why we are doing this

Uzbek speakers need speech tools that are easier to understand, adapt, and improve. Existing options can be difficult to customize, may offer limited transparency, and do not always clearly explain their language coverage, data, evaluation, or limitations.

We want to help close that gap with open-source work that is measurable and honest. We will not invent accuracy numbers or present an early experiment as a finished product.

## Current status

This is a new, early-stage project. The repository is being started by a beginner developer with the help of Claude. We are learning in public and turning that learning into reusable code, documentation, and benchmarks for future contributors.

A GPU is planned for the next stage of development. Once the hardware is available, we will run documented, reproducible experiments and publish the results with their limitations.

Models, datasets, or evaluation artifacts will be published on Hugging Face when they are ready and legally shareable. The link will be added here after the Hugging Face project is created.

## Join us

If you care about the Uzbek language, speech technology, open source, linguistics, education, or accessible voice interfaces, you are welcome here. We are looking for developers, language experts, data annotators, testers, documentation writers, and curious beginners.

Open an issue, suggest a dataset, review a translation, improve the documentation, or contribute code. You do not need to be an expert to help build an open foundation for Uzbek voice technology.

## Roadmap

The roadmap is deliberately staged: first make the project understandable and measurable, then improve the models. Each stage should leave behind something useful for the community, even before the final models are ready.

### Stage 1 — A reliable open-source foundation

- Set up the Python package structure, development environment, tests, formatting, and continuous integration.
- Publish contribution guidelines, a code of conduct, issue templates, and a clear project glossary.
- Define the first public interfaces for speech-to-text and text-to-speech experiments.

**Outcome:** a clean repository that a new contributor can install, understand, and extend.

### Stage 2 — Uzbek language and audio utilities

- Implement text normalization for Uzbek Latin and Cyrillic, including punctuation and metadata handling.
- Add utilities for validating audio files, preparing manifests, and checking dataset quality.
- Document language-specific decisions and invite review from Uzbek speakers and linguists.

**Outcome:** reusable, tested building blocks that are useful even without training a new model.

### Stage 3 — Data and evaluation before claims

- Document speaker consent, privacy, licensing, and annotation requirements.
- Identify legally usable public datasets and define a transparent data card for every dataset we use.
- Create a small evaluation protocol with reproducible splits and clear metrics for STT and TTS.

**Outcome:** a trustworthy baseline that lets us measure progress instead of relying on anecdotes.

### Stage 4 — Baseline models and reproducible experiments

- Integrate suitable open models through clearly documented adapters.
- Run baseline STT and TTS experiments using fixed configurations, seeds, and evaluation scripts.
- Use the planned GPU when available and publish experiment notes, limitations, and reproducibility details.

**Outcome:** the first comparable results for the project, with no hidden assumptions or inflated accuracy claims.

### Stage 5 — Public artifacts and community review

- Publish approved models, datasets, checkpoints, or evaluation artifacts on Hugging Face with correct licenses and model cards.
- Collect feedback from Uzbek developers, educators, researchers, and everyday users.
- Prioritize improvements based on real issues, language coverage, and reproducible evidence.

**Outcome:** public artifacts that others can inspect, test, and build on.

### Stage 6 — Easier ways to use the project

- Stabilize the Python API and add practical examples for local and server-side use.
- Consider an optional TypeScript SDK or web demo after the Python core and evaluation process are stable.
- Improve onboarding so that contributors can participate through code, language review, testing, documentation, or data work.

**Outcome:** a project that is not only technically useful, but also approachable for the wider Uzbek community.

## Principles

- Open source and transparent development.
- No invented accuracy numbers or unsupported claims.
- Respect for speaker consent, privacy, and dataset licenses.
- Uzbek-first usability with English documentation where helpful.
- Learn in public and make it easier for the next contributor.

## License

The code is released under the MIT License. Dataset and model licenses will be documented separately before distribution.
