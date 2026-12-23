# After-Romans

Alternative-history map project based on the LOT4 Europe & Mediterranean map.

## Initial political setup

- Scenario date: 1 January 450 CE
- Every LOT4 region is assigned to one placeholder state: `ROM`
- Placeholder name: **Unified State**
- Placeholder color: **#FFFFFF**
- All original region geometry and city locations are preserved
- Original countries are replaced by the single placeholder state

## Prepare the map

The original LOT4 ZIP is a source asset and is not embedded in this repository yet. Put the archive in the project folder, then run:

```bash
python prepare_map.py LOT4-Europe-Mediterranean.zip
```

This creates `After-Romans-450-blank.zip`, ready to import into the map editor.

The converter deliberately changes only political ownership and country metadata. It does not redraw geography or invent historical borders. Future states will be created only from the user's instructions.
