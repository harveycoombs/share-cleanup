from pyodide.ffi import to_js

PREFIX = "uploads/"
MAX_KEYS_PER_DELETE = 1000

async def delete_uploads_from_storage(bucket, access_ids):
    if not access_ids:
        return 0

    keys = []
    cursor = None

    while True:
        options = {"prefix": PREFIX}
        if cursor:
            options["cursor"] = cursor

        page = await bucket.list(**options)

        for obj in page.objects:
            access_id, separator, _ = obj.key.removeprefix(PREFIX).partition("/")

            if separator and access_id in access_ids:
                keys.append(obj.key)

        if not page.truncated:
            break

        cursor = page.cursor

    for i in range(0, len(keys), MAX_KEYS_PER_DELETE):
        await bucket.delete(to_js(keys[i:i + MAX_KEYS_PER_DELETE]))

    return len(keys)
