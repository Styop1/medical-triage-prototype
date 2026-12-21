
import os
import html

from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

from app.triage import analyze


load_dotenv()
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")


TRANSLATIONS = {
    "en": {
        "title": "MEDICAL TRIAGE RESULT",
        "priority": "Priority",
        "language": "Detected language",
        "symptoms": "Recognized symptoms",
        "no_symptoms": "No symptoms confidently recognized.",
        "booking": "Routine booking",
        "allowed": "Allowed",
        "blocked": "Blocked",
        "alert": "Staff alert",
        "yes": "Yes",
        "no": "No",
        "assessment": "Assessment",
        "disclaimer": (
            "Educational prototype only. Not a medical device or diagnosis. "
            "This bot is not monitored for emergencies. "
            "If you may be experiencing an emergency, "
            "contact local emergency services immediately."
        ),
        "labels": {
            "P1": "Emergency assessment",
            "P2": "Urgent clinical review",
            "P3": "Routine clinical review",
            "UNASSESSED": "Needs human review",
        },
        "messages": {
            "P1": (
                "Potential emergency warning sign detected. "
                "Seek emergency medical help now; do not wait for routine booking."
            ),
            "P2": (
                "Prompt clinical assessment is recommended. "
                "If symptoms are severe or worsening, seek emergency help."
            ),
            "P3": (
                "No emergency trigger was recognized by this demo. "
                "Arrange an appropriate clinical consultation if needed."
            ),
            "UNASSESSED": (
                "The prototype could not confidently identify symptoms. "
                "Please contact a healthcare professional; "
                "do not interpret this as low risk."
            ),
        },
        "symptoms_names": {
            "chest_pain": "Chest pain",
            "difficulty_breathing": "Difficulty breathing",
            "stroke_signs": "Possible stroke signs",
            "headache": "Headache",
            "fever": "Fever",
            "sore_throat": "Sore throat",
        },
    },

    "ru": {
        "title": "РЕЗУЛЬТАТ МЕДИЦИНСКОГО ТРИАЖА",
        "priority": "Приоритет",
        "language": "Определённый язык",
        "symptoms": "Распознанные симптомы",
        "no_symptoms": "Не удалось уверенно распознать симптомы.",
        "booking": "Обычная запись к врачу",
        "allowed": "Разрешена",
        "blocked": "Заблокирована",
        "alert": "Оповещение персонала",
        "yes": "Да",
        "no": "Нет",
        "assessment": "Оценка состояния",
        "disclaimer": (
            "Это образовательный прототип. Он не является медицинским "
            "устройством и не ставит диагнозы. Бот не отслеживается "
            "медицинским персоналом в режиме реального времени. "
            "При возможном экстренном состоянии немедленно обратитесь "
            "в местную службу экстренной помощи."
        ),
        "labels": {
            "P1": "Экстренная медицинская помощь",
            "P2": "Срочная медицинская оценка",
            "P3": "Плановая медицинская консультация",
            "UNASSESSED": "Требуется оценка специалиста",
        },
        "messages": {
            "P1": (
                "Обнаружен потенциально опасный признак. "
                "Немедленно обратитесь за экстренной медицинской помощью. "
                "Не ждите обычной записи к врачу."
            ),
            "P2": (
                "Рекомендуется как можно скорее пройти медицинское обследование. "
                "Если симптомы тяжёлые или усиливаются, обратитесь за экстренной помощью."
            ),
            "P3": (
                "Демонстрационная система не обнаружила признаков экстренного состояния. "
                "При необходимости запишитесь на консультацию к врачу."
            ),
            "UNASSESSED": (
                "Прототип не смог уверенно определить симптомы. "
                "Обратитесь к медицинскому специалисту. "
                "Не воспринимайте этот результат как подтверждение низкого риска."
            ),
        },
        "symptoms_names": {
            "chest_pain": "Боль в груди",
            "difficulty_breathing": "Затруднённое дыхание",
            "stroke_signs": "Возможные признаки инсульта",
            "headache": "Головная боль",
            "fever": "Повышенная температура",
            "sore_throat": "Боль в горле",
        },
    },

    "hy": {
        "title": "ԲԺՇԿԱԿԱՆ ՏՐԻԱԺԻ ԱՐԴՅՈՒՆՔ",
        "priority": "Առաջնահերթություն",
        "language": "Հայտնաբերված լեզու",
        "symptoms": "Հայտնաբերված ախտանիշներ",
        "no_symptoms": "Չհաջողվեց վստահորեն հայտնաբերել ախտանիշներ։",
        "booking": "Սովորական այցի գրանցում",
        "allowed": "Թույլատրված է",
        "blocked": "Արգելափակված է",
        "alert": "Անձնակազմի ծանուցում",
        "yes": "Այո",
        "no": "Ոչ",
        "assessment": "Գնահատական",
        "disclaimer": (
            "Սա ուսումնական նախատիպ է։ Այն բժշկական սարք կամ ախտորոշման "
            "միջոց չէ։ Բոտը չի վերահսկվում բժշկական անձնակազմի կողմից։ "
            "Հնարավոր արտակարգ իրավիճակի դեպքում անմիջապես դիմեք "
            "շտապ բժշկական օգնության ծառայություն։"
        ),
        "labels": {
            "P1": "Շտապ բժշկական օգնություն",
            "P2": "Անհետաձգելի բժշկական գնահատում",
            "P3": "Պլանային բժշկական խորհրդատվություն",
            "UNASSESSED": "Անհրաժեշտ է մասնագետի գնահատում",
        },
        "messages": {
            "P1": (
                "Հայտնաբերվել է հնարավոր վտանգավոր նշան։ "
                "Անմիջապես դիմեք շտապ բժշկական օգնության։ "
                "Մի սպասեք սովորական գրանցմանը։"
            ),
            "P2": (
                "Խորհուրդ է տրվում հնարավորինս շուտ անցնել բժշկական զննում։ "
                "Եթե ախտանիշները ծանր են կամ վատանում են, դիմեք շտապ օգնության։"
            ),
            "P3": (
                "Այս ցուցադրական համակարգը չի հայտնաբերել արտակարգ վիճակի "
                "ազդանշան։ Անհրաժեշտության դեպքում դիմեք բժշկի խորհրդատվության։"
            ),
            "UNASSESSED": (
                "Նախատիպը չկարողացավ վստահորեն ճանաչել ախտանիշները։ "
                "Դիմեք բժշկական մասնագետի։ Այս արդյունքը մի համարեք "
                "ցածր ռիսկի հաստատում։"
            ),
        },
        "symptoms_names": {
            "chest_pain": "Կրծքավանդակի ցավ",
            "difficulty_breathing": "Շնչառության դժվարացում",
            "stroke_signs": "Կաթվածի հնարավոր նշաններ",
            "headache": "Գլխացավ",
            "fever": "Բարձր ջերմություն",
            "sore_throat": "Կոկորդի ցավ",
        },
    },
}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Welcome to Medical Triage Assistant!\n\n"
        "Բարի գալուստ բժշկական տրիաժի օգնական։\n\n"
        "Добро пожаловать в медицинский триаж-ассистент!\n\n"
        "Describe your symptoms in English, Russian or Armenian."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Send a description of your symptoms in English, Russian or Armenian.\n\n"
        "Отправьте описание симптомов на русском, английском или армянском.\n\n"
        "Նկարագրեք ձեր ախտանիշները հայերեն, ռուսերեն կամ անգլերեն։"
    )


async def handle_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    user_text = update.message.text

    result = analyze(user_text)

    if "error" in result:
        await update.message.reply_text(result["error"])
        return

    lang = result["detected_language"]
    t = TRANSLATIONS.get(lang, TRANSLATIONS["en"])

    symptoms = result["recognized_symptoms"]

    if symptoms:
        symptom_lines = []

        for symptom in symptoms:
            key = symptom["key"]
            name = t["symptoms_names"].get(key, symptom["name"])
            symptom_lines.append(f"• {html.escape(name)}")

        symptom_text = "\n".join(symptom_lines)
    else:
        symptom_text = t["no_symptoms"]

    priority = result["priority"]

    response = (
        f"🩺 <b>{t['title']}</b>\n\n"
        f"📊 <b>{t['priority']}:</b> {priority}\n"
        f"<b>{t['labels'][priority]}</b>\n\n"
        f"🌐 <b>{t['language']}:</b> {lang}\n\n"
        f"🔍 <b>{t['symptoms']}:</b>\n{symptom_text}\n\n"
        f"📋 <b>{t['booking']}:</b> "
        f"{t['allowed'] if result['booking_allowed'] else t['blocked']}\n"
        f"🔔 <b>{t['alert']}:</b> "
        f"{t['yes'] if result['staff_alert'] else t['no']}\n\n"
        f"💬 <b>{t['assessment']}:</b>\n"
        f"{t['messages'][priority]}\n\n"
        f"⚠️ <i>{t['disclaimer']}</i>"
    )

    await update.message.reply_text(
        response,
        parse_mode="HTML"
    )


def main():
    if not TOKEN:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is missing from .env")

    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))

    application.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
    )

    print("Medical Triage Telegram Bot is running...")

    application.run_polling()


if __name__ == "__main__":
    main()
