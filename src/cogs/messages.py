import random
import re
from datetime import UTC, datetime, timedelta

import discord
from discord.ext import commands


class MessageInteraction:
    def __init__(self,text, reply= True, cooldown:timedelta=timedelta(minutes=0)):
        self.text = text
        self.reply = reply
        self.cooldown = cooldown
        self.last_used = {}

    def is_on_cooldown(self,message:discord.message.Message) -> bool:
        guild_id = message.guild.id
        time = self.last_used.get(guild_id)
        if time is None: return False
        time_since_last = datetime.now(UTC) - time
        return not time_since_last > self.cooldown

    async def trigger(self,message:discord.message.Message):
        if self.is_on_cooldown(message): return
        await self.set_cooldown(message.guild.id)
        if self.reply:
            await message.reply(self.text)
        else:
            await message.channel.send(self.text)
    async def set_cooldown(self,guildId):
        self.last_used[guildId] = datetime.now(UTC)

class ReactionInteraction:
    def __init__(self,reactions:list):
        self.reactions = reactions
    async def trigger(self,message:discord.message.Message):
        reactions = self.reactions() if callable(self.reactions) else self.reactions
        for r in reactions:
            await message.add_reaction(r)


class MessageFilter(commands.Cog):

    def register_pattern(self,regex:str,interaction:ReactionInteraction | MessageInteraction):
        self.patterns[regex] = interaction


    def __init__(self, bot):
        self.patterns = {}
        self.bot = bot

        # register pattern interactions
        self.register_pattern(r't+e+r+r+y+n+a+l+d+|^.*(6|six).*(7|seven).*$', ReactionInteraction(["6️⃣","7️⃣"]))
        self.register_pattern(r'^.*(4|fourty).*(2|two).*$', ReactionInteraction(
            lambda: random.choice([["❌","6️⃣","7️⃣"],["4️⃣","2️⃣"]])
        )
                              
        )
        self.register_pattern(r't+e+r+r+y+|t+e+r+r+i+', ReactionInteraction(
                lambda: [random.choice(["👋","👀","😸"])]
            )
        )
        self.register_pattern(r'test', ReactionInteraction([":skull:"]))
        self.register_pattern(r'(?i)sharp\s?low', ReactionInteraction(["🫃"]))
        self.register_pattern(r'u+n+i+v+e+r+s+e+', MessageInteraction("NOM NOM NOM"))
        self.register_pattern(r'm+e+o+w+|m+r+p+', MessageInteraction("Oliver? 👀",True,timedelta(minutes=1))),
        self.register_pattern(r'o+l+i+v+e+r+', ReactionInteraction(
                lambda : [random.choice(["😘","❤️","❤️‍🩹"])]
            )
        )
        self.register_pattern(r'b+l+u+b', ReactionInteraction(["🐙"]))
    
    @commands.Cog.listener()
    async def on_message(self, message:discord.message.Message):
        if message.author.bot:
            return
        content = message.content
        
        # Check each pattern
        for pattern, response in self.patterns.items():
            if re.search(pattern, content, re.IGNORECASE):
                await response.trigger(message)

def setup(bot):
    bot.add_cog(MessageFilter(bot))