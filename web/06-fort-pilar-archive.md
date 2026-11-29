> [← All write-ups](../README.md)

# 6. Fort Pilar Archive (Web)

**Flag:** `U7{filters_are_not_paths_56711f5363}`

### Reconnaissance

I opened the challenge website and checked its document viewer. It used a `view.php` page with a `doc` parameter to retrieve documents.

### Exploitation

I tried changing the `doc` parameter to access the flag file.

Payload:

```text
....//flag.txt
```

I used it in the following URL:

https://69b1967aea2e.unit7000.site/view.php?doc=....//flag.txt

The page returned the contents of the flag file.

### Flag

`U7{filters_are_not_paths_56711f5363}`

### Tools Used

- Web browser
- URL manipulation

### Conclusion

I modified the document parameter using `....//flag.txt` and was able to retrieve the flag.
