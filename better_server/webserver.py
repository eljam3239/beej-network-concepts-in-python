import socket
import sys
import os

server_root = os.path.abspath('.')

if __name__ == "__main__":
    s = socket.socket()
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    port = 23202
    
    if len(sys.argv) > 2:
        port = int(sys.argv[2])

    s.bind(('', port))
    s.listen()
    while True:
        new_con, client_address = s.accept()
        while True:

            res = b''

            while True:
                data = new_con.recv(4096)

                if not data:
                    break

                res += data

                if b"\r\n\r\n" in res:
                    break
            if not res:
                break

            res_decoded = res.decode("ISO-8859-1")
            headers_part, _, body = res_decoded.partition("\r\n\r\n")
            #print(headers_part)
            request_line = headers_part.split("\r\n")[0]
            #print(request_line)
            #print(request_line.split(" ")[0:3])
            request_method, path, protocol = request_line.split(" ")
            response = ""
            print(request_method, path, protocol)
            if path == "/":
                files = os.listdir(server_root)

                html = "<html><body><h1>Directory Listing</h1>"

                for file in files:
                    html += f'<a href="/{file}">{file}</a><br>'

                html += "</body></html>"

                html_bytes = html.encode("ISO-8859-1")

                response = (
                    f"HTTP/1.1 200 OK\r\n"
                    f"Content-Type: text/html\r\n"
                    f"Content-Length: {len(html_bytes)}\r\n"
                    f"Connection: keep-alive\r\n\r\n"
                ).encode("ISO-8859-1") + html_bytes 

            else:

                file_path = os.path.sep.join((server_root, path))
                file_path = os.path.abspath(file_path)

                if not file_path.startswith(server_root):
                    response = (
                        "HTTP/1.1 404 Not Found\r\n"
                        "Content-Type: text/plain\r\n"
                        "Content-Length: 13\r\n"
                        "Connection: keep-alive\r\n\r\n"
                        "404 not found"
                    ).encode("ISO-8859-1")
                    new_con.sendall(response)
                    continue

                file = path.split("/")[-1]
                #print(file)

                file_type = file.split('.')[-1] if '.' in file else ""
                #print(file_type)
                if file_type == "html":
                    content_type = "text/html"
                elif file_type == "txt":
                    content_type = "text/plain"
                elif file_type == "jpeg":
                    content_type = "image/jpeg"
                elif file_type == "pdf":
                    content_type = "application/pdf"
                
                try:
                    with open(file_path, "rb") as fp:
                        data = fp.read()   # Read entire file
                        #print(data)
                        headers = (
                            f"HTTP/1.1 200 OK\r\n"
                            f"Content-Type: {content_type}\r\n"
                            f"Content-Length: {len(data)}\r\n"
                            f"Connection: keep-alive\r\n\r\n"
                        ).encode("ISO-8859-1")

                        response = headers + data

                except:
                # File not found or other error
                # TODO send a 404
                    response = (
                        "HTTP/1.1 404 Not Found\r\n"
                        "Content-Type: text/plain\r\n"
                        "Content-Length: 13\r\n"
                        "Connection: keep-alive\r\n\r\n"
                        "404 not found"
                    ).encode("ISO-8859-1")

            new_con.sendall(response)
        new_con.close()

        
        
