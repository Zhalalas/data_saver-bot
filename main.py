import telebot
import sqlite3

bot=telebot.TeleBot("telegram_token")

with sqlite3.connect("heh.db") as conn:
    cursor=conn.cursor()
    cursor.execute("""create table if not exists users(
            id int primary key autoincrement,
            first_name text,
            last_name text,
            weight real,
            height real
        );
    """)
    conn.commit()

@bot.message_handler(content_types=['text'])

def adding_to_database(message):
    with sqlite3.connect('heh.db') as conn:
        cursor=conn.cursor()
        inserting_data_query="""
            insert into users(first_name, last_name, weight, height) values (?, ?, ?, ?)
        """
        parts=message.text.split()
        first_name=parts[0] if len(parts)>0 else None
        last_name=parts[1] if len(parts)>1 else None
        weight=float(parts[2]) if len(parts)>2 else None
        height=float(parts[3]) if len(parts)>3 else None
        data=first_name, last_name, weight, height
        cursor.execute(inserting_data_query, data)
        conn.commit()
bot.polling()
         




















