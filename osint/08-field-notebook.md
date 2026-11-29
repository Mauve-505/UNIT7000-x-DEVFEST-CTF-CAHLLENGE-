> [← All write-ups](../README.md)

# 8. Field Notebook (OSINT / Geolocation)

**Flag:** `U7{tinago_illigan}`

### Challenge Description

We were given six lines of coordinates and location codes from the Philippines. The goal was to identify the city or municipality for each location, take their first letters in order, and form a word. The final flag format was `U7{word_city}`.

### Reconnaissance

The challenge provided six locations in different formats:

```text
1. 51P YN 18972 43423
2. w9zjhb4sy
3. PK13op20LS
4. 51P 303588 1613490
5. 6QR7456C+WQ
6. $GPGGA,063012.00,1449.8840,N,12017.0100,E,1,09,0.9,11.4,M,47.1,M,,*54
```

We investigated each location and used the first letter of each city or municipality to form a word.

### Investigation

After solving the six locations, the letters spelled `TINAGO`.

We searched for the word online, but at first, we weren't getting anywhere. I remembered Tinago Falls, so we searched for it instead and connected it to Iligan.

That gave us the city needed to complete the flag.

### Flag

`U7{tinago_illigan}`

### Tools Used

- Web browser
- Google Search
- Location searches

### Conclusion

We solved the six locations, took their first letters to form `TINAGO`, and used Tinago Falls to find Iligan and complete the flag.
