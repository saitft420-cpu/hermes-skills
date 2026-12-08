---
name: hermes-feature-lookup
description: "Use when asked where a Hermes button or setting is."
version: 1.0.0
metadata:
  hermes:
    tags: [hermes, desktop, settings, ui, remote-access, phone]
    related_skills: [hermes-agent]
---

# Finding a Hermes feature the user names

The user often names a UI element from memory, another app, or a newer build ("where's Pair a device"). Answer with where it really is, or say plainly it doesn't exist and give the real path to the goal behind it.

## Procedure

1. **Version first:** `hermes --version`. It prints the build date and whether an update is available. A local install can lag upstream by months.
2. **Docs, full text:** `curl -s https://hermes-agent.nousresearch.com/docs/llms-full.txt > $TMPDIR/llms-full.txt`, then `grep -n -i` the feature name and its synonyms (for a phone: `mobile|phone|ios|remote|web access`). `llms.txt` is only a one-line index and misses UI labels.
3. **Source, local vs upstream** (git install at `~/.hermes/hermes-agent`):
   ```bash
   cd ~/.hermes/hermes-agent && git fetch -q origin
   git grep -n -i "<label>" HEAD -- apps/desktop/src web/src hermes_cli | head
   git grep -n -i "<label>" origin/main -- apps/desktop/src web/src hermes_cli | head
   ```
   Found only in origin/main means it's a newer feature: tell the user to run `hermes update` first. Found in neither means it doesn't exist. Say so and don't invent a location.
4. **Answer short.** Give the real menu path, one line per option for different goals, and one question about which device or goal they mean if it's ambiguous. Then offer to set it up.

## Pitfalls

- **"Pairing" in Hermes means DM authorization:** approving a messaging user who wrote to the bot (Desktop Messaging page, dashboard `/pairing`, `hermes pairing`). It doesn't link a device. Don't send someone there to connect a phone.
- **`hermes glasses pair` is the only device-pair command**, and it comes from a plugin catalog entry for smart glasses and voice boxes. It isn't a phone or desktop link.
- **Grep labels, not just docs.** Docs describe flows. Exact button text lives in `apps/desktop/src` (and the i18n files).

## Ways to reach Hermes from another device

| Goal | Path |
|---|---|
| Phone or other PC in a browser | Desktop **Settings → Web Access** (newer builds). Signs in with a Nous account. LAN: `http://<host-ip>:9120` (plain HTTP, trusted network only), or set an HTTPS URL via Tailscale Serve or a tunnel (`webapp.public_url`). `hermes webapp --status` shows state. |
| Another Desktop app using this machine as the backend | Desktop **Remote Gateway** connection to `hermes dashboard`/`hermes serve` (port 9119, login creds in `.env`), or SSH mode |
| Chat from phone via messenger | Desktop/dashboard **Messaging → Telegram → Create with QR**. Needs the gateway running (`hermes gateway`) to reply. |
