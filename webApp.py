import socket

class webApp:
    def __init__ (self, hostname, port):

        server_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((hostname, port))

        server_socket.listen(5)

        print("Servidor iniciado en http://localhost:{port}/".format(port=port))
        try:
            while True:
                (recv_socket, address) = server_socket.accept()
                print("Conexión establecida con", address)
                req = recv_socket.recv(8*1024).decode('utf8')
                print(req)
                parsedReq = self.parse(req)
                (state, headers, body) = self.process(parsedReq)
                print("Answering back...")
                if parsedReq["resource"] == '/favicon.ico':
                    favicon = open("favicon.ico", "rb")
                    ans = favicon.read()
                    resp = "HTTP/1.1 {state} \r\n {headers} \r\n\r\n".format(
                        state=state, headers=headers).encode('utf8')
                    recv_socket.send(resp + ans)
                else:
                    resp = ("HTTP/1.1 {state}\r\n{headers}\r\n\r\n<html><body>{body} "
                            "</body></html>").format(state=state, headers=headers, body=body).encode('utf8')
                    print(resp)
                    recv_socket.send(resp)
                recv_socket.close()
        except KeyboardInterrupt:
            print("Closing server...")
            server_socket.close()


    def parse (self, req):
        print("Parse: Returning None")
        return {"method": None, "resource": None, "body": None}

    def process (self, parsedReq):

        print("Process: Returning 200 OK message")
        return "200 OK", "", "<html><body><h1> Funciona!</h1></body></html>"


if __name__ == "__main__":
    app = webApp("localhost", 1234)

