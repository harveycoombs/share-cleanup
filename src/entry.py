from workers import WorkerEntrypoint

from storage import delete_uploads_from_storage
from uploads import get_expired_access_ids

async def cleanup(env):
    print("Share.surf clean-up script, running now.")

    access_ids = await get_expired_access_ids(env.DB)
    deleted = await delete_uploads_from_storage(env.BUCKET, access_ids)

    print(f"Deleted {deleted} file(s) from storage.")

class Default(WorkerEntrypoint):
    async def scheduled(self, controller, env, ctx):
        await cleanup(self.env)
