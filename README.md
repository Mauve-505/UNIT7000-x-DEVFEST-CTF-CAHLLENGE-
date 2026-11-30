# UNIT7000 DevFest CTF — Write-ups

Write-ups for the UNIT7000 × DevFest CTF, organized into one folder per category. Each folder has a short index and one Markdown file per challenge, covering reconnaissance, the solution, the flag, tools used, and a conclusion.

## Categories

- [Command Injection](command-injection/) — 1 challenge
- [Cryptography](cryptography/) — 1 challenge
- [Network Forensics](forensics/) — 1 challenge
- [Misc](misc/) — 2 challenges
- [OSINT](osint/) — 4 challenges
- [Steganography](steganography/) — 1 challenge
- [Web](web/) — 4 challenges

## All challenges

| # | Challenge | Category | Flag |
|---|-----------|----------|------|
| 01 | [New Business Venture](osint/01-new-business-venture.md) | OSINT | `U7{28ARCTRADING_09461090951}` |
| 02 | [Cards are for Nerds](osint/02-cards-are-for-nerds.md) | OSINT | `U7{ilovecards}` |
| 03 | [Gatekeeper](command-injection/03-gatekeeper.md) | Command Injection | `U7{shells_hide_in_strings_23cce00fc7}` |
| 04 | [TheFounder](osint/04-thefounder.md) | OSINT | `hunt{p0w3r_b3l0ngs_2d_p30pl3_th4t_t4k3_it}` |
| 05 | [Roster Leak](web/05-roster-leak.md) | Web | `U7{authz_is_per_object_61b5d37df0}` |
| 06 | [Fort Pilar Archive](web/06-fort-pilar-archive.md) | Web | `U7{filters_are_not_paths_56711f5363}` |
| 07 | [Vinta Dispatch](web/07-vinta-dispatch.md) | Web | `U7{never_trust_the_client_ba8c5c57f6}` |
| 08 | [Field Notebook](osint/08-field-notebook.md) | OSINT / Geolocation | `U7{tinago_illigan}` |
| 09 | [Shield Wall](web/09-shield-wall.md) | Web | `U7{unsigned_means_untrusted_4adfb8645b}` |
| 10 | [Phalanx Cipher](cryptography/10-phalanx-cipher.md) | Cryptography | `U7{short_keys_fall_35721d7ad7}` |
| 11 | [Shield Metadata](steganography/11-shield-metadata.md) | Steganography | `U7{metadata_tells_all_1160d7d9ac}` |
| 12 | [To Print or Not to Print](misc/12-to-print-or-not-to-print.md) | Misc / Esoteric Programming | `U7{4ll_th3_w0rld5_4_st4g3}` |
| 13 | [HEXtravaganza](misc/13-hextravaganza.md) | Misc | `U7{f4k3_3ncrypt10n_1s_n0t_r34l}` |
| 14 | [Whispers in the Wire](forensics/14-whispers-in-the-wire.md) | Network Forensics | `U7{dn5_15_n0t_ju5t_f0r_n4m35}` |

## Solver scripts

A couple of write-ups include the small scripts used to solve them:

- `web/09-shield-wall/solve.py`
- `cryptography/10-phalanx-cipher/solve.py`
