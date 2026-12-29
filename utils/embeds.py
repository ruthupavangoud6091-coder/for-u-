
import discord

from config import BOT_NAME, VERSION


def base_embed(
    title: str = None,
    description: str = None,
    color: discord.Color = None
) -> discord.Embed:
    """Create a standard Nayoa embed."""

    embed = discord.Embed(
        title=title,
        description=description,
        color=color or discord.Color.blurple(),
        timestamp=discord.utils.utcnow()
    )

    embed.set_footer(
        text=f"{BOT_NAME} • v{VERSION}"
    )

    return embed


def success(title="Success", description=None):
    return base_embed(
        title=title,
        description=description,
        color=discord.Color.green()
    )


def error(title="Error", description=None):
    return base_embed(
        title=title,
        description=description,
        color=discord.Color.red()
    )


def warning(title="Warning", description=None):
    return base_embed(
        title=title,
        description=description,
        color=discord.Color.orange()
    )


def info(title="Information", description=None):
    return base_embed(
        title=title,
        description=description,
        color=discord.Color.blue()
    )


def premium(
    title="Nayoa 2.0 Premium",
    description=None
):
    return base_embed(
        title=title,
        description=description,
        color=discord.Color.gold()
    )


def creator(title="Creator", description=None):
    return base_embed(
        title=title,
        description=description,
        color=discord.Color.dark_red()
    )


def set_author(embed, user):
    embed.set_author(
        name=str(user),
        icon_url=user.display_avatar.url
    )
    return embed


def add_user_footer(embed, user):
    embed.set_footer(
        text=f"{BOT_NAME} • Requested by {user}"
    )
    return embed
