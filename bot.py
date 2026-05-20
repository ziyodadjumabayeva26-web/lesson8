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
    await sms.answer(text='Qanday reklamangiz bar, mavzusini jazing:')
    await state.set_state(RegState.name)
@dp.message(RegState.name)
async def save_name(sms:types.Message,state:FSMContext):
    await state.update_data(ati=sms.text)
    await sms.answer(text='Endi reklama tekstin jazing :',
                     reply_markup=send_contact )
    await state.set_state(RegState.phone)
@dp.message(RegState.phone)
async def save_phone(sms:types.Message,state:FSMContext):
   await state.update_data(nomer=sms.contact.phone_number)
   await sms.answer(text='Endi reklama rasmi bolsa yuboring')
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



async def main():
    await dp.start_polling(bot)


if __name__=='__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
