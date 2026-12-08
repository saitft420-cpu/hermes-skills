#!/usr/bin/env bash
# WaveSpeed AI unified image generation script
# Usage: wavespeed.sh generate --model MODEL --prompt "..." [options]
#        wavespeed.sh models
#        wavespeed.sh status TASK_ID
#
# Env: WAVESPEED_API_KEY (required)
# Outputs image to --output path (default: ~/Pictures/wavespeed/)

set -euo pipefail

API_BASE="https://api.wavespeed.ai/api/v3"
API_KEY="${WAVESPEED_API_KEY:?Set WAVESPEED_API_KEY}"
OUTPUT_DIR="${HOME}/Pictures/wavespeed"
POLL_INTERVAL=2
MAX_WAIT=300

# Mac sync via Tailscale SSH (CDN download approach)
MAC_SYNC="${WAVESPEED_MAC_SYNC:-false}"
MAC_USER="${MAC_USER:-your-mac-user}"
MAC_HOST="${MAC_HOST:-your-mac-hostname}"
MAC_DIR="~/Pictures/wavespeed"
TS_SOCKET="/tmp/tailscaled.sock"
SSH_OPTS=(-o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o ConnectTimeout=5 -o "ProxyCommand tailscale --socket=${TS_SOCKET} nc %h %p")

# ── Model registry ──────────────────────────────────────────────────
# Add new models here. Format: alias|endpoint|default_params_json
declare -A MODEL_ENDPOINTS=(
  # Google Nano Banana Pro (Gemini 3 Pro Image)
  ["nano-banana"]="google/nano-banana-pro/text-to-image"
  ["nano-banana-multi"]="google/nano-banana-pro/text-to-image-multi"
  ["nano-banana-ultra"]="google/nano-banana-pro/text-to-image-ultra"
  ["nano-banana-edit"]="google/nano-banana-pro/edit"

  # Kling O3 (latest)
  ["kling-o3"]="kwaivgi/kling-image-o3/text-to-image"
  ["kling-o3-edit"]="kwaivgi/kling-image-o3/edit"

  # Kling O1
  ["kling-o1"]="kwaivgi/kling-image-o1/text-to-image"
  ["kling-o1-edit"]="kwaivgi/kling-image-o1/edit"

  # Seedream
  ["seedream"]="bytedance/seedream-v4"
  ["seedream-3.1"]="bytedance/seedream-v3.1"

  # FLUX
  ["flux-dev"]="wavespeed-ai/flux-dev"
  ["flux-schnell"]="wavespeed-ai/flux-schnell"

  # Qwen Image
  ["qwen"]="wavespeed-ai/qwen-image/text-to-image"

  # GPT Image
  ["gpt-image"]="openai/gpt-image-1/text-to-image"
)

# Default model
DEFAULT_MODEL="nano-banana"

usage() {
  cat <<'EOF'
wavespeed.sh - WaveSpeed AI image generation

COMMANDS:
  generate    Generate an image
  models      List available models
  status ID   Check task status

GENERATE OPTIONS:
  --model, -m     Model alias (default: nano-banana). Use 'models' to list.
  --prompt, -p    Text prompt (required)
  --width, -w     Width in pixels
  --height, -h    Height in pixels
  --aspect, -a    Aspect ratio (e.g., 16:9, 1:1, 9:16)
  --resolution    Resolution tier: 1k, 2k, 4k (default: 1k)
  --format, -f    Output format: png, jpeg, webp (default: png)
  --num, -n       Number of images (default: 1)
  --seed          Random seed for reproducibility
  --output, -o    Output file path (auto-generated if not set)
  --sync          Enable sync mode (wait for result in single request)
  --enhance       Enable prompt enhancer (Kling models)
  --extra JSON    Additional JSON params merged into request body

EXAMPLES:
  wavespeed.sh generate -m nano-banana -p "a cat in space"
  wavespeed.sh generate -m kling-o3 -p "cyberpunk city" -a 16:9 --resolution 2k
  wavespeed.sh generate -m gpt-image -p "logo design" -n 4
  wavespeed.sh models
EOF
  exit 0
}

list_models() {
  echo "Available models:"
  echo ""
  printf "  %-22s %s\n" "ALIAS" "ENDPOINT"
  printf "  %-22s %s\n" "-----" "--------"
  for alias in $(echo "${!MODEL_ENDPOINTS[@]}" | tr ' ' '\n' | sort); do
    printf "  %-22s %s\n" "$alias" "${MODEL_ENDPOINTS[$alias]}"
  done
  echo ""
  echo "Default: $DEFAULT_MODEL"
}

check_status() {
  local task_id="$1"
  curl -s -X GET "${API_BASE}/predictions/${task_id}/result" \
    -H "Authorization: Bearer ${API_KEY}" | jq .
}

generate() {
  local model="$DEFAULT_MODEL"
  local prompt=""
  local width="" height="" aspect="" resolution="1k" format="png"
  local num_images=1 seed="" output="" sync=false enhance=false extra=""

  while [[ $# -gt 0 ]]; do
    case "$1" in
      --model|-m)   model="$2"; shift 2 ;;
      --prompt|-p)  prompt="$2"; shift 2 ;;
      --width|-w)   width="$2"; shift 2 ;;
      --height|-h)  height="$2"; shift 2 ;;
      --aspect|-a)  aspect="$2"; shift 2 ;;
      --resolution) resolution="$2"; shift 2 ;;
      --format|-f)  format="$2"; shift 2 ;;
      --num|-n)     num_images="$2"; shift 2 ;;
      --seed)       seed="$2"; shift 2 ;;
      --output|-o)  output="$2"; shift 2 ;;
      --sync)       sync=true; shift ;;
      --enhance)    enhance=true; shift ;;
      --extra)      extra="$2"; shift 2 ;;
      *) echo "Unknown option: $1" >&2; exit 1 ;;
    esac
  done

  if [[ -z "$prompt" ]]; then
    echo "Error: --prompt is required" >&2
    exit 1
  fi

  # Resolve model endpoint
  local endpoint="${MODEL_ENDPOINTS[$model]:-}"
  if [[ -z "$endpoint" ]]; then
    # Allow raw endpoint passthrough
    endpoint="$model"
  fi

  # Build JSON body
  local body
  body=$(jq -n \
    --arg prompt "$prompt" \
    --arg resolution "$resolution" \
    --arg format "$format" \
    --argjson num "$num_images" \
    '{
      prompt: $prompt,
      resolution: $resolution,
      output_format: $format,
      num_images: $num
    }')

  # Optional fields
  [[ -n "$width" ]]  && body=$(echo "$body" | jq --argjson w "$width" '. + {width: $w}')
  [[ -n "$height" ]] && body=$(echo "$body" | jq --argjson h "$height" '. + {height: $h}')
  [[ -n "$aspect" ]] && body=$(echo "$body" | jq --arg a "$aspect" '. + {aspect_ratio: $a}')
  [[ -n "$seed" ]]   && body=$(echo "$body" | jq --argjson s "$seed" '. + {seed: $s}')
  [[ "$sync" == "true" ]]    && body=$(echo "$body" | jq '. + {enable_sync_mode: true}')
  [[ "$enhance" == "true" ]] && body=$(echo "$body" | jq '. + {prompt_enhancer: true}')
  [[ -n "$extra" ]]  && body=$(echo "$body" | jq --argjson e "$extra" '. * $e')

  echo "🎨 Generating with ${model} (${endpoint})..." >&2
  echo "📝 Prompt: ${prompt:0:100}..." >&2

  # Submit task
  local response
  response=$(curl -s -X POST "${API_BASE}/${endpoint}" \
    -H "Authorization: Bearer ${API_KEY}" \
    -H "Content-Type: application/json" \
    -d "$body")

  local code
  code=$(echo "$response" | jq -r '.code // empty')
  if [[ "$code" != "200" ]]; then
    echo "Error submitting task:" >&2
    echo "$response" | jq . >&2
    exit 1
  fi

  local task_id
  task_id=$(echo "$response" | jq -r '.data.id // empty')
  if [[ -z "$task_id" ]]; then
    echo "Error: no task ID in response" >&2
    echo "$response" | jq . >&2
    exit 1
  fi

  echo "⏳ Task: ${task_id}" >&2

  # If sync mode and outputs already present
  local status outputs
  status=$(echo "$response" | jq -r '.data.status // "created"')
  outputs=$(echo "$response" | jq -r '.data.outputs // [] | length')
  if [[ "$status" == "completed" && "$outputs" -gt 0 ]]; then
    download_outputs "$response" "$model" "$output"
    return
  fi

  # Poll for result
  local elapsed=0
  while [[ $elapsed -lt $MAX_WAIT ]]; do
    sleep $POLL_INTERVAL
    elapsed=$((elapsed + POLL_INTERVAL))

    response=$(curl -s -X GET "${API_BASE}/predictions/${task_id}/result" \
      -H "Authorization: Bearer ${API_KEY}")

    status=$(echo "$response" | jq -r '.data.status // "unknown"')

    case "$status" in
      completed)
        local inference_ms
        inference_ms=$(echo "$response" | jq -r '.data.timings.inference // "?"')
        echo "✅ Done in ${inference_ms}ms" >&2
        download_outputs "$response" "$model" "$output"
        return
        ;;
      failed)
        local error
        error=$(echo "$response" | jq -r '.data.error // "Unknown error"')
        echo "❌ Failed: ${error}" >&2
        exit 1
        ;;
      *)
        printf "\r⏳ %ds / %ds (%s)..." "$elapsed" "$MAX_WAIT" "$status" >&2
        ;;
    esac
  done

  echo "" >&2
  echo "⏰ Timeout after ${MAX_WAIT}s. Task ID: ${task_id}" >&2
  echo "Check later with: wavespeed.sh status ${task_id}" >&2
  exit 1
}

download_outputs() {
  local response="$1" model="$2" output="$3"
  local urls
  urls=$(echo "$response" | jq -r '.data.outputs[]? // empty')

  if [[ -z "$urls" ]]; then
    echo "⚠️  No output URLs found" >&2
    echo "$response" | jq . >&2
    return
  fi

  mkdir -p "$OUTPUT_DIR"
  local ts
  ts=$(date +%Y-%m-%d-%H-%M-%S)
  local i=0

  while IFS= read -r url; do
    if [[ -z "$url" ]]; then continue; fi
    i=$((i + 1))

    local ext="png"
    [[ "$url" == *.jpg ]] || [[ "$url" == *.jpeg ]] && ext="jpg"
    [[ "$url" == *.webp ]] && ext="webp"

    local filepath
    if [[ -n "$output" && $i -eq 1 ]]; then
      filepath="$output"
    else
      filepath="${OUTPUT_DIR}/${ts}-${model}-${i}.${ext}"
    fi

    curl -s -o "$filepath" "$url"
    echo "📁 Saved: ${filepath}"
    echo "MEDIA:${filepath}"

    # Sync to Mac via Tailscale (Mac downloads from CDN directly)
    if [[ "$MAC_SYNC" == "true" ]]; then
      local fname
      fname=$(basename "$filepath")
      ssh "${SSH_OPTS[@]}" "${MAC_USER}@${MAC_HOST}" \
        "mkdir -p ${MAC_DIR} && curl -s -o ${MAC_DIR}/${fname} '${url}'" 2>/dev/null \
        && echo "🖥️  Mac: ${MAC_DIR}/${fname}" \
        || echo "⚠️  Mac sync failed (offline?)" >&2
    fi
  done <<< "$urls"
}

# ── Main ─────────────────────────────────────────────────────────────
case "${1:-help}" in
  generate)  shift; generate "$@" ;;
  models)    list_models ;;
  status)    check_status "${2:?Task ID required}" ;;
  help|--help|-h) usage ;;
  *) echo "Unknown command: $1. Use 'help' for usage." >&2; exit 1 ;;
esac
