import discord
from discord.ext import commands
import os, random
import requests

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix = '?', intents = intents)

@bot.event
async def on_ready():
    print(f'Ha iniciado sesión como {bot.user}')

@bot.command()
async def papel(ctx):
    videos = ["https://youtu.be/5Pf8C00MnGU?si=MG3Z5aZFLYF6ORkO",
              "https://youtu.be/BPSh5r2xF_U?si=a7uyXaAyqFYzH9MR",
              "https://youtu.be/lCFqW1cSIHY?si=300BwksxY0U5QT7u",
              "https://youtu.be/_3ho0hybLmQ?si=nOdU2IbkgTuyCHJ5"]

    await ctx.send(random.choice(videos))
    
@bot.command()
async def carton(ctx):
    videos = ["https://youtu.be/0t6UI0vijto?si=jtTwvITdHHixiKhC",
              "https://youtu.be/Ql6Bpi-qWAQ?si=JvmQQR779BOE6av1",
              "https://youtu.be/nOBPDipq2gY?si=gqs39qVgbyI4MVd1"]
    
    await ctx.send(random.choice(videos))


bot.run('MTQ4Mzk1NTU3MDk3NjQ5MzYyOA.Gj38W5.s440XNWyMVW4bYiNYATR31KASJMUExeJg7gEWw')