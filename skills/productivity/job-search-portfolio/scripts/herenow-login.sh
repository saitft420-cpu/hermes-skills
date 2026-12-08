#!/usr/bin/env bash
# Run AFTER requesting a code: curl -sS https://here.now/api/auth/agent/request-code -H 'content-type: application/json' -d '{"email":"EMAIL"}'
# Prompts for the emailed here.now code, exchanges it for an API key, saves it. Prints nothing secret.
EMAIL="${1:?usage: herenow-login.sh <email>}"
read -rp "here.now code from your email: " code
resp=$(curl -sS https://here.now/api/auth/agent/verify-code -H "content-type: application/json" \
  -d "$(jq -n --arg e "$EMAIL" --arg c "$code" '{email:$e,code:$c}')")
key=$(jq -r '.apiKey // empty' <<<"$resp")
if [ -n "$key" ]; then
  mkdir -p ~/.herenow && printf '%s\n' "$key" > ~/.herenow/credentials && chmod 600 ~/.herenow/credentials && echo "Saved. Tell the assistant: done"
else
  echo "Failed: $(jq -r '.error // .message // "unknown error"' <<<"$resp")"
fi
