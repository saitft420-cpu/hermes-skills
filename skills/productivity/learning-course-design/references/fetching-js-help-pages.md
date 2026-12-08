# Fetching JS-rendered official help pages

Some official help centers (e.g. Amazon Seller Central `/help/hub/reference/external/<ID>`) return only a shell to `web_extract` and to plain curl. You get about 800–1,900 chars of nav text, or a 403 from the extraction backend. The article loads client-side.

## What works

1. `browser_navigate` to the help URL (`?locale=en-US` for US rules).
2. Wait for render, then read the text with `browser_console`:
   ```js
   new Promise(r=>setTimeout(()=>{const t=document.body.innerText;const i=t.indexOf('This article');r(t.slice(i,i+4000))},5000))
   ```
   Slicing from an anchor phrase ("This article applies to") skips the language-picker boilerplate.
3. If the body is still only the nav (some IDs don't render headless), search
   `site:sellercentral.amazon.com <topic>` instead. The search description often
   carries the rule text verbatim, so cite the help URL from that result.

## Marketing pages

`sell.amazon.com/...` pages (pricing, A+ Content, Brand Registry, blog) work with plain `curl -sL` and a desktop User-Agent, then strip `<script>/<style>` and tags. `web_extract` may 403 on them.

## Always

Check extracted length before trusting it. A ~1.9 KB body that is identical across different help IDs is the shell, not the article.
