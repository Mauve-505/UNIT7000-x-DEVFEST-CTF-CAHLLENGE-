> [← All write-ups](../README.md)

# 10. Phalanx Cipher (Cryptography)

**Flag:** `U7{short_keys_fall_35721d7ad7}`

### Reconnaissance

The challenge gave us a hexadecimal ciphertext encrypted using a short repeating XOR key. It also gave us a known plaintext prefix because every UNIT7000 flag starts with `U7{`.

Ciphertext:

```text
c93500ef6a14ee7624f76702ef5d1dfd6e17c3314eab304af8351af83506
```

### Exploitation

Since we knew the plaintext started with `U7{`, we used those first three characters to recover the beginning of the XOR key.

We then tried short repeating key lengths until the decrypted text became readable.

Recovered key:

```text
9c 02 7b
```

I used Python to decrypt the ciphertext:

```python
cipher = bytes.fromhex(
    "c93500ef6a14ee7624f76702ef5d1dfd6e17c3314eab304af8351af83506"
)

key = bytes.fromhex("9c027b")

plaintext = bytes(c ^ key[i % len(key)] for i, c in enumerate(cipher))

print(plaintext.decode())
```

The output revealed the flag.

### Flag

`U7{short_keys_fall_35721d7ad7}`

### Tools Used

- Python
- XOR
- Hex decoding

### Conclusion

I used the known `U7{` prefix to recover the repeating XOR key, then decrypted the ciphertext to get the flag.
