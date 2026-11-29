cipher = bytes.fromhex(
    "c93500ef6a14ee7624f76702ef5d1dfd6e17c3314eab304af8351af83506"
)

key = bytes.fromhex("9c027b")

plaintext = bytes(c ^ key[i % len(key)] for i, c in enumerate(cipher))

print(plaintext.decode())