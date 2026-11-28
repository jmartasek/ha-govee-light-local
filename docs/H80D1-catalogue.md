# H80D1 effect catalogue snapshot

Retrieved 28 November 2026 from Govee's app catalogue endpoint.

Raw response SHA-256: `33914226f771fe71b602702ba9dbf0a21634aec0c2c3a9cbe283dc047e68b11f`.

- 89 scenes and 89 primary light-effect variants; no duplicate names or codes.
- 86 parameterised effects; three parameter-free firmware effects.
- 10 H80D1-specific `specialEffect` overrides selected.
- Scene types: {5: 41, 2: 45, 0: 3}; command versions: {0: 53, 1: 36}.
- 89 entries with no declared compatibility restrictions.
- 57 entries advertise speed support; speed encoding is not implemented.
- No scene firmware/hardware minimums or maximums; all effect-level `rules` arrays are empty.
- No duplicate (code, selected parameter) pairs or excluded SKU-specific overrides in this snapshot.
- Absence of restrictions does not establish that every effect works on this controller.
- HA's three actual effects correspond to Rainbow (22), Meteor shower (38), Star (39).
  `none` is an HA restore-colour option, not an additional catalogue scene.
- 86 additional names are absent from the current HA effect selector.

## Categories

- Natural: 29
- Festival: 29
- Soothing: 11
- Life: 14
- Zootopia 2: 6

## Full index

Codes come from `lightEffects[].sceneCode`, not the placeholder on the scene object.
Parameter bytes below refer to the selected H80D1 payload. Raw base64, original payloads,
model overrides, rules, IDs, speed metadata and DIY references are retained in `H80D1.json`.

| Category | Effect | sceneCode | Parameter ID | Bytes | Type | cmdVersion | H80D1 override |
|---|---|---:|---:|---:|---:|---:|---|
| Natural | Spring | 8734 | 20105 | 43 | 5 | 0 |  |
| Natural | Summer | 11957 | 20133 | 115 | 2 | 1 |  |
| Natural | Fall | 11958 | 20134 | 64 | 2 | 1 |  |
| Natural | Winter | 8735 | 20106 | 67 | 5 | 0 |  |
| Natural | Stars | 8736 | 20107 | 55 | 5 | 0 |  |
| Natural | Snow flake | 8737 | 20108 | 30 | 5 | 0 |  |
| Natural | Cherry blossoms | 8738 | 20109 | 63 | 5 | 0 |  |
| Natural | Firefly | 8739 | 20110 | 58 | 5 | 0 |  |
| Natural | Glacier | 8740 | 20111 | 91 | 5 | 0 |  |
| Natural | Flower Field | 8741 | 20112 | 73 | 5 | 0 |  |
| Natural | Fire | 8742 | 20113 | 28 | 5 | 0 |  |
| Natural | Ripple | 8743 | 20114 | 39 | 5 | 0 |  |
| Natural | Karst Cave | 8744 | 20115 | 64 | 5 | 0 |  |
| Natural | Birdsong | 8745 | 20116 | 66 | 5 | 0 |  |
| Natural | Waterfall | 8746 | 20117 | 61 | 5 | 0 |  |
| Natural | Deep sea | 8747 | 20118 | 64 | 5 | 0 |  |
| Natural | Cornfield | 8748 | 20119 | 31 | 5 | 0 |  |
| Natural | Forest | 11955 | 20131 | 109 | 2 | 1 |  |
| Natural | Universe | 11956 | 20132 | 37 | 2 | 1 |  |
| Natural | Aurora | 11959 | 20135 | 34 | 2 | 1 |  |
| Natural | Wave | 11960 | 20136 | 109 | 2 | 0 |  |
| Natural | Rainbow | 22 | 20137 | 0 | 0 | 0 |  |
| Natural | Meteor shower | 38 | 20138 | 0 | 0 | 0 |  |
| Natural | Star | 39 | 20396 | 0 | 0 | 0 |  |
| Natural | Downpour | 18329 | 23648 | 31 | 5 | 0 |  |
| Natural | Grove | 12743 | 23653 | 106 | 2 | 1 |  |
| Natural | Morning | 12744 | 23654 | 88 | 2 | 1 |  |
| Natural | Sky | 12823 | 24081 | 61 | 2 | 1 |  |
| Natural | Sailboat | 12824 | 24082 | 109 | 2 | 1 |  |
| Festival | Christmas | 8749 | 20120 | 37 | 5 | 0 |  |
| Festival | Christmas B | 8750 | 20121 | 37 | 5 | 0 |  |
| Festival | Halloween | 11961 | 20140 | 73 | 2 | 1 |  |
| Festival | Halloween B | 8751 | 20122 | 79 | 5 | 0 |  |
| Festival | New Years | 8752 | 20123 | 37 | 5 | 0 |  |
| Festival | Mother's Day | 11962 | 20141 | 67 | 2 | 1 |  |
| Festival | Father's Day | 11963 | 20142 | 91 | 2 | 1 |  |
| Festival | Easter | 11964 | 20143 | 70 | 2 | 1 |  |
| Festival | Carnival | 11965 | 20144 | 136 | 2 | 0 |  |
| Festival | Valentine's Day | 12745 | 23655 | 43 | 2 | 1 |  |
| Festival | Candlelight | 18546 | 24021 | 28 | 5 | 0 |  |
| Festival | Fireworks | 18547 | 24022 | 89 | 5 | 0 |  |
| Festival | Ghost | 18548 | 24023 | 49 | 5 | 0 |  |
| Festival | Party | 18549 | 39099 | 45 | 5 | 0 | yes |
| Festival | Dance Party | 18550 | 39100 | 45 | 5 | 0 | yes |
| Festival | Disco | 18551 | 39101 | 51 | 5 | 0 | yes |
| Festival | Christmas Tree | 18552 | 39102 | 63 | 5 | 0 | yes |
| Festival | Sled | 18553 | 39103 | 66 | 5 | 0 | yes |
| Festival | Christmas Gift | 18554 | 39104 | 48 | 5 | 0 | yes |
| Festival | Hooray | 12787 | 24039 | 211 | 2 | 1 |  |
| Festival | Music Show | 12788 | 24040 | 190 | 2 | 1 |  |
| Festival | Funfair | 12789 | 24041 | 172 | 2 | 1 |  |
| Festival | Christmas Wreath | 12790 | 24042 | 160 | 2 | 1 |  |
| Festival | Saint Patrick's Day | 12791 | 24043 | 88 | 2 | 1 |  |
| Festival | Amusement | 12792 | 24044 | 172 | 2 | 1 |  |
| Festival | Flower Parade | 12793 | 24045 | 169 | 2 | 1 |  |
| Festival | Beer Festival | 12794 | 24046 | 133 | 2 | 1 |  |
| Festival | Let It Snow | 18589 | 24140 | 60 | 5 | 0 |  |
| Festival | Winter Twilight | 12849 | 24141 | 55 | 2 | 1 |  |
| Soothing | Blossom | 8753 | 20124 | 39 | 5 | 0 |  |
| Soothing | Dynamic | 8754 | 20125 | 37 | 5 | 0 |  |
| Soothing | Swing | 8755 | 20126 | 37 | 5 | 0 |  |
| Soothing | Dreamland | 11966 | 20145 | 139 | 2 | 0 |  |
| Soothing | Happy | 11967 | 20146 | 124 | 2 | 0 |  |
| Soothing | Romantic | 11968 | 20147 | 73 | 2 | 1 |  |
| Soothing | Warm | 11969 | 20148 | 100 | 2 | 1 |  |
| Soothing | Energetic | 11970 | 20149 | 118 | 2 | 0 |  |
| Soothing | Light | 18330 | 39105 | 34 | 5 | 0 | yes |
| Soothing | Release | 18331 | 39106 | 33 | 5 | 0 | yes |
| Soothing | Meditation | 12746 | 23656 | 112 | 2 | 0 |  |
| Life | White Light | 11971 | 20150 | 28 | 2 | 0 |  |
| Life | Illumination | 8758 | 20129 | 31 | 5 | 0 |  |
| Life | Fluctuate | 8756 | 20127 | 37 | 5 | 0 |  |
| Life | Siren | 8757 | 20128 | 33 | 5 | 0 |  |
| Life | Sports | 8759 | 20130 | 55 | 5 | 0 |  |
| Life | Quiet | 11972 | 20151 | 67 | 2 | 1 |  |
| Life | Leisure | 11973 | 20152 | 100 | 2 | 1 |  |
| Life | Soothing | 11974 | 20153 | 40 | 2 | 1 |  |
| Life | Drift | 18332 | 39107 | 37 | 5 | 0 | yes |
| Life | Graffiti | 18333 | 39108 | 49 | 5 | 0 | yes |
| Life | Enthusiastic | 12747 | 23657 | 121 | 2 | 1 |  |
| Life | Dusk | 12748 | 23658 | 160 | 2 | 1 |  |
| Life | Sunset Glow | 12749 | 23659 | 127 | 2 | 1 |  |
| Life | Pumpkin Spice | 33961 | 46548 | 94 | 2 | 0 |  |
| Zootopia 2 | Flash | 14835 | 32757 | 34 | 2 | 1 |  |
| Zootopia 2 | Gary | 14836 | 32758 | 145 | 2 | 1 |  |
| Zootopia 2 | Judy | 14837 | 32759 | 172 | 2 | 1 |  |
| Zootopia 2 | Nick | 14838 | 32760 | 130 | 2 | 1 |  |
| Zootopia 2 | ZDP Duo | 14839 | 32761 | 91 | 2 | 0 |  |
| Zootopia 2 | ZDP Trio | 14840 | 32762 | 118 | 2 | 1 |  |
