# Content Repurpose Agent

**Department:** Marketing
**Status:** In Build
**Build Complexity:** Tier 2 (light customization)
**Build Pack:** TBD
**Featured Client:** N/A

## What it does
Takes a long-form video (uploaded MP4 or YouTube URL), transcribes it, asks Claude to identify the best short-form moments, lets the operator approve specific clips, then stream-copy trims each approved clip into a downloadable MP4. Replaces the manual scrub-and-find workflow that bottlenecks every repurposing pipeline.

## When the client needs this
- Founders or creators shoot long-form video but rarely ship shorts
- Editors spend hours scrubbing recordings to find clip-worthy moments
- Long-form content lives on YouTube but doesn't reach Reels / TikTok / Shorts
- Repurposing happens in waves (binge then silence) instead of weekly cadence
- The "find the moments" step is the bottleneck, not the cutting

## Inputs
- Local MP4 upload
- YouTube URL (downloaded via yt-dlp)
- Desired clip count (3, 5, 7, or 10)
- Anthropic and Groq API keys (set once via Settings panel)

## Outputs
- Suggested clips with title, timestamp range, rationale, and transcript excerpt
- Approved clips trimmed as raw MP4 (original aspect ratio, no reframing or captions)
- Downloadable individually from the results page

## Integrations
- Anthropic Claude (clip suggestion)
- Groq Whisper API (transcription)
- yt-dlp (YouTube ingestion)
- ffmpeg (normalization and cutting)
- Next.js UI + FastAPI backend

## Impact
**Monthly savings:** TBD (no client deployment yet)
**Time saved:** TBD
**Other gains:** Repurposing cadence becomes mechanical instead of inspiration-dependent; same long-form yields more output channels

## Common variations
- Reframing pass added (9:16 plus caption overlay) for ship-ready shorts (Tier 3 add-on)
- Multi-platform output (TikTok-specific cuts vs YouTube Shorts vs Reels)
- Brand-prompt tuning (clips must hit a specific hook or theme)
- Auto-upload to social schedulers (Buffer, Hypefury, native APIs)

## Build complexity notes
Tier 2 because the pipeline orchestrates external APIs (transcription, LLM) plus media tooling. The cutting step is reusable; per-client work is prompt tuning for which moments matter, and optional add-ons like reframing or auto-captioning.
