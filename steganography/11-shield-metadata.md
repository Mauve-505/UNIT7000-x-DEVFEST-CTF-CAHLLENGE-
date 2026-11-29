> [← All write-ups](../README.md)

# 11. Shield Metadata (Steganography)

**Flag:** `U7{metadata_tells_all_1160d7d9ac}`

### Reconnaissance

The challenge provided a shield emblem named `shield.png`. The description hinted that there was something hidden in the file itself.

### Investigation

I downloaded the image and checked its metadata using ExifTool.

```bash
exiftool shield.png
```

I found a Base64-encoded string in the Comment field. I copied it and decoded it from Base64, which revealed the flag.

### Flag

`U7{metadata_tells_all_1160d7d9ac}`

### Tools Used

- ExifTool
- Base64 decoder

### Conclusion

I checked the image metadata, found the encoded text in the Comment field, and decoded it to get the flag.
