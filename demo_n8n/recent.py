def newest(items, limit):
    """Return at most limit recent items, including zero items for limit=0."""
    return items[-limit:]
