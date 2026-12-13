def xor_cipher(data, key):
    result = bytearray()
    klen = len(key)
    for i, b in enumerate(data):
        result.append(b ^ key[i % klen])
    return bytes(result)
