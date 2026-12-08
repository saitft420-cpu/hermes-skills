# A channel's style (Vox, Kurzgesagt, ...) for free, from a reference video

Use this when Sai wants a video "in the style of" a channel but without HyperFrames Pro. Pro gates the `style-sampling` templates and `reverse-any-video`. The free route is HyperFrames' "From a reference": study one real episode, write its grammar down, and build a new film to it.

The reference is something you study. Its footage, logo, voice and name never appear in the output.

Standing rules: no paid generators (Higgsfield, Kie, Wavespeed) and no HeyGen sign-in. Use real photos plus code-drawn graphics. Video work runs on Sonnet 5.5 unless Sai names another model for the task.

## Before building

- **Ask in one clarify call:**
  - the topic (offer 3);
  - the voice: Kokoro on-device, Sai's own recording, or text plus music only;
  - a reference link.

  If Sai just says "start", pick a short reference yourself with `yt-dlp --flat-playlist --print "%(id)s | %(duration)s | %(title)s" "ytsearch15:<channel> <topic>"`. Prefer one whose subject is close to his, so the signature moves carry over (a vehicle-design video for a vehicle topic).
- **A channel can have several house styles.** Vox has a cream paper collage ("America, Explained") and a dark style: near-black dusty ground, insets with no border, neon-yellow outline traces. Name which one the reference shows.

## 1. Measure the reference

```bash
yt-dlp -f "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[height<=1080]" --merge-output-format mp4 \
  --write-auto-subs --sub-langs en --sub-format json3 -o "reference/ref.%(ext)s" <url>
ffmpeg -i reference/ref.mp4 -vf "scale=480:-1,scdet=threshold=12" -an -f null - 2>&1 | grep -o "lavfi.scd.time: [0-9.]*"
ffmpeg -i reference/ref.mp4 -vf "fps=1/4,scale=640:-1,drawtext=text='%{pts\:hms}':x=10:y=10:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6" frames/f%03d.jpg
```

- Shot length (median, p25, p75) comes from the scdet cut times. Narration wpm comes from the json3 caption words; Vox runs at about 180.
- scdet misses dissolves, so check suspected dissolve frames by eye.
- Look at the 4x3 contact sheets. Then cut 2–3 fps strips across each signature move to see how it animates (draws on, fades, slides).
- Pixel-sample the colours instead of guessing them. Vox's yellow is #FAFE02, and its dark ground is RGB 4,4,4.
- Write `GRAMMAR.md` with each rule marked M (measured) or G (guessed): pace, ground, framing, signature moves, type, and what each colour is for.

## 2. Assets

- **Photos:** use the Wikimedia Commons API (`generator=search`, `gsrnamespace=6`, `prop=imageinfo`, `iiprop=url|extmetadata`, `iiurlwidth=2400`) and log the license and artist to `assets/credits.json`. Commons returns 429 after about 15 fast queries, so space them 1–2 s apart and retry with backoff. Credit CC BY / BY-SA on screen or in the README.
- **Cutouts:** use rembg `isnet-general-use`. Keep only the connected components at least 4% the size of the largest, then close and fill holes; this drops stray fragments. Make the collage sticker border by max-filtering the alpha. Make torn prints by displacing each edge with 1-D noise.
- **Neon outline trace:** run the cutout alpha through skimage `find_contours`, then `approximate_polygon(tol≈1.5)`, starting at the leftmost-bottom point. Draw it as an SVG path with `pathLength="1"`, `stroke-dasharray="1 1"` and dashoffset going 1→0 over about 1.4 s, with the glow from an SVG feGaussianBlur. Use butt caps on hidden-dash paths, because round caps paint a dot while the path should be hidden.
- **Film dust:** render 4 grain-and-speck frames and swap them every 1/12 s with `tl.set` in a full-length ground sub-composition. This roughly triples the render size, so re-encode the delivery file with x264 at crf 19.
- **Map:** project a country GeoJSON equirectangularly with cos(lat) scaling into one SVG path. Flat fill, light stroke, a yellow place dot plus a yellow label box.
- **Type:** download the closest Google family as woff2 into `assets/fonts/` (Libre Franklin for Vox's Balto). Google's CSS2 API serves one variable file per style, so declare `font-weight: 100 900`.

## 3. Voice, music, build

- **Kokoro voice:** run `HYPERFRAMES_PYTHON=<kokoro venv>/bin/python npx hyperframes tts --text-file script_tts.txt -v am_michael -s 1.15`. Keep the real text in `script.txt` and respell names and foreign words in `script_tts.txt` (e.g. "kah-lessa", "Sa-rah-oh"). Re-transcribe with faster-whisper to confirm the take, because you can't listen to it. Keep a line only if a source photo shows it: rewrite "chrome horses" if no free photo shows a hood horse.
- **Timing:** get word timings from faster-whisper. Cut on phrase starts and reveal on the named word.
- **Music and SFX:** synthesise them in numpy/scipy, with the SFX cue list written as scene start + local tween time. For mixing, start from VO data-volume 2.0, music 0.11, SFX 0.14. Keep the VO about 10 dB over the music (measure each stem with ebur128). Lift the master to -14 LUFS with `volume=+xdB,alimiter=limit=0.89:level=false`.
- **Build:** generate `index.html` and every scene file from one `tools/build.py` that reads the outlines, map and timings. Never hand-edit the outputs.
- **Check:** `check`'s `line_unread` (0.5 s + 0.3 s per word) flags short-held source tags. Shorten the tag or move the credit to the README rather than slowing a Vox-paced cut. Snapshot the scene midpoints and verify every outline, arrow and label at full resolution.
- **Hard cuts:** a slide-in on a hard cut must already be in frame on its first frame (start around x 520, not 1000+). Otherwise the cut shows empty ground.

## Deliver

- Copy the MP4 to `~/Videos/`.
- Make a comparison sheet with `magick montage -label "..."`: one row per grammar move, columns for the reference, the new version, and the previous version. ffmpeg drawtext quoting breaks on labels with spaces and colons.
- Report what differs, and say plainly that you couldn't listen to the TTS yourself.
- Add the lessons to the kit's `video-projects/LEARNINGS.md`.
