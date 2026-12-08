# Ultron — Local AI Voice Assistant

> A privacy-first personal AI assistant that runs **entirely on my own hardware** — no cloud APIs. Local LLM reasoning, voice in/out, long-term memory, and smart-home control through Home Assistant.

![status](https://img.shields.io/badge/status-in%20active%20development-orange) ![python](https://img.shields.io/badge/python-3.11+-blue) ![license](https://img.shields.io/badge/runs-100%25%20local-green)

## Why I built it
Most voice assistants send every word you say to someone else's servers. Ultron keeps speech, reasoning and memory on a machine I control, while still being able to act on the real world (lights, devices, sensors) through Home Assistant.

## Architecture

```
 Wake-word device (Raspberry Pi / mic)
            │  audio
            ▼
 Home Assistant  ── STT (faster-whisper) · TTS (Piper) · wake word (openWakeWord)
            │  text   via Local AI Bridge  ──▶  github.com/robertogeffrard/homeassistant-local-ai-bridge
            ▼
 Ultron backend (FastAPI)
   ├── ai/       reasoner · planner · personality · prompt + context builder
   ├── memory/   embeddings + ChromaDB vector store (long-term recall)
   ├── ha/       Home Assistant REST/WebSocket client (entities, services, events)
   └── core/     config (.env), logging, constants
            │
            ▼
 Ollama (local LLM, e.g. DeepSeek-R1)
```

**Design rule:** Home Assistant handles device control and simple local intents first; everything else (questions, multi-step tasks, persona replies) is routed to the local LLM.

## Tech stack
Python · FastAPI · Ollama · ChromaDB · Home Assistant · faster-whisper · Piper · openWakeWord

## Project structure
```
app/
├── ai/        # reasoning, planning, personality, prompts, context
├── core/      # config, constants, logging
├── ha/        # Home Assistant client, entities, services, events
└── memory/    # embeddings, vector store, memory manager
run.py         # entry point
.env.example   # configuration template
```

## Getting started
```bash
git clone https://github.com/robertogeffrard/ultron.git
cd ultron
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env    # add your Home Assistant URL + long-lived token, Ollama URL
python run.py
```

## Roadmap
- [x] Project architecture and module layout
- [x] Home Assistant ↔ backend bridge ([Local AI Bridge](https://github.com/robertogeffrard/homeassistant-local-ai-bridge))
- [ ] Conversation endpoint wired to Ollama
- [ ] Vector memory (ChromaDB) for long-term recall
- [ ] Tool calling: web search, file access, device control
- [ ] Multi-room wake-word satellites (Raspberry Pi)

## History
Earlier prototypes (v1–v3, Whisper-based speech pipeline) are archived in my [capstone ePortfolio](https://github.com/robertogeffrard/eportfolio/tree/main/artifacts).
