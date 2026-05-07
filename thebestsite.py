import requests
from flask import Flask, request

app = Flask(__name__)

# --- НАСТРОЙКИ ---
TOKEN = '8647653751:AAG-jju87yx50fZiBuUBpaesCM0UM0OSby4'
MY_ID = 'ВСТАВЬ_СВОЙ_ID_ТУТ' # Не забудь вставить свой ID из @userinfobot!

def send_to_tg(name, contact, text):
    msg = f"🚀 **НОВАЯ ЗАЯВКА С САЙТА!**\n\n👤 Имя: {name}\n📱 Контакт: {contact}\n💬 Задача: {text}"
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": MY_ID, "text": msg, "parse_mode": "Markdown"})

@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>SmartBot Lab | Команда Ильи и Степана</title>
        <style>
            :root {
                --bg: #0d1117;
                --card: #161b22;
                --accent: #58a6ff;
                --success: #238636;
                --text: #c9d1d9;
            }
            body { font-family: 'Segoe UI', sans-serif; background: var(--bg); color: var(--text); margin: 0; scroll-behavior: smooth; }
            
            nav { background: rgba(13, 17, 23, 0.95); padding: 15px 50px; display: flex; justify-content: space-between; align-items: center; position: fixed; width: 100%; z-index: 1000; border-bottom: 1px solid #30363d; box-sizing: border-box; }
            .logo { font-size: 1.5em; font-weight: bold; color: white; text-decoration: none; }
            .nav-links a { color: var(--text); text-decoration: none; margin-left: 20px; transition: 0.3s; font-size: 0.9em; }
            .nav-links a:hover { color: var(--accent); }

            header {
                background: linear-gradient(rgba(13, 17, 23, 0.8), rgba(13, 17, 23, 0.8)), url('https://images.unsplash.com/photo-1550751827-4bd374c3f58b?auto=format&fit=crop&w=1920&q=80');
                background-size: cover; background-position: center;
                padding: 180px 20px 120px; text-align: center;
            }
            
            .container { max-width: 1200px; margin: 0 auto; padding: 40px 20px; }
            h2 { text-align: center; font-size: 2.5em; margin-bottom: 50px; color: white; }

            /* 8 карточек преимуществ */
            .advantages { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 20px; }
            .adv-card { background: var(--card); padding: 30px; border-radius: 12px; border: 1px solid #30363d; transition: 0.3s; text-align: center; }
            .adv-card:hover { transform: translateY(-5px); border-color: var(--accent); }
            .adv-card h3 { color: var(--accent); margin-top: 10px; }

            /* Галерея: 3 фото в ряд */
            .gallery { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; margin: 50px 0; }
            .gallery img { width: 100%; height: 250px; object-fit: cover; border-radius: 15px; border: 1px solid #30363d; transition: 0.5s; }
            .gallery img:hover { transform: scale(1.03); border-color: var(--accent); }

            /* Блок команды */
            .team { display: flex; flex-wrap: wrap; justify-content: center; gap: 30px; margin-top: 50px; }
            .team-card { background: #21262d; padding: 40px; border-radius: 20px; width: 300px; text-align: center; border: 1px solid #30363d; }
            .team-card img { width: 120px; height: 120px; border-radius: 50%; border: 3px solid var(--accent); margin-bottom: 20px; }
            .role { color: var(--accent); font-weight: bold; margin-bottom: 15px; display: block; }

            form { background: var(--card); padding: 40px; border-radius: 20px; border: 1px solid #30363d; max-width: 600px; margin: 0 auto; }
            input, textarea { width: 100%; padding: 15px; margin: 10px 0; background: var(--bg); border: 1px solid #30363d; color: white; border-radius: 8px; box-sizing: border-box; }
            .submit-btn { background: var(--success); color: white; border: none; padding: 18px; width: 100%; border-radius: 8px; cursor: pointer; font-size: 1.1em; font-weight: bold; }
            
            @media (max-width: 900px) { .gallery { grid-template-columns: 1fr; } }
        </style>
    </head>
    <body>
        <nav>
            <a href="#" class="logo">SmartBot Lab</a>
            <div class="nav-links">
                <a href="#about">Преимущества</a>
                <a href="#lab">Лаборатория</a>
                <a href="#team">Команда</a>
                <a href="https://t.me/ixxsys" style="color: var(--accent); font-weight: bold;">ТГ Владельца</a>
            </div>
        </nav>

        <header>
            <h1>Профессиональные боты для вашего бизнеса</h1>
            <p style="font-size: 1.2em; color: #8b949e; margin: 20px 0 40px;">Автоматизируем процессы, создаем сайты и ботов любой сложности.</p>
            <a href="#order" style="background: var(--accent); color: white; padding: 15px 40px; border-radius: 30px; text-decoration: none; font-weight: bold;">Заказать проект</a>
        </header>

        <div class="container">
            <h2 id="about">Почему мы — лучшие?</h2>
            <div class="advantages">
                <div class="adv-card"><h3>⚡ Скорость</h3><p>Запуск готового бота в течение 24 часов.</p></div>
                <div class="adv-card"><h3>🐍 Python</h3><p>Пишем на самом мощном языке для нейросетей и ботов.</p></div>
                <div class="adv-card"><h3>📞 24/7 Поддержка</h3><p>Всегда на связи со своими клиентами.</p></div>
                <div class="adv-card"><h3>💎 Дизайн</h3><p>Ваш бот будет выглядеть дорого и современно.</p></div>
                <div class="adv-card"><h3>🤖 ChatGPT</h3><p>Внедряем ИИ для автоматизации общения.</p></div>
                <div class="adv-card"><h3>💰 Выгода</h3><p>Бот экономит ваш бюджет на сотрудников.</p></div>
                <div class="adv-card"><h3>🔒 Защита</h3><p>Гарантируем полную безопасность ваших данных.</p></div>
                <div class="adv-card"><h3>🚀 Масштаб</h3><p>Наши системы готовы к миллионам пользователей.</p></div>
            </div>

            <h2 id="lab">Наша Лаборатория</h2>
            <div class="gallery">
                <img src="https://images.unsplash.com/photo-1555066931-4365d14bab8c?auto=format&fit=crop&w=800&q=80" alt="Code area">
                <img src="https://images.unsplash.com/photo-1517694712202-14dd9538aa97?auto=format&fit=crop&w=800&q=80" alt="Workspace">
                <img src="https://images.unsplash.com/photo-1550751827-4bd374c3f58b?auto=format&fit=crop&w=800&q=80" alt="Cyber lab">
            </div>

            <h2 id="team">Наши Основатели</h2>
            <div class="team">
                <div class="team-card">
                    <img src="https://cdn-icons-png.flaticon.com/512/6840/6840478.png" alt="Ilya">
                    <h3>Илья</h3>
                    <span class="role">Владелец / Head of Projects</span>
                    <p>Отвечает за стратегию и развитие SmartBot Lab.</p>
                </div>
                <div class="team-card">
                    <img src="https://cdn-icons-png.flaticon.com/512/3242/3242257.png" alt="Stepan">
                    <h3>Степан</h3>
                    <span class="role">Правая рука / Lead Dev</span>
                    <p>Главный по коду и технической реализации.</p>
                </div>
            </div>

            <div id="order" style="margin-top: 100px;">
                <h2>Оставить заявку</h2>
                <form action="/send" method="post">
                    <input type="text" name="n" placeholder="Ваше имя" required>
                    <input type="text" name="c" placeholder="Ваш Telegram ник" required>
                    <textarea name="q" placeholder="Какая у вас идея проекта?" rows="5" required></textarea>
                    <button type="submit" class="submit-btn">ОТПРАВИТЬ ИЛЬЕ И СТЕПАНУ</button>
                </form>
            </div>
        </div>

        <footer style="text-align: center; padding: 50px; background: #161b22; margin-top: 50px; border-top: 1px solid #30363d;">
            <p>© 2026 SmartBot Lab. Команда Ильи и Степана.</p>
            <p>Связь напрямую: <a href="https://t.me/ixxsys" style="color: var(--accent);">@ixxsys</a></p>
        </footer>
    </body>
    </html>
    """

@app.route('/send', methods=['POST'])
def send():
    name = request.form.get('n')
    contact = request.form.get('c')
    question = request.form.get('q')
    send_to_tg(name, contact, question)
    return """
    <body style="background: #0d1117; color: white; text-align: center; padding-top: 100px; font-family: sans-serif;">
        <h1 style="color: #238636;">Заявка принята! ✅</h1>
        <p>Илья и Степан свяжутся с вами в ближайшее время.</p>
        <br>
        <a href="/" style="color: #58a6ff; text-decoration: none; border: 1px solid #58a6ff; padding: 10px 20px; border-radius: 8px;">Назад на сайт</a>
    </body>
    """

if __name__ == '__main__':
    app.run(debug=True)