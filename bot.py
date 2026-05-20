from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State,StatesGroup
import logging
import asyncio
from aiogram import Bot,Dispatcher,types,F
from aiogram.filters import Command
from buttons import send_contact
from datas import add_to_db,show_users,show_user_ids


class AdminState(StatesGroup):
    reklama = State()

class RegState(StatesGroup):
    name=State()
    phone=State()
    adress=State()
admin_id=8409538613
api = '8618653478:AAF67ZtZQkins9VJ0F_CtYaT99zVQbpciso'
bot = Bot(api)
dp=Dispatcher()


@dp.message(Command('start'))
async def send_Salem(sms:types.Message):
    if admin_id==sms.from_user.id:
        await sms.answer(text='Salem Admin!')
    else:
        await sms.answer(text='Hello')
@dp.message(F.text=='registration')
async def start_reg(sms:types.Message,state:FSMContext):
    await sms.answer(text='Axa,endi bizga ismingizni yozing:')
    await state.set_state(RegState.name)
@dp.message(RegState.name)
async def save_name(sms:types.Message,state:FSMContext):
    await state.update_data(ati=sms.text)
    await sms.answer(text='Endi bizga nomeringizni yozing:',
                     reply_markup=send_contact )
    await state.set_state(RegState.phone)
@dp.message(RegState.phone)
async def save_phone(sms:types.Message,state:FSMContext):
   await state.update_data(nomer=sms.contact.phone_number)
   await sms.answer(text='Endi manzilingizni yonzing')
   await state.set_state(RegState.adress)
@dp.message(RegState.adress)
async def save_all(sms:types.Message,state:FSMContext):
    await state.update_data(adress=sms.text)
    datas= await state.get_data()
    await state.clear()
    await add_to_db(
        id=sms.from_user.id,
        name=datas['ati'],
        phone=datas['nomer'],
        adress=datas['adress']
    )
@dp.message(Command("send"))
async def start_send(sms: types.Message, state: FSMContext):
    if sms.from_user.id != admin_id:
        return

    await sms.answer("Reklama matnini yuboring:")
    await state.set_state(AdminState.reklama)

@dp.message(AdminState.reklama)
async def send_reklama(sms: types.Message, state: FSMContext):
    users = await show_user_ids()   # datas.py dagi funksiya

    success = 0
    failed = 0

    for user in users:
        user_id = int(user[0])   # ('123456789',) -> 123456789

        try:
            await bot.send_message(
                chat_id=user_id,
                text=sms.text
            )
            success += 1
        except:
            failed += 1

    await sms.answer(
        f"✅ Reklama yuborildi!\n\n"
        f"Yuborildi: {success}\n"
        f"Xatolik: {failed}"
    )

    await state.clear()




async def main():
    await dp.start_polling(bot)


if __name__=='__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
