> [← All write-ups](../README.md)

# 5. Roster Leak (Web)

**Flag:** `U7{authz_is_per_object_61b5d37df0}`

### Reconnaissance

I opened the challenge website and checked the requests in Developer Tools under the Network tab.

I noticed a request to:

```http
GET /api/users/7
```

I checked the response and found that my own account was user ID 7.

### Enumeration

I started checking the API using different user IDs, going from 7 down to 1.

```text
/api/users/6
/api/users/5
/api/users/4
/api/users/3
/api/users/2
/api/users/1
```

I compared the responses until I found the information needed to solve the challenge.

### Flag

`U7{authz_is_per_object_61b5d37df0}`

### Tools Used

- Browser Developer Tools
- Network tab
- API inspection

### Conclusion

I found the user API through the Network tab, identified my account as ID 7, and checked the other user IDs down to 1. Comparing the responses led me to the flag.
