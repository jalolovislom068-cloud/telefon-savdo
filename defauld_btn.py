from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.filters import StateFilter

defauld_btn_router = Router()

class OrderStates(StatesGroup):
    selected_product = State()
    selected_memory = State()
    waiting_for_name = State()
    waiting_for_phone = State()
    waiting_for_address = State()
    waiting_for_confirmation = State()

order_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="buyurtma berish")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)

menu = ReplyKeyboardMarkup(
    keyboard=[
      [KeyboardButton(text="telefonlar", style="danger")], 
      [KeyboardButton(text="noutbooklar", style="success")],
      [KeyboardButton(text="bog'lanish", style="primary")]
    ],
    resize_keyboard=True
)

telefonlar = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Samsung"), KeyboardButton(text="Iphone")],
        [KeyboardButton(text="redmi"), KeyboardButton(text="honor")],
        [KeyboardButton(text="ortga")]
    ], 
    resize_keyboard=True
)

samsung = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="samsung s25 ultra 512/12, 256/8, 128/6gb"), KeyboardButton(text="samsung s24 ultra 512/12, 256/8, 128/6gb")],
        [KeyboardButton(text="samsung s23 ultra 512/12, 256/8, 128/6gb"), KeyboardButton(text="samsung s22 ultra 256/8, 128/6gb")],
        [KeyboardButton(text="samsung a55 5g 256/8, 128/6gb"), KeyboardButton(text="smasung a25 5g 256/8, 128/6gb")],
        [KeyboardButton(text="samsung a17 5g 256/8, 128/6gb"), KeyboardButton(text="samsung a16 128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
s_x = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="512/12gb"), KeyboardButton(text="256/8gb"), KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
s_x2 = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="512/12gb"), KeyboardButton(text="256/8gb"), KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
s_x3 = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="512/12gb"), KeyboardButton(text="256/8gb"), KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
s_x4 = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="256/8gb"), KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
s_x5 = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="256/8gb"), KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
s_x6 = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="256/8gb"), KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
s_x7 = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="256/8gb"), KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
s_x8 = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)

iphone = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="iphone 17 pro max 1024/16 512/12, 256/8gb"), KeyboardButton(text="iphone 17 pro 1024/16 512/12, 256/8gb")],
        [KeyboardButton(text="iphone 16 pro max 1024/16 512/12, 256/8gb"), KeyboardButton(text="iphone 16 pro 1024/16 512/12, 256/8gb")],
        [KeyboardButton(text="iphone 15 pro max 1024/16 512/12, 256/8gb"), KeyboardButton(text="iphone 15 pro 1024/16 512/12, 256/8gb")],
        [KeyboardButton(text="iphone 14 pro max 512/12, 256/8, 128/6gb"), KeyboardButton(text="iphone 14 pro 512/12, 256/8, 128/6gb")],
        [KeyboardButton(text="iphone 13 pro max 512/10, 256/8, 128/6gb"), KeyboardButton(text="iphone 13 pro 512/10, 256/8, 128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
i_x = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="1024/16gb"), KeyboardButton(text="512/12gb"), KeyboardButton(text="256/8gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
i_x2 = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="1024/16gb"), KeyboardButton(text="512/12gb"), KeyboardButton(text="256/8gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
i_x3 = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="1024/16gb"), KeyboardButton(text="512/12gb"), KeyboardButton(text="256/8gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
i_x4 = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="1024/16gb"), KeyboardButton(text="512/12gb"), KeyboardButton(text="256/8gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
i_x5 = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="1024/16gb"), KeyboardButton(text="512/12gb"), KeyboardButton(text="256/8gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
i_x6 = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="1024/16gb"), KeyboardButton(text="512/12gb"), KeyboardButton(text="256/8gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
i_x7 = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="512/12gb"), KeyboardButton(text="256/8gb"), KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
i_x8 = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="512/12gb"), KeyboardButton(text="256/8gb"), KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
i_x9 = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="512/10gb"), KeyboardButton(text="256/8gb"), KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
i_x10 = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="512/10gb"), KeyboardButton(text="256/8gb"), KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)



redmi = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="xiomi 17 pro 512/10, 256/8, 128/6gb"), KeyboardButton(text="xiomi 15 ultra 512/10, 256/8, 128/6gb")],
        [KeyboardButton(text="xiomi 14 ultra 512/10, 256/8, 128/6gb"), KeyboardButton(text="redmi 15 note pro 512/10, 256/8, 128/6gb")],
        [KeyboardButton(text="redmi 14 note pro 256/8, 128/6gb"), KeyboardButton(text="redmi 13 note pro 256/8, 128/6gb")],
        [KeyboardButton(text="redmi 12 note pro 256/8, 128/6gb"), KeyboardButton(text="redmi 11 note pro 256/8, 128/6gb")],
        [KeyboardButton(text="redmi 10 note pro 128/6, 64/4gb"), KeyboardButton(text="redmi 8 note 64/6, 32/4gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
r1_x = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="512/10gb"), KeyboardButton(text="256/8gb"), KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
r2_x = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="512/10gb"), KeyboardButton(text="256/8gb"), KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
r3_x = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="512/10gb"), KeyboardButton(text="256/8gb"), KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
r4_x = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="512/10gb"), KeyboardButton(text="256/8gb"), KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
r5_x = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="256/8gb"), KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
r6_x = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="256/8gb"), KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
r7_x = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="256/8gb"), KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
r8_x = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="256/8gb"), KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
r9_x = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="128/6gb"), KeyboardButton(text="64/4gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
r10_x = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="64/6gb"), KeyboardButton(text="32/4gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)

honor = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="honor x 9d 512/12, 256/8, 128/6gb"), KeyboardButton(text="honor x 8d 512/12, 256/8, 128/6gb")],
        [KeyboardButton(text="honor x 7d 256/8, 128/6gb"), KeyboardButton(text="honor x 6d 256/8, 128/6gb")],
        [KeyboardButton(text="honor x 9 lite 128/6, 64/4gb"), KeyboardButton(text="honor x 8 lite 128/6, 64/4gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
bir_x = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="512/12gb"), KeyboardButton(text="256/8gb"), KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
ikki_x = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="512/10gb"), KeyboardButton(text="256/8gb"), KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
uch_x = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="256/8gb"), KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
turt_x = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="256/8gb"), KeyboardButton(text="128/6gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
besh_x = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="128/6gb"), KeyboardButton(text="64/4gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)
olti_x = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="128/6gb"), KeyboardButton(text="64/4gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)

noutbooklar = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="lenovo loq 1tb/18gb, 512/12gb"), KeyboardButton(text="asus 1tb/16gb, 512/12gb")],
        [KeyboardButton(text="acer 1tb/16gb, 512/12gb"), KeyboardButton(text="hp 1tb/16gb, 512/12gb")],
        [KeyboardButton(text="macbook air 1tb/16gb, 512/12gb"), KeyboardButton(text="macbook air 4tb/18gb, 2tb/18gb")],
        [KeyboardButton(text="ortga")]
    ], 
    resize_keyboard=True
)

n_l_x = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="1tb/18gb"), KeyboardButton(text="512/12gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)

n_a_x = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="1tb/16gb"), KeyboardButton(text="512/12gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)

n_ac_x = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="1tb/16gb"), KeyboardButton(text="512/12gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)

m_a_x = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="1tb/16gb"), KeyboardButton(text="512/12gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)

m_a_x2 = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="4tb/18gb"), KeyboardButton(text="2tb/18gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)

n_h_x = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="1tb/16gb"), KeyboardButton(text="512/12gb")],
        [KeyboardButton(text="ortga")]
    ],
    resize_keyboard=True
)

boglanish = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="telegram orqali", style="success"), KeyboardButton(text="telefon raqam orqali", style="primary")],
        [KeyboardButton(text="ortga", style="danger")]
    ],
    resize_keyboard=True
)

buyurtma_berish = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="buyurtma berish", style="success")],
        [KeyboardButton(text="ortga", style="danger")]
    ]
)

@defauld_btn_router.message(F.text == "telefonlar")
async def tel_cmd(msg: Message):
    await msg.reply("siz telefonlar bulimiga utdingiz \n qaysi kompaniya yoqsa ushani ustiga bosing", reply_markup=telefonlar)

@defauld_btn_router.message(F.text == "Samsung")
async def Samsung_cmd(msg: Message):
    await msg.reply("siz samsung telefonlari bulimiga utdingiz \n qaysi telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=samsung)

@defauld_btn_router.message(F.text == "ortga")
async def ortga_cmd(msg: Message):
    await msg.reply("siz asosiy bulimga qaytdingiz", reply_markup=menu)

@defauld_btn_router.message(F.text == "Iphone")
async def iphone_cmd(msg: Message):
    await msg.reply("siz iphone telefonlari bulimiga utdingiz \n qaysi telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=iphone)

@defauld_btn_router.message(F.text == "redmi")
async def redmi_cmd(msg: Message):
    await msg.reply("siz redmi telefonlari bulimiga utdingiz \n qaysi telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=redmi)

@defauld_btn_router.message(F.text == "honor")
async def honor_cmd(msg: Message):
    await msg.reply("siz honor telefonlari bulimiga utdingiz \n qaysi telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=honor)

@defauld_btn_router.message(F.text == "noutbooklar")
async def honor_cmd(msg: Message):
    await msg.reply("siz noutbooklar bulimiga utdingiz \n qaysi noutbook yoqgan bo'lsa ushani ustiga bosing", reply_markup=noutbooklar)

@defauld_btn_router.message(F.text == "lenovo loq 1tb/18gb, 512/12gb")
async def lenovo_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Lenovo Loq")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali noutbook yoqgan bo'lsa ushani ustiga bosing", reply_markup=n_l_x)

@defauld_btn_router.message(F.text == "asus 1tb/16gb, 512/12gb")
async def asus_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Asus")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali noutbook yoqgan bo'lsa ushani ustiga bosing", reply_markup=n_a_x)

@defauld_btn_router.message(F.text == "acer 1tb/16gb, 512/12gb")
async def acer_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Acer")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali noutbook yoqgan bo'lsa ushani ustiga bosing", reply_markup=n_ac_x)

@defauld_btn_router.message(F.text == "hp 1tb/16gb, 512/12gb")
async def hp_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="HP")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali noutbook yoqgan bo'lsa ushani ustiga bosing", reply_markup=n_h_x)

@defauld_btn_router.message(F.text == "macbook air 1tb/16gb, 512/12gb")
async def macbook_air_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="MacBook Air")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali noutbook yoqgan bo'lsa ushani ustiga bosing", reply_markup=m_a_x)

@defauld_btn_router.message(F.text == "macbook air 4tb/18gb, 2tb/18gb")
async def macbook_air2_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="MacBook Air 4TB")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali noutbook yoqgan bo'lsa ushani ustiga bosing", reply_markup=m_a_x2)

@defauld_btn_router.message(F.text == "honor x 9d 512/12, 256/8, 128/6gb")
async def honor_x_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Honor X 9D")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=bir_x)
  
@defauld_btn_router.message(F.text == "honor x 8d 512/12, 256/8, 128/6gb")
async def honor_x2_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Honor X 8D")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=ikki_x)

@defauld_btn_router.message(F.text == "honor x 7d 256/8, 128/6gb")
async def honor_x3_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Honor X 7D")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=uch_x)

@defauld_btn_router.message(F.text == "honor x 6d 256/8, 128/6gb")
async def honor_x4_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Honor X 6D")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=turt_x)

@defauld_btn_router.message(F.text == "honor x 9 lite 128/6, 64/4gb")
async def honor_x5_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Honor X 9 Lite")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=besh_x)

@defauld_btn_router.message(F.text == "honor x 8 lite 128/6, 64/4gb")
async def honor_x6_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Honor X 8 Lite")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=olti_x)

@defauld_btn_router.message(F.text == "xiomi 17 pro 512/10, 256/8, 128/6gb")
async def xiomi_17_pro_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Xiaomi 17 Pro")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=r1_x)

@defauld_btn_router.message(F.text == "xiomi 15 ultra 512/10, 256/8, 128/6gb")
async def xiomi_15ultra_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Xiaomi 15 Ultra")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=r2_x)

@defauld_btn_router.message(F.text == "xiomi 14 ultra 512/10, 256/8, 128/6gb")
async def xiomi_14ultra_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Xiaomi 14 Ultra")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=r3_x)

@defauld_btn_router.message(F.text == "redmi 15 note pro 512/10, 256/8, 128/6gb")
async def redmi_15_note_pro_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Redmi 15 Note Pro")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=r4_x)

@defauld_btn_router.message(F.text == "redmi 14 note pro 256/8, 128/6gb")
async def redmi_14_note_pro_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Redmi 14 Note Pro")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=r5_x)

@defauld_btn_router.message(F.text == "redmi 13 note pro 256/8, 128/6gb")
async def redmi_13_note_pro_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Redmi 13 Note Pro")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=r6_x)

@defauld_btn_router.message(F.text == "redmi 12 note pro 256/8, 128/6gb")
async def redmi_12_note_pro_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Redmi 12 Note Pro")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=r7_x)

@defauld_btn_router.message(F.text == "redmi 11 note pro 256/8, 128/6gb")
async def redmi_11_note_pro_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Redmi 11 Note Pro")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=r8_x)

@defauld_btn_router.message(F.text == "redmi 10 note pro 128/6, 64/4gb")
async def redmi_10_note_pro_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Redmi 10 Note Pro")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=r9_x)

@defauld_btn_router.message(F.text == "redmi 8 note 64/6, 32/4gb")
async def redmi_8_note_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Redmi 8 Note")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=r10_x)

@defauld_btn_router.message(F.text == "iphone 17 pro max 1024/16 512/12, 256/8gb")
async def iphone_17_pro_max_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="iPhone 17 Pro Max")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=i_x)

@defauld_btn_router.message(F.text == "iphone 17 pro 1024/16 512/12, 256/8gb")
async def iphone_17_pro_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="iPhone 17 Pro")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=i_x2)

@defauld_btn_router.message(F.text == "iphone 16 pro max 1024/16 512/12, 256/8gb")
async def iphone_16_pro_max_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="iPhone 16 Pro Max")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=i_x3)

@defauld_btn_router.message(F.text == "iphone 16 pro 1024/16 512/12, 256/8gb")
async def iphone_16_pro_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="iPhone 16 Pro")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=i_x4)

@defauld_btn_router.message(F.text == "iphone 15 pro max 1024/16 512/12, 256/8gb")
async def iphone_15_pro_max_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="iPhone 15 Pro Max")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=i_x5)

@defauld_btn_router.message(F.text == "iphone 15 pro 1024/16 512/12, 256/8gb")
async def iphone_15_pro_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="iPhone 15 Pro")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=i_x6)

@defauld_btn_router.message(F.text == "iphone 14 pro max 512/12, 256/8, 128/6gb")
async def iphone_14_pro_max_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="iPhone 14 Pro Max")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=i_x7)

@defauld_btn_router.message(F.text == "iphone 14 pro 512/12, 256/8, 128/6gb")
async def iphone_14_pro_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="iPhone 14 Pro")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=i_x8)

@defauld_btn_router.message(F.text == "iphone 13 pro max 512/10, 256/8, 128/6gb")
async def iphone_13_pro_max_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="iPhone 13 Pro Max")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=i_x9)

@defauld_btn_router.message(F.text == "iphone 13 pro 512/10, 256/8, 128/6gb")
async def iphone_13_pro_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="iPhone 13 Pro")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=i_x10)

@defauld_btn_router.message(F.text == "samsung s25 ultra 512/12, 256/8, 128/6gb")
async def samsung_s25_ultra_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Samsung S25 Ultra")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=s_x)

@defauld_btn_router.message(F.text == "samsung s24 ultra 512/12, 256/8, 128/6gb")
async def samsung_s24_ultra_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Samsung S24 Ultra")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=s_x2)

@defauld_btn_router.message(F.text == "samsung s23 ultra 512/12, 256/8, 128/6gb")
async def samsung_s23_ultra_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Samsung S23 Ultra")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=s_x3)

@defauld_btn_router.message(F.text == "samsung s22 ultra 256/8, 128/6gb")
async def samsung_s22_ultra_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Samsung S22 Ultra")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=s_x4)

@defauld_btn_router.message(F.text == "samsung a55 5g 256/8, 128/6gb")
async def samsung_a55_5g_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Samsung A55 5G")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=s_x5)

@defauld_btn_router.message(F.text == "smasung a25 5g 256/8, 128/6gb")
async def samsung_a25_5g_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Samsung A25 5G")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=s_x6)

@defauld_btn_router.message(F.text == "samsung a17 5g 256/8, 128/6gb")
async def samsung_a17_5g_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Samsung A17 5G")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=s_x7)

@defauld_btn_router.message(F.text == "samsung a16 128/6gb")
async def samsung_a16_cmd(msg: Message, state: FSMContext):
    await state.update_data(product="Samsung A16")
    await state.set_state(OrderStates.selected_product)
    await msg.reply("siz xotirani tanlash bulimiga utdingiz \n qaysi xotirali telefon yoqgan bo'lsa ushani ustiga bosing", reply_markup=s_x8)

@defauld_btn_router.message(F.text == "bog'lanish")
async def boglanish_cmd(msg: Message):
    await msg.reply("Bog'lanish bulimiga utdingiz", reply_markup=boglanish)

@defauld_btn_router.message(F.text == "telegram orqali")
async def telegram_boglanish_cmd(msg: Message):
    await msg.reply("telegram orqali bog'lanish uchun @dark_084 ni ustiga bosing \nbu bot adminining telegrami")

@defauld_btn_router.message(F.text == "telefon raqam orqali")
async def telefon_boglanish_cmd(msg: Message):
    await msg.reply("telefon raqam orqali bog'lanish uchun +998 99 333 45-33 raqamiga qo'ng'iroq qiling")

price_map = {
    "Samsung S25 Ultra": {
        "512/12gb": "15 000 000",
        "256/8gb": "14 000 000",
        "128/6gb": "13 000 000",
    },
    "Samsung S24 Ultra": {
        "512/12gb": "14 500 000",
        "256/8gb": "13 500 000",
        "128/6gb": "12 500 000",
    },
    "Samsung S23 Ultra": {
        "512/12gb": "14 000 000",
        "256/8gb": "13 000 000",
        "128/6gb": "12 000 000",
    },
    "Samsung S22 Ultra": {
        "256/8gb": "12 500 000",
        "128/6gb": "11 500 000",
    },
    "Samsung A55 5G": {
        "256/8gb": "8 000 000",
        "128/6gb": "7 500 000",
    },
    "Samsung A25 5G": {
        "256/8gb": "7 000 000",
        "128/6gb": "6 500 000",
    },
    "Samsung A17 5G": {
        "256/8gb": "6 000 000",
        "128/6gb": "5 500 000",
    },
    "Samsung A16": {
        "128/6gb": "5 000 000",
    },
    "iPhone 17 Pro Max": {
        "1024/16gb": "25 000 000",
        "512/12gb": "24 000 000",
        "256/8gb": "23 000 000",
    },
    "iPhone 17 Pro": {
        "1024/16gb": "24 500 000",
        "512/12gb": "23 500 000",
        "256/8gb": "22 500 000",
    },
    "iPhone 16 Pro Max": {
        "1024/16gb": "24 000 000",
        "512/12gb": "23 000 000",
        "256/8gb": "22 000 000",
    },
    "iPhone 16 Pro": {
        "1024/16gb": "23 500 000",
        "512/12gb": "22 500 000",
        "256/8gb": "21 500 000",
    },
    "iPhone 15 Pro Max": {
        "1024/16gb": "23 000 000",
        "512/12gb": "22 000 000",
        "256/8gb": "21 000 000",
    },
    "iPhone 15 Pro": {
        "1024/16gb": "22 500 000",
        "512/12gb": "21 500 000",
        "256/8gb": "20 500 000",
    },
    "iPhone 14 Pro Max": {
        "512/12gb": "21 000 000",
        "256/8gb": "20 000 000",
        "128/6gb": "19 000 000",
    },
    "iPhone 14 Pro": {
        "512/12gb": "20 500 000",
        "256/8gb": "19 500 000",
        "128/6gb": "18 500 000",
    },
    "iPhone 13 Pro Max": {
        "512/10gb": "19 000 000",
        "256/8gb": "18 000 000",
        "128/6gb": "17 000 000",
    },
    "iPhone 13 Pro": {
        "512/10gb": "18 500 000",
        "256/8gb": "17 500 000",
        "128/6gb": "16 500 000",
    },
    "Xiaomi 17 Pro": {
        "512/10gb": "12 000 000",
        "256/8gb": "11 500 000",
        "128/6gb": "11 000 000",
    },
    "Xiaomi 15 Ultra": {
        "512/10gb": "11 500 000",
        "256/8gb": "11 000 000",
        "128/6gb": "10 500 000",
    },
    "Xiaomi 14 Ultra": {
        "512/10gb": "11 000 000",
        "256/8gb": "10 500 000",
        "128/6gb": "10 000 000",
    },
    "Redmi 15 Note Pro": {
        "512/10gb": "9 000 000",
        "256/8gb": "8 500 000",
        "128/6gb": "8 000 000",
    },
    "Redmi 14 Note Pro": {
        "256/8gb": "8 000 000",
        "128/6gb": "7 500 000",
    },
    "Redmi 13 Note Pro": {
        "256/8gb": "7 500 000",
        "128/6gb": "7 000 000",
    },
    "Redmi 12 Note Pro": {
        "256/8gb": "7 000 000",
        "128/6gb": "6 500 000",
    },
    "Redmi 11 Note Pro": {
        "256/8gb": "6 500 000",
        "128/6gb": "6 000 000",
    },
    "Redmi 10 Note Pro": {
        "128/6gb": "5 500 000",
        "64/4gb": "5 000 000",
    },
    "Redmi 8 Note": {
        "64/6gb": "4 500 000",
        "32/4gb": "4 000 000",
    },
    "Honor X 9D": {
        "512/12gb": "10 000 000",
        "256/8gb": "9 500 000",
        "128/6gb": "9 000 000",
    },
    "Honor X 8D": {
        "512/12gb": "9 500 000",
        "256/8gb": "9 000 000",
        "128/6gb": "8 500 000",
    },
    "Honor X 7D": {
        "256/8gb": "8 500 000",
        "128/6gb": "8 000 000",
    },
    "Honor X 6D": {
        "256/8gb": "8 000 000",
        "128/6gb": "7 500 000",
    },
    "Honor X 9 Lite": {
        "128/6gb": "6 500 000",
        "64/4gb": "6 000 000",
    },
    "Honor X 8 Lite": {
        "128/6gb": "6 000 000",
        "64/4gb": "5 500 000",
    },
    "Lenovo Loq": {
        "1tb/16gb": "18 000 000",
        "512/12gb": "17 000 000",
    },
    "Asus": {
        "1tb/16gb": "20 000 000",
        "512/12gb": "19 000 000",
    },
    "Acer": {
        "1tb/16gb": "19 000 000",
        "512/12gb": "18 000 000",
    },
    "HP": {
        "1tb/16gb": "19 500 000",
        "512/12gb": "18 500 000",
    },
    "MacBook Air": {
        "1tb/16gb": "25 000 000",
        "512/12gb": "24 000 000",
    },
    "MacBook Air 4TB": {
        "4tb/18gb": "30 000 000",
        "2tb/18gb": "28 000 000",
    },
}

@defauld_btn_router.message(StateFilter(OrderStates.selected_product), F.text.regexp(r'[0-9]+(?:tb|gb)?/[0-9]+gb'))
async def memory_selected(msg: Message, state: FSMContext):
    await state.update_data(memory=msg.text)
    await state.set_state(OrderStates.selected_memory)
    data = await state.get_data()
    # lookup price
    price = price_map.get(data.get('product',''), {}).get(msg.text, 'narx mavjud emas')
    await msg.reply(f"{data.get('product','Noma\'lum')} {msg.text} tanlandi.\nNarx: {price} so'm.\nBuyurtma berish uchun tugmani bosing yoki ortga qayting.", reply_markup=order_keyboard)

@defauld_btn_router.message(StateFilter(OrderStates.selected_memory), F.text == "buyurtma berish")
async def buyurtma_cmd(msg: Message, state: FSMContext):
    await msg.reply("Buyurtma berish uchun sizdan ma'lumotlar kerak. Ismingizni kiriting:")
    await state.set_state(OrderStates.waiting_for_name)

@defauld_btn_router.message(StateFilter(OrderStates.waiting_for_name))
async def process_name(msg: Message, state: FSMContext):
    await state.update_data(name=msg.text)
    await msg.reply("Rahmat. Endi telefon raqamingizni kiriting:")
    await state.set_state(OrderStates.waiting_for_phone)

@defauld_btn_router.message(StateFilter(OrderStates.waiting_for_phone))
async def process_phone(msg: Message, state: FSMContext):
    await state.update_data(phone=msg.text)
    await msg.reply("Rahmat. Endi manzilingizni kiriting:")
    await state.set_state(OrderStates.waiting_for_address)

@defauld_btn_router.message(StateFilter(OrderStates.waiting_for_address))
async def process_address(msg: Message, state: FSMContext):
    await state.update_data(address=msg.text)
    data = await state.get_data()
    text = (
        f"Ma'lumotlaringiz:\nMahsulot: {data.get('product', 'Noma\'lum')} {data.get('memory', '')}\n"
        f"Ism: {data['name']}\nTelefon: {data['phone']}\nManzil: {data['address']}"
    )
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Ha", callback_data="user_confirm_yes"),
         InlineKeyboardButton(text="Yo'q", callback_data="user_confirm_no")]
    ])
    await msg.reply(text, reply_markup=keyboard)
    await state.set_state(OrderStates.waiting_for_confirmation)

@defauld_btn_router.message(StateFilter(OrderStates.selected_memory), F.text == "ortga")
async def back_from_order(msg: Message, state: FSMContext):
    await state.clear()
    await msg.reply("Ortga qaytdingiz. Asosiy menyudan tanlang.", reply_markup=menu)

# user confirmation callback
@defauld_btn_router.callback_query(StateFilter(OrderStates.waiting_for_confirmation), lambda c: c.data.startswith("user_confirm_"))
async def user_confirmation(c: CallbackQuery, state: FSMContext):
    if c.data == "user_confirm_yes":
        data = await state.get_data()
        await c.message.edit_text("Buyurtmangiz adminga yuborildi. Iltimos kuting.")
        admin_kb = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="Tasdiqlaydi ✅", callback_data=f"admin_yes:{c.from_user.id}"),
             InlineKeyboardButton(text="Bekor qiladi ❌", callback_data=f"admin_no:{c.from_user.id}")]
        ])
        username_text = f"@{c.from_user.username}" if c.from_user.username else "username yok"
        await c.bot.send_message(8560459628,
            f"Yangi buyurtma:\nUser ID: {c.from_user.id}\nUsername: {username_text}\nIsm: {data['name']}\nTelefon: {data['phone']}\nManzil: {data['address']}\n"
            f"Mahsulot: {data.get('product','')} {data.get('memory','')}", reply_markup=admin_kb)
        await state.clear()
    else:
        await c.message.edit_text("Buyurtma bekor qilindi.")
        await state.clear()

# admin response callbacks
@defauld_btn_router.callback_query(lambda c: c.data.startswith("admin_yes:"))
async def admin_confirm_yes(c: CallbackQuery):
    user_id = int(c.data.split(":")[1])
    await c.bot.send_message(user_id, "Buyurtmangiz qabul qilindi! 2 kundan keyin qulingizga eltib beriladi.")
    await c.answer("Foydalanuvchiga habar yuborildi.", show_alert=True)

@defauld_btn_router.callback_query(lambda c: c.data.startswith("admin_no:"))
async def admin_confirm_no(c: CallbackQuery):
    user_id = int(c.data.split(":")[1])
    await c.bot.send_message(user_id, "Afsuski, buyurtmangiz bekor qilindi.")
    await c.answer("Foydalanuvchiga habar yuborildi.", show_alert=True)