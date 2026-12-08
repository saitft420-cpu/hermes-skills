---
name: wavespeed-gen
description: Generate images via WaveSpeed AI (700+ models including Nano Banana Pro, Kling O3, Seedream, FLUX, GPT-Image)
---

# WaveSpeed Image Generation

Unified script for WaveSpeed AI image generation. Supports multiple models through aliases.

## Setup

Set env var: `WAVESPEED_API_KEY`

## Quick Reference

```bash
# Generate with default model (Nano Banana Pro / Gemini 3)
skills/wavespeed-gen/scripts/wavespeed.sh generate -p "your prompt"

# Generate with specific model
skills/wavespeed-gen/scripts/wavespeed.sh generate -m kling-o3 -p "your prompt"

# With options
skills/wavespeed-gen/scripts/wavespeed.sh generate -m nano-banana -p "a sunset over mountains" -a 16:9 --resolution 2k -f png

# List all models
skills/wavespeed-gen/scripts/wavespeed.sh models

# Check task status
skills/wavespeed-gen/scripts/wavespeed.sh status TASK_ID
```

## Models (Initial Set)

| Alias | Model | Best For |
|-------|-------|----------|
| `nano-banana` | Google Nano Banana Pro (Gemini 3) | High-quality, text rendering, camera controls |
| `kling-o3` | Kling O3 | 4K, prompt enhancer, batch gen |
| `seedream` | Seedream v4 | Stylized, anime, illustration |
| `flux-dev` | FLUX Dev | Fast, fine detail |
| `gpt-image` | GPT-Image-1 | General purpose, style variety |
| `qwen` | Qwen Image | 20B MMDiT, strong composition |

## Adding New Models

1. Open `scripts/wavespeed.sh`
2. Add entry to `MODEL_ENDPOINTS` associative array: `["alias"]="provider/model/task"`
3. Find endpoint slug from WaveSpeed docs: `https://wavespeed.ai/docs/docs-api`
4. The API pattern is always: `POST https://api.wavespeed.ai/api/v3/{endpoint}` → poll `GET /predictions/{id}/result`

## Options

- `--model, -m` — Model alias or raw endpoint slug
- `--prompt, -p` — Text prompt (required)
- `--aspect, -a` — Aspect ratio (1:1, 16:9, 9:16, 3:4, 4:3)
- `--width, -w` / `--height, -h` — Explicit pixel dimensions
- `--resolution` — 1k (default), 2k, 4k
- `--format, -f` — png (default), jpeg, webp
- `--num, -n` — Number of images (default: 1)
- `--seed` — Reproducibility seed
- `--sync` — Wait for result in single request
- `--enhance` — Enable prompt enhancer (Kling)
- `--extra JSON` — Merge additional params into request body
- `--output, -o` — Custom output path

## Output

Images saved to `~/Pictures/wavespeed/` with `MEDIA:` lines for OpenClaw auto-attach.

## API Pattern (for adding models)

All WaveSpeed models follow this pattern:
```
POST /api/v3/{model-slug}  →  { code: 200, data: { id, status: "created" } }
GET  /api/v3/predictions/{id}/result  →  { data: { status, outputs: [url, ...] } }
```
Statuses: created → processing → completed/failed

## Pricing Reference

- Nano Banana Pro: ~$0.02/image (1K)
- Kling O3: ~$0.028/image (1K/2K), $0.056 (4K)
- Seedream v4: ~$0.02/image
- FLUX Dev: ~$0.025/image
