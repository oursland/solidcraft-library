# MIL-HDBK-5J materials

SolidCraft material cards with the design values of MIL-HDBK-5J, "Metallic Materials and Elements for
Aerospace Vehicle Structures" (US Department of Defense, 31 January 2003). The handbook is a US
government work, approved for public release. It was replaced by MMPDS in 2004, which is copyrighted and
is not a source here. Check a design against the current specification.

`MIL-HDBK-5J aluminium sheet and plate/` holds the sheet and plate tables of Chapter 3. One card is
one alloy, temper and thickness range. Every value cites its table, page, row and printed number.

The cards need card schema 3 (tangency-labs/solidcraft#27578).

## Rebuild

The cards are written by a script, never by hand. With the handbook's PDF and poppler's `pdftotext`:

```sh
python3 tools/mil-hdbk-5j/make_cards.py MIL-HDBK-5J.pdf packs/mil-hdbk-5j --report report.json
python3 tools/mil-hdbk-5j/test_pack.py
```

`report.json` lists the cards held back, the columns skipped and what the schema can't hold yet.
