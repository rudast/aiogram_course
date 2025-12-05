from aiogram import Router
from aiogram.filters import Command
from aiogram.filters import CommandStart
from aiogram.types import Message


router = Router()


@router.message(CommandStart())
async def start_cmd(msg: Message):
    await msg.answer('Валлейкумасслам.')


@router.message(Command(commands='help'))
async def help_cmd(msg: Message):
    await msg.answer('Не рамси, пиши /start.')
