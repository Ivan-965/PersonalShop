from aiogram import Router, F, Bot
from aiogram.types import CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder

from bot_utils.cart_text import generate_cart_text
from keyboards.inline import cart_actions_kb
from database.utils import db_get_product_for_delete, db_increase_product_quantity, db_get_cart_items, \
    db_decrease_product_quantity

router = Router()

@router.callback_query(F.data == "add_item")
async def choose_product_to_add(callback: CallbackQuery):
    """Обработка увеличения количества товара в корзине"""
    cart_products = db_get_product_for_delete(callback.from_user.id)
    builder = InlineKeyboardBuilder()
    for cart_id, name in cart_products:
        builder.button(text= f"➕ {name}", callback_data= f"increase_{cart_id}")
    builder.button(text="🔙 Назад", callback_data=f"back_to_cart_review")
    builder.adjust(1)

    await callback.message.edit_text(text='Выберите товар для увеличения', reply_markup=builder.as_markup())
    await callback.answer()

@router.callback_query(F.data == "remove_item")
async def choose_product_to_remove(callback: CallbackQuery):
    """Обработка уменьшения количества товара в корзине"""
    cart_products = db_get_product_for_delete(callback.from_user.id)
    builder = InlineKeyboardBuilder()
    for cart_id, name in cart_products:
        builder.button(text= f"➖ {name}", callback_data= f"decrease_{cart_id}")
    builder.button(text="🔙 Назад", callback_data=f"back_to_cart_review")
    builder.adjust(1)

    await callback.message.edit_text(text='Выберите товар для уменьшения', reply_markup=builder.as_markup())
    await callback.answer()

@router.callback_query(F.data.startswith('increase_'))
async def increase_quantity(callback: CallbackQuery):
    """увеличение количества товара"""
    cart_id = int(callback.data.split('_')[1])
    db_increase_product_quantity(cart_id)

    user_id = callback.from_user.id
    cart_items = db_get_cart_items(user_id)
    text = generate_cart_text(cart_items)

    builder = InlineKeyboardBuilder()
    builder.button(text="⬅️ Назад", callback_data="back_to_cart_review")
    builder.button(text="➕ увеличить количество", callback_data=f"increase_{cart_id}")
    builder.adjust(1)

    await callback.message.edit_text(text=text, reply_markup=builder.as_markup())
    await callback.answer('количество увеличено')

@router.callback_query(F.data.startswith('decrease_'))
async def decrease_quantity(callback: CallbackQuery, bot: Bot):
    '''уменьшение количества товара'''
    cart_id = int(callback.data.split('_')[1])
    db_decrease_product_quantity(cart_id)

    user_id = callback.from_user.id
    cart_items = db_get_cart_items(user_id)
    if not cart_items:
        try:
            await callback.message.delete()
            await bot.delete_message(chat_id=callback.message.chat.id, message_id=callback.message.message_id-1)
        except Exception as e:
            print(f"не уудалось удалить сообщение [error: {e}]")
        await bot.send_message(
            chat_id=callback.message.chat.id,
            text='корзина пуста, оформите заказ🍉'
        )
    else:
        text = generate_cart_text(cart_items)
        keyboard = cart_actions_kb()
        await callback.message.edit_text(text=text, reply_markup=keyboard)
    await callback.answer('количество уменьшено')


@router.callback_query(F.data == "back_to_cart_review")
async def back_to_cart(callback: CallbackQuery):
    """Возврат к просмотру товаров в корзине"""
    user_id = callback.from_user.id
    cart_items = db_get_cart_items(user_id)

    if not cart_items:
        await callback.message.edit_text("Ваша Корзинка пустая! Добавьте товары в нее.", reply_markup=cart_actions_kb())
        await callback.answer()
        return

    text = generate_cart_text(cart_items)
    await callback.message.edit_text(text=text, reply_markup=cart_actions_kb())
    await callback.answer()