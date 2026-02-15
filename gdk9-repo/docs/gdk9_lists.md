# GDK9 Unicode Character Lists (English + Russian)

Maintainable, modular tables of Unicode characters relevant to English (Latin) and Russian (Cyrillic). Arabic and Chinese are intentionally excluded.

**Purpose**
- Provide canonical, human-readable character inventories for parsing, validation, and normalization.
- Keep tables modular so subsets can be used independently.

**Inclusions**
- English Latin letters (A-Z, a-z)
- Russian Cyrillic letters (uppercase and lowercase)
- Digits, punctuation, and symbols commonly used with English and Russian

**Exclusions**
- Arabic, Chinese, and other scripts
- Extended Latin letter inventories beyond basic English usage
- Extended Cyrillic letters not used in standard Russian

**Columns**
- `Char`: the literal character
- `Code Point`: Unicode code point in `U+XXXX`
- `Unicode Name`: official Unicode name
- `Block`: Unicode block
- `Notes`: usage or category hints

**Normalization Notes**
- Canonical equivalence should use Unicode NFC.
- The list includes both ASCII hyphen-minus `-` and typographic dashes `–` and `—`.
- In Russian text, the `Ё/ё` letters are included and should not be stripped.

---

## Latin Letters (English)

### Latin Uppercase A-Z
| Char | Code Point | Unicode Name | Block | Notes |
|---|---|---|---|---|
| A | U+0041 | LATIN CAPITAL LETTER A | Basic Latin | English uppercase |
| B | U+0042 | LATIN CAPITAL LETTER B | Basic Latin | English uppercase |
| C | U+0043 | LATIN CAPITAL LETTER C | Basic Latin | English uppercase |
| D | U+0044 | LATIN CAPITAL LETTER D | Basic Latin | English uppercase |
| E | U+0045 | LATIN CAPITAL LETTER E | Basic Latin | English uppercase |
| F | U+0046 | LATIN CAPITAL LETTER F | Basic Latin | English uppercase |
| G | U+0047 | LATIN CAPITAL LETTER G | Basic Latin | English uppercase |
| H | U+0048 | LATIN CAPITAL LETTER H | Basic Latin | English uppercase |
| I | U+0049 | LATIN CAPITAL LETTER I | Basic Latin | English uppercase |
| J | U+004A | LATIN CAPITAL LETTER J | Basic Latin | English uppercase |
| K | U+004B | LATIN CAPITAL LETTER K | Basic Latin | English uppercase |
| L | U+004C | LATIN CAPITAL LETTER L | Basic Latin | English uppercase |
| M | U+004D | LATIN CAPITAL LETTER M | Basic Latin | English uppercase |
| N | U+004E | LATIN CAPITAL LETTER N | Basic Latin | English uppercase |
| O | U+004F | LATIN CAPITAL LETTER O | Basic Latin | English uppercase |
| P | U+0050 | LATIN CAPITAL LETTER P | Basic Latin | English uppercase |
| Q | U+0051 | LATIN CAPITAL LETTER Q | Basic Latin | English uppercase |
| R | U+0052 | LATIN CAPITAL LETTER R | Basic Latin | English uppercase |
| S | U+0053 | LATIN CAPITAL LETTER S | Basic Latin | English uppercase |
| T | U+0054 | LATIN CAPITAL LETTER T | Basic Latin | English uppercase |
| U | U+0055 | LATIN CAPITAL LETTER U | Basic Latin | English uppercase |
| V | U+0056 | LATIN CAPITAL LETTER V | Basic Latin | English uppercase |
| W | U+0057 | LATIN CAPITAL LETTER W | Basic Latin | English uppercase |
| X | U+0058 | LATIN CAPITAL LETTER X | Basic Latin | English uppercase |
| Y | U+0059 | LATIN CAPITAL LETTER Y | Basic Latin | English uppercase |
| Z | U+005A | LATIN CAPITAL LETTER Z | Basic Latin | English uppercase |

### Latin Lowercase a-z
| Char | Code Point | Unicode Name | Block | Notes |
|---|---|---|---|---|
| a | U+0061 | LATIN SMALL LETTER A | Basic Latin | English lowercase |
| b | U+0062 | LATIN SMALL LETTER B | Basic Latin | English lowercase |
| c | U+0063 | LATIN SMALL LETTER C | Basic Latin | English lowercase |
| d | U+0064 | LATIN SMALL LETTER D | Basic Latin | English lowercase |
| e | U+0065 | LATIN SMALL LETTER E | Basic Latin | English lowercase |
| f | U+0066 | LATIN SMALL LETTER F | Basic Latin | English lowercase |
| g | U+0067 | LATIN SMALL LETTER G | Basic Latin | English lowercase |
| h | U+0068 | LATIN SMALL LETTER H | Basic Latin | English lowercase |
| i | U+0069 | LATIN SMALL LETTER I | Basic Latin | English lowercase |
| j | U+006A | LATIN SMALL LETTER J | Basic Latin | English lowercase |
| k | U+006B | LATIN SMALL LETTER K | Basic Latin | English lowercase |
| l | U+006C | LATIN SMALL LETTER L | Basic Latin | English lowercase |
| m | U+006D | LATIN SMALL LETTER M | Basic Latin | English lowercase |
| n | U+006E | LATIN SMALL LETTER N | Basic Latin | English lowercase |
| o | U+006F | LATIN SMALL LETTER O | Basic Latin | English lowercase |
| p | U+0070 | LATIN SMALL LETTER P | Basic Latin | English lowercase |
| q | U+0071 | LATIN SMALL LETTER Q | Basic Latin | English lowercase |
| r | U+0072 | LATIN SMALL LETTER R | Basic Latin | English lowercase |
| s | U+0073 | LATIN SMALL LETTER S | Basic Latin | English lowercase |
| t | U+0074 | LATIN SMALL LETTER T | Basic Latin | English lowercase |
| u | U+0075 | LATIN SMALL LETTER U | Basic Latin | English lowercase |
| v | U+0076 | LATIN SMALL LETTER V | Basic Latin | English lowercase |
| w | U+0077 | LATIN SMALL LETTER W | Basic Latin | English lowercase |
| x | U+0078 | LATIN SMALL LETTER X | Basic Latin | English lowercase |
| y | U+0079 | LATIN SMALL LETTER Y | Basic Latin | English lowercase |
| z | U+007A | LATIN SMALL LETTER Z | Basic Latin | English lowercase |

### Digits 0-9
| Char | Code Point | Unicode Name | Block | Notes |
|---|---|---|---|---|
| 0 | U+0030 | DIGIT ZERO | Basic Latin | ASCII digit |
| 1 | U+0031 | DIGIT ONE | Basic Latin | ASCII digit |
| 2 | U+0032 | DIGIT TWO | Basic Latin | ASCII digit |
| 3 | U+0033 | DIGIT THREE | Basic Latin | ASCII digit |
| 4 | U+0034 | DIGIT FOUR | Basic Latin | ASCII digit |
| 5 | U+0035 | DIGIT FIVE | Basic Latin | ASCII digit |
| 6 | U+0036 | DIGIT SIX | Basic Latin | ASCII digit |
| 7 | U+0037 | DIGIT SEVEN | Basic Latin | ASCII digit |
| 8 | U+0038 | DIGIT EIGHT | Basic Latin | ASCII digit |
| 9 | U+0039 | DIGIT NINE | Basic Latin | ASCII digit |

---

## Special Characters (Latin)

### Basic ASCII Punctuation and Symbols
| Char | Code Point | Unicode Name | Block | Notes |
|---|---|---|---|---|
| (space) | U+0020 | SPACE | Basic Latin | word separator |
| ! | U+0021 | EXCLAMATION MARK | Basic Latin | punctuation |
| " | U+0022 | QUOTATION MARK | Basic Latin | punctuation |
| # | U+0023 | NUMBER SIGN | Basic Latin | symbol |
| $ | U+0024 | DOLLAR SIGN | Basic Latin | currency |
| % | U+0025 | PERCENT SIGN | Basic Latin | symbol |
| & | U+0026 | AMPERSAND | Basic Latin | symbol |
| ' | U+0027 | APOSTROPHE | Basic Latin | punctuation |
| ( | U+0028 | LEFT PARENTHESIS | Basic Latin | punctuation |
| ) | U+0029 | RIGHT PARENTHESIS | Basic Latin | punctuation |
| * | U+002A | ASTERISK | Basic Latin | symbol |
| + | U+002B | PLUS SIGN | Basic Latin | math |
| , | U+002C | COMMA | Basic Latin | punctuation |
| - | U+002D | HYPHEN-MINUS | Basic Latin | punctuation |
| . | U+002E | FULL STOP | Basic Latin | punctuation |
| / | U+002F | SOLIDUS | Basic Latin | punctuation |
| : | U+003A | COLON | Basic Latin | punctuation |
| ; | U+003B | SEMICOLON | Basic Latin | punctuation |
| < | U+003C | LESS-THAN SIGN | Basic Latin | math |
| = | U+003D | EQUALS SIGN | Basic Latin | math |
| > | U+003E | GREATER-THAN SIGN | Basic Latin | math |
| ? | U+003F | QUESTION MARK | Basic Latin | punctuation |
| @ | U+0040 | COMMERCIAL AT | Basic Latin | symbol |
| [ | U+005B | LEFT SQUARE BRACKET | Basic Latin | punctuation |
| \ | U+005C | REVERSE SOLIDUS | Basic Latin | punctuation |
| ] | U+005D | RIGHT SQUARE BRACKET | Basic Latin | punctuation |
| ^ | U+005E | CIRCUMFLEX ACCENT | Basic Latin | symbol |
| _ | U+005F | LOW LINE | Basic Latin | symbol |
| ` | U+0060 | GRAVE ACCENT | Basic Latin | symbol |
| { | U+007B | LEFT CURLY BRACKET | Basic Latin | punctuation |
| | | U+007C | VERTICAL LINE | Basic Latin | symbol |
| } | U+007D | RIGHT CURLY BRACKET | Basic Latin | punctuation |
| ~ | U+007E | TILDE | Basic Latin | symbol |

### Latin-1 Supplement Symbols (Non-Letters)
| Char | Code Point | Unicode Name | Block | Notes |
|---|---|---|---|---|
| (nbsp) | U+00A0 | NO-BREAK SPACE | Latin-1 Supplement | non-breaking space |
| ¢ | U+00A2 | CENT SIGN | Latin-1 Supplement | currency |
| £ | U+00A3 | POUND SIGN | Latin-1 Supplement | currency |
| ¤ | U+00A4 | CURRENCY SIGN | Latin-1 Supplement | currency |
| ¥ | U+00A5 | YEN SIGN | Latin-1 Supplement | currency |
| ¦ | U+00A6 | BROKEN BAR | Latin-1 Supplement | symbol |
| § | U+00A7 | SECTION SIGN | Latin-1 Supplement | symbol |
| ¨ | U+00A8 | DIAERESIS | Latin-1 Supplement | diacritic symbol |
| © | U+00A9 | COPYRIGHT SIGN | Latin-1 Supplement | legal |
| ª | U+00AA | FEMININE ORDINAL INDICATOR | Latin-1 Supplement | symbol |
| « | U+00AB | LEFT-POINTING DOUBLE ANGLE QUOTATION MARK | Latin-1 Supplement | punctuation |
| ¬ | U+00AC | NOT SIGN | Latin-1 Supplement | logic |
| (shy) | U+00AD | SOFT HYPHEN | Latin-1 Supplement | invisible unless line-break |
| ® | U+00AE | REGISTERED SIGN | Latin-1 Supplement | legal |
| ¯ | U+00AF | MACRON | Latin-1 Supplement | diacritic symbol |
| ° | U+00B0 | DEGREE SIGN | Latin-1 Supplement | measurement |
| ± | U+00B1 | PLUS-MINUS SIGN | Latin-1 Supplement | math |
| ² | U+00B2 | SUPERSCRIPT TWO | Latin-1 Supplement | math |
| ³ | U+00B3 | SUPERSCRIPT THREE | Latin-1 Supplement | math |
| ´ | U+00B4 | ACUTE ACCENT | Latin-1 Supplement | diacritic symbol |
| µ | U+00B5 | MICRO SIGN | Latin-1 Supplement | measurement |
| ¶ | U+00B6 | PILCROW SIGN | Latin-1 Supplement | symbol |
| · | U+00B7 | MIDDLE DOT | Latin-1 Supplement | punctuation |
| ¸ | U+00B8 | CEDILLA | Latin-1 Supplement | diacritic symbol |
| ¹ | U+00B9 | SUPERSCRIPT ONE | Latin-1 Supplement | math |
| º | U+00BA | MASCULINE ORDINAL INDICATOR | Latin-1 Supplement | symbol |
| » | U+00BB | RIGHT-POINTING DOUBLE ANGLE QUOTATION MARK | Latin-1 Supplement | punctuation |
| ¼ | U+00BC | VULGAR FRACTION ONE QUARTER | Latin-1 Supplement | fraction |
| ½ | U+00BD | VULGAR FRACTION ONE HALF | Latin-1 Supplement | fraction |
| ¾ | U+00BE | VULGAR FRACTION THREE QUARTERS | Latin-1 Supplement | fraction |
| ¿ | U+00BF | INVERTED QUESTION MARK | Latin-1 Supplement | punctuation |
| × | U+00D7 | MULTIPLICATION SIGN | Latin-1 Supplement | math |
| ÷ | U+00F7 | DIVISION SIGN | Latin-1 Supplement | math |

### Common Typographic Punctuation (General Punctuation)
| Char | Code Point | Unicode Name | Block | Notes |
|---|---|---|---|---|
| – | U+2013 | EN DASH | General Punctuation | punctuation |
| — | U+2014 | EM DASH | General Punctuation | punctuation |
| ‘ | U+2018 | LEFT SINGLE QUOTATION MARK | General Punctuation | punctuation |
| ’ | U+2019 | RIGHT SINGLE QUOTATION MARK | General Punctuation | punctuation |
| “ | U+201C | LEFT DOUBLE QUOTATION MARK | General Punctuation | punctuation |
| ” | U+201D | RIGHT DOUBLE QUOTATION MARK | General Punctuation | punctuation |
| • | U+2022 | BULLET | General Punctuation | list marker |
| … | U+2026 | HORIZONTAL ELLIPSIS | General Punctuation | punctuation |

### Whitespace and Controls (Common)
| Char | Code Point | Unicode Name | Block | Notes |
|---|---|---|---|---|
| (tab) | U+0009 | CHARACTER TABULATION | C0 Controls | horizontal tab |
| (lf) | U+000A | LINE FEED | C0 Controls | newline |
| (cr) | U+000D | CARRIAGE RETURN | C0 Controls | carriage return |

---

## Cyrillic Letters (Russian)

### Cyrillic Uppercase (Russian Alphabet)
| Char | Code Point | Unicode Name | Block | Notes |
|---|---|---|---|---|
| А | U+0410 | CYRILLIC CAPITAL LETTER A | Cyrillic | Russian uppercase |
| Б | U+0411 | CYRILLIC CAPITAL LETTER BE | Cyrillic | Russian uppercase |
| В | U+0412 | CYRILLIC CAPITAL LETTER VE | Cyrillic | Russian uppercase |
| Г | U+0413 | CYRILLIC CAPITAL LETTER GHE | Cyrillic | Russian uppercase |
| Д | U+0414 | CYRILLIC CAPITAL LETTER DE | Cyrillic | Russian uppercase |
| Е | U+0415 | CYRILLIC CAPITAL LETTER IE | Cyrillic | Russian uppercase |
| Ё | U+0401 | CYRILLIC CAPITAL LETTER IO | Cyrillic | Russian uppercase |
| Ж | U+0416 | CYRILLIC CAPITAL LETTER ZHE | Cyrillic | Russian uppercase |
| З | U+0417 | CYRILLIC CAPITAL LETTER ZE | Cyrillic | Russian uppercase |
| И | U+0418 | CYRILLIC CAPITAL LETTER I | Cyrillic | Russian uppercase |
| Й | U+0419 | CYRILLIC CAPITAL LETTER SHORT I | Cyrillic | Russian uppercase |
| К | U+041A | CYRILLIC CAPITAL LETTER KA | Cyrillic | Russian uppercase |
| Л | U+041B | CYRILLIC CAPITAL LETTER EL | Cyrillic | Russian uppercase |
| М | U+041C | CYRILLIC CAPITAL LETTER EM | Cyrillic | Russian uppercase |
| Н | U+041D | CYRILLIC CAPITAL LETTER EN | Cyrillic | Russian uppercase |
| О | U+041E | CYRILLIC CAPITAL LETTER O | Cyrillic | Russian uppercase |
| П | U+041F | CYRILLIC CAPITAL LETTER PE | Cyrillic | Russian uppercase |
| Р | U+0420 | CYRILLIC CAPITAL LETTER ER | Cyrillic | Russian uppercase |
| С | U+0421 | CYRILLIC CAPITAL LETTER ES | Cyrillic | Russian uppercase |
| Т | U+0422 | CYRILLIC CAPITAL LETTER TE | Cyrillic | Russian uppercase |
| У | U+0423 | CYRILLIC CAPITAL LETTER U | Cyrillic | Russian uppercase |
| Ф | U+0424 | CYRILLIC CAPITAL LETTER EF | Cyrillic | Russian uppercase |
| Х | U+0425 | CYRILLIC CAPITAL LETTER HA | Cyrillic | Russian uppercase |
| Ц | U+0426 | CYRILLIC CAPITAL LETTER TSE | Cyrillic | Russian uppercase |
| Ч | U+0427 | CYRILLIC CAPITAL LETTER CHE | Cyrillic | Russian uppercase |
| Ш | U+0428 | CYRILLIC CAPITAL LETTER SHA | Cyrillic | Russian uppercase |
| Щ | U+0429 | CYRILLIC CAPITAL LETTER SHCHA | Cyrillic | Russian uppercase |
| Ъ | U+042A | CYRILLIC CAPITAL LETTER HARD SIGN | Cyrillic | Russian uppercase |
| Ы | U+042B | CYRILLIC CAPITAL LETTER YERU | Cyrillic | Russian uppercase |
| Ь | U+042C | CYRILLIC CAPITAL LETTER SOFT SIGN | Cyrillic | Russian uppercase |
| Э | U+042D | CYRILLIC CAPITAL LETTER E | Cyrillic | Russian uppercase |
| Ю | U+042E | CYRILLIC CAPITAL LETTER YU | Cyrillic | Russian uppercase |
| Я | U+042F | CYRILLIC CAPITAL LETTER YA | Cyrillic | Russian uppercase |

### Cyrillic Lowercase (Russian Alphabet)
| Char | Code Point | Unicode Name | Block | Notes |
|---|---|---|---|---|
| а | U+0430 | CYRILLIC SMALL LETTER A | Cyrillic | Russian lowercase |
| б | U+0431 | CYRILLIC SMALL LETTER BE | Cyrillic | Russian lowercase |
| в | U+0432 | CYRILLIC SMALL LETTER VE | Cyrillic | Russian lowercase |
| г | U+0433 | CYRILLIC SMALL LETTER GHE | Cyrillic | Russian lowercase |
| д | U+0434 | CYRILLIC SMALL LETTER DE | Cyrillic | Russian lowercase |
| е | U+0435 | CYRILLIC SMALL LETTER IE | Cyrillic | Russian lowercase |
| ё | U+0451 | CYRILLIC SMALL LETTER IO | Cyrillic | Russian lowercase |
| ж | U+0436 | CYRILLIC SMALL LETTER ZHE | Cyrillic | Russian lowercase |
| з | U+0437 | CYRILLIC SMALL LETTER ZE | Cyrillic | Russian lowercase |
| и | U+0438 | CYRILLIC SMALL LETTER I | Cyrillic | Russian lowercase |
| й | U+0439 | CYRILLIC SMALL LETTER SHORT I | Cyrillic | Russian lowercase |
| к | U+043A | CYRILLIC SMALL LETTER KA | Cyrillic | Russian lowercase |
| л | U+043B | CYRILLIC SMALL LETTER EL | Cyrillic | Russian lowercase |
| м | U+043C | CYRILLIC SMALL LETTER EM | Cyrillic | Russian lowercase |
| н | U+043D | CYRILLIC SMALL LETTER EN | Cyrillic | Russian lowercase |
| о | U+043E | CYRILLIC SMALL LETTER O | Cyrillic | Russian lowercase |
| п | U+043F | CYRILLIC SMALL LETTER PE | Cyrillic | Russian lowercase |
| р | U+0440 | CYRILLIC SMALL LETTER ER | Cyrillic | Russian lowercase |
| с | U+0441 | CYRILLIC SMALL LETTER ES | Cyrillic | Russian lowercase |
| т | U+0442 | CYRILLIC SMALL LETTER TE | Cyrillic | Russian lowercase |
| у | U+0443 | CYRILLIC SMALL LETTER U | Cyrillic | Russian lowercase |
| ф | U+0444 | CYRILLIC SMALL LETTER EF | Cyrillic | Russian lowercase |
| х | U+0445 | CYRILLIC SMALL LETTER HA | Cyrillic | Russian lowercase |
| ц | U+0446 | CYRILLIC SMALL LETTER TSE | Cyrillic | Russian lowercase |
| ч | U+0447 | CYRILLIC SMALL LETTER CHE | Cyrillic | Russian lowercase |
| ш | U+0448 | CYRILLIC SMALL LETTER SHA | Cyrillic | Russian lowercase |
| щ | U+0449 | CYRILLIC SMALL LETTER SHCHA | Cyrillic | Russian lowercase |
| ъ | U+044A | CYRILLIC SMALL LETTER HARD SIGN | Cyrillic | Russian lowercase |
| ы | U+044B | CYRILLIC SMALL LETTER YERU | Cyrillic | Russian lowercase |
| ь | U+044C | CYRILLIC SMALL LETTER SOFT SIGN | Cyrillic | Russian lowercase |
| э | U+044D | CYRILLIC SMALL LETTER E | Cyrillic | Russian lowercase |
| ю | U+044E | CYRILLIC SMALL LETTER YU | Cyrillic | Russian lowercase |
| я | U+044F | CYRILLIC SMALL LETTER YA | Cyrillic | Russian lowercase |

### Russian Punctuation and Symbols (Common)
| Char | Code Point | Unicode Name | Block | Notes |
|---|---|---|---|---|
| № | U+2116 | NUMERO SIGN | Letterlike Symbols | Russian numbering |
| ₽ | U+20BD | RUBLE SIGN | Currency Symbols | currency |
| « | U+00AB | LEFT-POINTING DOUBLE ANGLE QUOTATION MARK | Latin-1 Supplement | quotation |
| » | U+00BB | RIGHT-POINTING DOUBLE ANGLE QUOTATION MARK | Latin-1 Supplement | quotation |
| — | U+2014 | EM DASH | General Punctuation | punctuation |
| … | U+2026 | HORIZONTAL ELLIPSIS | General Punctuation | punctuation |

---

## Maintenance

**Update Policy**
- Additions must be justified by documented usage in English or Russian corpora.
- Keep punctuation lists minimal and practical for parsing and UI rendering.

**Change Log**
- 2026-02-10: Added scope, normalization notes, whitespace controls, and Russian-specific symbols.
