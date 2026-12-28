# OldStories

**Some stories deserve to be heard again.**

OldStories is an open-source digital legacy AI experiment. The long-term goal is to preserve family stories and memories and explore transparent, consent-based AI conversations.

## Current implementation

A small **text-only, deterministic** memory search demonstration. No LLM, audio, voice cloning, avatar, or hosted service is implemented yet.

## Try it

```bash
python3 -m oldstories.cli
python3 -m unittest discover -s tests -v
```

The demo memories are fictional. Never commit private family stories, photos, or recordings.

## Planned stages

1. Consented memory ingestion and provenance
2. Retrieval-grounded conversations
3. Streaming speech-to-text and text-to-speech
4. Optional avatar and real-time orchestration
5. Privacy, safety, and grief-informed evaluation

See [architecture](docs/ARCHITECTURE.md) and [safety](docs/SAFETY.md).

**Source provenance:** The original Echo Kin implementation files could not be recovered. This repository contains a newly written starter scaffold based on the prior concept.
