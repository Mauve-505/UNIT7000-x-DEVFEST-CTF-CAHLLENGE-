> [← All write-ups](../README.md)

# 14. Whispers in the Wire (Forensics)

**Flag:** `U7{dn5_15_n0t_ju5t_f0r_n4m35}`

### Reconnaissance

I opened the PCAP file in Wireshark and checked the network traffic. Most of it looked like normal HTTPS traffic, but I noticed unusual DNS queries and one HTTP request to `203.0.113.50`.

### Investigation

I checked the ICMP traffic first, but the payloads were just normal ping patterns.

Next, I looked through the DNS queries and noticed unusual domains with numbered subdomains that seemed to contain hidden data. One of them decoded into a decoy flag, so I continued with the other domain.

I decoded the DNS data, but it needed another layer. I then checked the HTTP traffic and found an `X-Session` header containing:

```text
c4ptur3d
```

I used it as the XOR key to decode the hidden data and retrieve the actual flag.

### Flag

`U7{dn5_15_n0t_ju5t_f0r_n4m35}`

### Tools Used

- Wireshark
- Base64 decoder
- Base32 decoder
- Python (XOR decoding)

### Conclusion

I found suspicious DNS queries in the PCAP, decoded the hidden data, and used the key from the HTTP response to recover the flag.
