import os
from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.parse import parse_qs

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONTACTS_FILE = os.path.join(BASE_DIR, "contacts.html")


class Handler(SimpleHTTPRequestHandler):
    """Отдаёт страницу контактов и обрабатывает POST-форму."""

    def _send_html(self, html: str, status: int = 200) -> None:
        body = html.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path in ("/", "/contacts", "/contacts/"):
            try:
                with open(CONTACTS_FILE, encoding="utf-8") as file:
                    html = file.read()
            except OSError as error:
                print(f"Ошибка чтения contacts.html: {error}")
                self._send_html("<h1>500 Internal Server Error</h1>", 500)
                return
            self._send_html(html)
            return

        # Остальные файлы (css/bootstrap.min.css и другие страницы)
        # отдаёт стандартный обработчик.
        super().do_GET()

    def do_POST(self) -> None:
        if self.path not in ("/contacts", "/contacts/"):
            self._send_html("<h1>404 Not Found</h1>", 404)
            return

        length = int(self.headers.get("Content-Length", 0))
        raw_body = self.rfile.read(length).decode("utf-8")
        form_data = parse_qs(raw_body)

        print("POST /contacts:", form_data, flush=True)

        with open(CONTACTS_FILE, encoding="utf-8") as file:
            self._send_html(file.read())


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8000), Handler)
    print("Сервер запущен: http://localhost:8000/contacts")
    server.serve_forever()