# turn "1.2.3.4" to b'\x01\x02\x03\x04'
def convert_IP_to_bytes(ip_addr):
    output = b''
    nums_array = ip_addr.split('.')
    for num in nums_array:
        output += int(num).to_bytes(1, 'big')
    return output

# ex output: ff 00 ff 01 7f ff 00 01 00 06 0d a2 (ff 00 ff 01 | 7f ff 00 01 | 00 | 06 | 0d a2 )
def generate_pseudo_header(source, dest, protocol, length):
    output = b''
    output += source
    output += dest
    output += b'\x00'
    output += protocol
    output += length.to_bytes(2, 'big')
    return output

def calc_checksum(words):

    total = 0
    for word in words:
        total += word
        total = (total & 0xffff) + (total >> 16) #carry around if sum exceeds 16 bits
    return (~total) & 0xffff  # one's complement

def solve():
    for i in range(10):
        with open(f"tcp_data/tcp_addrs_{i}.txt", "r") as f:
            source, dest = f.read().split(' ')
            source_IP_in_bytes = convert_IP_to_bytes(source)
            dest_IP_in_bytes = convert_IP_to_bytes(dest)
        with open(f"tcp_data/tcp_data_{i}.dat", "rb") as fp:
            tcp_data = fp.read()
            tcp_length = len(tcp_data)  
        pseudo_header = generate_pseudo_header(
            source_IP_in_bytes,
            dest_IP_in_bytes,
            b'\x06',
            tcp_length
        )

        # 3. Get checksum from original header (this is an int)
        og_checksum = tcp_data[16:18]

        # 4. Generate a version of that header and TCP data where the checksum is set to zero
        tcp_zero_cksum = tcp_data[:16] + b'\x00\x00' + tcp_data[18:]

        # 5. Do the checksum
        if len(tcp_zero_cksum) % 2 == 1:
            tcp_zero_cksum += b'\x00'
        data = pseudo_header+tcp_zero_cksum
        offset = 0   # byte offset into data
        words = []
        while offset < len(data):        # Slice 2 bytes out and get their value:
            word = int.from_bytes(data[offset:offset + 2], "big")
            words.append(word)
            offset += 2   # Go to the next 2-byte value
        checksum = calc_checksum(words)
        passed = False
        og_checksum_int = int.from_bytes(og_checksum, "big")
        if checksum == og_checksum_int:
            passed = True
        print(checksum, og_checksum_int, passed)

solve()
