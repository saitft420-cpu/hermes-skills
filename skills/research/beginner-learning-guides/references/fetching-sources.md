# Fetching sources when web_extract comes back empty

## Fallback order

1. **`web_extract` first** (batches of 5, char_limit ~14000). Save each page's content to scratch for later quoting.
2. **If a result has an error or an empty body**, use curl with a browser UA and strip the tags:
   ```python
   terminal(f"curl -sL -A 'Mozilla/5.0 (X11; Linux x86_64) Chrome/126' --max-time 25 '{u}' -o {d}/{k}.html")
   # then drop <script>/<style> blocks and other tags with re, html.unescape, and collapse whitespace
   ```
   This works for marketing and blog pages (for example sell.amazon.com, hiretalent.ph).
3. **JS-rendered help centers** (such as sellercentral.amazon.com/help/...) return a ~800–1900 byte shell to both extract and curl (it contains only the nav and "Loading"). Open the page with `browser_navigate`, then read the text after a delay:
   ```js
   new Promise(r=>setTimeout(()=>{const t=document.body.innerText;const i=t.indexOf('This article');r(t.slice(i,i+4000))},5000))
   ```
   Some help article IDs render nothing even this way. Search for the metric or topic and use the search result that points to the official help page, which often includes the full rule text in its description.
4. **Watch for fake successes:** a short body that holds only the nav, "Loading", or a language picker is a shell, not the article. Check for expected content words before you cite the page.

## Source-weighting notes

- Official help/docs give the rules, fees, and thresholds.
- Job posts on OnlineJobs.ph render fine through web_extract and are the best evidence for real tasks, tools, pay, and application-test questions.
- Reddit (r/buhaydigital, r/phcareers) is useful for scam patterns and sentiment. Label it as user reports.
