# OldStories architecture

OldStories is a consent-first digital legacy AI concept, previously discussed as Echo Kin.

Proposed pipeline: microphone → speech-to-text → consented memory retrieval → conversational LLM → expressive speech synthesis → optional talking avatar.

Potential technologies to evaluate include faster-whisper, Ollama, Chatterbox / Qwen3-TTS, MuseTalk / SoulX-FlashHead, and Pipecat / LiveKit. These are **candidates**, not implemented components.

The original Echo Kin source code has not been recovered; this document is a reconstruction of the discussed design.

## Safety requirements

AI responses must be visibly labeled as simulated, never messages from the deceased. Recordings, memories, voices and likenesses require appropriate permission. Private family data must remain private by default, with deletion controls and grounded responses.
