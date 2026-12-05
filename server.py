import socket
import urllib.request

url_git = "https://github.com/AlinaKorzhova/proects9/blob/developer/contacts.html"



def get_html_from_repo(url: str) -> str:
    """Скачивает HTML-файл с удалённого репозитория и возвращает его как текст."""
    with urllib.request.urlopen(url) as response:
        return response.read().decode("utf-8")


server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind(("", 8000))
server_socket.listen(5)

print("Сервер запущен: http://localhost:8000")

while True:
    client_socket, address = server_socket.accept()

    request = client_socket.recv(1024).decode("utf-8")
    print(f"Запрос от {address}: {request.splitlines()[0] if request else 'пусто'}")

    try:
        html = get_html_from_repo(url_git)
        body = html.encode("utf-8")
        response = (
            "HTTP/1.1 200 OK\r\n"
            "Content-Type: text/html; charset=utf-8\r\n"
            f"Content-Length: {len(body)}\r\n"
            "Connection: close\r\n"
            "\r\n"
        ).encode("utf-8") + body
    except Exception as error:
        print(f"Ошибка при загрузке страницы: {error}")
        body = "<h1>500 Internal Server Error</h1>".encode("utf-8")
        response = (
            "HTTP/1.1 500 Internal Server Error\r\n"
            "Content-Type: text/html; charset=utf-8\r\n"
            f"Content-Length: {len(body)}\r\n"
            "Connection: close\r\n"
            "\r\n"
        ).encode("utf-8") + body

    client_socket.sendall(response)
    client_socket.close()
