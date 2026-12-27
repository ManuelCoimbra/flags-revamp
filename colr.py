"""The colour table with both versions of COLR: version 0 for all software, version 1 for what does not fit in it."""
from fontTools.colorLib import builder, unbuilder
from fontTools.ttLib.tables import otTables
from fontTools.ttLib.tables.C_O_L_R_ import LayerRecord

LIMIT = 0xFFFF  # layers in version 0


def share(table, glyphs, glyphMap=None):
    """Fill in the version 0 part from {glyph: [(layer glyph, colour)]}. Unlike fontTools, equal lists are stored once."""
    records, layers, place = [], [], {}
    for name, found in sorted(glyphs.items(), key=lambda item: glyphMap[item[0]] if glyphMap else 0):
        key = tuple(map(tuple, found))
        if key not in place:
            place[key] = len(layers)
            layers += key
        record = otTables.BaseGlyphRecord()
        record.BaseGlyph, record.FirstLayerIndex, record.NumLayers = name, place[key], len(key)
        records.append(record)
    assert len(layers) <= LIMIT, len(layers)
    table.BaseGlyphRecordArray = table.LayerRecordArray = None
    if records:
        table.BaseGlyphRecordArray, table.LayerRecordArray = otTables.BaseGlyphRecordArray(), otTables.LayerRecordArray()
        table.BaseGlyphRecordArray.BaseGlyphRecord, table.LayerRecordArray.LayerRecord = records, []
        for name, colour in layers:
            layer = otTables.LayerRecord()
            layer.LayerGlyph, layer.PaletteIndex = name, colour
            table.LayerRecordArray.LayerRecord.append(layer)
    table.BaseGlyphRecordCount, table.LayerRecordCount = len(records), len(layers)


builder.populateCOLRv0 = share  # also for fontTools.subset


def add(font, glyphs, box):
    """Add the version 1 layers {glyph: [LayerRecord]} to a font with version 0 layers."""
    old = {g: [(l.name, l.colorID) for l in layers] for g, layers in font["COLR"].ColorLayers.items()}
    number = font.getReverseGlyphMap(rebuild=True)
    solid = lambda l: {"Format": otTables.PaintFormat.PaintGlyph, "Glyph": l.name, "Paint": {
        "Format": otTables.PaintFormat.PaintSolid, "PaletteIndex": l.colorID, "Alpha": 1.0}}
    new = {g: {"Format": otTables.PaintFormat.PaintColrLayers, "Layers": list(map(solid, layers))}
           for g, layers in glyphs.items()}
    font["COLR"] = builder.buildCOLR(new, version=1, glyphMap=number, clipBoxes=dict.fromkeys(new, box))
    share(font["COLR"].table, old, number)


def layers(font):
    """{glyph: [LayerRecord]} as new software draws them, and the names of the glyphs that old software draws in yellow."""
    table = font["COLR"]
    if table.version == 0:
        return table.ColorLayers, set()
    result = table._decompileColorLayersV0(table.table)
    new = {}
    for name, paint in unbuilder.unbuildColrV1(table.table.LayerList, table.table.BaseGlyphList).items():
        new[name] = [LayerRecord(p["Glyph"], p["Paint"]["PaletteIndex"]) for p in paint["Layers"]]
    return result | new, set(new)
