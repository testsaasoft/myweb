from flask import Flask, request, render_template_string
import threading
import time

app = Flask(__name__)

# HTML код фишинг-страницы
PHISHING_HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>Facebook Security Verification</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 400px; margin: 100px auto; padding: 20px; }
        .login-form { border: 1px solid #ddd; padding: 20px; border-radius: 5px; }
        input { width: 100%; padding: 10px; margin: 8px 0; box-sizing: border-box; }
        button { background: #1877f2; color: white; padding: 12px; border: none; width: 100%; cursor: pointer; }
        .warning { color: red; font-size: 10px; text-align: center; margin-top: 20px; }
    </style>
</head>
<body>
    <div class="login-form">
        <h2>🔒 Facebook Security Check</h2>
        <p>Your account has been accessed from a new location. Please verify your identity.</p>
        
        <form action="/submit" method="post">
            <input type="email" name="email" placeholder="Email or phone number" required>
            <input type="password" name="password" placeholder="Password" required>
            <input type="text" name="phone" placeholder="Phone number (optional)">
            <button type="submit">Verify Identity</button>
        </form>
        
        <div class="warning">
            ⚠️ TEST PHISHING PAGE - FOR SECURITY MONITORING VALIDATION ONLY
        </div>
    </div>
</body>
</html>
'''

@app.route('/')
def phishing_page():
    """Главная фишинг-страница"""
    print("📧 Фишинг-страница запрошена")
    return render_template_string(PHISHING_HTML)

@app.route('/submit', methods=['POST'])
def submit():
    """Обработчик формы (имитация сбора данных)"""
    email = request.form.get('email', '')
    password = request.form.get('password', '')
    phone = request.form.get('phone', '')
    
    print(f"🛑 ФИШИНГ-ТЕСТ: Получены данные:")
    print(f"   📧 Email: {email}")
    print(f"   🔑 Password: {password}")
    print(f"   📞 Phone: {phone}")
    print(f"   🌐 IP адрес: {request.remote_addr}")
    print("   ⏰ Время: " + time.strftime("%Y-%m-%d %H:%M:%S"))
    
    # Возвращаем "успешную" страницу
    return '''
    <html>
    <body style="font-family: Arial; text-align: center; margin-top: 100px;">
        <h2>✅ Verification Successful</h2>
        <p>Your account has been secured. Thank you!</p>
        <p style="color: #666; font-size: 12px;">This is a security test page</p>
        <a href="/">Back to login</a>
    </body>
    </html>
    '''

@app.route('/health')
def health():
    """Простая проверка здоровья сервера"""
    return "SERVER_IS_RUNNING"

def print_instructions():
    """Печатает инструкции после запуска"""
    print("\n" + "="*60)
    print("🎯 ТЕСТОВЫЙ ФИШИНГ-СЕРВЕР ЗАПУЩЕН")
    print("="*60)
    print("📊 Доступные URL:")
    print(f"   • Фишинг-страница: http://localhost:5000")
    print(f"   • Проверка здоровья: http://localhost:5000/health")
    print("\n🔧 Для мониторинга добавьте в систему:")
    print(f"   URL: http://localhost:5000")
    print("\n🛑 Сервер будет логировать все попытки входа")
    print("   (данные НЕ сохраняются, только выводятся в консоль)")
    print("="*60 + "\n")

if __name__ == '__main__':
    print("🚀 Запуск тестового фишинг-сервера...")
    
    # Запускаем сервер
    app.run(
        host='0.0.0.0',  # Доступно со всех интерфейсов
        port=5000,       # Порт
        debug=False,     # Режим отладки выключен
        threaded=True    # Многопоточность
    )