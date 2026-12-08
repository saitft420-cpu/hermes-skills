---
name: API Gateway
slug: api-gateway
version: 1.0.54
homepage: https://clawhub.ai/byungkyu/api-gateway
description: Passthrough proxy for 100+ APIs (Google Workspace, Microsoft 365, GitHub, Notion, Slack, Airtable, Fathom, ElevenLabs, etc.) with managed OAuth via maton.ai. Use when you need to call a third-party API without managing OAuth yourself.
---

# API Gateway (by maton.ai)

Managed OAuth passthrough proxy. Connect an app once via browser OAuth, then call the native API forever with just a Maton API key.

## Setup

1. Create account at [maton.ai](https://maton.ai)
2. Get API key from [maton.ai/settings](https://maton.ai/settings)
3. Store as `MATON_API_KEY` env var only (config/TOOLS.md is non-secret reference config — record connection status there, never the key)
4. Connect apps via browser OAuth (one-time per service)

## Base URL

```
https://gateway.maton.ai/{app}/{native-api-path}
Authorization: Bearer $MATON_API_KEY
```

Replace `{app}` with the service name (e.g. `google-calendar`, `fathom`, `slack`).
Replace `{native-api-path}` with the actual API endpoint.

**IMPORTANT:** URL path MUST start with the app name. E.g., Gmail's native path starts with `gmail/v1/`, so full path is `/google-mail/gmail/v1/users/me/messages`.

## Authentication

All requests require the Maton API key:
```
Authorization: Bearer $MATON_API_KEY
```

The gateway automatically injects the appropriate OAuth token for the target service.

## Quick Start Example

```python
import urllib.request, os, json

# Call Slack native API
data = json.dumps({'channel': 'C0123456', 'text': 'Hello!'}).encode()
req = urllib.request.Request('https://gateway.maton.ai/slack/api/chat.postMessage', data=data, method='POST')
req.add_header('Authorization', f'Bearer {os.environ["MATON_API_KEY"]}')
req.add_header('Content-Type', 'application/json')
print(json.dumps(json.load(urllib.request.urlopen(req)), indent=2))
```

## Connection Management

Connection management uses a separate base URL: `https://ctrl.maton.ai`

### List Connections
```python
import urllib.request, os, json

req = urllib.request.Request('https://ctrl.maton.ai/connections?app=fathom&status=ACTIVE')
req.add_header('Authorization', f'Bearer {os.environ["MATON_API_KEY"]}')
print(json.dumps(json.load(urllib.request.urlopen(req)), indent=2))
```

### Create Connection (triggers browser OAuth)
```python
data = json.dumps({'app': 'fathom'}).encode()
req = urllib.request.Request('https://ctrl.maton.ai/connections', data=data, method='POST')
req.add_header('Authorization', f'Bearer {os.environ["MATON_API_KEY"]}')
req.add_header('Content-Type', 'application/json')
resp = json.load(urllib.request.urlopen(req))
print('Open this URL to authorize:', resp['connection']['url'])
```

### Specifying a Connection (if you have multiple for same app)
Add header: `Maton-Connection: {connection_id}`

## Supported Services (relevant subset)

| Service | App Name |
|---------|----------|
| Gmail | google-mail |
| Google Calendar | google-calendar |
| Google Drive | google-drive |
| Google Docs | google-docs |
| Google Contacts | google-contacts |
| GitHub | github |
| Notion | notion |
| Slack | slack |
| Airtable | airtable |
| Linear | linear |
| **Fathom** | **fathom** |
| **ElevenLabs** | **elevenlabs** |
| Fireflies | fireflies |
| HubSpot | hubspot |
| Dropbox | dropbox |
| Calendly | calendly |
| Clockify | clockify |
| ClickUp | clickup |
| ActiveCampaign | active-campaign |
| Google Analytics | google-analytics-data |
| Google Ads | google-ads |
| Gumroad | gumroad |
| beehiiv | beehiiv |

Full list: 100+ services at maton.ai/apps

## Priority Services for This Workspace

### Fathom (HIGH VALUE)
- **Why:** Nuvini candidate interview recordings (Gerson França + others) are on Fathom but currently inaccessible programmatically
- **Use:** Pull transcripts for candidate profiles, Nuvini recruiting workflow
- **Setup:** POST to `https://ctrl.maton.ai/connections` with `{"app": "fathom"}`, open OAuth URL in browser

### ElevenLabs (WHEN ACTIVE)
- **Why:** Voice generation for content work
- **Use:** Generate audio programmatically without browser
- **Status:** Paused while Burkhard collab is on hold

## Notes
- Rate limit: unclear, but consistent with other maton.ai-backed services
- Free tier likely sufficient for occasional Fathom queries
- Auth note: `MATON_API_KEY` needs to be set in the local shell environment (and in the launchd job environment for headless runs) or passed directly
- Installed manually from termo.ai mirror (clawhub rate-limited at install time Mar 2, 2026)
- Re-sync when rate limit clears: `clawhub install api-gateway --force`
