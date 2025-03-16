import shelve
import urllib.parse
from webApp import webApp

ROOT = """
        <!DOCTYPE html>
        <html lang='es'>
        <head>
            <meta charset='UTF-8'>
            <title>Servidor Web</title>
        </head>
        <body>
            <h1 style='text-align: center;'>Bienvenido al servidor</h1>
            <h2>Formulario para URL Acortada</h2>
            <form action='/' method='POST' style='text-align: center;'>
                <label for='url'>URL original:</label>
                <input type='text' name='url' required><br><br>
                <label for='alias'>Alias:</label>
                <input type='text' name='alias' required><br><br>
                <input type='submit' value='Acortar'>
            </form>
            <h2>URLs Acortadas</h2>
            <ul>
"""

NOT_FOUND = """
        <!DOCTYPE html>
        <html lang='es'>
        <head>
            <meta charset='UTF-8'>
            <title>Not found</title>
        </head>
        <body>
            <h1 style='text-align: center;'>Recurso {rec} no encontrado</h1>
        </body>

"""

NOT_ALOWED = """
        <!DOCTYPE html>
        <html lang='es'>
        <head>
            <meta charset='UTF-8'>
            <title>Not allowed method</title>
        </head>
        <body>
            <h1 style='text-align: center;'>Metodo no permitido</h1>
        </body>
"""

BAD_REQ = """
        <!DOCTYPE html>
        <html lang='es'>
        <head>
            <meta charset='UTF-8'>
            <title>Bad Request</title>
        </head>
        <body>
            <h1 style='text-align: center;'>400 Bad Request</h1>
            <p>Error: {error}</p>
        </body>
"""

REDIRECT = """
        <!DOCTYPE html>
        <html lang='es'>
        <head>
            <meta charset='UTF-8'>
            <title>Redireccion</title>
        </head>
        <body>
            <p>Redirigiendo... <a href={url}>Haz clic aquí si no eres redirigido</a></p>
        </body>
"""



DB_FILENAME = "short_urls.db"

short_urls = {}

class shortener(webApp):
    def __init__(self, hostname, port):
        self.resources = {
            "/": ROOT,
        }
        self.load_urls()
        super().__init__(hostname, port)

    def parse(self, req):
        parts = req.split(" ", 2)
        if len(parts) < 2:
            return {"method": "UNKNOWN", "resource": "/", "body": ""}
        index = req.find("\r\n\r\n")
        if index != -1:
            body = req[index + 4:]
        else:
            body = ""
        return {"method": parts[0], "resource": parts[1], "body": body}

    def process(self, parsedReq):
        if parsedReq["method"] == "GET":
            return self.get(parsedReq["resource"])
        elif parsedReq["method"] == "POST":
            return self.post(parsedReq["resource"], parsedReq["body"])
        else:
            return "405 Method Not Allowed", "Content-Type: text/html", NOT_ALOWED

    def get(self, rec):
        if rec == "/":
            content = self.resources[rec] + self.show_urls()
        elif rec == "/favicon.ico":
            return "200 OK", "Content-Type: image/x-icon", ""
        elif rec.split("/", 2)[1] == "delete":
            self.delete_url(rec.split("/", 2)[2])
            return "200 OK", "Content-Type: text/html", ROOT + self.show_urls() + "<p>URL eliminada</p>"
        else:
            alias = rec.lstrip("/")
            if alias in short_urls:
                return ("302 Found", f"Location: {short_urls[alias]}",
                        REDIRECT.format(url=short_urls[alias]))
            else:
                return ("404 Not Found", "Content-Type: text/html",
                        NOT_FOUND.format(rec=rec))

        return "200 OK", "Content-Type: text/html", content

    def post(self, rec, body):
        if rec == "/":
            index_url = body.find("url=")
            index_alias = body.find("alias=")
            if index_url == -1 or index_alias == -1:
                return ("400 Bad Request", "Content-Type: text/html",
                        BAD_REQ.format(error="Los campos 'url' y 'alias' son obligatorios."))
            url_codificada = body[index_url + 4:body.find("&", index_url)].strip()
            url = urllib.parse.unquote(url_codificada)
            alias = body[index_alias + 6:].strip()
            if alias and url:
                self.short_url(url, alias)
                return "200 OK", "Content-Type: text/html", ROOT + self.show_urls()
            else:
                return ("400 Bad Request", "Content-Type: text/html",
                        BAD_REQ.format(error="Los campos 'url' y 'alias' son obligatorios."))
        else:
            return ("400 Bad Request", "Content-Type: text/html",
                    BAD_REQ.format(error="Método POST no soportado en esta ruta."))

    def short_url(self, url, alias):
        short_urls[alias] = url
        with shelve.open(DB_FILENAME) as db:
            db[alias] = url

    def show_urls(self):
        list = ""
        for alias, url in short_urls.items():
            list += f"<li><a href='{url}'>{alias}</a> - {url}</li>"
        return f"</ul>{list}</ul>"

    def load_urls(self):
        global short_urls
        with shelve.open(DB_FILENAME) as db:
            short_urls = dict(db)

    def delete_url(self, alias):
        del short_urls[alias]
        with shelve.open(DB_FILENAME) as db:
            del db[alias]

if __name__ == "__main__":
    app = shortener("localhost", 1234)



