import time

DAY_MS = 24 * 60 * 60 * 1000

async def get_expired_access_ids(db):
    now = int(time.time() * 1000)

    result = await db.prepare(
        "SELECT access_id FROM uploads WHERE created_at < ? AND COALESCE(expires_at, 0) <= ? AND access_id != ''"
    ).bind(now - DAY_MS, now).all()

    return {row.access_id for row in result.results}
