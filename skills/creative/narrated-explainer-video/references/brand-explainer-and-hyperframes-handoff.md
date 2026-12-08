# Brand or agency explainers (English, HyperFrames build)

Use this for a sales or service explainer, such as Resonans pitching local businesses, rather than a Filipino history episode. Write the script with the `writing-video-scripts` order (viewer, insight, segments, visuals, voice, claims), then use this file for the parts that skill doesn't cover.

## Before the script

- **Reuse what earlier versions decided.** Look in `04-resources/*/video/` and `outputs/content/<brand>/` for earlier scripts and builds. Carry over their offer, contact, voice, format and sample name instead of asking again, and ask only whether the new video replaces the old one. A replacement goes in a new `-v2` file, with the old one left untouched.
- **When Sai says "grill me" on a direction,** ask each round through the clarify tool, with up to 4 clickable choices per question (recommended choice first) and at most 5 questions per call. He asked for checkboxes over a prose list. Before each next round, check his answers against each other. When they collide (a long content list inside a short runtime), show the word-budget arithmetic and make the trade-off the first question of the next round. Decide any question he skips yourself, using your recommendation, and flag it as yours to veto.
- **Check that the surface matches the buyer.** When other Facebook pages will repost the video, their followers are the viewer. If they aren't the buyer (big Filipino pages reposting a pitch aimed at US firms), ask which goal the video serves before writing, because the language, insight and offer all change.
- **Read the brand's own system first** (README, `tokens.json`, logos, fonts). Its voice rules override defaults: digits for every number, offers stated as counts ("8 to 12 posts and 2 short videos a month", never "social media management"), one brand-hue element per frame, no gradients or shadows.
- **Keep Sai's offer and Sai's pipeline.** When a brand kit or a partner's material proposes a different offer, or someone else's animation code, show it as a before and after option and keep Sai's version unless he picks the swap.

## Script shape for a service menu

- Run one sample business through 3 problem moments, then a turn line swaps in the other business types ("your café, clinic, resort or store").
- After the name, map each service to one problem moment, in the same order. A service read off a list turns segment 4 into a feature tour.
- Services the voice skips go on the end card as labels, with no prices. A price in a big page's repost becomes the price every lead expects.
- Promise the work and its counts, never "more customers" or rankings. Drop the proof segment until a client is live.
- Make the contact concrete on the end card (name plus number) and in the voice ("message Sai on Messenger or WhatsApp").

## Linting and budgeting the script

- Count words per beat in code before showing the script. Split each `**Voice.**` line, drop `[pause N]`, divide by the voice's measured wpm, then add the pauses. Aim for the runtime minus about 5 s for holds. Drafts written by eye ran about 10% long.
- Which `ai_slop_lint.py` hits come up most in scripts:
  - `persuade/first-line` wants a digit or "you" in the opener.
  - `persuade/words` caps every paragraph at 50 words, Screen lines, Sound notes and Decided bullets included.
  - In docs without `job: persuade` (storyboards, briefs), a bare `m:ss` gets flagged as a clock (`tell/no-am-pm`). Write "until the cut" or "to the end at 90 s" instead.
  - Quote voice lines in quotation marks so `thin-sentence` doesn't flag them.

## Story shapes that work for a service menu

- **Two-shop contrast.** One customer compares two sample businesses on her phone. Shop 1 loses her at each gap in the order she meets them (Google listing, website, Facebook page, unanswered message). A rival wins at the same gaps. After the name, each service is a before/after of shop 1, and a final loop beat shows the next customer booking shop 1. Plant every service's gap in the story first, or its product beat comes out of nowhere.
- Give the rival its own non-brand colour so viewers never read it as the agency's work. Use made-up place and site names on sample props, because real local names let viewers guess which real business the sample copies.
- Label every before/after "Sample business" and never call them results until a client is live. Keep the "after" screens to what the script promises: no star ratings or review counts unless reviews are a named service.

## Storyboard (after the script is locked)

- Put the shots in one Python list (id, time, beat, voice, frame, motion with cues pinned to words, labels, reuse vs new) and generate both `STORYBOARD.md` and a panel board `storyboard.html` from it, so edits happen in one place. Working example: `outputs/content/resonans/explainer-90-v2/make_storyboard.py`.
- Draw panels as CSS wireframes in the brand tokens, the panel aspect matching the master (4:5), with the caption bar drawn in, so caption-zone collisions show before the build.
- Check the panel board as an image: `chromium --headless=new --window-size=1200,2600 --screenshot=$TMPDIR/sb.png file://<abs>/storyboard.html`, then view it. Show it to Sai inline with `::preview{file=...}`.
- Mark each shot REUSE (name the v1 composition) or NEW, so the asset list falls out of the storyboard.

## Voice: measure, then record with word timings

- ElevenLabs premade voices read faster than 150 wpm. Measured: Bella `hpp4J3VqNfWAUOO0d1Us` (warm, professional; the pick for local-business explainers) 183 wpm, Chris `iP95p4xoKVk53GoZ742B` 174, Eric `cjVigY5qzO86Huf0OWal` 204. Voice 2 real lines, time them with `ffprobe`, and size the script from that rate. The rate varies with the text: Bella read the v2 two-shop script at 163 wpm (94.7 s for 250 words) against the 183 measured on v1. `voice_settings.speed: 1.08` brought it to 90.3 s with no edit. Keep the slower take under a suffixed name.
- The working key is `ELEVENLABS_API_KEY` in `~/.hermes/.env`. A project `.env` can carry the name with an empty value. Read it into a variable and never print it.
- Full track: join the voice lines, replace `[pause N]` with `<break time="Ns" />`, and write "4 a.m." for "4 am". POST to `/v1/text-to-speech/<id>/with-timestamps` (`eleven_multilingual_v2`), decode `audio_base64`, and build words by splitting `alignment.characters` on whitespace.
- **Strip the break-tag tokens** (`<break`, `time="…"`, `/>`) from the word list. They come back as zero-length words and throw caption timing off.
- Put each beat's measured start time in the brief. The script's planned m:ss times are only estimates.

## Assets for a public explainer

- **Review the builder's props, not only its scenes.** Builder checks passed several things a frame review on the v2 explainer caught:
  - placeholder "Lorem ipsum" on a prop that zooms 2.2x, so it can be read on pause;
  - a dated-site prop set in a modern font;
  - real place and agency names (Apo Island, PADI, a tourism office) in sample-shop copy;
  - a star rating on the rebuilt sample, which the script never promised;
  - a one-frame black half-screen inside a whip;
  - captions crossfading, so a spoken word sat at 20% opacity.

  After every builder pass, grep the prop generators for real names. Pull frames at 10 fps across each transition.

- Build every screen as an HTML prop for a made-up sample business: site, Facebook page, map pin, inbox, feed. Web-search the sample name first so it isn't a real business.
- Real photos come only from free-licence stock (Pexels, Unsplash, Wikimedia CC0/CC BY) and are logged in `CREDITS.md`. Blur real names, signs, logos, plates and identifiable faces. Use no AI images when the brand bans them.
- Format for the Facebook feed: 4:5 at 1080 x 1350. Burn in captions from the word timings, since autoplay starts muted.

## Handoff to Sonnet (HyperFrames)

The build itself follows the `delegated-video-builds` skill: BRIEF.md with numbers, a phased `CONTINUE.md` + `PROGRESS.md` loop for anything bigger than a fix pass, `--model claude-sonnet-5-5` pinned with `--disallowedTools "Agent,Task"`, your own review on frames from the MP4, and fix passes that don't render. What follows is only what that skill doesn't cover.

- **Render speed.** `npx --yes hyperframes@<pin> render --quality draft --workers 2 -o renders/<name>-v<N>.mp4` used BeginFrame capture and took about 7.5 min for 90 s. The default fell back to screenshot capture and took about 17 min.
- **Stopping a run.** When Sai says stop, kill the background job with `process_manage kill`, confirm with `pgrep -af "claude -p"`, and report what state the files were left in. The next session starts with "you were stopped partway; check the current state first".
- **On a `--resume`,** `total_cost_usd` is the session's running total, not the cost of that pass.

### What a Resonans-style brief must spell out

A builder given only the script and the brand rules ships a draft that passes `npm run check` and its own VERIFY.md and still fails on a phone feed.

- **Scale.** At 1080 x 1350 the phone is about 560 to 620 px wide and fills the height above the caption zone. Product beats put the phone at about 460 to 480 px with a service column of about 380 px. Left to itself, the builder draws phones at about a quarter of the frame width.
- **Prop density.** Name the content of every prop: a dated serif header, a washed-out photo, a price line, a dated last post, a map with coastline, roads and a listing card, readable message bubbles with timestamps, a feed grid with play icons. A prop described only as a "website" comes back as grey boxes. Write the shop's actual copy into the brief ("Click HERE to contact us for prices", "Last updated: 12/03/2016"), or the builder fills the gaps with lorem ipsum that turns readable when the shot zooms.
- **Composites.** A screen on a photographed phone needs measured screen corners (the builder can fit them: trace each display edge, fit lines, intersect) and a `matrix3d` corner pin. Say "no floating second phone".
- **Captions verified on the MP4.** A caption sub-composition can mount and lint clean yet render nothing, or crossfade so the spoken word is faint. Require hard cuts between groups, and check the caption band on frames from the MP4.
- **Mix.** Check loudness with `ffmpeg -af ebur128=peak=true`, and tell Sai nobody has listened to it by ear.
