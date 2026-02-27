# Updates sensor.n8n_latest_news_rss from n8n RSS workflow payload
markdown = data.get("markdown", "")
entries = data.get("entries", 0)
updated_at = data.get("updated_at", "")

hass.states.set(
    "sensor.n8n_latest_news_rss",
    updated_at or "updated",
    {
        "friendly_name": "Latest News (RSS)",
        "icon": "mdi:newspaper",
        "markdown": markdown,
        "entries": entries,
        "updated_at": updated_at,
    },
)
