# AI 101 Exercises

Welcome to the hands-on exercises! These challenges help you deepen your understanding of AI APIs through experimentation.

## About These Exercises

Each exercise follows modern educational principles:
- **Progressive difficulty** - Start simple, build complexity
- **Hands-on experimentation** - Learn by doing
- **Real-world applications** - Build practical tools
- **Reflection prompts** - Understand the "why" behind results

## Exercise Structure

Each example has its own exercise file with challenges ranging from basic parameter tweaking to building complete applications.

## Exercise Sets

| # | Example | Focus Area | Exercises |
|---|---------|------------|-----------|
| 1 | [Basic Chat](01_basic_chat.md) | API fundamentals, parameters | Temperature, tokens, cost tracking |
| 2 | [System Prompt](02_system_prompt.md) | Behavior control, formatting | Personas, JSON mode, constraints |
| 3 | [Prompt Templates](03_prompt_template.md) | Reusable prompts | Variables, conditionals |
| 4 | [Vision](04_vision.md) | Image analysis, multimodal AI | Resolution, OCR, multi-image |
| 5 | [Safety Check (Text)](05_safety_text.md) | Content moderation | Boundary testing, validators |
| 6 | [Safety Check (Image)](06_safety_image.md) | Vision moderation | Context, artistic content |
| 7 | [Prompt Guard](07_prompt_guard.md) | Security, jailbreak detection | Attack patterns, validation |
| 8 | [Whisper Audio](08_whisper.md) | Speech-to-text | Quality, languages, noise |
| 8b | [Whisper Local](08b_whisper_local.md) | Local speech-to-text with `faster-whisper` (optional pip install) | Model sizes, RTF, subtitles, privacy vs cost |
| 9 | [Tavily Search](09_tavily_search.md) | Web search API | News, finance, images, depth |
| 10 | [Tavily Extract](10_tavily_extract.md) | Content extraction | Summaries, cleaning, scoring |
| 11 | [Tool Use](11_tool_use.md) | AI agents, function calling | Single tool, multi-tool, custom tools, research agent |
| 12 | [Web Search (OpenRouter)](12_web_search.md) | Built-in search via the `:online` model suffix | Boolean logic, domains, country, model compare |
| 13 | [Code Execution](13_code_execution.md) | Python execution via `openai/gpt-oss-20b` | Primes, exceptions, parsing, performance |
| 14 | [Reasoning](14_reasoning.md) | Step-by-step thinking, prompt caching | Formats, effort levels, cache optimization |
| 15 | [Text-to-Speech](15_text_to_speech.md) | Voice synthesis with Fish Audio (free, via OpenRouter) | Voice cloning IDs, multi-speaker dialogue |
| 16 | [Podcast](16_podcast.md) | Two-speaker podcast generation | Voice casting, script writing, bilingual content |
| 18 | [Pose Estimation](18_pose_estimation.md) | Computer vision, webcam pose detection | Blue ball → shapes → ArUco → face → skeleton → jump analyzer |
| 19 | [Audiobook Voices](19_audiobook_voices.md) | Gemini TTS: narrator + 2-speaker dialogue | Casting, style directions, caching |
| 20 | [Audiobook SFX](20_audiobook_sfx.md) | ElevenLabs text-to-sound-effect | Prompt craft, credit napkin math, call budgets |
| 21 | [Audiobook Music](21_audiobook_music.md) | AI writes a score, we write MIDI and render it | Validating AI output, synthesis, timbre |
| 22 | [Audiobook Mix](22_audiobook_mix.md) | Timeline mixing: gain, fades, overlap | Ducking, stereo, your own episode |
| 23 | [Creator Safety and Rights](23_creator_safety.md) | Secrets, privacy, sensitive topics, copyright, AI disclosure | A Socratic investigation of YouTube's documented rules vs folklore |
| 24 | [Podcast Script](24_podcast_script.md) | Two-host script from sources | Fact-check pass, press releases, prompt injection |
| 25 | [Pictures](25_pictures.md) | Consistent, relevant, fair pictures | Palette, EXIF/GPS, real people and consent |
| 26 | [Long Video](26_long_video.md) | Timings, captions, ffmpeg | SRT, zoom, your own voice |
| 27 | [Shorts](27_shorts.md) | The vertical bite | Picking the bite, crop, music level, honest hooks |
| 28 | [Publish](28_publish.md) | Thumbnail, RSS feed, YouTube request | Gates, private first, made for kids, disclosure |
| 29 | [Capstone](29_capstone_spec.md) | Spec and review | You write the spec, a parent runs the AI coder, you review |

## Learning Path

Lesson numbers are labels (they follow the order lessons were written), not a strict order. Follow these
stages; inside a stage, go in the order listed.

| Stage | Lessons | Why here |
|---|---|---|
| 1. Basics | 1, 2, 3 | Requests, roles, templates: everything else builds on them |
| 2. Safety early | 5, 6, 7, 23 | Moderation, prompt injection, and creator safety before you build anything public |
| 3. Senses | 4, 8 (or 8b), 15 | Images, audio in, audio out |
| 4. Web and agents | 9, 10, 12, 11, 13, 14 | Search and extraction come before agents that call them |
| 5. Audio projects | 16, 19, 20, 21, 22 | Two voices, then a full audio drama |
| 6. Creator series | 24, 25, 26, 27, 28, 29 | Podcast, long video, Short, publish, capstone (needs 23; 22 helps) |
| Any time | 18 | Webcam computer vision, after stage 1 |

### Who runs what

OpenRouter, Claude, the Gemini API, ElevenLabs and Tavily require users to be 18+ (checked November
2026). For a learner under 18, **a parent owns the accounts and keys and runs the lessons that need
them** (1-16 except 8b, 19, 20, the AI path of 21). A learner can run **alone, offline**: 8b, 18, 21
(built-in score), and 23-29.

## How to Use These Exercises

1. **Start with what interests you** - Don't feel obligated to go in order
2. **Document your findings** - Keep notes or a spreadsheet
3. **Experiment freely** - Try variations beyond what's suggested
4. **Share discoveries** - Document cool findings for others
5. **Combine concepts** - Mix exercises from different examples

## Levels

**Beginner:** Stage 1, then stage 2 (see the [Learning Path](#learning-path) table).

**Intermediate:** Stages 3 and 4.

**Advanced:** Stages 5 and 6, ending with the capstone (29).

## Prerequisites

- Complete the basic examples in your language of choice ([bash/](../bash/), [nodejs/](../nodejs/), [python/](../python/), [go/](../go/))
- Have your `OPENROUTER_API_KEY` environment variable set (plus `GROQ_API_KEY` for the reasoning and code execution exercises). Under 18: these keys belong to a parent (see [Who runs what](#who-runs-what))
- Lessons 23-29 need no key at all: Python 3.8+ and [ffmpeg](https://ffmpeg.org/download.html)
- Basic understanding of JSON and API requests

## Educational Philosophy

These exercises follow:
- **Bloom's Taxonomy** - Remember → Understand → Apply → Analyze → Evaluate → Create
- **Zone of Proximal Development** - Challenges are incrementally harder
- **Scaffolding** - Early exercises are guided, later ones require independence
- **Active Learning** - Predict before observing, reflect on results

## Ready to Start?

Pick an exercise file and dive in!

**Need help?** Return to the [main README](../README.md) or check the language-specific guides:
- [bash/README.md](../bash/README.md)
- [nodejs/README.md](../nodejs/README.md)
- [python/README.md](../python/README.md)
- [go/README.md](../go/README.md)
- [arduino/README.md](../arduino/README.md)
