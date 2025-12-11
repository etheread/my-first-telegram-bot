from telegram import Update
from telegram.ext import Application,CommandHandler,MessageHandler,filters,ContextTypes

BOT_USERNAME = "@qwyetqwyetsad_bot"

#commands
async def StartMessage(Update,ContextTypes):
    await Update.message.reply_text("hello its my first bot and its a test")


async def HelpCom(Update,ContextTypes):
    await Update.message.reply_text("there is no text yet because the bot is still under development")

async def AboutMe(Update,contextTypes):
    await Update.message.reply_text("founder of web3.reapers")

#responses

def responses(text):
    if "hello" in text:
        return "hello and welcome to my bot"

    if "how are you " in text:
        return "hello i am fine and you"

    return "i don't understand what you wrote"

#messages

async def hanMessage(Update,ContextTypes):
    message_type:str = Update.message.chat.type
    text:str = Update.message.text

    print(f'User is ({Update.message.chat.id}) in {message_type}:{text}')


    if message_type == "group":
        if BOT_USERNAME in text:
            new_text:str = text.replace(BOT_USERNAME,'').strip()
            response:str = responses()
        else:
            return
    else:
        response: str = responses(text)

    print("bot:",response)
    await Update.message.reply_text(response)

async def error(Update,ContextTypes):
    print(f'Update {Update} caused error {ContextTypes.error}')

if __name__ == "__main__":
    print('the program is starting')

    app = Application.builder().token(TOKEN).build()


    app.add_handler(CommandHandler('start',StartMessage))
    app.add_handler(CommandHandler('help',HelpCom))
    app.add_handler(CommandHandler('aboutme',AboutMe))

    app.add_handler(MessageHandler(filters.TEXT,hanMessage))

    app.add_error_handler(error)

    app.run_polling(poll_interval=5)