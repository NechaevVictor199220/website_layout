"""
Простое веб-приложение для задания
"""
from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse


class SimpleWebHandler(BaseHTTPRequestHandler):
    """Обработчик HTTP запросов"""

    def do_GET(self):
        """Обработка GET запросов"""
        # Определяем путь запроса
        path = urllib.parse.urlparse(self.path).path

        # По заданию: на любой GET-запрос возвращаем страницу "Контакты"
        # Но можно сделать роутинг по разным страницам

        if path == '/' or path == '/index.html':
            file_path = 'index.html'
            content_type = 'text/html'
        elif path == '/catalog.html':
            file_path = 'catalog.html'
            content_type = 'text/html'
        elif path == '/category.html':
            file_path = 'category.html'
            content_type = 'text/html'
        else:
            # По умолчанию возвращаем contacts.html (как в задании)
            file_path = 'contacts.html'
            content_type = 'text/html'

        try:
            # Читаем HTML файл
            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read()

            # Отправляем ответ
            self.send_response(200)
            self.send_header('Content-type', content_type)
            self.send_header('Content-length', len(content.encode('utf-8')))
            self.end_headers()

            # Отправляем содержимое
            self.wfile.write(content.encode('utf-8'))

            # Логируем запрос
            print(f"GET {path} -> {file_path}")

        except FileNotFoundError:
            # Если файл не найден
            self.send_error(404, f"File not found: {file_path}")
        except Exception as e:
            # Другие ошибки
            self.send_error(500, f"Server error: {str(e)}")

    def do_POST(self):
        """Обработка POST запросов (дополнительное задание)"""
        # Получаем длину тела запроса
        content_length = int(self.headers.get('Content-Length', 0))

        # Читаем данные
        post_data = self.rfile.read(content_length).decode('utf-8')

        # Парсим данные формы
        parsed_data = urllib.parse.parse_qs(post_data)

        # Выводим данные в консоль
        print("\n" + "=" * 50)
        print("POST запрос получен!")
        print("Данные формы:")
        for key, value in parsed_data.items():
            print(f"  {key}: {value[0]}")
        print("=" * 50 + "\n")

        # Отправляем ответ
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()

        # Простой ответ
        response = """
        <html>
        <body>
            <h1>Сообщение получено!</h1>
            <p>Ваши данные были обработаны.</p>
            <a href="/contacts.html">Вернуться к форме</a>
        </body>
        </html>
        """
        self.wfile.write(response.encode('utf-8'))

    def log_message(self, format, *args):
        """Кастомное логирование"""
        print(f"{self.address_string()} - {format % args}")


def run_server(port=8000):
    """Запуск сервера"""
    server_address = ('', port)
    httpd = HTTPServer(server_address, SimpleWebHandler)

    print(f"Сервер запущен на порту {port}")
    print("Доступные страницы:")
    print("  http://localhost:8000/              - Главная")
    print("  http://localhost:8000/index.html    - Главная")
    print("  http://localhost:8000/catalog.html  - Каталог")
    print("  http://localhost:8000/category.html - Категория")
    print("  http://localhost:8000/contacts.html - Контакты")
    print("\nНажмите Ctrl+C для остановки")

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nСервер остановлен")
        httpd.server_close()


if __name__ == '__main__':
    run_server()
