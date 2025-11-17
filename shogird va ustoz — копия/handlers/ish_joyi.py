from aiogram import Router,F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext


from states.states_file import IshJoyKerakState
from keyboards.default_btn import tekshir_btn

ish_joy_router = Router()

@ish_joy_router.message(F.text == "Ish joyi kerak")
async def start_btn(msg: Message, state:FSMContext):
    data = """
<b> Ish joyi topish uchun ariza berish </b>

Hozir sizga birinecha savollar beriladi.
Har biriga javob bering.
Oxrida agar hammasi to`g`ri bo`lsa, Ha tugmasini bosing va arizangiz Adminga yuboruladi.  """
    await msg.answer(data)
    await msg.answer("Ism familyangizni kiriting")
    await state.set_state(IshJoyKerakState.ism_familiya)


@ish_joy_router.message(IshJoyKerakState.ism_familiya)
async def get_fullname(msg: Message, state: FSMContext):
    await state.update_data(ism_familiya=msg.text)
    data = """
<b>🕑 Yosh: 

Yoshingizni kiriting?
Masalan, 19"""
    await msg.answer(data)
    await state.set_state(IshJoyKerakState.yosh)


@ish_joy_router.message(IshJoyKerakState.yosh)
async def get_yosh(msg:Message,state:FSMContext):
    await state.update_data(yosh=msg.text)
    data = """
<b>📚 Texnologiya:

Talab qilinadigan texnologiyalarni kiriting?
Texnologiya nomlarini vergul bilan ajrating. Masalan, 

Java, C++, C#"""


    await msg.answer(data)
    await staticmethod.set_state(IshJoyKerakState.texnologiya)


@ish_joy_router.message(IshJoyKerakState.texnologiya)
async def get_taxnologiya(msg: Message,state:FSMContext):
    await state.update_data(texnologiya=msg.text)
    data = """
<b>📞 Aloqa: 

Bog`lanish uchun raqamingizni kiriting?
Masalan, +998 90 123 45 67
"""

    await msg.answer(data)
    await state.set_state(IshJoyKerakState.aloqa)



@ish_joy_router.message(IshJoyKerakState.alopa)
async def get_aloqa(msg: Message,state:FSMContext):
    await state.update_data(get_aloqa=msg.text)
    data = """
<b>🌐 Hudud: 

Qaysi hududdansiz?
Viloyat nomi, Toshkent shahar yoki Respublikani kiriting.
"""

    await msg.answer(data)
    await state.set_state(IshJoyKerakState.hudud)



@ish_joy_router.message(IshJoyKerakState.hudud)
async def get_hudud(msg: Message,state:FSMContext):
    await state.update_data(get_hudud=msg.text)
    data = """
<b>u
💰 Narxi:

Tolov qilasizmi yoki Tekinmi?
Kerak bo`lsa, Summani kiriting
"""

    await msg.answer(data)
    await state.set_state(IshJoyKerakState.narx)




@ish_joy_router.message(IshJoyKerakState.narx)
async def get_narx(msg: Message,state:FSMContext):
    await state.update_data(get_narx=msg.text)
    data = """
<b>u
👨🏻‍💻 Kasbi: 

Ishlaysizmi yoki o`qiysizmi?
Masalan, Talaba
"""

    await msg.answer(data)
    await state.set_state(IshJoyKerakState.kasb)




@ish_joy_router.message(IshJoyKerakState.kasb)
async def get_kasb(msg: Message,state:FSMContext):
    await state.update_data(get_kasb=msg.text)
    data = """
<b>u
🕰 Murojaat qilish vaqti: 

Qaysi vaqtda murojaat qilish mumkin?
Masalan, 9:00 - 18:00
"""

    await msg.answer(data)
    await state.set_state(IshJoyKerakState.murojaat_vaqti)




@ish_joy_router.message(IshJoyKerakState.murojaat_vaqti)
async def murojaat_vaqti(msg: Message,state:FSMContext):
    await state.update_data(murojaat_vaqti=msg.text)
    data = """
<b>🔎 Maqsad: 

Maqsadingizni qisqacha yozib bering
"""

    await msg.answer(data)
    await state.set_state(IshJoyKerakState.maqsad)


@ish_joy_router.message(IshJoyKerakState.maqsad)
async def get_maqsad(msg: Message,state:FSMContext):
    await state.update_data(get_maqsad=msg.text)
    data = f"""
<b> Ish joyi kerak: </b>



👨‍💼 Xodim: <b> {info['ism_familiya']} </b>
🕑 Yosh: <b> {info['yosh']} </b>
📚 Texnologiya: <b> {info['texnologiya']} </b>
🇺🇿 Telegram: <b> {msg.from_user.username} </b>
📞 Aloqa: <b> {info['aloqa']} </b>
🌐 Hudud: <b> {info['hudud']} </b>
💰 Narxi: <b> {info['narx']} </b>
👨🏻‍💻 Kasbi: <b> {info['kasb']} </b>
🕰 Murojaat qilish vaqti: <b> {info['murojaat_vaqti']} </b>
🔎 Maqsad: <b> {info['maqsad']} </b>
    """
    await msg.answer(data)
    await msg.answer("Barcha ma'lumotlar to`g`rimi", reply_markup=tekshir_btn)
