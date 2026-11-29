> [← All write-ups](../README.md)

# 13. HEXtravaganza (Misc)

**Flag:** `U7{f4k3_3ncrypt10n_1s_n0t_r34l}`

### Challenge Description

The ZIP file supposedly had a password, even though I didn't remember setting one. The README opened normally, so it contained clues on what to do.

### Investigation

I decoded the README's clues.

The first clue was Base64, and it mentioned:

> Maybe the password is the friends we made along the way?

The second clue needed Base64 decoding followed by ROT13.

Another clue said:

> My favorite number is 08, but why does my ZIP hex have two 09's?

### Exploitation

I opened the ZIP in a hex editor and found the two `09` values mentioned in the README.

I replaced both `09` values with `08`, saved the file, and reopened the ZIP. It no longer asked for a password, so I was able to extract the contents and get the flag.

### Flag

`U7{f4k3_3ncrypt10n_1s_n0t_r34l}`

### Tools Used

- Base64 decoder
- ROT13 decoder
- Hex editor
- ZIP archive

### Conclusion

I followed the README clues, decoded the text, then edited the ZIP's hexadecimal values. Changing both `09` values to `08` removed the password restriction and let me extract the flag.
