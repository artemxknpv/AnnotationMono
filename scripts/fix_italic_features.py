"""Make ss02 and cv01-cv05 work in the static italic fonts.

In the static `*_Italic` instances the italic form is already the default
glyph (`f`, not `f.ital`), so the lookups that map `f.ital` to `f.ital.plain`
never match. Add the same mapping for the default glyph names.
"""
import pathlib
import sys

from fontTools.ttLib import TTFont

for path in sorted(pathlib.Path(sys.argv[1]).glob("*/*_Italic.[ot]tf")):
    font = TTFont(path)
    gsub = font["GSUB"].table
    lookups = {
        i
        for record in gsub.FeatureList.FeatureRecord
        if record.FeatureTag == "ss02" or record.FeatureTag.startswith("cv")
        for i in record.Feature.LookupListIndex
    }
    for i in lookups:
        for subtable in gsub.LookupList.Lookup[i].SubTable:
            mapping = getattr(subtable, "ExtSubTable", subtable).mapping
            mapping.update(
                {k[:-5]: v for k, v in list(mapping.items()) if k.endswith(".ital")}
            )
    font.save(path)
