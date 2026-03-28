from flask import Flask
import threading
import discord
from discord.ext import commands
import secrets
import os

# ======================
# 🌐 Flask（UptimeRobot用）
# ======================
app = Flask(__name__)

@app.route('/')
def home():
    return "alive"

def run_web():
    app.run(host="0.0.0.0", port=8080)


# ======================
# 🤖 Discord Bot
# ======================
intents = discord.Intents.default()

bot = commands.Bot(command_prefix="!", intents=intents)

# 🎲 サイコロ
def roll_dice():
    return sorted([secrets.randbelow(6) + 1 for _ in range(3)])

# 🎯 役判定
def judge(dice):
    a, b, c = dice

    if dice == [1, 1, 1]:
        return "ピンゾロ（最強）"

    if a == b == c:
        return f"ゾロ目（{a}）"

    if dice == [4, 5, 6]:
        return "シゴロ（勝ち）"

    if dice == [1, 2, 3]:
        return "ヒフミ（負け）"

    if a == b:
        return f"{c}の目"
    if b == c:
        return f"{a}の目"

    return "役なし（振り直し）"


@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"ログイン成功: {bot.user}")


# 🎲 スラッシュコマンド
@bot.tree.command(name="roll", description="チンチロでサイコロを振る")
async def roll(interaction: discord.Interaction):
    dice = roll_dice()
    result = judge(dice)

    await interaction.response.send_message(
        f"🎲 出目: {dice}\n🎯 結果: {result}"
    )


# ======================
# 🚀 同時起動
# ======================
if __name__ == "__main__":
    threading.Thread(target=run_web).start()
    bot.run(os.environ["TOKEN"])
