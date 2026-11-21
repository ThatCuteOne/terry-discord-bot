import logging

import discord
from discord.ext import commands

logger = logging.getLogger("Terry Bot")
logging.basicConfig(level=logging.INFO,format='[%(asctime)s] [%(name)s/%(levelname)s] %(message)s',datefmt='%H:%M:%S')

class TerryBot(commands.Bot):
    log = logger
    @commands.Cog.listener()
    async def on_application_command_error(self, ctx: discord.ApplicationContext, error: Exception):
        logger.exception("Command failed", exc_info=error)
        msg = f"ERROR: {type(error).__name__}: {error}"
        if ctx.response.is_done():
            await ctx.followup.send(msg, ephemeral=True)
        else:
            await ctx.respond(msg, ephemeral=True)