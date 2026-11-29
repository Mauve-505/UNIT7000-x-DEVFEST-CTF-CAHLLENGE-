> [← All write-ups](../README.md)

# 4. TheFounder (OSINT)

**Flag:** `hunt{p0w3r_b3l0ngs_2d_p30pl3_th4t_t4k3_it}`

**Slug:** `whoishuntsman`  
**Category:** OSINT  
**Difficulty:** Easy  
**Points:** 150

### Reconnaissance

The challenge description mentioned a founder, a hidden secret, and an interactive terminal. The slug `whoishuntsman` led me to search for HuntsmanSec.

I found the GitHub profile:

https://github.com/HuntsmanSec

### Investigation

I checked the profile and found a repository named `HuntsmanSec.github.io`, which hosted the founder's website.

- Repository: https://github.com/HuntsmanSec/HuntsmanSec.github.io
- Website: https://huntsmansec.github.io/

The website had an interactive terminal.

### Exploitation

I opened the terminal and used `ls` to check the available files.

```bash
ls
```

It showed `flag.txt`, so I read it using:

```bash
cat flag.txt
```

The terminal displayed the flag.

### Flag

`hunt{p0w3r_b3l0ngs_2d_p30pl3_th4t_t4k3_it}`

### Tools Used

- Web browser
- GitHub
- Terminal (`ls`, `cat`)

### Conclusion

I followed the `whoishuntsman` clue to HuntsmanSec's GitHub profile, found the website, and used its built-in terminal to read `flag.txt`.
