# RSS News -> Home Assistant (RSS)

RSS paket za Home Assistant + n8n, bez AI obrade.

## What It Does
- Fetches global news from:
  - BBC World RSS
  - The Guardian World RSS
  - CNN via Google News RSS
- Merges and sorts all items by publish date.
- Keeps top N latest items (`max_items`, default `5`).
- Builds a markdown list (numbered items with source/date/link).
- Sends markdown to Home Assistant via `python_script.update_latest_news_rss`.

## Source Detection
Workflow tries to show real portal source (not generic `News`):
- BBC feed -> `BBC`
- The Guardian feed -> `The Guardian`
- CNN Google News feed -> `CNN`
- Fallback remains `News` only if no reliable mapping is possible.

## Project Structure
- `workflows/rss-to-home-assistant-rss.json`
- `home-assistant/python_scripts/update_latest_news_rss.py`
- `home-assistant/dashboard/news-markdown-card.yaml`
- `home-assistant/dashboard/news-meta-card.yaml`
- `home-assistant/dashboard/news-ticker-card.yaml`

## Home Assistant Setup
1. Enable in `/config/configuration.yaml`:

```yaml
python_script:
```

2. Copy script:
- from `home-assistant/python_scripts/update_latest_news_rss.py`
- to `/config/python_scripts/update_latest_news_rss.py`

3. Restart Home Assistant (or reload `python_script` integration).

## n8n Setup
1. Import workflow:
- `workflows/rss-to-home-assistant-rss.json`

2. Set Home Assistant credential in node:
- `Publish to Home Assistant (RSS)`

3. Activate workflow.

## User Config
Edit only node `Workflow Config`:
- `max_items` (default `5`)

`python_script` service is intentionally fixed to `update_latest_news_rss` for safer scope.

## Output Entity
Python script writes to:
- `sensor.n8n_latest_news_rss`

Attributes:
- `markdown`
- `entries`
- `updated_at`

## Trigger
- Hourly schedule (`Schedule Trigger (Hourly)`)
- Manual trigger for testing

## Dashboard Samples
Main markdown card:

```yaml
type: markdown
content: "{{ state_attr('sensor.n8n_latest_news_rss', 'markdown') }}"
```

Ready samples are included in `home-assistant/dashboard/`.

## Troubleshooting
- If every item still shows old formatting or wrong source labels, n8n is likely running an older imported workflow.
- Re-import `workflows/rss-to-home-assistant-rss.json`, activate it, and disable older RSS variants.

## Security Notes
- Workflow accepts only `https` links in output markdown.
- RSS title/source text is escaped before markdown generation.
- Keep Home Assistant credentials in n8n scoped only to required services.
