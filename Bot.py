import discord 
from discord.ext import commands
intens = discord.Intents.default()
intens.message_content = True
bot =  commands.Bot(command_prefix="¡",intents= intens)
@bot.event
async def on_ready():
    print(f"el bot llamado {bot.user}")
@bot.command()
async def Hola(ctx):
    await ctx.send("Hola como estas, en que puedo ayudarte")
bot.run("MTQxOTg0NDgzMTU3NTgwMjAwOQ.Gz3o34.zc2keL-FTV8HS3FLXHw9bMnqTACOzpe7QM8Xtc")  
