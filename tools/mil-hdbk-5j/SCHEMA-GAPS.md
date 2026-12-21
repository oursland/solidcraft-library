# What material card schema 3 can't hold

Found while writing 318 cards from the 50 sheet and plate tables of MIL-HDBK-5J Chapter 3. The counts are
cards in that batch. Until a gap is closed, the card says in its description what was left off.

Two gaps found here are already closed in tangency-labs/solidcraft#27578: a card holds up to 64 properties
(thick plate prints up to 37), and `shear_modulus` keeps the printed G, which differs by up to 3.3 % from the one
that E and Poisson's ratio imply.

## Blocks the pack

1. **Library folders don't read `{id, look, card}` files.** SolidCraft's folder reader expects the older
   entry shape (`id`, `revision`, `provenance`, `definition`), so every file is refused as "made by a newer
   SolidCraft". Converted to that shape, they open. Proposal: read `{id, look, card}` in `materials/` too,
   as the built-in library does.

## Loses printed values

2. **No temperature range (76 cards).** Mean thermal expansion holds from 68 to 212 F. A card's value has one
   temperature. Proposal: `temperature_max_k` beside `temperature_k`, or a reference temperature on expansion.
3. **No secondary modulus for clad sheet (74 cards).** Clad sheet has one modulus until the cladding yields and a
   lower one after. Proposal: a secondary modulus in tension and in compression.
4. **One value per thickness (28 cards).** Elongation often changes with thickness inside one card's range, but
   two values that differ only in thickness are refused as duplicates. Proposal: allow a repeat when the
   thickness ranges don't overlap.
5. **No direction at 45 degrees to the grain (5 cards).** 2090-T83 sheet yields at 56 ksi there, against 70 along
   the grain and 66 across it, so the card's values miss its weakest direction. Proposal: a `diagonal` direction.
6. **No Poisson's ratio on its own (4 cards).** 2090 and 2424 give E by direction and one ratio.
   Proposal: a `poisson_ratio` kind.
7. **No shear plane (3 cards).** 2297 gives shear strength by grain and loading direction (S-L, T-S).
   Fracture toughness needs the same pair. Proposal: a `plane` condition.

## Warnings held only as text

8. **Edgewise bearing in thick plate (106 cards).** Table 3.1.2.1.1 takes 5 to 15 % off for a load on the plate's
   edge. A tool that reads the card's number would miss it.
9. **Stress-corrosion rating (22 cards).** Rated A to D by grain direction (Table 3.1.2.3.1).
10. **Temper and cladding (all cards).** They are only in the name, so the library can't filter by them.

## Needed by later chapters

- Reduction of area (steel, titanium and heat-resistant alloys).
- A diameter or a largest cross-section area, beside thickness (bar, forgings, extrusions).
- A casting's quality class and whether the value holds in a designated area.
- Curves: strength against temperature, stress-strain, tangent modulus and fatigue.
