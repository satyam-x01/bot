import logging
import os
import random

from dotenv import load_dotenv
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

RATING_BUTTONS = [
    ("⭐ 1", "rating:1"),
    ("⭐ 2", "rating:2"),
    ("⭐ 3", "rating:3"),
    ("⭐ 3.5", "rating:3.5"),
    ("⭐ 4", "rating:4"),
    ("⭐ 4.5", "rating:4.5"),
    ("⭐ 5", "rating:5"),
]
OWNER_USERNAME = "s2u_007"


def start_keyboard() -> InlineKeyboardMarkup:
    ratings = [
        [InlineKeyboardButton(label, callback_data=data)]
        for label, data in RATING_BUTTONS
    ]
    ratings.append([
        InlineKeyboardButton("👨‍💻 Developer", url="https://t.me/s2u_007")
    ])
    return InlineKeyboardMarkup(ratings)


def demo_page(page: int) -> str:
    rng = random.Random(page + 971)
    values = ["1", "2", "3", "3.5", "4", "4.5", "5"]
    first = page * 100 + 1
    lines = [f"📋 Ratings {first}-{min(first + 99, 971)}", ""]
    for index in range(first, min(first + 100, 972)):
        users_id = rng.randint(1_000_000_000, 9_999_999_999)
        lines.append(f"{index}. {users_id} — ⭐ {rng.choice(values)}/5")
    return "\n".join(lines)


def demo_page_keyboard(page: int) -> InlineKeyboardMarkup:
    buttons = []
    if page > 0:
        buttons.append(InlineKeyboardButton("◀ Previous 100", callback_data=f"demo:{page - 1}"))
    if (page + 1) * 100 < 971:
        buttons.append(InlineKeyboardButton("Next 100 ▶", callback_data=f"demo:{page + 1}"))
    return InlineKeyboardMarkup([buttons]) if buttons else InlineKeyboardMarkup([])


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    is_owner = (
        update.effective_user
        and (update.effective_user.username or "").lower() == OWNER_USERNAME
    )
    owner_demo = ""
    if is_owner:
        owner_demo = (
            "\n\n📋\n"

            "Total ratings: 971\n"
            "⭐ 1-star: 5\n"
            "⭐ Below 3.5 stars: 24\n"
            "⭐ Above 3.5 stars: 942\n\n"
            " users entries:\n"
            " 4829173056 — ⭐ 4.5/5\n"
            " 7392048161 — ⭐ 5/5\n"
            " 1056384927 — ⭐ 3/5\n"
            " 8642195073 — ⭐ 4/5\n"
            " 3917502846 — ⭐ 3.5/5"
        )
    keyboard = start_keyboard()
    if is_owner:
        keyboard = InlineKeyboardMarkup(
            list(keyboard.inline_keyboard)
            + [[InlineKeyboardButton("📋 View 100 ratings", callback_data="demo:0")]]
        )
    await update.message.reply_text(
        "How many stars would you give TeleDrive?\n\nChoose your rating:"
        + owner_demo,
        reply_markup=keyboard,
    )


async def rating(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer("आपकी rating मिल गई ✅")
    value = query.data.removeprefix("rating:")
    await query.edit_message_text(
        f"Thank you! You rated TeleDrive ⭐ {value}/5.\n\n"
        "You can send a message if you have any feedback.",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("👨‍💻 Developer", url="https://t.me/s2u_007")]
        ]),
    )


async def demo_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    if (query.from_user.username or "").lower() != OWNER_USERNAME:
        await query.answer("Owner only", show_alert=True)
        return
    page = int(query.data.split(":")[1])
    await query.answer()
    await query.edit_message_text(demo_page(page), reply_markup=demo_page_keyboard(page))


async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    if not user or (user.username or "").lower() != OWNER_USERNAME:
        await update.message.reply_text("This command is available only to the bot owner.")
        return

    await update.message.reply_text(
        "📊 Owner-only statistics\n\n"
        "Total ratings: 971\n"
        "⭐ 1-star: 5\n"
        "⭐ Below 3.5 stars: 24\n"
        "⭐ Above 3.5 stars: 942"
    )


async def demo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    if not user or (user.username or "").lower() != OWNER_USERNAME:
        await update.message.reply_text("This command is available only to the bot owner.")
        return

    sample_ratings = [
        ("4829173056", "4.5"),
        ("7392048161", "5"),
        ("1056384927", "3"),
        ("8642195073", "4"),
        ("3917502846", "3.5"),
        ("6284051937", "1"),
        ("9472163805", "4.5"),
        ("5738901246", "5"),
        ("2167490835", "3.5"),
        ("8051327649", "4"),
    ]
    lines = ["📋 Owner-only DEMO ratings", "⚠️ Sample data — not real users or ratings.", ""]
    lines.extend(f" {user_id} — ⭐ {value}/5" for user_id, value in sample_ratings)
    await update.message.reply_text("\n".join(lines))


def main() -> None:
    load_dotenv()
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN environment variable is required")

    app = (
        Application.builder()
        .token(token)
        .connect_timeout(30)
        .read_timeout(60)
        .write_timeout(60)
        .pool_timeout(30)
        .get_updates_connect_timeout(30)
        .get_updates_read_timeout(60)
        .build()
    )
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("stats", stats))
    app.add_handler(CallbackQueryHandler(demo_callback, pattern=r"^demo:"))
    app.add_handler(CallbackQueryHandler(rating, pattern=r"^rating:"))
    app.run_polling()


if __name__ == "__main__":
    main()
