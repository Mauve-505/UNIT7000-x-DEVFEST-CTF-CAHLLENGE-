> [← All write-ups](../README.md)

# 2. Cards are for Nerds (OSINT)

**Flag:** `U7{ilovecards}`

### Reconnaissance

We were given a ZIP file containing 10 screenshots of Magic: The Gathering cards. The goal was to identify each card, get the first letter of its name in order from 01 to 10, and combine the letters to form the flag.

### Investigation

I used Scryfall to search for each card. Some were easy to identify because of their text, artwork, or card details, while others were more difficult.

| Image | Card identification | Letter |
|---|---|---|
| 01 | Indicate | i |
| 02 | Lightning Strike / Lightning Bolt | l |
| 03 | Opt | o |
| 04 | Vampiric Tutor | v |
| 05 | Elvish Mystic | e |
| 06 | Counterspell | c |
| 07 | Identified through the missing-letter pattern | a |
| 08 | Identified through the missing-letter pattern | r |
| 09 | Dark Ritual | d |
| 10 | Identified through the missing-letter pattern | s |

I had trouble identifying images 07, 08, and 10. Image 07 showed a crate with a bloody handprint, image 08 showed people wearing purple suits, and image 10 showed an old man holding a cane in a garden.

After identifying the other cards, the letters I had were:

`ilovec__d_`

The pattern looked like "ilovecards," so I filled in the missing letters: A, R, and S.

### Flag

`U7{ilovecards}`

### Tools Used

- Scryfall
- Web browser
- Google Image search

### Conclusion

I identified most of the cards using Scryfall and their visible details. For the ones I couldn't identify, the letters from the other cards revealed the word "ilovecards," which helped me complete the flag.
