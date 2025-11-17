from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command

help_router = Router

@help_router.message(Command('help'))
async def help_cmd(msg:Message):
    data = """
levelUp faollari tomonidan tuzilgan Ustoz-Shogird kanali. 

Bu yerda Programmalash bo`yicha
  #Ustoz,  
  #Shogird,
  #oquvKursi,
  #Sherik,  
  #Xodim va 
  #IshJoyi 
 topishingiz mumkin. 

E'lon berish: @UstozShogirdBot

Admin @anvar_python

"""
    await msg.answer(data)