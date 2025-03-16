STYLE = """
<style>
                body {
                    font-family: Arial, sans-serif;
                    background-color: #fff9eb;
                    color: black;
                    text-align: center;
                    margin: 0;
                    padding: 0;
                }
                h1 {
                    background-color: #ff99cc;
                    padding: 20px;
                    border-radius: 10px;
                    display: inline-block;
                    box-shadow: 2px 2px 10px rgba(0, 0, 0, 0.2);
                }
                h2 {
                    color: #d63384;
                }
                form {
                    background: #ffccff;
                    padding: 20px;
                    border-radius: 10px;
                    display: inline-block;
                    box-shadow: 2px 2px 10px rgba(0, 0, 0, 0.2);
                }
                input[type="text"] {
                    padding: 8px;
                    border: 1px solid #d63384;
                    border-radius: 5px;
                    width: 80%;
                    max-width: 300px;
                    margin: 5px 0;
                }
                input[type="submit"] {
                    background-color: #d63384;
                    color: white;
                    border: none;
                    padding: 10px 20px;
                    border-radius: 5px;
                    cursor: pointer;
                    transition: 0.3s;
                }
                input[type="submit"]:hover {
                    background-color: #b3226a;
                }
                ul {
                    list-style: none;
                    padding: 0;
                }
                li {
                    background: #ffe5fd;
                    margin: 5px;
                    padding: 10px;
                    border-radius: 5px;
                    display: inline-block;
                    width: 80%;
                    max-width: 400px;
                    box-shadow: 2px 2px 5px rgba(0, 0, 0, 0.1);
                }
                a {
                    color: #d63384;
                    text-decoration: none;
                    font-weight: bold;
                }
            </style>
"""

ROOT = """
        <!DOCTYPE html>
        <html lang="es">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Servidor Web</title>
            {style}
        </head>
        <body>
            <h1>Bienvenido al servidor</h1>
            <h2>Formulario para URL Acortada</h2>
            <form action="/" method="POST">
                <label for="url">URL original:</label><br>
                <input type="text" name="url" required><br><br>
                <label for="alias">Alias:</label><br>
                <input type="text" name="alias" required><br><br>
                <input type="submit" value="Acortar">
            </form>
            <h2>URLs Acortadas</h2>
            <ul>
""".format(style=STYLE)

NOT_FOUND = """
            <!DOCTYPE html>
            <html lang='es'>
            <head>
                <meta charset='UTF-8'>
                <title>Not found</title>
                {style}
            </head>
            <body>
                <h1 style='text-align: center;'>Recurso {rec} no encontrado</h1>
                <img src=/notfound.png alt="Imagen no encontrada" style="display: block; margin: 0 auto;">
            </body>
            </html>


"""

NOT_ALOWED = """
        <!DOCTYPE html>
        <html lang='es'>
        <head>
            <meta charset='UTF-8'>
            <title>Not allowed method</title>
            {style}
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
            {style}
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
            {style}
        </head>
        <body>
            <p>Redirigiendo... <a href={url}>Haz clic aquí si no eres redirigido</a></p>
        </body>
"""