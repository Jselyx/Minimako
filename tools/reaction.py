from aiogram.types import ReactionTypeEmoji

async def set_reaction(message, emoji):
    reaction = ReactionTypeEmoji(emoji=emoji)
    await message.react(
        reaction=[reaction]
    )