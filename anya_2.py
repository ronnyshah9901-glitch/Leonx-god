#          𝗧𝗵𝗶𝘀 𝗦𝗰𝗿𝗶𝗽𝘁 𝗗𝗲𝘃𝗹𝗼𝗽𝗲𝗱 𝗕𝗬 : #𝐀ɴᴀʏᴀ ~!! 

#=============== 𝗥𝗘𝗣𝗔𝗟𝗖𝗘 𝗬𝗢𝗨𝗥 𝗧𝗔𝗚 =================

#𒁍 Enter Your Not Sudo Massage 
NOT_SUDO_MSG = """𝐁ᴏʟ #𝐀ɴᴀʏᴀ ~!!~ 𝐁ʜɢᴡᴀɴ 𝐇ʏ 𝐅ʀ 𝐒ᴜᴅᴏ 𝐌𝐢ɪʟᴇɢᴀ 🎀 """   

#𒁍 Enter Owner Name 
OWNER = "Obera"  

#𒁍 Enter Your Menu Tag                       
MENU_TITAL = """𝐏ᴏᴡᴇʀ 𝐁ʏ : 𓆩#𝐀ɴᴀʏᴀ ~!!"""    
       
#𒁍 Enter Owner ID
CHAT_ID = 6746030040
                     
# Enter Your Bot Token 
TOKENS = [
"8857638669:AAFo3QrFJKql-9ty-CJJAweL_Z4tLT-pJWE",

"8108591451:AAEeWGEE7FAGYD6UEfBOfUJpHbeiTQQoQ8U",

"8869255666:AAF4URRAcxa-EVdd6Rv3HShahANxNh7gDVA",

"8915496476:AAGjEurNh4rHEuM4_l4-fWMkjbvNPn0-y3c",

"8668219846:AAFZ2ud_WfK0aUbQ6ikBFXa9-jp0CN8fA-I",


"8702111621:AAGtuInxeCY5r3H5bX2agmDtuQRnOLngkkA",


"8742743276:AAHX__bSVypY_gjfTKbhVUPfuvHlh4Bjbc0",


"8875589501:AAGRSAbB-cXjZo1YG2m6RHSEbDDopExaDFM",


"8846349477:AAEtXplWFehyXqG68cwxfiMnh3P-WABZoXA",


"8775127917:AAHGb1xIirOai31XuHK6l0IJ8H6XIPh4fu8",

]

#===================
from datetime import datetime
import pytz
import asyncio
import json
import os
import sys
import getpass
import time
import io
import random
import logging
from collections import defaultdict
from telegram import Update
from telegram.error import RetryAfter, TimedOut, NetworkError
from telegram.ext import Application, CommandHandler, ContextTypes
import telegram

MENU_FILE = "nullx_menu.json"
MENU_MEDIA = {"type": None, "file_ids": {}}

def load_menu_media():
    if os.path.exists(MENU_FILE):
        try:
            with open(MENU_FILE) as f:
                data = json.load(f)
                MENU_MEDIA["type"] = data.get("type")
                MENU_MEDIA["file_ids"] = data.get("file_ids", {})
        except Exception:
            pass

def save_menu_media():
    try:
        with open(MENU_FILE, "w") as f:
            json.dump(MENU_MEDIA, f)
    except Exception:
        pass

load_menu_media()
START_TIME = time.monotonic()

OWNER_FILE = "owner.json"

def load_owner():
    if os.path.exists(OWNER_FILE):
        with open(OWNER_FILE, "r") as f:
            return json.load(f)["owner"]
    return CHAT_ID

OWNER_ID = load_owner()

SUDO_FILE = "null_sudo.json"

if os.path.exists(SUDO_FILE):
    with open(SUDO_FILE) as f:
        SUDO_USERS = set(json.load(f))
else:
    SUDO_USERS = set()
xz = " #𝐀ɴᴀʏᴀ ~!!- 𝐊ɪ 𝐆ᴜʟᴀᴍɪ 𝐊ᴀʀ"
def save_sudo():
    with open(SUDO_FILE, "w") as f:
        json.dump(list(SUDO_USERS), f)
def load_sudo():
    global SUDO_USERS

    if os.path.exists(SUDO_FILE):
        with open(SUDO_FILE) as f:
            SUDO_USERS = set(json.load(f))
    else:
        SUDO_USERS = set()
def save_owner(owner_id):
    global OWNER_ID

    OWNER_ID = owner_id

    with open(OWNER_FILE, "w") as f:
        json.dump({"owner": owner_id}, f, indent=4)
apps = []
BOT_STATUS = {}
INDIA_TZ = pytz.timezone("Asia/Kolkata")
bots = []
W_ntext = "#𝐀ɴᴀʏᴀ ~!!"
nc_tasks = {}
mass_tasks = {}
replyr_tasks = {}
pfp_tasks = {}
chat_pfps = {}
W_text = f"𝐖ᴏɴ 𝐁ʏ [ {W_ntext} ]"
GLOBAL_DELAY = 0.05
logging.basicConfig(level=logging.INFO)
# ══════════════════════════════════════════════
# MEDIA SEND / UPLOAD HELPERS
# ══════════════════════════════════════════════

async def _do_send_media(bot, chat_id, typ, fid, caption=None, parse_mode=None):
    kwargs = {}
    if caption:
        kwargs["caption"] = caption
        kwargs["parse_mode"] = parse_mode
    try:
        if typ == "photo":
            await bot.send_photo(chat_id, fid, **kwargs)
        elif typ == "video":
            await bot.send_video(chat_id, fid, supports_streaming=True, **kwargs)
        elif typ == "animation":
            await bot.send_animation(chat_id, fid, **kwargs)
        return True
    except Exception as e:
        if "caption" in str(e).lower():
            try:
                if typ == "photo":
                    await bot.send_photo(chat_id, fid)
                elif typ == "video":
                    await bot.send_video(chat_id, fid, supports_streaming=True)
                elif typ == "animation":
                    await bot.send_animation(chat_id, fid)
            except Exception:
                pass
        return False


async def send_menu_media(message, bot, caption=None, parse_mode=None):
    """Try to send menu video/gif/photo. Returns True if sent."""
    if not MENU_MEDIA.get("type"):
        return False
    fid = MENU_MEDIA["file_ids"].get(str(bot.id))
    if not fid:
        return False
    typ = MENU_MEDIA["type"]
    try:
        return await asyncio.wait_for(
            _do_send_media(bot, message.chat_id, typ, fid, caption, parse_mode),
            timeout=10.0
        )
    except asyncio.TimeoutError:
        print(f"⏱ Menu media timeout (bot {bot.id})")
    except Exception as e:
        print(f"❌ Menu send fail (bot {bot.id}): {e}")
    return False


async def send_with_media_or_text(message, bot, text, parse_mode="HTML"):
    """Media-first; fallback to text. Use this in /nullx, /start, /ping, /uptime."""
    sent = False
    try:
        sent = await asyncio.wait_for(
            send_menu_media(message, bot, caption=text, parse_mode=parse_mode),
            timeout=8.0
        )
    except Exception:
        sent = False
    if not sent:
        try:
            await message.reply_text(text, parse_mode=parse_mode)
        except Exception:
            await message.reply_text(text)
def is_owner_or_sudo(uid):
    load_sudo()      # har command se pehle latest sudo list reload hogi
    return uid == OWNER_ID or uid in SUDO_USERS
def owner_only(func):
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE):
        if update.effective_user.id == OWNER_ID:
            return await func(update, context)
        await update.message.reply_text(f"𝐓ʜɪꜱ 𝐂ᴏᴍᴍɴᴅꜱ ᴏ𝐍ʟʏ ᴜꜱᴇ 𝐎ᴡɴᴇʀ \n\n 𝐎ᴡɴᴇʀ : {OWNER_ID} ")
    return wrapper
def sudo_only(func):
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE):
        if is_owner_or_sudo(update.effective_user.id):
            return await func(update, context)
        await update.message.reply_text(NOT_SUDO_MSG)
    return wrapper

 # REPLAY FUNCTION

REPLY_TEXT = [
    "Tumhari maa ki chut me sulfuric acid daal kr natural aur white bana dunga!\nUske baad usi chut me bleaching powder daal kr aur bhi safed kar dunga! 🧪",
    "Teri maa ki chut me atom bomb daal kr Pakistan bhej dunga operation ke liye!\nWahan jaake wo apni chut se pura Pakistan uraa degi! 💣",
    "Tohar mausi ke bur awaj niche karke baat kar!\nAur apni maa ko bhi bhej, dono ki dono ko ek saath chodunga! 🎤",
    "Teri maa ki chut me washing machine laga kr full automatic kar dunga!\nAb teri maa ko kapde dhone ki zarurat nahi, bas chudne ki zarurat hogi! 🌀",
    "Teri behen ki gaand me WiFi router laga kr free internet de dunga!\nAb wo apni gaand se pura mohalla ko internet baantegi! 📡",
    "Teri maa ki chut me nuclear reactor laga kr bijli bana dunga!\nAb pura India teri maa ki chut se roshan hoga! ⚛️",
    "Tohar behen ke bur me AC laga kr thanda thanda cool cool kar dunga!\nAb wo apni chut se pura garmi bhaga degi! ❄️",
    "Teri maa ki chut me MRI machine daal kr report nikal dunga!\nReport me likha hoga: 'Yeh chut ab kabhi nahi bhar sakti!' 🏥",
    "Teri behen ki gaand me metro station bana dunga, rukna mat!\nRoz subah 8 baje local train teri behen ki gaand se guzregi! 🚇",
    "Tohar maa ke bur me dishwasher laga kr bartan dhula dunga!\nAb teri maa ko bartan dhone ki zarurat nahi, bas chudne ki zarurat hogi! 🍽️",
    "Teri maa ki chut me satellite chhod kr ISRO ko call kar dunga!\nAb ISRO teri maa ki chut se live telecast karega! 🛰️",
    "Teri behen ki gaand me 5G tower laga kr network full kar dunga!\nAb wo apni gaand se pura India ko 5G de degi! 📶",
    "Tohar mausi ke bur me pizza oven laga kr cheese burst bana dunga!\nAb wo apni chut se garam garam pizza nikaalegi! 🍕",
    "Teri maa ki chut me CT scan karwa kr report lekar aunga!\nReport me dikhega ki teri maa ki chut me pura universe hai! 🩻",
    "Teri behen ki gaand me bullet train chala dunga!\nAb wo apni gaand se pura India ghumegi! 🚄",
    "Tohar maa ke bur me telescope daal kr Mars dekhunga!\nAb teri maa ki chut se pura solar system dikhega! 🔭",
    "Teri maa ki chut me cement daal kr pakka kar dunga!\nAb wo apni chut se pura ghar bana degi! 🧱",
    "Teri behen ki gaand me swimming pool bana dunga!\nAb wo apni gaand se pura mohalla ko nahla degi! 🏊",
    "Tohar behen ke bur me rocket laga kr moon pe bhej dunga!\nAb wo apni chut se chand pe pahunch jayegi! 🚀",
    "Teri maa ki chut me refrigerator laga kr beer thanda karunga!\nAb wo apni chut se pura daru ka theka khol degi! 🍺",
    "Teri behen ki gaand me ATM laga kr paisa nikalunga!\nAb wo apni gaand se pura India ko paisa baantegi! 🏧",
    "Tohar maa ke bur me library bana kr books rakh dunga!\nAb wo apni chut se pura syllabus padha degi! 📚",
    "Teri maa ki chut me drone udaa kr video bana dunga!\nAb wo apni chut se pura YouTube bhar degi! 🛸",
    "Teri behen ki gaand me helicopter laga kr udaa dunga!\nAb wo apni gaand se pura aasman ghumegi! 🚁",
    "Tohar mausi ke bur me generator laga kr light jala dunga!\nAb wo apni chut se pura gaon roshan karegi! 💡",
    "Teri maa ki chut me spa khol kr massage kar dunga!\nAb wo apni chut se pura India ko relax karwa degi! 💆",
    "Teri behen ki gaand me gym khol kr six pack bana dunga!\nAb wo apni gaand se pura India ko fit kar degi! 🏋️",
    "Tohar maa ke bur me temple bana kr puja kar dunga!\nAb wo apni chut se pura bhagwan ko bula legi! 🛕",
    "Teri maa ki chut me bank khol kr FD karwa dunga!\nAb wo apni chut se pura India ko loan degi! 🏦",
    "Teri behen ki gaand me hospital khol kr operation kar dunga!\nAb wo apni gaand se pura India ko thik kar degi! 🏨",
    "Tohar behen ke bur me airport bana kr flight chala dunga!\nAb wo apni chut se pura duniya ghumegi! ✈️",
    "Teri maa ki chut me cricket stadium bana kr IPL karwa dunga!\nAb wo apni chut se pura IPL jeetegi! 🏏",
    "Teri behen ki gaand me football ground bana kr match karwa dunga!\nAb wo apni gaand se pura world cup jeetegi! ⚽",
    "Tohar maa ke bur me cinema hall bana kr movie dikha dunga!\nAb wo apni chut se pura Bollywood hit degi! 🎬",
    "Teri maa ki chut me parking lot bana kr gaadi khadi kar dunga!\nAb wo apni chut se pura traffic control karegi! 🚗",
    "Teri behen ki gaand me garden bana kr phool ugа dunga!\nAb wo apni gaand se pura India mehka degi! 🌻",
    "Tohar mausi ke bur me kitchen bana kr khana bana dunga!\nAb wo apni chut se pura mohalla ko khana khila degi! 🍳",
    "Teri maa ki chut me school khol kr padhai karwa dunga!\nAb wo apni chut se pura India ko padha degi! 🏫",
    "Teri behen ki gaand me factory laga kr production kar dunga!\nAb wo apni gaand se pura India ko supply degi! 🏭",
    "Tohar maa ke bur me zoo bana kr janwar rakh dunga!\nAb wo apni chut se pura jungle bana degi! 🦁",
    "Teri maa ki chut me police station bana kr FIR likh dunga!\nAb wo apni chut se pura India ko arrest karwa degi! 🚔",
    "Teri behen ki gaand me jail bana kr band kar dunga!\nAb wo apni gaand se pura India ko band karwa degi! ⛓️",
    "Tohar behen ke bur me museum bana kr rakh dunga!\nAb wo apni chut se pura history dikha degi! 🏛️",
    "Teri maa ki chut me temple bana kr aarti kar dunga!\nAb wo apni chut se pura India ko aashirwad degi! 🪔",
    "Teri behen ki gaand me beach bana kr swimming kar dunga!\nAb wo apni gaand se pura samundar bana degi! 🏖️",
    "Tohar maa ke bur me mountain bana kr trekking kar dunga!\nAb wo apni chut se pura Himalaya bana degi! 🏔️",
    "Teri maa ki chut me desert bana kr camel chala dunga!\nAb wo apni chut se pura Sahara bana degi! 🐪",
    "Teri behen ki gaand me forest bana kr jungle safari kar dunga!\nAb wo apni gaand se pura Amazon bana degi! 🌴",
    "Tohar mausi ke bur me river bana kr naav chala dunga!\nAb wo apni chut se pura Ganga bana degi! 🚣",
    "Teri maa ki chut me waterfall laga kr nahane chala jaunga!\nAb wo apni chut se pura Niagara bana degi! 🌊",
    "Teri behen ki gaand me semiconductor daal kr processor bana dunga!\nAb wo apni gaand se pura Intel bana degi! 💻",
    "Tohar maa ke bur me quantum computer laga kr calculation kar dunga!\nAb wo apni chut se pura NASA ko solve kar degi! 🖥️",
    "Teri maa ki chut me black hole bana kr light kheech lunga!\nAb wo apni chut se pura universe kheech legi! 🕳️",
    "Teri behen ki gaand me DNA test karwa kr report nikal dunga!\nReport me likha hoga: 'Yeh gaand ab kabhi nahi bhar sakti!' 🧬",
    "Tohar behen ke bur me microscope daal kr bacteria dekhu!\nAb wo apni chut se pura biology sikha degi! 🔬",
    "Teri maa ki chut me particle accelerator laga dunga!\nAb wo apni chut se pura atom tod degi! ⚡",
    "Teri behen ki gaand me periodic table daal kr chemistry kar dunga!\nAb wo apni gaand se pura chemistry sikha degi! 🧫",
    "Tohar maa ke bur me rocket fuel daal kr launch kar dunga!\nAb wo apni chut se pura space mein pahunch jayegi! 🛢️",
    "Teri maa ki chut me telescope laga kr galaxy dekhunga!\nAb wo apni chut se pura galaxy dikha degi! 🌌",
    "Teri behen ki gaand me gravity daal kr sab kuch gira dunga!\nAb wo apni gaand se pura universe gira degi! 🪐",
    "Tohar mausi ke bur me laser laga kr operation kar dunga!\nAb wo apni chut se pura India ko thik kar degi! 🔦",
    "Teri maa ki chut me solar panel laga kr bijli bana dunga!\nAb wo apni chut se pura India roshan karegi! ☀️",
    "Teri behen ki gaand me battery daal kr charge kar dunga!\nAb wo apni gaand se pura India charge karegi! 🔋",
    "Tohar maa ke bur me motor laga kr ghuma dunga!\nAb wo apni chut se pura India ghuma degi! ⚙️",
    "Teri maa ki chut me engine daal kr race karwa dunga!\nAb wo apni chut se pura Formula 1 jeetegi! 🏎️",
    "Teri behen ki gaand me turbine laga kr wind energy bana dunga!\nAb wo apni gaand se pura India ko hawa degi! 🌬️",
    "Tohar behen ke bur me drone camera laga kr video bana dunga!\nAb wo apni chut se pura YouTube bhar degi! 📷",
    "Teri maa ki chut me printer laga kr photo print kar dunga!\nAb wo apni chut se pura album bhar degi! 🖨️",
    "Teri behen ki gaand me scanner daal kr document scan kar dunga!\nAb wo apni gaand se pura office ka kaam karegi! 📠",
    "Tohar maa ke bur me projector laga kr movie dikha dunga!\nAb wo apni chut se pura cinema bhar degi! 📽️",
    "Teri maa ki chut me speaker laga kr music baja dunga!\nAb wo apni chut se pura India ko naach degi! 🔊",
    "Teri behen ki gaand me mic daal kr recording kar dunga!\nAb wo apni gaand se pura podcast bhar degi! 🎙️",
    "Tohar mausi ke bur me headphone laga kr gaana suna dunga!\nAb wo apni chut se pura music bana degi! 🎧",
    "Teri maa ki chut me keyboard daal kr typing karwa dunga!\nAb wo apni chut se pura novel likh degi! ⌨️",
    "Teri behen ki gaand me mouse daal kr click karwa dunga!\nAb wo apni gaand se pura internet chala degi! 🖱️",
    "Tohar maa ke bur me monitor laga kr display kar dunga!\nAb wo apni chut se pura India ko dikha degi! 🖥️",
    "Teri maa ki chut me CPU daal kr processing karwa dunga!\nAb wo apni chut se pura data process karegi! 🧠",
    "Teri behen ki gaand me RAM daal kr speed badha dunga!\nAb wo apni gaand se pura India ko speed degi! ⏩",
    "Tohar behen ke bur me hard disk daal kr data store kar dunga!\nAb wo apni chut se pura data store karegi! 💾",
    "Teri maa ki chut me pendrive daal kr file transfer kar dunga!\nAb wo apni chut se pura file transfer karegi! 📁",
    "Teri behen ki gaand me bluetooth laga kr connect kar dunga!\nAb wo apni gaand se pura India ko connect karegi! 🔗",
    "Tohar maa ke bur me hotspot laga kr internet de dunga!\nAb wo apni chut se pura India ko internet degi! 🌐",
    "Teri maa ki chut me GPS laga kr location track kar dunga!\nAb wo apni chut se pura India ghumegi! 📍",
    "Teri behen ki gaand me CCTV laga kr 24 ghante dekhunga!\nAb wo apni gaand se pura India ko dikha degi! 📹",
    "Tohar mausi ke bur me alarm laga kr subah utha dunga!\nAb wo apni chut se pura India ko utha degi! ⏰",
    "Teri maa ki chut me calculator daal kr hisaab karwa dunga!\nAb wo apni chut se pura India ka hisaab karegi! 🧮",
    "Teri behen ki gaand me clock laga kr time dekhunga!\nAb wo apni gaand se pura India ka time batayegi! 🕐",
    "Tohar maa ke bur me calendar daal kr date dekhunga!\nAb wo apni chut se pura India ka calendar bana degi! 📅",
    "Teri maa ki chut me compass daal kr direction dhundhunga!\nAb wo apni chut se pura India ko raasta dikha degi! 🧭",
    "Teri behen ki gaand me thermometer daal kr temperature check karunga!\nAb wo apni gaand se pura India ka mausam batayegi! 🌡️",
    "Tohar behen ke bur me weighing machine laga kr weight check karunga!\nAb wo apni chut se pura India ka wajan batayegi! ⚖️",
    "Teri maa ki chut me microscope daal kr bacteria dhundhunga!\nAb wo apni chut se pura India ko bacteria degi! 🦠",
    "Teri behen ki gaand me periscope daal kr dekhunga!\nAb wo apni gaand se pura India ko dikha degi! 🔭",
    "Tohar maa ke bur me kaleidoscope daal kr colours dekhunga!\nAb wo apni chut se pura India ko colours degi! 🌈",
    "Teri maa ki chut me stethoscope laga kr heartbeat sununga!\nAb wo apni chut se pura India ki heartbeat sunegi! 🫀",
    "Teri behen ki gaand me endoscope daal kr andar dekhunga!\nAb wo apni gaand se pura India ko andar dikha degi! 🔍",
    "Tohar mausi ke bur me gyroscope daal kr balance karunga!\nAb wo apni chut se pura India ko balance degi! 🎯",
    "Teri maa ki chut me gulab jamun daal kr mithai bana dunga!\nAb wo apni chut se pura India ko meetha degi! 🍩",
    "Teri behen ki gaand me samosa daal kr garam garam khila dunga!\nAb wo apni gaand se pura India ko garam degi! 🥟",
    "Tohar maa ke bur me jalebi daal kr meethi kar dunga!\nAb wo apni chut se pura India ko jalebi degi! 🍥",
    "Teri maa ki chut me pani puri daal kr chatpata bana dunga!\nAb wo apni chut se pura India ko chatpata degi! 🥘",
    "Teri behen ki gaand me vada pav daal kr Mumbai style kar dunga!\nAb wo apni gaand se pura Mumbai ko khila degi! 🍔",
    "Tohar behen ke bur me dosa daal kr South Indian bana dunga!\nAb wo apni chut se pura South India ko khila degi! 🥞",
    "Teri maa ki chut me biryani daal kr Hyderabadi bana dunga!\nAb wo apni chut se pura Hyderabad ko khila degi! 🍛",
    "Teri behen ki gaand me chole bhature daal kr Delhi style kar dunga!\nAb wo apni gaand se pura Delhi ko khila degi! 🫓",
    "Tohar maa ke bur me dhokla daal kr Gujarati bana dunga!\nAb wo apni chut se pura Gujarat ko khila degi! 🧁",
    "Teri maa ki chut me rasgulla daal kr Bengali bana dunga!\nAb wo apni chut se pura Bengal ko khila degi! 🍮",
    "Teri behen ki gaand me litti chokha daal kr Bihari bana dunga!\nAb wo apni gaand se pura Bihar ko khila degi! 🌾",
    "Tohar mausi ke bur me puchka daal kr Kolkata style kar dunga!\nAb wo apni chut se pura Kolkata ko khila degi! 🥙",
    "Teri maa ki chut me idli sambar daal kr breakfast bana dunga!\nAb wo apni chut se pura India ko breakfast degi! 🍲",
    "Teri behen ki gaand me pav bhaji daal kr street food bana dunga!\nAb wo apni gaand se pura India ko street food degi! 🍞",
    "Tohar maa ke bur me kulfi daal kr thanda kar dunga!\nAb wo apni chut se pura India ko thanda degi! 🍦",
    "Teri maa ki chut me falooda daal kr dessert bana dunga!\nAb wo apni chut se pura India ko dessert degi! 🍨",
    "Teri behen ki gaand me kheer daal kr mithai bana dunga!\nAb wo apni gaand se pura India ko kheer degi! 🥛",
    "Tohar behen ke bur me halwa daal kr garma garam khila dunga!\nAb wo apni chut se pura India ko halwa degi! 🍯",
    "Teri maa ki chut me rabri daal kr malai bana dunga!\nAb wo apni chut se pura India ko rabri degi! 🧈",
    "Teri behen ki gaand me lassi daal kr Punjab style kar dunga!\nAb wo apni gaand se pura Punjab ko lassi degi! 🥤",
    "Tohar maa ke bur me chai daal kr tapri khol dunga!\nAb wo apni chut se pura India ko chai degi! ☕",
    "Teri maa ki chut me coffee daal kr cafe khol dunga!\nAb wo apni chut se pura India ko coffee degi! 🫖",
    "Teri behen ki gaand me thandai daal kr Holi celebrate karunga!\nAb wo apni gaand se pura India ko thandai degi! 🎨",
    "Tohar mausi ke bur me sharbat daal kr garmi bhaga dunga!\nAb wo apni chut se pura India ko sharbat degi! 🧃",
    "Teri maa ki chut me nimbu pani daal kr thanda kar dunga!\nAb wo apni chut se pura India ko nimbu pani degi! 🍋",
    "Teri behen ki gaand me coconut water daal kr fresh kar dunga!\nAb wo apni gaand se pura India ko coconut water degi! 🥥",
    "Tohar maa ke bur me sugarcane juice daal kr meetha kar dunga!\nAb wo apni chut se pura India ko sugarcane juice degi! 🎋",
    "Teri maa ki chut me mango shake daal kr summer enjoy karunga!\nAb wo apni chut se pura India ko mango shake degi! 🥭",
    "Teri behen ki gaand me banana shake daal kr protein le lunga!\nAb wo apni gaand se pura India ko banana shake degi! 🍌",
    "Tohar behen ke bur me oreo shake daal kr creamy bana dunga!\nAb wo apni chut se pura India ko oreo shake degi! 🍪",
    "Teri maa ki chut me kitkat shake daal kr chocolate bana dunga!\nAb wo apni chut se pura India ko kitkat shake degi! 🍫",
    "Teri behen ki gaand me cold coffee daal kr chilled kar dunga!\nAb wo apni gaand se pura India ko cold coffee degi! 🧊",
    "Tohar mausi ke bur me ice cream daal kr frozen bana dunga!\nAb wo apni chut se pura India ko ice cream degi! 🍧",
    "Teri maa ki chut me faluda daal kr rose flavour de dunga!\nAb wo apni chut se pura India ko faluda degi! 🌹",
    "Teri behen ki gaand me kulfi faluda daal kr Punjabi style kar dunga!\nAb wo apni gaand se pura Punjab ko kulfi degi! 🎠",
    "Tohar maa ke bur me gola daal kr colourful bana dunga!\nAb wo apni chut se pura India ko gola degi! 🎡",
    "Teri maa ki chut me kala khatta daal kr tangy bana dunga!\nAb wo apni chut se pura India ko kala khatta degi! 🍇",
    "Teri behen ki gaand me jaljeera daal kr tasty bana dunga!\nAb wo apni gaand se pura India ko jaljeera degi! 🌿",
    "Tohar behen ke bur me aam panna daal kr summer special bana dunga!\nAb wo apni chut se pura India ko aam panna degi! 🍹",
    "Teri maa ki chut me sattu daal kr Bihar style kar dunga!\nAb wo apni chut se pura Bihar ko sattu degi! 🥣"
]
LREPLY_TEXT = [
    "𝐈 𝐰𝐢𝐥𝐥 𝐟𝐮𝐜𝐤 𝐲𝐨𝐮𝐫 𝐦𝐨𝐦 𝐬𝐨 𝐡𝐚𝐫𝐝 𝐬𝐡𝐞 𝐰𝐢𝐥𝐥 𝐟𝐨𝐫𝐠𝐞𝐭 𝐲𝐨𝐮𝐫 𝐧𝐚𝐦𝐞, 𝐛𝐢𝐭𝐜𝐡! 😆",
    "𝐘𝐨𝐮𝐫 𝐦𝐨𝐦’𝐬 𝐩𝐮𝐬𝐬𝐲 𝐢𝐬 𝐬𝐨 𝐥𝐨𝐨𝐬𝐞, 𝐈’𝐥𝐥 𝐩𝐚𝐫𝐤 𝐦𝐲 𝐝𝐢𝐜𝐤 𝐢𝐧𝐬𝐢𝐝𝐞 𝐚𝐧𝐝 𝐬𝐥𝐞𝐞𝐩! 😾",
    "𝐈’𝐥𝐥 𝐬𝐡𝐨𝐯𝐞 𝐦𝐲 𝐝𝐢𝐜𝐤 𝐛𝐞𝐭𝐰𝐞𝐞𝐧 𝐲𝐨𝐮𝐫 𝐬𝐢𝐬𝐭𝐞𝐫’𝐬 𝐛𝐨𝐨𝐛𝐬 𝐚𝐧𝐝 𝐜𝐮𝐦 𝐚𝐥𝐥 𝐨𝐯𝐞𝐫 𝐡𝐞𝐫 𝐟𝐚𝐜𝐞, 𝐬𝐥𝐮𝐭! 😆",
    "𝐘𝐨𝐮𝐫 𝐦𝐨𝐦’𝐬 𝐜𝐮𝐧𝐭 𝐢𝐬 𝐦𝐲 𝐩𝐞𝐫𝐬𝐨𝐧𝐚𝐥 𝐜𝐮𝐦 𝐝𝐮𝐦𝐩, 𝐲𝐨𝐮 𝐰𝐨𝐫𝐭𝐡𝐥𝐞𝐬𝐬 𝐛𝐚𝐬𝐭𝐚𝐫𝐝! 😆",
    "𝐘𝐨𝐮𝐫 𝐬𝐢𝐬𝐭𝐞𝐫’𝐬 𝐩𝐮𝐬𝐬𝐲 𝐢𝐬 𝐬𝐨 𝐩𝐢𝐧𝐤, 𝐈’𝐦 𝐠𝐨𝐧𝐧𝐚 𝐩𝐚𝐢𝐧𝐭 𝐢𝐭 𝐰𝐡𝐢𝐭𝐞 𝐭𝐨𝐧𝐢𝐠𝐡𝐭! 😆",
    "𝐘𝐨𝐮𝐫 𝐦𝐨𝐦 𝐬𝐜𝐫𝐞𝐚𝐦𝐬 𝐥𝐢𝐤𝐞 𝐚 𝐰𝐡𝐨𝐫𝐞 𝐰𝐡𝐞𝐧 𝐈 𝐟𝐮𝐜𝐤 𝐡𝐞𝐫, 𝐣𝐮𝐬𝐭 𝐥𝐢𝐤𝐞 𝐲𝐨𝐮, 𝐜𝐫𝐲𝐛𝐚𝐛𝐲 𝐛𝐢𝐭𝐜𝐡! 😆",
    "𝐈’𝐥𝐥 𝐭𝐞𝐚𝐫 𝐲𝐨𝐮𝐫 𝐬𝐢𝐬𝐭𝐞𝐫’𝐬 𝐩𝐮𝐬𝐬𝐲 𝐚𝐩𝐚𝐫𝐭 𝐚𝐧𝐝 𝐟𝐢𝐥𝐥 𝐢𝐭 𝐰𝐢𝐭𝐡 𝐦𝐲 𝐡𝐨𝐭 𝐥𝐨𝐚𝐝, 𝐬𝐥𝐚𝐯𝐞! 😆",
    "𝐆𝐨 𝐬𝐮𝐜𝐤 𝐲𝐨𝐮𝐫 𝐝𝐚𝐝’𝐬 𝐝𝐢𝐜𝐤, 𝐲𝐨𝐮 𝐟𝐮𝐜𝐤𝐢𝐧𝐠 𝐜𝐮𝐜𝐤! 😾",
    "𝐘𝐨𝐮𝐫 𝐦𝐨𝐦’𝐬 𝐚𝐬𝐬𝐡𝐨𝐥𝐞 𝐢𝐬 𝐦𝐲 𝐟𝐚𝐯𝐨𝐫𝐢𝐭𝐞 𝐩𝐥𝐚𝐲𝐠𝐫𝐨𝐮𝐧𝐝, 𝐛𝐚𝐬𝐭𝐚𝐫𝐝! 😆",
    "𝐈’𝐥𝐥 𝐟𝐮𝐜𝐤 𝐲𝐨𝐮𝐫 𝐬𝐢𝐬𝐭𝐞𝐫 𝐬𝐨 𝐝𝐞𝐞𝐩 𝐬𝐡𝐞’𝐥𝐥 𝐭𝐚𝐬𝐭𝐞 𝐦𝐲 𝐜𝐮𝐦 𝐢𝐧 𝐡𝐞𝐫 𝐭𝐡𝐫𝐨𝐚𝐭! 😆",
    "𝐘𝐨𝐮𝐫 𝐦𝐨𝐦 𝐛𝐞𝐠𝐬 𝐟𝐨𝐫 𝐦𝐲 𝐝𝐢𝐜𝐤 𝐞𝐯𝐞𝐫𝐲 𝐧𝐢𝐠𝐡𝐭, 𝐲𝐨𝐮 𝐩𝐚𝐭𝐡𝐞𝐭𝐢𝐜 𝐥𝐨𝐬𝐞𝐫! 😾",
    "𝐈’𝐦 𝐠𝐨𝐧𝐧𝐚 𝐜𝐮𝐦 𝐢𝐧𝐬𝐢𝐝𝐞 𝐲𝐨𝐮𝐫 𝐬𝐢𝐬𝐭𝐞𝐫 𝐚𝐧𝐝 𝐦𝐚𝐤𝐞 𝐡𝐞𝐫 𝐜𝐚𝐫𝐫𝐲 𝐦𝐲 𝐛𝐚𝐬𝐭𝐚𝐫𝐝 𝐜𝐡𝐢𝐥𝐝! 😆",
    "𝐘𝐨𝐮𝐫 𝐦𝐨𝐦’𝐬 𝐭𝐢𝐭𝐬 𝐚𝐫𝐞 𝐬𝐨 𝐬𝐚𝐠𝐠𝐲, 𝐈 𝐮𝐬𝐞 𝐭𝐡𝐞𝐦 𝐚𝐬 𝐩𝐮𝐧𝐜𝐡𝐢𝐧𝐠 𝐛𝐚𝐠𝐬 𝐰𝐡𝐢𝐥𝐞 𝐟𝐮𝐜𝐤𝐢𝐧𝐠 𝐡𝐞𝐫! 😆",
    "𝐆𝐞𝐭 𝐨𝐧 𝐲𝐨𝐮𝐫 𝐤𝐧𝐞𝐞𝐬 𝐚𝐧𝐝 𝐰𝐚𝐭𝐜𝐡 𝐦𝐞 𝐝𝐞𝐬𝐭𝐫𝐨𝐲 𝐲𝐨𝐮𝐫 𝐬𝐢𝐬𝐭𝐞𝐫’𝐬 𝐭𝐢𝐠𝐡𝐭 𝐩𝐮𝐬𝐬𝐲! 😆",
    "𝐘𝐨𝐮𝐫 𝐞𝐧𝐭𝐢𝐫𝐞 𝐟𝐚𝐦𝐢𝐥𝐲 𝐢𝐬 𝐦𝐲 𝐩𝐞𝐫𝐬𝐨𝐧𝐚𝐥 𝐟𝐮𝐜𝐤 𝐭𝐨𝐲 𝐜𝐨𝐥𝐥𝐞𝐜𝐭𝐢𝐨𝐧, 𝐛𝐢𝐭𝐜𝐡! 😾",
    "𝐈’𝐥𝐥 𝐟𝐮𝐜𝐤 𝐲𝐨𝐮𝐫 𝐦𝐨𝐦 𝐢𝐧 𝐟𝐫𝐨𝐧𝐭 𝐨𝐟 𝐲𝐨𝐮 𝐚𝐧𝐝 𝐦𝐚𝐤𝐞 𝐲𝐨𝐮 𝐜𝐥𝐞𝐚𝐧 𝐭𝐡𝐞 𝐦𝐞𝐬𝐬, 𝐜𝐮𝐜𝐤𝐛𝐨𝐲! 😆",
    "𝐘𝐨𝐮𝐫 𝐬𝐢𝐬𝐭𝐞𝐫’𝐬 𝐩𝐮𝐬𝐬𝐲 𝐣𝐮𝐢𝐜𝐞 𝐭𝐚𝐬𝐭𝐞𝐬 𝐛𝐞𝐭𝐭𝐞𝐫 𝐭𝐡𝐚𝐧 𝐲𝐨𝐮𝐫 𝐭𝐞𝐚𝐫𝐬, 𝐥𝐨𝐬𝐞𝐫! 😆",
    "𝐈’𝐦 𝐛𝐚𝐥𝐥𝐬 𝐝𝐞𝐞𝐩 𝐢𝐧 𝐲𝐨𝐮𝐫 𝐦𝐨𝐦 𝐫𝐢𝐠𝐡𝐭 𝐧𝐨𝐰 𝐰𝐡𝐢𝐥𝐞 𝐬𝐡𝐞 𝐦𝐨𝐚𝐧𝐬 𝐲𝐨𝐮𝐫 𝐧𝐚𝐦𝐞! 😆",
    "𝐘𝐨𝐮𝐫 𝐬𝐢𝐬𝐭𝐞𝐫’𝐬 𝐚𝐬𝐬𝐡𝐨𝐥𝐞 𝐢𝐬 𝐠𝐚𝐩𝐢𝐧𝐠 𝐚𝐟𝐭𝐞𝐫 𝐈 𝐝𝐞𝐬𝐭𝐫𝐨𝐲𝐞𝐝 𝐢𝐭 𝐥𝐚𝐬𝐭 𝐧𝐢𝐠𝐡𝐭! 😾",
    "𝐈’𝐥𝐥 𝐤𝐞𝐞𝐩 𝐟𝐮𝐜𝐤𝐢𝐧𝐠 𝐲𝐨𝐮𝐫 𝐦𝐨𝐦 𝐮𝐧𝐭𝐢𝐥 𝐬𝐡𝐞 𝐟𝐨𝐫𝐠𝐞𝐭𝐬 𝐬𝐡𝐞 𝐞𝐯𝐞𝐧 𝐠𝐚𝐯𝐞 𝐛𝐢𝐫𝐭𝐡 𝐭𝐨 𝐚 𝐟𝐚𝐢𝐥𝐮𝐫𝐞 𝐥𝐢𝐤𝐞 𝐲𝐨𝐮! 😆",
]
SREPLY_TEXT = "{text}"

async def ping(update: Update, context: ContextTypes.DEFAULT_TYPE):
    start = time.perf_counter()
    text = "🏓 Pong! Checking..."
    sent = False
    try:
        sent = await asyncio.wait_for(
            send_menu_media(update.message, context.bot, caption=text, parse_mode="HTML"),
            timeout=8.0
        )
    except Exception:
        sent = False

    latency = (time.perf_counter() - start) * 1000
    new_text = f"🏓 Pong!\n⚡ Latency: {latency:.2f} ms"

    if sent:
        await update.message.reply_text(new_text)
    else:
        await update.message.reply_text(new_text)


async def uptime(update: Update, context: ContextTypes.DEFAULT_TYPE):
    total = int(time.monotonic() - START_TIME)
    days, total = divmod(total, 86400)
    hours, total = divmod(total, 3600)
    minutes, seconds = divmod(total, 60)

    text = (
        f"⏱ Bot Uptime\n\n"
        f"Days: {days}\nHours: {hours}\n"
        f"Minutes: {minutes}\nSeconds: {seconds}"
    )
    await send_with_media_or_text(update.message, context.bot, text)

async def indreply_loop(bot, chat_id, target_msg_id):
    i = 0
    while True:
        try:
            message = REPLY_TEXT[i % len(REPLY_TEXT)]
            await bot.send_message(chat_id, message, reply_to_message_id=target_msg_id)
            i += 1
            await asyncio.sleep(GLOBAL_DELAY)
        except asyncio.CancelledError:
            break
        except RetryAfter as e:
            await asyncio.sleep(e.retry_after)
        except Exception:
            await asyncio.sleep(1)

# ══════════════════════════════════════════════
# SET / RESET MENU MEDIA
# ══════════════════════════════════════════════

async def _prepare_upload(source_bot, reply_msg):
    if reply_msg.animation:
        typ = "animation"
        file_obj = reply_msg.animation
        size = file_obj.file_size or 0
    elif reply_msg.video:
        typ = "video"
        file_obj = reply_msg.video
        size = file_obj.file_size or 0
    elif reply_msg.photo:
        typ = "photo"
        file_obj = reply_msg.photo[-1]
        size = file_obj.file_size or 0
    else:
        return None, None, "unsupported"

    if size > 20 * 1024 * 1024:
        return None, None, "too_large"

    buf = io.BytesIO()
    tg_file = await source_bot.get_file(file_obj.file_id)
    await tg_file.download_to_memory(buf)
    return typ, buf.getvalue(), None


async def _upload_one(bot, chat_id, content, typ):
    fname = "menu.jpg" if typ == "photo" else "menu.mp4"
    data = io.BytesIO(content)
    data.name = fname

    if typ == "photo":
        m = await bot.send_photo(chat_id, data, disable_notification=True)
        fid = m.photo[-1].file_id
    elif typ == "video":
        m = await bot.send_video(chat_id, data, disable_notification=True,
                                 supports_streaming=True)
        fid = m.video.file_id if m.video else m.document.file_id
    else:
        m = await bot.send_animation(chat_id, data, disable_notification=True)
        if m.animation:
            fid = m.animation.file_id
        elif m.document:
            fid = m.document.file_id
        else:
            fid = m.video.file_id

    try:
        await bot.delete_message(chat_id, m.message_id)
    except Exception:
        pass
    return fid


@sudo_only
async def setmenu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message
    bot = context.bot
    r = message.reply_to_message

    if not r:
        return await message.reply_text(
            "❌ Kisi <b>photo / video / GIF</b> ko reply karke /setmenu bhejo",
            parse_mode="HTML"
        )

    try:
        status = await message.reply_text("⏳ Downloading source file...")
    except Exception:
        status = None

    try:
        typ, content, err = await _prepare_upload(bot, r)
    except Exception as e:
        return await message.reply_text(f"❌ Download fail: {e}")

    if err == "too_large":
        return await message.reply_text("❌ File 20MB se bada hai")
    if err or not content:
        return await message.reply_text("❌ Sirf photo / video / GIF allowed")

    total = len(bots)
    file_ids = {}
    failed = 0

    for i, b in enumerate(bots, 1):
        try:
            fid = await _upload_one(b, message.chat_id, content, typ)
            file_ids[str(b.id)] = fid
        except Exception as e:
            failed += 1
            print(f"❌ Upload fail bot {b.id}: {e}")

        if status and (i % 2 == 0 or i == total):
            try:
                await status.edit_text(
                    f"⏳ Uploading {i}/{total} — ✅ {len(file_ids)} OK, ❌ {failed} fail"
                )
            except Exception:
                pass

    if not file_ids:
        return await message.reply_text("❌ Koi bot upload nahi kar saka")

    MENU_MEDIA["type"] = typ
    MENU_MEDIA["file_ids"] = file_ids
    save_menu_media()

    await message.reply_text(
        f"✅ Set ({typ})\n📊 {len(file_ids)}/{total} OK, ❌ {failed} fail\n"
        f"Ab /nullx, /start, /ping, /uptime pe video aayegi."
    )


@sudo_only
async def resetmenu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    MENU_MEDIA["type"] = None
    MENU_MEDIA["file_ids"] = {}
    save_menu_media()
    await update.message.reply_text("🗑 Menu media removed. Sirf text aayega.")

async def engreply_loop(bot, chat_id, target_msg_id):
    i = 0
    while True:
        try:
            message = LREPLY_TEXT[i % len(LREPLY_TEXT)]
            await bot.send_message(chat_id, message, reply_to_message_id=target_msg_id)
            i += 1
            await asyncio.sleep(GLOBAL_DELAY)
        except asyncio.CancelledError:
            break
        except RetryAfter as e:
            await asyncio.sleep(e.retry_after)
        except Exception:
            await asyncio.sleep(1)

async def reply_loop(bot, chat_id, target_msg_id, text):
    i = 0
    while True:
        try:
            message = SREPLY_TEXT.format(text=text)
            await bot.send_message(chat_id, message, reply_to_message_id=target_msg_id)
            i += 1
            await asyncio.sleep(GLOBAL_DELAY)
        except asyncio.CancelledError:
            break
        except RetryAfter as e:
            await asyncio.sleep(e.retry_after)
        except Exception:
            await asyncio.sleep(1)

                        # SUDO USER 

@sudo_only
async def indreply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message.reply_to_message:
        return await update.message.reply_text(f"{SHOW_MENU}\n\n❌Use : /indreply <reply>")
    chat_id = update.message.chat_id
    target_msg_id = update.message.reply_to_message.message_id
    if chat_id in replyr_tasks:
        for task in replyr_tasks[chat_id]:
            task.cancel()
    tasks = [asyncio.create_task(indreply_loop(b, chat_id, target_msg_id)) for b in bots]
    replyr_tasks[chat_id] = tasks
    await update.message.reply_text(f"{SHOW_MENU}\n\n✅ 𝗜𝗻𝗱𝗶𝗮𝗻 𝗥𝗲𝗽𝗹𝘆 𝗦𝘁𝗮𝗿𝘁")

@sudo_only
async def engreply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message.reply_to_message:
        return await update.message.reply_text(f"{SHOW_MENU}\n\n❌Use : /engreply <reply>")
    chat_id = update.message.chat_id
    target_msg_id = update.message.reply_to_message.message_id
    if chat_id in replyr_tasks:
        for task in replyr_tasks[chat_id]:
            task.cancel()
    tasks = [asyncio.create_task(engreply_loop(b, chat_id, target_msg_id)) for b in bots]
    replyr_tasks[chat_id] = tasks
    await update.message.reply_text("✅ 𝗘𝗻𝗴𝗹𝗶𝘀𝗵 𝗥𝗲𝗽𝗹𝘆 𝗦𝘁𝗮𝗿𝘁")

@sudo_only
async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text(f"{SHOW_MENU}\n\n ❌ Use : /reply <reply>  ")
    if not update.message.reply_to_message:
        return await update.message.reply_text(f"{SHOW_MENU}\n\n ❌ Use : /reply <reply>  ")
    text = " ".join(context.args)
    chat_id = update.message.chat_id
    target_msg_id = update.message.reply_to_message.message_id
    if chat_id in replyr_tasks:
        for task in replyr_tasks[chat_id]:
            task.cancel()
    tasks = [asyncio.create_task(reply_loop(b, chat_id, target_msg_id, text)) for b in bots]
    replyr_tasks[chat_id] = tasks
    await update.message.reply_text(f"✅ 𝗡𝗼𝗿𝗺𝗮𝗹 𝗥𝗲𝗽𝗹𝘆 𝗦𝘁𝗮𝗿𝘁 ")

@sudo_only
async def pausereply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if chat_id in replyr_tasks:
        for task in replyr_tasks[chat_id]:
            task.cancel()
        del replyr_tasks[chat_id]
        await update.message.reply_text(f"{SHOW_MENU}\n\n🛑 𝗣𝗮𝘂𝘀𝗲 𝗔𝗹𝗹 𝗠𝗮𝘀𝘀 𝗥𝗲𝗽𝗹𝘆")
    else:
        await update.message.reply_text(f"{SHOW_MENU}\n\n🛑 𝗣𝗮𝘂𝘀𝗲 𝗔𝗹𝗹 𝗠𝗮𝘀𝘀 𝗥𝗲𝗽𝗹𝘆")
# NAME CHANGER 

STYLE1_TEMPLATE = [
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️𒁃❤️",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡𒁃🧡",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛𒁃💛",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚𒁃💚",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙𒁃💙",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜𒁃💜",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤𒁃🖤",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍𒁃🤍",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎𒁃🤎",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔𒁃💔",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️𒁃❣️",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕𒁃💕",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞𒁃💞",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓𒁃💓",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗𒁃💗",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖𒁃💖",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘𒁃💘",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝𒁃💝",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟𒁃💟",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️𒁃♥️",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌𒁃💌"
]

STYLE1_TEMPLATE2X = [
"{text} 𝗠𝗔𝗗𝗛𝗔𝗥𝗖𝗛❤️𝗗 ˚𓂃🌼!!",
"{text} 𝗠𝗔𝗗𝗛𝗔𝗥𝗖𝗛🧡𝗗 ˚𓂃🌼!!",
"{text} 𝗠𝗔𝗗𝗛𝗔𝗥𝗖𝗛💛𝗗 ˚𓂃🌼!!",
"{text} 𝗠𝗔𝗗𝗛𝗔𝗥𝗖𝗛💚𝗗 ˚𓂃🌼!!",
"{text} 𝗠𝗔𝗗𝗛𝗔𝗥𝗖𝗛💙𝗗 ˚𓂃🌼!!",
"{text} 𝗠𝗔𝗗𝗛𝗔𝗥𝗖𝗛💜𝗗 ˚𓂃🌼!!",
"{text} 𝗠𝗔𝗗𝗛𝗔𝗥𝗖𝗛🖤𝗗 ˚𓂃🌼!!",
"{text} 𝗠𝗔𝗗𝗛𝗔𝗥𝗖𝗛🤍𝗗 ˚𓂃🌼!!",
"{text} 𝗠𝗔𝗗𝗛𝗔𝗥𝗖𝗛🤎𝗗 ˚𓂃🌼!!",
"{text} 𝗠𝗔𝗗𝗛𝗔𝗥𝗖𝗛❤️‍🔥𝗗 ˚𓂃🌼!!",

"{text} 𝗕𝗘𝗛𝗘𝗡𝗖𝗛❤️𝗗 ˚𓂃🌼!!",
"{text} 𝗕𝗘𝗛𝗘𝗡𝗖𝗛🧡𝗗 ˚𓂃🌼!!",
"{text} 𝗕𝗘𝗛𝗘𝗡𝗖𝗛💛𝗗 ˚𓂃🌼!!",
"{text} 𝗕𝗘𝗛𝗘𝗡𝗖𝗛💚𝗗 ˚𓂃🌼!!",
"{text} 𝗕𝗘𝗛𝗘𝗡𝗖𝗛💙𝗗 ˚𓂃🌼!!",
"{text} 𝗕𝗘𝗛𝗘𝗡𝗖𝗛💜𝗗 ˚𓂃🌼!!",
"{text} 𝗕𝗘𝗛𝗘𝗡𝗖𝗛🖤𝗗 ˚𓂃🌼!!",
"{text} 𝗕𝗘𝗛𝗘𝗡𝗖𝗛🤍𝗗 ˚𓂃🌼!!",
"{text} 𝗕𝗘𝗛𝗘𝗡𝗖𝗛🤎𝗗 ˚𓂃🌼!!",
"{text} 𝗕𝗘𝗛𝗘𝗡𝗖𝗛❤️‍🔥𝗗 ˚𓂃🌼!!",

"{text} 𝗧𝗠𝗞𝗖 ˚𓂃🌼!!",
"{text} T҉M҉K҉C҉ ˚𓂃🌼!!",
"{text} 🆃🅼🅺🅲˚𓂃🌼!!",
"{text} 🇹​​🇲​​🇰​​🇨​ ˚𓂃🌼!!",
"{text} ＴＭＫＣ ˚𓂃🌼!!",
"{text} 𝕋𝕄𝕂ℂ ˚𓂃🌼!!",
"{text} 𝒯𝑀𝒦𝒞 ˚𓂃🌼!!",
"{text} 𝓣𝓜𝓚𝓒 ˚𓂃🌼!!"
]

async def sxnc1_loop(bot, chat_id, text):
    i = 0
    while True:
        try:
            pattern = STYLE1_TEMPLATE2X[i % len(STYLE1_TEMPLATE2X)]
            new_title = pattern.format(text=text)
            await bot.set_chat_title(chat_id, new_title)
            i += 1
            await asyncio.sleep(GLOBAL_DELAY)
        except asyncio.CancelledError:
            break
        except RetryAfter as e:
            await asyncio.sleep(e.retry_after)
        except Exception:
            await asyncio.sleep(1)

@sudo_only
async def sxnc1(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text(f"{SHOW_MENU}\n\n❌ Usage: /sxnc1 <target name>")
    text = " ".join(context.args)
    chat_id = update.message.chat_id
    if chat_id in nc_tasks:
        for task in nc_tasks[chat_id]:
            task.cancel()
    tasks = [asyncio.create_task(sxnc1_loop(b, chat_id, text)) for b in bots]
    nc_tasks[chat_id] = tasks
    await update.message.reply_text(f"{SHOW_MENU}\n\n✅𝗦𝗺𝗮𝗹𝗹 𝗡𝗖 𝟭 Start\n📝 Text: {text}")

LORD_NC_TEMPLATE1 = [
    "℃𝐚Ļᒪ 𝓶𝓮 {text} 𝓓𝐀𝕕𝓓𝕪 ⚡︎ 𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑",
    "℃𝐚Ļᒪ мє {text} 𝓓𝐀𝕕𝓓𝕪 ⚡︎ 𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑",
    "℃𝐚Ļᒪ 𝐦𝐞 {text} 𝓓𝐀𝕕𝓓𝕪 ⚡︎ 𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑",
    "℃𝐚Ļᒪ ɱɛ {text} 𝓓𝐀𝕕𝓓𝕪 ⚡︎ 𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑",
    "℃𝐚Ļᒪ ᎷᏋ {text} 𝓓𝐀𝕕𝓓𝕪 ⚡︎ 𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑",
    "℃𝐚Ļᒪ ʍɛ {text} 𝓓𝐀𝕕𝓓𝕪 ⚡︎ 𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑",
    "℃𝐚Ļᒪ ɱҽ {text} 𝓓𝐀𝕕𝓓𝕪 ⚡︎ 𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑",
    "℃𝐚Ļᒪ ๓є {text} 𝓓𝐀𝕕𝓓𝕪 ⚡︎ 𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑",
    "℃𝐚Ļᒪ ₘₑ {text} 𝓓𝐀𝕕𝓓𝕪 ⚡︎ 𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑",
    "℃𝐚Ļᒪ 🄼🄴 {text} 𝓓𝐀𝕕𝓓𝕪 ⚡︎ 𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑",
    "℃𝐚Ļᒪ 🇲​​🇪 {text} 𝓓𝐀𝕕𝓓𝕪 ⚡︎ 𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑",
    "℃𝐚Ļᒪ ᴍᴇ {text} 𝓓𝐀𝕕𝓓𝕪 ⚡︎ 𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑",
    "℃𝐚Ļᒪ 𝔪𝔢 {text} 𝓓𝐀𝕕𝓓𝕪 ⚡︎ 𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑",
    "℃𝐚Ļᒪ m̾e̾ {text} 𝓓𝐀𝕕𝓓𝕪 ⚡︎ 𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑",
    "℃𝐚Ļᒪ m̷e̷ {text} 𝓓𝐀𝕕𝓓𝕪 ⚡︎ 𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑",
    "℃𝐚Ļᒪ m̴e̴ {text} 𝓓𝐀𝕕𝓓𝕪 ⚡︎ 𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑",
    "℃𝐚Ļᒪ m̶e̶ {text} 𝓓𝐀𝕕𝓓𝕪 ⚡︎ 𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑",
    "℃𝐚Ļᒪ ʍҽ {text} 𝓓𝐀𝕕𝓓𝕪 ⚡︎ 𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑",
    "℃𝐚Ļᒪ m҉e҉ {text} 𝓓𝐀𝕕𝓓𝕪 ⚡︎ 𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑",
    "℃𝐚Ļᒪ 爪乇  {text} 𝓓𝐀𝕕𝓓𝕪 ⚡︎ 𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑",
    "℃𝐚Ļᒪ ₥Ɇ {text} 𝓓𝐀𝕕𝓓𝕪 ⚡︎ 𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑",
    "℃𝐚Ļᒪ ʍҽ {text} 𝓓𝐀𝕕𝓓𝕪 ⚡︎ 𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑𒐫𒐫👑",
]

async def lordnc_loop(bot, chat_id, text):
    i = 0
    while True:
        try:
            pattern = LORD_NC_TEMPLATE1[i % len(LORD_NC_TEMPLATE1)]
            new_title = pattern.format(text=text)
            await bot.set_chat_title(chat_id, new_title)
            i += 1
            await asyncio.sleep(GLOBAL_DELAY)
        except asyncio.CancelledError:
            break
        except RetryAfter as e:
            await asyncio.sleep(e.retry_after)
        except Exception:
            await asyncio.sleep(1)

@sudo_only
async def lordnc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text(f"{SHOW_MENU}\n\n❌ Usage: /lordnc <own name>")
    text = " ".join(context.args)
    chat_id = update.message.chat_id
    if chat_id in nc_tasks:
        for task in nc_tasks[chat_id]:
            task.cancel()
    tasks = [asyncio.create_task(lordnc_loop(b, chat_id, text)) for b in bots]
    nc_tasks[chat_id] = tasks
    await update.message.reply_text(f"{SHOW_MENU}\n\n✅𝓛𝓸𝓻𝓭 𝗡𝗖  Start\n📝 Text: {text}")

LSTYLE1_TEMPLATE2X = [
"{text} 𝗠𝗔𝗗𝗛𝗔𝗥𝗖𝗛❤️𝗗 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} 𝗠𝗔𝗗𝗛𝗔𝗥𝗖𝗛🧡𝗗 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",  
"{text} 𝗠𝗔𝗗𝗛𝗔𝗥𝗖𝗛💛𝗗 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} 𝗠𝗔𝗗𝗛𝗔𝗥𝗖𝗛💚𝗗 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} 𝗠𝗔𝗗𝗛𝗔𝗥𝗖𝗛💙𝗗 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} 𝗠𝗔𝗗𝗛𝗔𝗥𝗖𝗛💜𝗗 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} 𝗠𝗔𝗗𝗛𝗔𝗥𝗖𝗛🖤𝗗 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} 𝗠𝗔𝗗𝗛𝗔𝗥𝗖𝗛🤍𝗗 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} 𝗠𝗔𝗗𝗛𝗔𝗥𝗖𝗛🤎𝗗 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} 𝗠𝗔𝗗𝗛𝗔𝗥𝗖𝗛❤️‍🔥𝗗 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",

"{text} 𝗕𝗘𝗛𝗘𝗡𝗖𝗛❤️𝗗 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} 𝗕𝗘𝗛𝗘𝗡𝗖𝗛🧡𝗗 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} 𝗕𝗘𝗛𝗘𝗡𝗖𝗛💛𝗗 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} 𝗕𝗘𝗛𝗘𝗡𝗖𝗛💚𝗗 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} 𝗕𝗘𝗛𝗘𝗡𝗖𝗛💙𝗗 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} 𝗕𝗘𝗛𝗘𝗡𝗖𝗛💜𝗗 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} 𝗕𝗘𝗛𝗘𝗡𝗖𝗛🖤𝗗 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} 𝗕𝗘𝗛𝗘𝗡𝗖𝗛🤍𝗗 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} 𝗕𝗘𝗛𝗘𝗡𝗖𝗛🤎𝗗 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} 𝗕𝗘𝗛𝗘𝗡𝗖𝗛❤️‍🔥𝗗 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",

"{text} 𝗧𝗠𝗞𝗖 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} T҉M҉K҉C҉ 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} 🆃🅼🅺🅲 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} 🇹​​🇲​​🇰​​🇨​ 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} ＴＭＫＣ 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} 𝕋𝕄𝕂ℂ 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} 𝒯𝑀𝒦𝒞 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫",
"{text} 𝓣𝓜𝓚𝓒 𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫"
]

async def lxnc1_loop(bot, chat_id, text):
    i = 0
    while True:
        try:
            pattern = LSTYLE1_TEMPLATE2X[i % len(LSTYLE1_TEMPLATE2X)]
            new_title = pattern.format(text=text)
            await bot.set_chat_title(chat_id, new_title)
            i += 1
            await asyncio.sleep(GLOBAL_DELAY)
        except asyncio.CancelledError:
            break
        except RetryAfter as e:
            await asyncio.sleep(e.retry_after)
        except Exception:
            await asyncio.sleep(1)

@sudo_only
async def lxnc1(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text(f"{SHOW_MENU}\n\n❌ Usage: /lxnc1 <target_name>")
    text = " ".join(context.args)
    chat_id = update.message.chat_id
    if chat_id in nc_tasks:
        for task in nc_tasks[chat_id]:
            task.cancel()
    tasks = [asyncio.create_task(lxnc1_loop(b, chat_id, text)) for b in bots]
    nc_tasks[chat_id] = tasks
    await update.message.reply_text(f"{SHOW_MENU}\n\n✅𝗟𝗼𝗻𝗴 𝗡𝗖 𝟭 Start\n📝 Text: {text}")

STYLE2_TEMPLATE = [
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀𒁃😀",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁𒁃😁",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂𒁃😂",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣𒁃🤣",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃𒁃😃",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄𒁃😄",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅𒁃😅",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆𒁃😆",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊𒁃😊",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇𒁃😇",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂𒁃🙂",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃𒁃🙃",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌𒁃😌",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍𒁃😍",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰𒁃🥰",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘𒁃😘",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋𒁃😋",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜𒁃😜",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪𒁃🤪",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎𒁃😎",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗𒁃🤗",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩𒁃🤩",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏𒁃😏",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴𒁃😴",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔𒁃🤔",
"ـــــــﮩ٨ـ𓁋𓄂{text}𓆃𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨𒁃🤨"
]
TNC_EMOJI = [
     "⌚", "⏰", "⏱️", "⏲️", "🕰️",
    "🕐", "🕑", "🕒", "🕓", "🕔", "🕕",
    "🕖", "🕗", "🕘", "🕙", "🕚", "🕛",
    "🕜", "🕝", "🕞", "🕟", "🕠", "🕡",
    "🕢", "🕣", "🕤", "🕥", "🕦", "🕧"
]
TIME_MASS_TEMPLATE = "{emoji}[{time}]-𝙏𝙄𝙈𝙀 𝘿𝙀𝙆𝙃 𝘿𝙀𝙆𝙃 𝙆𝘼𝙍 𝙏𝙀𝙍𝙄 𝙈𝘼𝘼 𝘾⭕𝘿𝙐𝙉𝙂𝘼 ────⋆⋅☆⋅⋆──────⋆⋅☆⋅⋆──────⋆⋅☆⋅⋆──────⋆⋅☆⋅⋆──{text}────{emoji}──  ִֶָ"
SHOW_MENU = f"""

⎛₎╰(☫)╯₍⎞ [[ {W_ntext} ]] 

➤ [[ {W_ntext} ]] 𝐊ɪ 𝐁ᴏᴛ 𝐇ᴇᴇ !
➤ 𝐓ᴇʀɪ ɪ𝐃 𝐂ᴜᴅ 𝐏ʀ 𝐘ᴇ 𝐍ᴀʜɪ 🇮🇲

╚═━──────༺༻──────━═╝
"""
TNC_PATTERNS = "𒁍{emoji}-{time}𓏲ּ𝄢{text} 🇹​​🇮​​🇲​​🇪​ ​🇩​​🇪​​🇰​​🇭​ ​🇩​​🇪​​🇰​​🇭​ ​🇰​​🇦​​🇷​ ​🇹​​🇪​​🇷​​🇮​ ​🇲​​🇦​​🇦​ ​🇨​​🇴​​🇩​​🇺​​🇳​​🇬​​🇦​ ✌"
SHORT_MASS_TEMPLATE = "#/n#/n#─── ⋆⋅☆⋅⋆ ──{text}─── ⋆⋅☆⋅⋆ ───── ⋆⋅☆⋅⋆ ───── ⋆⋅☆⋅⋆ ── {emoji} 𝗨𝗧𝗛 𝗚𝗨𝗟𝗔𝗠 𝗠𝗔𝗥𝗔 𝗞𝗘𝗦𝗘 ─── ⋆⋅☆⋅⋆ ───── ⋆⋅☆⋅⋆ ───── ⋆⋅☆⋅⋆ ──"
NC_EMOJI = [
"🌑",
"🌒",
"🌓",
"🌔",
"🌕",
"🌙",
"🌖",
"🌗",
"🌘",
"🌚",
"☀️",
"☁️",
"⛅",
"⛈️",
"🌤️",
"🌥️",
"🌦️",
"🌧️",
"🌨️",
"🌩️",
"⭐",
"❄️",
"🌀",
"🌪️",
"⚡",
"☔",
"💧",
]
LONG_MASS_TEMPLATE = """ㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤ/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/n#/𓆩{emoji}𓆪 𓆩{text}𓆪 𝐓ᴇʀɪ 𝐌ᴀᴀ ʜᴜᴍᴇꜱʜᴀ ᴍᴜᴊʜꜱᴇ ʜɪ ᴋʏᴜ चुडती है ¡! 𝐋ᴜɴᴅ 𝐒ʏ 𝐔ᴛᴀʀ ɢᴜʟᴀᴍ. 𓆩{emoji}𓆪 /n#"""
NC_EMOJI_STYLE = "{emoji}˚#{text} ᴘʜʟᴇ ᴛᴇʀɪ ʙʜᴇɴ चोदू ʙᴀᴀᴅ ᴍɪᴇ चोदू ᴍᴀɪʏᴀ ¡!𓆩{emoji}𓆪˚>"



SHORT_MASS = (SHORT_MASS_TEMPLATE + "\n") * 10
LONG_MASS = (LONG_MASS_TEMPLATE + "\n\n") * 1

STYLE_TEMPLATE = [
"-🖤-𓍯𓂃⚚ {text} -🖤-𓍯𓂃",
"-❤️-𓍯𓂃⚚ {text} -❤️-𓍯𓂃",
"-🩷-𓍯𓂃⚚ {text} -🩷-𓍯𓂃",
"-🩵-𓍯𓂃⚚ {text} -🩵-𓍯𓂃",
"-💙-𓍯𓂃⚚ {text} -💙-𓍯𓂃",
"-💜-𓍯𓂃⚚ {text} -💜-𓍯𓂃",
"-🤍-𓍯𓂃⚚ {text} -🤍-𓍯𓂃",
"-🤎-𓍯𓂃⚚ {text} -🤎-𓍯𓂃",
"-💛-𓍯𓂃⚚ {text} -💛-𓍯𓂃",
"-💚-𓍯𓂃⚚ {text} -💚-𓍯𓂃",
"-🧡-𓍯𓂃⚚ {text} -🧡-𓍯𓂃",
"-💖-𓍯𓂃⚚ {text} -💖-𓍯𓂃",
"-💘-𓍯𓂃⚚ {text} -💘-𓍯𓂃",
"-💝-𓍯𓂃⚚ {text} -💝-𓍯𓂃",
"-💞-𓍯𓂃⚚ {text} -💞-𓍯𓂃",
"-💕-𓍯𓂃⚚ {text} -💕-𓍯𓂃",
"-💓-𓍯𓂃⚚ {text} -💓-𓍯𓂃",
"-💗-𓍯𓂃⚚ {text} -💗-𓍯𓂃",
"-💟-𓍯𓂃⚚ {text} -💟-𓍯𓂃",
"-❣️-𓍯𓂃⚚ {text} -❣️-𓍯𓂃",
"-🔥-𓍯𓂃⚚ {text} -🔥-𓍯𓂃",
"-⚡-𓍯𓂃⚚ {text} -⚡-𓍯𓂃",
"-✨-𓍯𓂃⚚ {text} -✨-𓍯𓂃",
"-⭐-𓍯𓂃⚚ {text} -⭐-𓍯𓂃",
"-🌟-𓍯𓂃⚚ {text} -🌟-𓍯𓂃",
"-🌙-𓍯𓂃⚚ {text} -🌙-𓍯𓂃",
"-🌈-𓍯𓂃⚚ {text} -🌈-𓍯𓂃",
"-☁️-𓍯𓂃⚚ {text} -☁️-𓍯𓂃",
"-🌊-𓍯𓂃⚚ {text} -🌊-𓍯𓂃",
"-🌸-𓍯𓂃⚚ {text} -🌸-𓍯𓂃",
"-🌹-𓍯𓂃⚚ {text} -🌹-𓍯𓂃",
"-🦋-𓍯𓂃⚚ {text} -🦋-𓍯𓂃",
"-👑-𓍯𓂃⚚ {text} -👑-𓍯𓂃",
"-⚔️-𓍯𓂃⚚ {text} -⚔️-𓍯𓂃",
"-🏆-𓍯𓂃⚚ {text} -🏆-𓍯𓂃",
"-🎯-𓍯𓂃⚚ {text} -🎯-𓍯𓂃",
"-💎-𓍯𓂃⚚ {text} -💎-𓍯𓂃",
"-🔱-𓍯𓂃⚚ {text} -🔱-𓍯𓂃",
"-🪐-𓍯𓂃⚚ {text} -🪐-𓍯𓂃",
"-🚀-𓍯𓂃⚚ {text} -🚀-𓍯𓂃",
"-✈️-𓍯𓂃⚚ {text} -✈️-𓍯𓂃",
"-🚁-𓍯𓂃⚚ {text} -🚁-𓍯𓂃",
"-𝐍ᴜʟʟx- 𝐊ɪ 𝐆ᴜʟᴀᴍɪ 𝐊ᴀʀ",
"-🚂-𓍯𓂃⚚ {text} -🚂-𓍯𓂃",
"-🚗-𓍯𓂃⚚ {text} -🚗-𓍯𓂃",
"-🏍️-𓍯𓂃⚚ {text} -🏍️-𓍯𓂃",
"-⚓-𓍯𓂃⚚ {text} -⚓-𓍯𓂃",
"-🧿-𓍯𓂃⚚ {text} -🧿-𓍯𓂃",
"-🔮-𓍯𓂃⚚ {text} -🔮-𓍯𓂃",
"-🎀-𓍯𓂃⚚ {text} -🎀-𓍯𓂃",
"-🏴-𓍯𓂃⚚ {text} -🏴-𓍯𓂃",
"-🚩-𓍯𓂃⚚ {text} -🚩-𓍯𓂃"  
]
async def nc_loop(bot, chat_id, text):
    i = 0
    while True:
        try:
            pattern = STYLE_TEMPLATE[i % len(STYLE_TEMPLATE)]
            new_title = pattern.format(text=text)
            await bot.set_chat_title(chat_id, new_title)
            i += 1
            await asyncio.sleep(GLOBAL_DELAY)
        except asyncio.CancelledError:
            break
        except RetryAfter as e:
            await asyncio.sleep(e.retry_after)
        except Exception:
            await asyncio.sleep(1)

@sudo_only
async def nc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text(f"{SHOW_MENU}\n\n❌ Usage: /nc <text>")
    text = " ".join(context.args)
    chat_id = update.message.chat_id
    if chat_id in nc_tasks:
        for task in nc_tasks[chat_id]:
            task.cancel()
    tasks = [asyncio.create_task(nc_loop(b, chat_id, text)) for b in bots]
    nc_tasks[chat_id] = tasks
    await update.message.reply_text(f"{SHOW_MENU}\n\n✅ Simple NC start\n\n📝 Text: {text}")

async def effectnc1_loop(bot, chat_id, text):
    i = 0
    while True:
        try:
            pattern = STYLE1_TEMPLATE[i % len(STYLE1_TEMPLATE)]
            new_title = pattern.format(text=text)
            await bot.set_chat_title(chat_id, new_title)
            i += 1
            await asyncio.sleep(GLOBAL_DELAY)
        except asyncio.CancelledError:
            break
        except RetryAfter as e:
            await asyncio.sleep(e.retry_after)
        except Exception:
            await asyncio.sleep(1)

@sudo_only
async def effectnc1(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text(f"{SHOW_MENU}\n\n❌ Usage: /effectnc1 <text>")
    text = " ".join(context.args)
    chat_id = update.message.chat_id
    if chat_id in nc_tasks:
        for task in nc_tasks[chat_id]:
            task.cancel()
    tasks = [asyncio.create_task(effectnc1_loop(b, chat_id, text)) for b in bots]
    nc_tasks[chat_id] = tasks
    await update.message.reply_text(f"{SHOW_MENU}\n\n✅𝗘𝗳𝗳𝗲𝗰𝘁 𝗡𝗖 𝟭 Start\n📝 Text: {text}")

async def effectnc2_loop(bot, chat_id, text):
    i = 0
    while True:
        try:
            pattern = STYLE2_TEMPLATE[i % len(STYLE2_TEMPLATE)]
            new_title = pattern.format(text=text)
            await bot.set_chat_title(chat_id, new_title)
            i += 1
            await asyncio.sleep(GLOBAL_DELAY)
        except asyncio.CancelledError:
            break
        except RetryAfter as e:
            await asyncio.sleep(e.retry_after)
        except Exception:
            await asyncio.sleep(1)

@sudo_only
async def effectnc2(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text(f"{SHOW_MENU}\n\n❌ Usage: /effectnc2 <text>")
    text = " ".join(context.args)
    chat_id = update.message.chat_id
    if chat_id in nc_tasks:
        for task in nc_tasks[chat_id]:
            task.cancel()
    tasks = [asyncio.create_task(effectnc2_loop(b, chat_id, text)) for b in bots]
    nc_tasks[chat_id] = tasks
    await update.message.reply_text(f" ✅𝗘𝗳𝗳𝗲𝗰𝘁 𝗡𝗖 𝟭 Start\n📝 Text: {text}")

async def tnc_loop(bot, chat_id, text):
    i = 0
    while True:
        try:
            emoji = TNC_EMOJI[i % len(TNC_EMOJI)]

            # Live India Time
            current_time = datetime.now(INDIA_TZ).strftime("%I:%M:%S %p")

            new_title = TNC_PATTERNS.format(
                text=text,
                emoji=emoji,
                time=current_time
            )

            await bot.set_chat_title(chat_id, new_title)

            i += 1
            await asyncio.sleep(GLOBAL_DELAY)

        except asyncio.CancelledError:
            break
        except RetryAfter as e:
            await asyncio.sleep(e.retry_after)
        except Exception:
            await asyncio.sleep(1)

@sudo_only
async def tnc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("❌ Usage: /tnc <text>")
    text = " ".join(context.args)
    chat_id = update.message.chat_id
    if chat_id in nc_tasks:
        for task in nc_tasks[chat_id]:
            task.cancel()
    tasks = [asyncio.create_task(tnc_loop(b, chat_id, text)) for b in bots]
    nc_tasks[chat_id] = tasks
    await update.message.reply_text(f"✅ 𝐓𝐢𝐦𝐞 𝐍𝐂 𝐒𝐭𝐚𝐫𝐭\n\n📝 Text: {text}")

async def sfnc_loop(bot, chat_id, text):
    i = 0
    while True:
        try:
            emoji = NC_EMOJI[i % len(NC_EMOJI)]
            new_title = NC_EMOJI_STYLE.format(text=text, emoji=emoji)
            await bot.set_chat_title(chat_id, new_title)
            i += 1
            await asyncio.sleep(GLOBAL_DELAY)
        except asyncio.CancelledError:
            break
        except RetryAfter as e:
            await asyncio.sleep(e.retry_after)
        except Exception:
            await asyncio.sleep(1)

@sudo_only
async def sfnc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("❌ Usage: /sfnc <text>")
    text = " ".join(context.args)
    chat_id = update.message.chat_id
    if chat_id in nc_tasks:
        for task in nc_tasks[chat_id]:
            task.cancel()
    tasks = [asyncio.create_task(sfnc_loop(b, chat_id, text)) for b in bots]
    nc_tasks[chat_id] = tasks
    await update.message.reply_text(f"✅𝗦𝘂𝗽𝗲𝗿 𝗙𝗮𝘀𝘁 𝗡𝗖 𝗦𝘁𝗮𝗿𝘁\n📝 Text: {text}")

SXNC2_TEMPLATE = [
        "🦜", "🦉", "🐸", "🐊", "🐢", "🦎", "🐍", "🦭", "🐉",
    "🦕", "🦖", "🐳", "🐋", "🐬", "🫍", "🦭", "🐟", "🐠",
    "🐡", "🦈", "🐙", "🐚", "🪸", "🪼", "🦀", "🦞",
    "🦐", "🦑", "🦪", "🐌", "🦋", "🐛", "🐜", "🐝", "🌵"
]
SXNC_EMOJI_STYLE = "˚𓂃{emoji}!! {text}࿐ 𝐅ᴜᴄᴋ 𝐘ᴏᴜ 𝐁ɪᴛᴄʜ ¡!𓆩{emoji}𓆪˚>"

async def sfnc2_loop(bot, chat_id, text):
    i = 0
    while True:
        try:
            emoji = SXNC2_TEMPLATE[i % len(SXNC2_TEMPLATE)]
            new_title = SXNC_EMOJI_STYLE.format(text=text, emoji=emoji)
            await bot.set_chat_title(chat_id, new_title)
            i += 1
            await asyncio.sleep(GLOBAL_DELAY)
        except asyncio.CancelledError:
            break
        except RetryAfter as e:
            await asyncio.sleep(e.retry_after)
        except Exception:
            await asyncio.sleep(1)

@sudo_only
async def sfnc2(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("❌ Usage: /sfnc2 <text>")
    text = " ".join(context.args)
    chat_id = update.message.chat_id
    if chat_id in nc_tasks:
        for task in nc_tasks[chat_id]:
            task.cancel()
    tasks = [asyncio.create_task(sfnc2_loop(b, chat_id, text)) for b in bots]
    nc_tasks[chat_id] = tasks
    await update.message.reply_text(f"✅𝗦𝘂𝗽𝗲𝗿 𝗙𝗮𝘀𝘁 𝗡𝗖 2 𝗦𝘁𝗮𝗿𝘁\n📝 Text: {text}")

SXNC2X_TEMPLATE = [

    "🇦🇫", "🇦🇱", "🇩🇿", "🇦🇩", "🇦🇴", "🇦🇬", "🇦🇷", "🇦🇲",
    "🇦🇺", "🇦🇹", "🇦🇿", "🇧🇸", "🇧🇭", "🇧🇩", "🇧🇧", "🇧🇾",
    "🇧🇪", "🇧🇿", "🇧🇯", "🇧🇹", "🇧🇴", "🇧🇦", "🇧🇼", "🇧🇷",
    "🇧🇳", "🇧🇬", "🇧🇫", "🇧🇮", "🇨🇻", "🇰🇭", "🇨🇲", "🇨🇦",
    "🇨🇫", "🇹🇩", "🇨🇱", "🇨🇳", "🇨🇴", "🇰🇲", "🇨🇬", "🇨🇩",
    "🇨🇷", "🇨🇮", "🇭🇷", "🇨🇺", "🇨🇾", "🇨🇿", "🇩🇰", "🇩🇯",
    "🇩🇲", "🇩🇴", "🇪🇨", "🇪🇬", "🇸🇻", "🇬🇶", "🇪🇷", "🇪🇪",
    "🇸🇿", "🇪🇹", "🇫🇯", "🇫🇮", "🇫🇷", "🇬🇦", "🇬🇲", "🇬🇪",
    "🇩🇪", "🇬🇭", "🇬🇷", "🇬🇩", "🇬🇹", "🇬🇳", "🇬🇼", "🇬🇾",
    "🇭🇹", "🇭🇳", "🇭🇺", "🇮🇸", "🇮🇳", "🇮🇩", "🇮🇷", "🇮🇶",
    "🇮🇪", "🇮🇱", "🇮🇹", "🇯🇲", "🇯🇵", "🇯🇴", "🇰🇿", "🇰🇪",
    "🇰🇮", "🇰🇼", "🇰🇬", "🇱🇦", "🇱🇻", "🇱🇧", "🇱🇸", "🇱🇷",
    "🇱🇾", "🇱🇮", "🇱🇹", "🇱🇺", "🇲🇬", "🇲🇼", "🇲🇾", "🇲🇻",
    "🇲🇱", "🇲🇹", "🇲🇭", "🇲🇷", "🇲🇺", "🇲🇽", "🇫🇲", "🇲🇩",
    "🇲🇨", "🇲🇳", "🇲🇪", "🇲🇦", "🇲🇿", "🇲🇲", "🇳🇦", "🇳🇷",
    "🇳🇵", "🇳🇱", "🇳🇿", "🇳🇮", "🇳🇪", "🇳🇬", "🇰🇵", "🇲🇰",
    "🇳🇴", "🇴🇲", "🇵🇰", "🇵🇼", "🇵🇸", "🇵🇦", "🇵🇬", "🇵🇾",
    "🇵🇪", "🇵🇭", "🇵🇱", "🇵🇹", "🇶🇦", "🇷🇴", "🇷🇺", "🇷🇼",
    "🇰🇳", "🇱🇨", "🇻🇨", "🇼🇸", "🇸🇲", "🇸🇹", "🇸🇦", "🇸🇳",
    "🇷🇸", "🇸🇨", "🇸🇱", "🇸🇬", "🇸🇰", "🇸🇮", "🇸🇧", "🇸🇴",
    "🇿🇦", "🇰🇷", "🇸🇸", "🇪🇸", "🇱🇰", "🇸🇩", "🇸🇷", "🇸🇪",
    "🇨🇭", "🇸🇾", "🇹🇯", "🇹🇿", "🇹🇭", "🇹🇱", "🇹🇬", "🇹🇴",
    "🇹🇹", "🇹🇳", "🇹🇷", "🇹🇲", "🇹🇻", "🇺🇬", "🇺🇦", "🇦🇪",
    "🇬🇧", "🇺🇸", "🇺🇾", "🇺🇿", "🇻🇺", "🇻🇦", "🇻🇪", "🇻🇳",
    "🇾🇪", "🇿🇲", "🇿🇼"

]
SXNC2X_EMOJI_STYLE = "⃟{emoji} {text} ? Jɪᴛɴᴀ ᴛᴜ ʙᴏʟᴇɢᴀ ᴜᴛɴɪ ᴛᴇʀɪ ᴍᴀᴀ ᴄʜᴜᴅᴇɢɪ !𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫𒐫"

async def sfnc3_loop(bot, chat_id, text):
    i = 0
    while True:
        try:
            emoji = SXNC2X_TEMPLATE[i % len(SXNC2X_TEMPLATE)]
            new_title = SXNC2X_EMOJI_STYLE.format(text=text, emoji=emoji)
            await bot.set_chat_title(chat_id, new_title)
            i += 1
            await asyncio.sleep(GLOBAL_DELAY)
        except asyncio.CancelledError:
            break
        except RetryAfter as e:
            await asyncio.sleep(e.retry_after)
        except Exception:
            await asyncio.sleep(1)

@sudo_only
async def sfnc3(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("❌ Usage: /sfnc3 <text>")
    text = " ".join(context.args)
    chat_id = update.message.chat_id
    if chat_id in nc_tasks:
        for task in nc_tasks[chat_id]:
            task.cancel()
    tasks = [asyncio.create_task(sfnc3_loop(b, chat_id, text)) for b in bots]
    nc_tasks[chat_id] = tasks
    await update.message.reply_text(f"✅𝗦𝘂𝗽𝗲𝗿 𝗙𝗮𝘀𝘁 𝗡𝗖 3 𝗦𝘁𝗮𝗿𝘁\n📝 Text: {text}")

@sudo_only
async def pausenc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if chat_id in nc_tasks:
        for task in nc_tasks[chat_id]:
            task.cancel()
        del nc_tasks[chat_id]
        await update.message.reply_text("🛑 All NC paused in this group")
    else:
        await update.message.reply_text("ℹ️ No NC running in this group")

# ═══════════════════════════════════════════════════════════════════════
# MASS TEXT SYSTEM - 4 DIFFERENT STYLES
# ═══════════════════════════════════════════════════════════════════════

async def shortmass_loop(bot, chat_id, text):
    i = 0
    while True:
        try:
            emoji = NC_EMOJI[i % len(NC_EMOJI)]
            message = SHORT_MASS.format(text=text, emoji=emoji)
            await bot.send_message(chat_id, message)
            i += 1
            await asyncio.sleep(GLOBAL_DELAY)
        except asyncio.CancelledError:
            break
        except RetryAfter as e:
            await asyncio.sleep(e.retry_after)
        except Exception:
            await asyncio.sleep(1)

@sudo_only
async def shortmass(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("❌ Usage: /shortmass <text>")
    text = " ".join(context.args)
    chat_id = update.message.chat_id
    if chat_id in mass_tasks:
        for task in mass_tasks[chat_id]:
            task.cancel()
    tasks = [asyncio.create_task(shortmass_loop(b, chat_id, text)) for b in bots]
    mass_tasks[chat_id] = tasks
    await update.message.reply_text(f"✅ Short Mass Start\n\n📝 Text: {text}")

async def longmass_loop(bot, chat_id, text):
    i = 0
    while True:
        try:
            emoji = NC_EMOJI[i % len(NC_EMOJI)]
            message = LONG_MASS.format(text=text, emoji=emoji)
            await bot.send_message(chat_id, message)
            i += 1
            await asyncio.sleep(GLOBAL_DELAY)
        except asyncio.CancelledError:
            break
        except RetryAfter as e:
            await asyncio.sleep(e.retry_after)
        except Exception:
            await asyncio.sleep(1)

@sudo_only
async def longmass(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("❌ Usage: /longmass <text>")
    text = " ".join(context.args)
    chat_id = update.message.chat_id
    if chat_id in mass_tasks:
        for task in mass_tasks[chat_id]:
            task.cancel()
    tasks = [asyncio.create_task(longmass_loop(b, chat_id, text)) for b in bots]
    mass_tasks[chat_id] = tasks
    await update.message.reply_text(f"✅ Long Mass Start \n\n📝 Text: {text}")

async def timemass_loop(bot, chat_id, text):
    i = 0
    while True:
        try:
            emoji = TNC_EMOJI[i % len(TNC_EMOJI)]

            # Live India Time
            current_time = datetime.now(INDIA_TZ).strftime("%I:%M:%S %p")

            message = TIME_MASS_TEMPLATE.format(
                text=text,
                emoji=emoji,
                time=current_time
            )

            await bot.send_message(chat_id, message)

            i += 1
            await asyncio.sleep(GLOBAL_DELAY)

        except asyncio.CancelledError:
            break
        except RetryAfter as e:
            await asyncio.sleep(e.retry_after)
        except Exception:
            await asyncio.sleep(1)

@sudo_only
async def timemass(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("❌ Usage: /timemass <text>")
    text = " ".join(context.args)
    chat_id = update.message.chat_id
    if chat_id in mass_tasks:
        for task in mass_tasks[chat_id]:
            task.cancel()
    tasks = [asyncio.create_task(timemass_loop(b, chat_id, text)) for b in bots]
    mass_tasks[chat_id] = tasks
    await update.message.reply_text(f"✅ Time Mass start \n\n📝 Text: {text}")

@sudo_only
async def pausemass(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if chat_id in mass_tasks:
        for task in mass_tasks[chat_id]:
            task.cancel()
        del mass_tasks[chat_id]
        await update.message.reply_text("🛑 All mass paused in this group")
    else:
        await update.message.reply_text("ℹ️ No mass running in this group")

# ═══════════════════════════════════════════════════════════════════════
# PFP CHANGER SYSTEM
# ═══════════════════════════════════════════════════════════════════════

@sudo_only
async def savepfp(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message.reply_to_message or not update.message.reply_to_message.photo:
        return await update.message.reply_text("❌ Reply to a photo with /savepfp!")
    chat_id = update.message.chat_id
    photo = update.message.reply_to_message.photo[-1]
    file = await photo.get_file()
    photo_bytes = await file.download_as_bytearray()
    chat_pfps[chat_id] = bytes(photo_bytes)
    await update.message.reply_text("✅ Photo saved!")

async def pfp_loop(bot, chat_id, photo_bytes):
    while True:
        try:
            await bot.set_chat_photo(chat_id, photo=io.BytesIO(photo_bytes))
            await asyncio.sleep(GLOBAL_DELAY)
        except asyncio.CancelledError:
            break
        except RetryAfter as e:
            await asyncio.sleep(e.retry_after)
        except Exception:
            await asyncio.sleep(1)

@sudo_only
async def pfp(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if chat_id not in chat_pfps:
        return await update.message.reply_text("❌ Use /savepfp first!")
    if chat_id in pfp_tasks:
        for task in pfp_tasks[chat_id]:
            task.cancel()
    photo_bytes = chat_pfps[chat_id]
    tasks = [asyncio.create_task(pfp_loop(b, chat_id, photo_bytes)) for b in bots]
    pfp_tasks[chat_id] = tasks
    await update.message.reply_text("✅ PFP changer started")

@sudo_only
async def pausepfp(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    if chat_id in pfp_tasks:
        for task in pfp_tasks[chat_id]:
            task.cancel()
        del pfp_tasks[chat_id]
        await update.message.reply_text("🛑 PFP changer paused")
    else:
        await update.message.reply_text("ℹ️ No PFP changer running")

# ═══════════════════════════════════════════════════════════════════════
# DELAY & SPEED CONTROL
# ═══════════════════════════════════════════════════════════════════════

@sudo_only
async def delay(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global GLOBAL_DELAY
    if not context.args:
        return await update.message.reply_text(f"⏱ Current Delay: {GLOBAL_DELAY}s\nUsage: /delay <seconds>")
    try:
        val = float(context.args[0])
        if val < 0:
            return await update.message.reply_text("❌ Delay cannot be negative!")
        GLOBAL_DELAY = val
        await update.message.reply_text(f"✅ Delay set to {GLOBAL_DELAY}s for ALL bots!")
    except ValueError:
        await update.message.reply_text("❌ Invalid number! Example: /delay 0.5")

# ═══════════════════════════════════════════════════════════════════════
# SUDO MANAGEMENT
# ═══════════════════════════════════════════════════════════════════════

@owner_only
async def addsudo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.reply_to_message:
        uid = update.message.reply_to_message.from_user.id
        name = update.message.reply_to_message.from_user.first_name
    elif context.args:
        try:
            uid = int(context.args[0])
            name = str(uid)
        except ValueError:
            return await update.message.reply_text("❌ Invalid user ID!")
    else:
        return await update.message.reply_text("❌ Reply to a user or give user ID!")
    SUDO_USERS.add(uid)
    save_sudo()
    await update.message.reply_text(f"✅ Added {name} ({uid}) to sudo users!")

@owner_only
async def delsudo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.reply_to_message:
        uid = update.message.reply_to_message.from_user.id
    elif context.args:
        try:
            uid = int(context.args[0])
        except ValueError:
            return await update.message.reply_text("❌ Invalid user ID!")
    else:
        return await update.message.reply_text("❌ Reply to a user or give user ID!")
    SUDO_USERS.discard(uid)
    save_sudo()
    await update.message.reply_text(f"✅ Removed {uid} from sudo users!")

@sudo_only
async def sudolist(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not SUDO_USERS:
        return await update.message.reply_text("📋 No sudo users added yet.")
    text = "📋 **SUDO USERS:**\n" + "\n".join(f"• `{uid}`" for uid in SUDO_USERS)
    await update.message.reply_text(text, parse_mode="Markdown")

@sudo_only
async def stopall(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    stopped = []
    if chat_id in nc_tasks:
        for t in nc_tasks[chat_id]:
            t.cancel()
        del nc_tasks[chat_id]
        stopped.append("NC")
    if chat_id in mass_tasks:
        for t in mass_tasks[chat_id]:
            t.cancel()
        del mass_tasks[chat_id]
        stopped.append("Mass")
    if chat_id in replyr_tasks:
        for t in replyr_tasks[chat_id]:
            t.cancel()
        del replyr_tasks[chat_id]
        stopped.append("Reply")
    if chat_id in pfp_tasks:
        for t in pfp_tasks[chat_id]:
            t.cancel()
        del pfp_tasks[chat_id]
        stopped.append("PFP")
    if stopped:
        await update.message.reply_text(f"🛑 Stopped: {', '.join(stopped)}")
    else:
        await update.message.reply_text("ℹ️ Nothing running in this group")

# ═══════════════════════════════════════════════════════════════════════
# HELP & STATUS MENU
# ═══════════════════════════════════════════════════════════════════════

@sudo_only
async def nullx_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    nc_active = "✅" if chat_id in nc_tasks else "❌"
    mass_active = "✅" if chat_id in mass_tasks else "❌"
    reply_active = "✅" if chat_id in replyr_tasks else "❌"
    pfp_active = "✅" if chat_id in pfp_tasks else "❌"
    menu = f"""
╔═━──────༺༻──────━═╗
      {MENU_TITAL}
╚═━──────༺༻──────━═╝

🤖 <b>ACTIVE BOTS:</b> <code>{len(bots)}/{len(TOKENS)}</code>
⏱ <b>DELAY:</b> <code>{GLOBAL_DELAY}s</code>
⚡ <b>STATUS:</b> NC {nc_active} | Mass {mass_active} | Reply {reply_active} | PFP {pfp_active}

┏━━━ <b>NAME CHANGERS</b> ━━━┓
┣ /nc &lt;text&gt; - Emoji NC
┣ /sxnc1 &lt;text&gt; - Small NC 1
┣ /lxnc1 &lt;text&gt; - Long NC 1
┣ /effectnc1 &lt;text&gt; - Effect NC 1
┣ /effectnc2 &lt;text&gt; - Effect NC 2
┣ /lordnc &lt;text&gt; - Lord NC
┣ /tnc &lt;text&gt; - Live Time NC
┣ /sfnc &lt;text&gt; - Super Fast NC 1
┣ /sfnc2 &lt;text&gt; - Super Fast NC 2
┣ /sfnc3 &lt;text&gt; - Super Fast NC 3
┗ /pausenc - Stop NC

┏━━━ <b>MASS TEXT</b> ━━━┓
┣ /shortmass &lt;text&gt; - Short Mass
┣ /longmass &lt;text&gt; - Long Mass
┣ /timemass &lt;text&gt; - Time Mass
┗ /pausemass - Stop Mass

┏━━━ <b>AUTO REPLY</b> ━━━┓
┣ /indreply (reply) - Indian Reply
┣ /engreply (reply) - English Reply
┣ /reply &lt;text&gt; (reply) - Custom Reply
┗ /pausereply - Stop Reply

┏━━━ <b>PFP &amp; MEDIA</b> ━━━┓
┣ /savepfp (reply photo) - Save PFP
┣ /pfp - Start PFP Loop
┣ /pausepfp - Stop PFP Loop
┣ /setmenu (reply media) - Set Menu Media
┗ /resetmenu - Remove Menu Media

┏━━━ <b>CONTROLS &amp; SUDO</b> ━━━┓
┣ /delay &lt;sec&gt; - Set Global Delay
┣ /stopall - Stop Everything in Chat
┣ /ping - Check Latency
┣ /uptime - Check Bot Uptime
┣ /addsudo (reply/id) - Add Sudo
┣ /delsudo (reply/id) - Remove Sudo
┗ /sudolist - View Sudo Users
"""
    await send_with_media_or_text(update.message, context.bot, menu, parse_mode="HTML")

@sudo_only
async def start_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await nullx_cmd(update, context)

# ═══════════════════════════════════════════════════════════════════════
# MAIN RUNNER
# ═══════════════════════════════════════════════════════════════════════

async def start_bot(token, idx):
    try:
        app = Application.builder().token(token).build()
        app.add_handler(CommandHandler(["start", "help"], start_cmd))
        app.add_handler(CommandHandler(["nullx", "menu"], nullx_cmd))
        app.add_handler(CommandHandler("ping", ping))
        app.add_handler(CommandHandler("uptime", uptime))
        app.add_handler(CommandHandler("setmenu", setmenu))
        app.add_handler(CommandHandler("resetmenu", resetmenu))

        app.add_handler(CommandHandler("nc", nc))
        app.add_handler(CommandHandler("sxnc1", sxnc1))
        app.add_handler(CommandHandler("lxnc1", lxnc1))
        app.add_handler(CommandHandler("effectnc1", effectnc1))
        app.add_handler(CommandHandler("effectnc2", effectnc2))
        app.add_handler(CommandHandler("lordnc", lordnc))
        app.add_handler(CommandHandler("tnc", tnc))
        app.add_handler(CommandHandler("sfnc", sfnc))
        app.add_handler(CommandHandler("sfnc2", sfnc2))
        app.add_handler(CommandHandler("sfnc3", sfnc3))
        app.add_handler(CommandHandler("pausenc", pausenc))

        app.add_handler(CommandHandler("shortmass", shortmass))
        app.add_handler(CommandHandler("longmass", longmass))
        app.add_handler(CommandHandler("timemass", timemass))
        app.add_handler(CommandHandler("pausemass", pausemass))

        app.add_handler(CommandHandler("indreply", indreply))
        app.add_handler(CommandHandler("engreply", engreply))
        app.add_handler(CommandHandler("reply", reply))
        app.add_handler(CommandHandler("pausereply", pausereply))

        app.add_handler(CommandHandler("savepfp", savepfp))
        app.add_handler(CommandHandler("pfp", pfp))
        app.add_handler(CommandHandler("pausepfp", pausepfp))

        app.add_handler(CommandHandler("delay", delay))
        app.add_handler(CommandHandler("stopall", stopall))
        app.add_handler(CommandHandler("addsudo", addsudo))
        app.add_handler(CommandHandler("delsudo", delsudo))
        app.add_handler(CommandHandler("sudolist", sudolist))

        await app.initialize()
        await app.start()
        await app.updater.start_polling(drop_pending_updates=True)

        bots.append(app.bot)
        apps.append(app)
        BOT_STATUS[idx] = f"@{app.bot.username}"
        print(f"✅ Bot {idx} started: @{app.bot.username}")
    except Exception as e:
        BOT_STATUS[idx] = f"Failed: {e}"
        print(f"❌ Bot {idx} failed: {e}")

async def main():
    print("🚀 Starting Multi-Bot System...")
    tasks = [start_bot(token, i + 1) for i, token in enumerate(TOKENS) if token.strip()]
    await asyncio.gather(*tasks)
    print(f"🔥 Total Active Bots: {len(bots)}/{len(TOKENS)}")
    await asyncio.Event().wait()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("🛑 Stopped.")
