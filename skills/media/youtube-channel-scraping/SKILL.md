---
name: youtube-channel-scraping
description: "Use when bulk-scraping a YouTube channel via yt-dlp."
version: 1.0.0
metadata:
  hermes:
    tags: [YouTube, yt-dlp, Scraping, Transcripts, Corpus]
    related_skills: [youtube-content]
---

# YouTube Channel Scraping

For ONE video's transcript -> summary, use `youtube-content`. This skill is for a whole channel (or a large slice of one): transcripts, metadata, or media.

## Procedure

1. **Check whether it's already scraped** before touching YouTube. A multi-hour scrape that duplicates existing data is the costliest mistake here.
   - Local corpus: `ls ~/Projects/sai-pms/knowledge/corpus/` (subjects are kebab-case, e.g. `nate-herk`), then `search_files` for the creator name (case-insensitive, with/without space) across `~/Projects`, `~/Documents`, `~/Downloads`, `~/Desktop`.
   - Christian's upstream repo (`~/Projects/personal-meta-system`, remote `ck123cabz/personal-meta-system`): `git fetch --all`, then check EVERY ref, not just main: `for b in $(git for-each-ref --format='%(refname:short)' refs/remotes refs/heads); do git ls-tree -r --name-only "$b" | grep -qi NAME && echo "HIT $b"; done`, plus `git log --all -i --grep=NAME`.
   - Anything unpushed on Christian's MacBook or in his private NotebookLM is unreachable from here; say so and offer `find ~ -maxdepth 6 -iname "*NAME*"` for him to run. NotebookLM output is Q&A answers, not full transcripts, so a fresh yt-dlp scrape is the complete-data path.
2. **Verify tooling** (one command): `yt-dlp --version; yt-dlp -U; which deno; pacman -Q yt-dlp yt-dlp-ejs deno`. YouTube requires JS-challenge solving: a JS runtime (Deno, default) + `yt-dlp-ejs` scripts. On this Arch/Omarchy machine upgrade with `sudo pacman -Syu yt-dlp` (repo notes saying `brew` come from Christian's Mac).
3. **List + count before scraping**, and report the count/time estimate to Sai before starting a long run:
   ```bash
   yt-dlp --flat-playlist --print "%(id)s %(upload_date)s %(title)s" "https://www.youtube.com/@HANDLE/videos"
   ```
   `/shorts` and `/streams` are separate tabs. ~143 videos ≈ 25 min at `--sleep-requests 1`.
4. **Scrape** into `knowledge/corpus/<subject>/` (transcripts + metadata, the corpus pipeline's expected shape):
   ```bash
   yt-dlp --skip-download --write-auto-subs --write-subs \
     --sub-langs "en.*,en" --sub-format json3 --write-info-json \
     --sleep-requests 1 --download-archive done.txt \
     -o "%(upload_date)s_%(id)s.%(ext)s" "https://www.youtube.com/@HANDLE/videos"
   ```
   Media instead: `-f "bv*[height<=1080]+ba/b"` (video) or `-x --audio-format mp3` (audio). Keep `--download-archive` so re-runs fetch only new uploads; `--dateafter YYYYMMDD` limits range.

## Pitfalls

- **"The page needs to be reloaded" on every video = stale yt-dlp**, not a YouTube block; upgrade before debugging anything else.
- **403s or videos missing subtitles = missing PO tokens.** The `web` client needs a PO token for subs and GVS, and tokens are bound per video ID, so manual tokens don't scale. Install the `bgutil-ytdlp-pot-provider` plugin (runs a small local server). Add it only when these symptoms appear; client fallback often suffices.
- **IP block**: `--cookies-from-browser firefox` helps; use a throwaway Google account since scraping can flag the account.
- **`--print` implies `--simulate`**: combining `--print ...` with `--write-subs` writes no files. Use a separate metadata call, or add `--no-simulate`.
- **A handful of videos (1–5) is not a scrape**: if yt-dlp sub fetches return HTTP 429, switch to `uvx --from youtube-transcript-api youtube_transcript_api ID1 ID2 --languages en --format json > out.json` (no install, one ID per call is safest). Then bucket the `{text,start}` entries into ~30 s `[m:ss]` paragraphs before reading. `web_extract` on a watch URL often returns a truncated or empty transcript, so don't rely on it.
- **Shorts are vertical: filter on width, not height.** `bv*[height<=480]` returns 240x426 for a 9:16 Short; use `bv*[width<=480]+ba/b[width<=480]` (480x854) when you need legible stills. `--download-sections "*0-3"` fetches just the opening seconds.
- **Sub fetches 429 while media downloads still work**: pull audio (`-f ba`) and transcribe locally with faster-whisper (models cached in `~/.cache/huggingface/hub`): `HF_HUB_OFFLINE=1 uvx --with faster-whisper python script.py`, `word_timestamps=True`. Decode audio with ffmpeg to a float32 numpy array first, because the uvx `av` build rejects faster-whisper's `metadata_errors` kwarg. Whisper adds punctuation (needed for sentence metrics) but snaps the first word to 0.00 s, so take speech-onset timing from YouTube json3 `tStartMs` where you have it.
- **Captions disabled (no `automatic_captions` in info.json; transcript-api says "Subtitles are disabled")** is common on Shorts (9 of 20 Kurzgesagt Shorts). Download audio and run faster-whisper: `uvx --with faster-whisper --with nvidia-cublas-cu12 --with "nvidia-cudnn-cu12==9.*" python script.py` with `LD_LIBRARY_PATH` set to the nvidia/cublas/lib and nvidia/cudnn/lib dirs (GPU works on this machine). Pass a numpy float32 array from a 16 kHz mono wav, not a path, because the bundled `av` rejects faster-whisper's `metadata_errors` kwarg. medium.en matched YouTube auto-subs at 0.95–1.0.
- **Flat-playlist view counts are rounded** (e.g. 13000000): rank on per-video info.json `view_count`. `--print` metadata for ~150 Shorts takes ~17 min.
- **Don't reach for alternatives by default** (bulk runs): `youtube-transcript-api` is single-video and IP-blocks fast in bulk; YouTube Data API v3 is metadata only (no captions of others' videos, daily quota); Apify actors cost money and the corpus notes already chose yt-dlp over them.
