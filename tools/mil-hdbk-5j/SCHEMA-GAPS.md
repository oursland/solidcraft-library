# What material card schema 3 can't hold

Found while writing 1,111 cards from every room-temperature design table of MIL-HDBK-5J. The counts are
cards. Until a gap is closed, the card says in its description what was left off or simplified.

Two gaps found here are already closed in tangency-labs/solidcraft#27578: a card holds up to 64 properties
(thick plate prints up to 37), and `shear_modulus` keeps the printed G beside E and Poisson's ratio.

## Blocks the pack

1. **Library folders don't read `{id, look, card}` files.** SolidCraft's folder reader expects the older
   entry shape (`id`, `revision`, `provenance`, `definition`), so every file is refused as "made by a newer
   SolidCraft". Converted to that shape, they open. Proposal: read `{id, look, card}` in `materials/` too,
   as the built-in library does. Discussed in tangency-labs/solidcraft#26314.
2. **A library material needs a density (10 columns).** The handbook prints none for 7249 hand forgings, so
   they have no cards.

## Simplifies a condition, so a card can look more general than it is

3. **Size is only a thickness (249 cards).** "Thickness or diameter" is held as thickness. Some tables also limit
   the cross-section area (121), the width (9) or the outside diameter (7). Proposal: `diameter_min_m`,
   `diameter_max_m` and `area_max_m2`.
4. **No plain transverse direction (85 cards).** For forgings and round bar, T means any direction across the
   grain. It is held as `long_transverse`. Proposal: a `transverse` direction.
5. **No casting class or location (54 cards).** A casting's strength depends on its class, and on whether the
   place is a designated area. Proposal: a `location` condition and a `quality_class`.
6. **No direction at 45 degrees to the grain (5 cards).** 2090-T83 sheet yields at 56 ksi there, against 70 along
   the grain and 66 across it, so the card's values miss its weakest direction. Proposal: a `diagonal` direction.

## Loses printed values

7. **No temperature range (184 cards).** Mean thermal expansion holds from, say, 68 to 212 F. A card's value has
   one temperature. Proposal: `temperature_max_k` beside `temperature_k`, or a reference temperature.
8. **No reduction of area (149 cards).** Printed for most steel, titanium and heat-resistant alloys. Proposal: a
   `reduction_of_area {ratio}` kind.
9. **No secondary modulus for clad sheet (74 cards).** Clad sheet has one modulus until the cladding yields and a
   lower one after. Proposal: a secondary modulus in tension and in compression.
10. **One value per thickness (63 cards).** Elongation often changes with thickness inside one card's range, but
    two values that differ only in thickness are refused as duplicates. Proposal: allow a repeat when the
    thickness ranges don't overlap. The same goes for two gauge lengths (22).
11. **No Poisson's ratio on its own (17 cards).** Some tables give E by direction and one ratio.
    Proposal: a `poisson_ratio` kind.
12. **Small ones:** shear yield strength (8), total strain at failure (8), shear strength by plane and loading
    direction (4), electrical conductivity (2).

## Warnings held only as text

13. **Edgewise bearing in thick plate (106 cards).** Table 3.1.2.1.1 takes 5 to 15 % off for a load on the plate's
    edge. A tool that reads the card's number would miss it.
14. **Stress-corrosion rating (70 cards).** Rated A to D by grain direction (Table 3.1.2.3.1).
15. **Temper, heat treatment and cladding (all cards).** They are only in the name, so the library can't filter by them.

## Not started

- Curves: strength against temperature, stress-strain, tangent modulus, creep and fatigue.
- Fracture toughness, which also needs a crack plane and direction.
