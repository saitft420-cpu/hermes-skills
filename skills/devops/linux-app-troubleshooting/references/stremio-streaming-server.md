# Stremio local streaming server (stremio-enhanced)

## Layout

- Package: `stremio-enhanced-git` (Electron app, `/usr/lib/stremio-enhanced/app.asar`, run by `/usr/lib/electron44/electron`).
- App config: `~/.config/stremio-enhanced/`. Server script `streamingserver/server.js` with `streamingserver/version.txt`; server log `stremio-server.log` (append-only, large, mostly `stats.json` polling).
- Server data: `~/.stremio-server/` (`server-settings.json`, `stremio-cache/<infohash>/`).
- The app forks `server.js` and sets `FFMPEG_BIN` / `FFPROBE_BIN` from `which ffmpeg` / `which ffprobe` in its own launch environment. Launched from the desktop session that is `/usr/bin/ffmpeg`. Without those vars the server searches `/usr/lib/jellyfin-ffmpeg/ffmpeg` before `/usr/bin/ffmpeg`.
- Listens on `http://127.0.0.1:11470` (tries up to 11474 when the port is taken), HTTPS on 12470.

## Endpoints for reproducing playback

`M` is the `mediaURL=` value copied from the log, e.g. `mediaURL=http%3A%2F%2F127.0.0.1%3A11470%2F<infohash>%2F<fileIdx>%3F`.

```bash
B=http://127.0.0.1:11470; Q="$M&videoCodecs=h264&audioCodecs=aac&maxAudioChannels=2"
curl -s "$B/hlsv2/probe?$M"                      # container, codecs, bitrate
curl -s "$B/hlsv2/t1/video0.m3u8?$Q" | head -5    # error JSON here = ffmpeg died
for s in video0/init.mp4 video0/segment1.m4s audio0/segment1.m4s; do
  curl -s -o /dev/null -w "$s %{http_code} %{size_download}B %{time_total}s\n" "$B/hlsv2/t1/$s?$Q"; done
curl -s "$B/hlsv2/t1/destroy"                     # stop the converter
```

Also `/settings` (server settings) and `/stats.json` (active torrent engines).

## Reading the failure

- The player asks for `videoCodecs=h264` only, so HEVC/x265 sources are transcoded with libx264 and H.264 sources are copied. "Some titles play, others error" usually splits on that line; check the codec with `/hlsv2/probe`.
- Log sequence `probe` → `master.m3u8` → `video0.m3u8` → `Error: stream ended` with no segment requests, and `{"error":{"code":10,"message":"Failed to read hls playlist: stream ended"}}` from `video0.m3u8`, means the ffmpeg process exited immediately. The server discards ffmpeg's stderr, so use the debug instance below.
- `hls-converter - Tests failed for [video] hw accel profile: ...` lines at startup are the hardware-transcode self-test. They do not decide playback by themselves, even when `transcodeHardwareAccel` is `true`. Read which encoder actually ran from the output, not the setting: `strings video0/init.mp4 | grep Lavc` prints `libx264` or `h264_nvenc`.

## "Error occurred when decoding" in the player

The player's message, not a server error. Split server from renderer before patching anything:

1. Server: run the curl segment test above on the same `mediaURL`, then decode the output locally: `cat init.mp4 segmentN.m4s | ffmpeg -v error -i - -f null -` for several segments across the file (`video0.m3u8` lists them all; try 1, the middle, the end). Silent output = the transcode is clean.
2. Torrent data: `Engine invalid piece N for <infohash>` lines in the log mean pieces failed their hash check (bad peers, or the cache being resized under an open engine). They are re-downloaded; a later clean decode of the same segments shows it healed.
3. Renderer: relaunch with a debug port (`kill <app.asar pid>`, then `uwsm app -t service -- stremio-enhanced --remote-debugging-port=9333`), take the page's `webSocketDebuggerUrl` from `curl localhost:9333/json`, and `Runtime.evaluate` an MSE test in the page: `MediaSource` + `addSourceBuffer('video/mp4; codecs="avc1.42E033"')`, append init + 4 segments fetched from 11470, `play()` muted, wait 6 s, read `video.error` and `getVideoPlaybackQuality()`. Node 26 has a global `WebSocket`, so a 10-line script drives CDP. Frames advancing with `error: null` only shows that Chromium can decode H.264. It does not clear Stremio's player (see below). If the user hits the error again while the port is open, read `document.querySelector('video').error.message` from the page for Chromium's exact pipeline error.

Check the known `-vsync` patch first (last section) before any of this; a server update silently removes it. When the server is clean and only transcoded titles fail, check the plugin fix below first (is `HlsInlineTransmux.plugin.js` still in `plugins/` and listed in localStorage `enabledPlugins`?). Don't patch playlists, and don't switch the user to the mpv external player: the user wants the built-in player, and mpv is only an option to offer.

A clean MSE test does not clear the real player. Hook `console.error` in the page before opening the player (it logs `"Player" {code:82, error:{details, err}}`), and wrap `MediaSource.prototype.addSourceBuffer` to log which buffers hls.js creates. Reopen the player route from CDP with `location.hash = '#/player/' + encodeURIComponent(base64(zlib(JSON.stringify({infoHash, fileIdx}))))`. Try a fix in the page first by rewriting `master.m3u8` responses in a fetch/XHR hook, and only then edit `server.js`.

**Known fix: hls.js Web Worker fails, so only the video buffer is created.** Every transcoded stream fails at random with `bufferAppendError` and `Attempting to append to the audio SourceBuffer, but it does not exist` (about 1 run in 3 succeeds by luck, so repeat every test 3-5 times). Root cause, seen with hls.js debug on: the hls.js transmux worker errors out in this Electron build (`Error setting up "main" Web Worker ... Converting circular structure to JSON`, or the async `Error in "audio" Web Worker, fallback to inline`). When the async fallback re-runs the video fragment, `BUFFER_CODECS` fires twice for video. That uses up the 2 expected codec events before audio arrives, so `creating sourceBuffer` runs for video only. **Fix:** the plugin `~/.config/stremio-enhanced/plugins/HlsInlineTransmux.plugin.js`, enabled through localStorage `enabledPlugins`. It wraps `Blob`, `URL.createObjectURL` and `Worker` so that only hls.js's blob worker (source starting `var exports={};var module={exports:exports};function define(f){f()};define.amd=true;`) throws on construction. hls.js then falls back to inline at setup, before any fragment. It played 5 of 5 runs, and every log showed `Error setting up ... disabled by HlsInlineTransmux` and never `Error in`. Other blob workers (Sentry compression, FPS) and core `worker.js` are left alone. A server.js patch (removing the TYPE=VIDEO group), stremio-enhanced 1.2.1 and an mpv external player do not fix the built-in player.

Getting hls.js debug logs: web.stremio.com's `main.js` holds the player's hls config as `debug:!1,enableWorker:!0,lowLatencyMode:!1,backBufferLength:30`. Patch it through CDP `Fetch.enable` (requestStage Response, pattern `*scripts/main.js*`) together with `Network.setBypassServiceWorker`, reload, and read the `[buffer-controller]` / `Web Worker` lines from `Runtime.consoleAPICalled`.

Startup quirk: right after the app launches, the streaming server is still running its hw-accel self-tests, so core's `/settings` fetch fails (`Failed to fetch ... 11470/settings` in the worker log). The player then sits at 00:00 until core polls again, about a minute later. `core.dispatch({action:'StreamingServer',args:{action:'Reload'}})` in the page starts it at once.

Updating stremio-enhanced-git: the AUR PKGBUILD lags, but it builds HEAD. Run `git clone https://aur.archlinux.org/stremio-enhanced-git.git` and `PATH=/usr/bin:$PATH makepkg -sf --noconfirm` (about 2 min, run it in the background), then `pkexec pacman -U <pkg>`. The update leaves `~/.config/stremio-enhanced/` (server.js, plugins) alone.

Misleading clues: `invalid piece` lines and clean ffmpeg decodes looked like transient torrent corruption, and one lucky successful run after a server.js playlist edit looked like a fix. Neither was the cause.

Do not blame VA-API on NVIDIA from the GPU flags alone: the app passes `VaapiVideoDecoder`, but in-page `navigator.mediaCapabilities.decodingInfo(...)` returning `powerEfficient:false` means Chromium decodes H.264 in software, so the VA-API path is not in play.

## Window closed mid-playback, app will not reopen

Renderer crash, not a server fault: the main `app.asar` process and `server.js` stay up, the `--type=renderer`/`--type=zygote` children are gone, and the log ends in ordinary `segmentN.m4s` requests. Relaunches forward to the stuck instance through `SingletonLock` and exit. Follow "App closed mid-use and now will not relaunch" in SKILL.md: kill the `app.asar` PID, relaunch, check `/settings` answers 200 on 11470.

## Debug instance (does not disturb the live server)

```bash
D=~/.hermes/cache/scratch/stremio-dbg; mkdir -p $D/app; cp ~/.config/stremio-enhanced/streamingserver/server.js $D/
cd $D && (APP_PATH=$D/app HLS_DEBUG=1 HLS_DEBUG_DIR=$D NO_HTTPS_SERVER=1 CASTING_DISABLED=1 \
  ELECTRON_RUN_AS_NODE=1 FFMPEG_BIN=/usr/bin/ffmpeg FFPROBE_BIN=/usr/bin/ffprobe \
  timeout 170 /usr/lib/electron44/electron $D/server.js > $D/server.out 2>&1 &)
sleep 7; grep 'started at' $D/server.out      # comes up on 11471
```

Send the same curl requests to port 11471; the `mediaURL` can keep pointing at the live engine on 11470. The ffmpeg arguments print in `server.out` as `HLSV2:convert:video0:args ...`, and ffmpeg's stderr lands in `$D/ffmpeg_video0_<url-encoded path>.log`. Edit `$D/server.js` to trial a patch before touching the real file. Stop the instance by PID.

## Web Stremio on another device (TV box browser) says "Video is not supported"

web.stremio.com has no streaming engine and looks for one at `127.0.0.1:11470` on the device itself. On a TV or TV-box browser there is none, so every stream fails with the HTML video error "Video is not supported". Confirm from the PC side: the server log shows only the desktop app's own requests (every `mediaURL=` points at `127.0.0.1`), and `ufw` (active by default on Omarchy, `/etc/ufw/user.rules` is readable) has no rule for 11470/12470. Ask the user how they watch before assuming a cast or a native app.

PC-side setup for using this machine as the TV's server. Each step below was checked from the PC; playback on the TV has not been confirmed with it, so treat the job as open until the TV plays:

1. Firewall (pkexec script): `ufw allow from <lan-cidr> to any port 11470,12470 proto tcp`.
2. HTTPS endpoint. The web UI is served over HTTPS, so `http://<pc-ip>:11470` is blocked as mixed content. The user turns on Settings > Streaming > "Enable remote HTTPS connections" and picks the LAN IP. That calls `/get-https?ipAddress=..&authKey=..`, which needs the account auth key, so the user clicks it; do not pull the key out of the app's storage. Success writes `~/.stremio-server/httpsCert.json` and gives an address of the form `https://<ip-with-dashes>.<hash>.stremio.rocks:12470` (read the real one from `domain` in `httpsCert.json` or the Url field in Settings).
3. On the TV: web.stremio.com > Settings > Streaming > Url = that HTTPS address.

The certificate name is tied to the PC's IP, so a DHCP change breaks it (reserve the IP on the router or redo step 2). The PC and Stremio must be running while the TV plays. Simpler option when the device runs Android TV: the native Stremio app from the Play Store, which carries its own server. Offer both paths and let the user pick.

Check the PC side before sending the user to the TV:

```bash
H=$(python3 -c "import json,os;print(json.load(open(os.path.expanduser('~/.stremio-server/httpsCert.json')))['domain'])")
getent hosts $H        # must print the LAN IP
curl -s -m 8 -o /dev/null -w '%{http_code} verify=%{ssl_verify_result}\n' https://$H:12470/heartbeat   # 200 verify=0
curl -s http://127.0.0.1:11470/settings | grep -o '"remoteHttps":"[^"]*"'     # the chosen LAN IP
```

Also ask the router's DNS server directly for `$H`. The name is public and maps to a private address, which a router with rebind protection drops, and the PC may resolve through a different server than the TV does.

Did the TV reach the server? The log records no client address, so note its line count `N`, have the user retry on the TV, and read what was appended:

```bash
tail -n +$((N+1)) ~/.config/stremio-enhanced/stremio-server.log | sed -E 's/authKey=[^& ]+/authKey=REDACTED/'
```

Nothing appended means the TV's browser never connected, and the cause is on the TV. Open candidates, none confirmed: a typo in the long address, a TV browser that renders pages on a remote server and so cannot see the LAN, a browser that blocks a public page from calling a private address. Collect three things in one message: what the TV browser shows for `<pc-ip>:11470` (the server answers `/` with a redirect and logs `GET /`, so arrival is visible in the log), the browser's name, and a phone photo of Settings > Streaming.

The `/get-https` request line stores the account auth key in the log in clear text. Redact it as above whenever this log is printed.

## "No streams" for a title: check the login before the server

When the server log shows only `GET /local-addon/stream/...` for the episode and `/stats.json` stays `{}` (no engine ever created), the app is likely signed out, so only Cinemeta is installed and no stream addon answers. Check without printing secrets: in `Local Storage/leveldb/*.log`, `search_history` values carry `"uid":null` when signed out, and a `profile` key is absent. A full disk (`No space left on device` in `journalctl --user`) makes Chromium discard and recreate `Local Storage` (fresh `MANIFEST-000001`/`000003.log` with a new mtime), which signs the user out and empties addons. Fix: the user signs in (their credentials, their click); addons return from the account. Confirm the disk has room first (`df -h /`).

## Addons

- Addons belong to the account profile and follow the login to every device. Read the installed list without the UI:

  ```bash
  cd ~/.config/stremio-enhanced/Local\ Storage/leveldb
  grep -a -b -o -E '"transportUrl":"[^"]{0,200}"' *.log \
    | sed -E 's#(realdebrid|alldebrid|premiumize|debridlink|torbox|offcloud|putio|easydebrid)=[^|/"]+#\1=REDACTED#g'
  ```

  The `.log` is append-only, so several profile snapshots sit in it; the group at the highest byte offsets is the current one. Configured addon URLs can embed debrid API keys, hence the `sed`. The same storage holds the account auth key, so never print wider context.
- Installing changes the user's account and takes their click on Install. `xdg-open 'stremio://<host>/manifest.json'` (handler `stremio-enhanced.desktop`, app already running) brings the app to its Addons page. Screenshot the window to see whether the install prompt opened; when it did not, the user goes Addons > Add addon and pastes `https://<host>/manifest.json`. Confirm with the Installed list or the grep above, and say plainly when you cannot tell whether the addon was already there.

## Known fix: `-vsync` rejected by newer ffmpeg

Server 4.21.x passes `-vsync cfr` on the transcode path. ffmpeg 9 exits with `Unrecognized option 'vsync'`, which breaks every transcoded (HEVC) stream.

```bash
S=~/.config/stremio-enhanced/streamingserver
cp -n $S/server.js $S/server.js.bak-vsync
sed -i 's/"-vsync", "cfr"/"-fps_mode", "cfr"/' $S/server.js
grep -c '"-fps_mode", "cfr"' $S/server.js    # expect 1
```

Restart the app (`uwsm app -t service -- stremio-enhanced.desktop`) and rerun the curl test on 11470.

The app checks for a newer `server.js` at startup and asks the user. Accepting deletes the patched file. After any server update run `grep -c '"-vsync"' server.js`; a non-zero count with ffmpeg 9+ means the patch has to be re-applied.
