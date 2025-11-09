# Notification Bot / روبوت الإشعارات

## Description / الوصف
This project is an automated bot designed to monitor a specific data source (such as a website or API) for changes or specific conditions, and then send notifications to users. It utilizes web scraping techniques and persistent session management to efficiently track updates.

هذا المشروع عبارة عن روبوت آلي مصمم لمراقبة مصدر بيانات معين (مثل موقع ويب أو واجهة برمجة تطبيقات) بحثًا عن تغييرات أو شروط محددة، ومن ثم إرسال إشعارات للمستخدمين. يستخدم تقنيات استخلاص البيانات من الويب وإدارة الجلسات المستمرة لتتبع التحديثات بكفاءة.

## Technologies Used / التقنيات المستخدمة
*   Python 3.x
*   `requests` (for HTTP requests)
*   `BeautifulSoup` (for scraping, inferred from `scraper.py`)
*   `Pyrogram` (for Telegram bot client)
*   Environment variables (`.env`) for configuration.

## Installation / التثبيت
1.  Clone the repository / استنسخ المستودع:
    ```bash
    git clone <repository_url>
    cd notification_bot
    ```
2.  Install dependencies using `requirements.txt` / قم بتثبيت التبعيات باستخدام `requirements.txt`:
    ```bash
    pip install -r requirements.txt
    ```

## Setup / الإعداد
1.  **Environment File (`.env`) / ملف البيئة:**
    Create a `.env` file in the root and fill it with the necessary environment variables (e.g., API keys, credentials, etc.).
    قم بإنشاء ملف `.env` في الجذر واملأه بالمتغيرات البيئية اللازمة (مثل مفاتيح API، بيانات الاعتماد، إلخ).

2.  **Configuration File (`config.py`) / ملف الإعدادات:**
    Review `config.py` to adjust bot-specific settings, such as checking intervals or notification configurations.
    راجع ملف `config.py` لتعديل الإعدادات الخاصة بالروبوت، مثل فترات الفحص أو إعدادات الإشعارات.

## Running the Bot / التشغيل
**1-** Edit `.env` file / عدل ملف `.env`\
**2-** To run the bot, use the following command / لتشغيل الروبوت، استخدم الأمر التالي:
```bash
python main.py
```