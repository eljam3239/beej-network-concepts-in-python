import socket
import sys

url = str(sys.argv[1])
port = int(sys.argv[2])

s = socket.socket()
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind((url, port))
s.listen()
while True:
    new_conn = s.accept()
    new_socket = new_conn[0]
    #print(new_conn)
    client_address = new_conn[1]
    #print(client_address) 
    res = b""
    
    while True:
        data = new_socket.recv(4096)

        if not data:
            break

        res += data

        # stop once we've received headers + body
        if b"\r\n\r\n" in res:
            break

     
    print("Request: ======================> ", res, sep="\n")
    res_decoded = res.decode("ISO-8859-1")
    decoded = res.decode("ISO-8859-1")

    headers_part, _, body = decoded.partition("\r\n\r\n")

    # first line is: GET / HTTP/1.1
    request_line = headers_part.split("\r\n")[0]

    # split into method, path, version
    method, path, version = request_line.split(" ")

    print("METHOD:", method)
    print("PAYLOAD:", body)
    response = "HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nContent-Length: 6\r\nConnection: close\r\n\r\nHello!\r\n\r\n"

    encoded_response = response.encode("ISO-8859-1")

    new_socket.sendall(encoded_response)
    new_socket.close()
