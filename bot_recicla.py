# =============================
#       Importações
# =============================

import discord
from discord.ext import commands

# ===================================
#       Configurações do Bot
# ===================================

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

# ===============================
#       Variáveis Globais
# ===============================

embalagens_g = 75

produtos = {
    "Frascos 500ml": (30, "un"),
    "Sinos de latinha": (70, "un"),
    "Camisetas": (200, "un"),
    "Mochilas": (450, "un"),
    "Vassouras de Pet": (800, "un"),
    "Telhas ecológicas": (4000, "m²"),
    "Gangorras": (70000, "un"),
    "Bancos de praça": (75000, "un"),
}

# ======================================
#       1. Formatação de peso
# ======================================


def formatar_peso(peso: float) -> str:
    if peso >= 1000:
        return f"{peso / 1000:.2f} kg"
    else:
        return f"{peso:.0f} g"

# ====================================
#       Calculo de produtos
# ====================================


def calcular(quantidade: int) -> discord.Embed:
    total = quantidade * embalagens_g

    embed = discord.Embed(
        title="♻️ O que dá para fazer com as suas embalagens?",
        description=(
            f"{quantidade} embalagens × {embalagens_g} g = "
            f"**{formatar_peso(total)}** de material.\n"
            "Cada item é calculado de forma individual:"
        ),
        color=discord.Color.green(),
    )

    for nome, (peso, unidade) in produtos.items():
        if unidade == "m²":
            area = total / peso
            if area >= 0.01:
                resultado = f"{area:.2f} m²"
            else:
                resultado = "❌ Material insuficiente"
        else:
            qtd = total // peso
            if qtd >= 1:
                resultado = f"{qtd} un"
            else:
                faltam = -(-(peso - total) // embalagens_g)  # arredonda para cima
                resultado = f"❌ Faltam {faltam} embalagem(ns)"
        embed.add_field(name=nome, value=resultado, inline=False)

    return embed

# ===============================
#       Comandos do Bot
# ===============================

@bot.event
async def on_ready():
    print(f"Bot online como {bot.user}")


@bot.command(name="reciclar")
async def reciclar(ctx, quantidade: int):
    if quantidade <= 0:
        await ctx.send("Informe um número maior que zero. Ex: `!reciclar 10`")
        return
    await ctx.send(embed=calcular(quantidade))


@reciclar.error
async def reciclar_error(ctx, error):
    await ctx.send("Use assim: `!reciclar 10` (o número de embalagens que você tem).")


bot.run("TOKEN")
