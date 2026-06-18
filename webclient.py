import socket
import sys

url = str(sys.argv[1])
port = int(sys.argv[2])
s = socket.socket()
s.connect((url, port))

# payload
payload = "fuck"
payload_bytes = 4


 # build request
request = f"GET / HTTP/1.1\r\nHost: {url}\r\nContent-Type: text/plain\r\nContent-Length: {payload_bytes}\r\nConnection: close\r\n\r\n{payload}"
#print(request)
# send a request
s.sendall(request.encode("ISO-8859-1"))

# receive a response
res = b""

while True:
    data = s.recv(4096)
    if not data:
        break
    res += data

s.close()

decoded_response = res.decode("ISO-8859-1")
headers, _, body = decoded_response.partition('\r\n\r\n')
#print(headers)
print(headers, body, sep="\n")

