import socket
import sys
import os
import time

def system_seconds_since_1900():
    """
    The time server returns the number of seconds since 1900, but Unix
    systems return the number of seconds since 1970. This function
    computes the number of seconds since 1900 on the system.
    """

    # Number of seconds between 1900-01-01 and 1970-01-01
    seconds_delta = 2208988800

    seconds_since_unix_epoch = int(time.time())
    seconds_since_1900_epoch = seconds_since_unix_epoch + seconds_delta

    return seconds_since_1900_epoch

if __name__ == "__main__":
    s = socket.socket()
    port = 37
    address = 'time.nist.gov'

    s.connect((address, port))
    data = s.recv(4096)
    x = int.from_bytes(data, "big")
    s.close()
    y = system_seconds_since_1900()
    print(f"NIST TIME  : {x}")
    print(f"System Time: {system_seconds_since_1900()}")

