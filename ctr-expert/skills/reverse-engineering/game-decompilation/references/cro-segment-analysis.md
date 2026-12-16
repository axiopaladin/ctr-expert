# CRO Segment Analysis Reference

## Understanding CRO Segment Structure

CRO files contain a **segment table** that defines code/data boundaries. This is critical for understanding what's actually in the CRO:

- **Segment 0 (type=0)**: Typically `.text` - executable code
- **Segment 1 (type=1)**: Typically `.rodata` - read-only data (often lookup tables)
- **Segment 2 (type=2)**: Typically `.data` - initialized data

## Key Insight: CROs Can Be Data-Heavy

Many CROs contain far more data than code. Example from DllContestPortrait analysis:

- **Total text section**: 7,808 bytes
- **Actual code**: 320 bytes (entry, nnroControlObject_ functions)
- **Data tables**: 7,488 bytes (contest_portrait_table + additional lookup tables)

**Lesson**: Don't assume "missing code" when analyzing CROs. Most of the "text" section may be data tables, not executable code.

## Conversion fidelity: cro2elf losses

Tools like `cro2elf` may not preserve all sections correctly — a CRO with 7808 bytes of text may convert to an ELF with only 320 bytes of `.text`. Verify conversion fidelity before analysis: compare the ELF's section sizes against the CRO's segment table, and don't conclude "no functions found" from a conversion that dropped most of the code.

## Segment Table Analysis Workflow

1. **Parse the segment table** (at offset 0x80+) to understand code/data boundaries — the bundled `../scripts/cro_segments.py <file.cro>` does this for you (per-segment index/offset/size/CRC32/type, `--json` for machine-readable output, plus magic and segment-count validation)
2. **Identify actual code sections** vs data sections
3. **Extract data tables separately** - they may contain game logic constants
4. **Use binary splitting tools** (like `tools/binary_split/split.py`) to isolate code sections

## Common Pitfall: Assuming Text Section = Code

**Problem**: Ghidra reports "missing code" when analyzing a CRO, but the code is actually in a data table.

**Fix**: Analyze the segment table first. If most of the "text" section is actually RODATA, the CRO is data-heavy, not code-heavy.

## Binary Splitting Tool

Use the `tools/binary_split/split.py` tool to split CRO/ELF binaries into individual object files:

```bash
# Split CRO into individual .o files
python split.py DllContestPortrait.cro split/

# Split ELF with symbol information
python split.py DllContestPortrait.elf split/ --symbols functions.csv
```

This helps isolate code sections and identify data tables within CRO files.
