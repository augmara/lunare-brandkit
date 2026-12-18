app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
var d = app.documents.add(DocumentColorSpace.RGB, 1800, 1500);
var blk = new RGBColor(); blk.red = 17; blk.green = 17; blk.blue = 17;
var rows = [["Thank you", "NovantiqueSerifDisplay-BoldItalic", -30], ["thank you", "NovantiqueSerifDisplay-BoldItalic", -30], ["Thank you", "NovantiqueSerifDisplay-Bold", -30], ["Thank you", "NovantiqueScript-Bold", 0], ["thank you", "NovantiqueScript-Bold", 0]];
var log = [];
for (var i = 0; i < rows.length; i++) {
  try {
    var f = app.textFonts.getByName(rows[i][1]);
    var t = d.textFrames.add(); t.contents = rows[i][0];
    var ca = t.textRange.characterAttributes; ca.textFont = f; ca.size = 200; ca.tracking = rows[i][2]; ca.fillColor = blk; ca.kerningMethod = AutoKernType.AUTO;
    t.position = [100, 1400 - i * 280];
    var g = t.createOutline(); g.name = "row" + i; log.push("ok " + rows[i][1]);
  } catch (e) { log.push("ERR " + rows[i][1] + " " + e); }
}
var o = new ExportOptionsSVG(); o.fontType = SVGFontType.OUTLINEFONT; o.coordinatePrecision = 3; o.cssProperties = SVGCSSPropertyLocation.PRESENTATIONATTRIBUTES; o.documentEncoding = SVGDocumentEncoding.UTF8;
d.exportFile(new File("/Users/don/Work/Lunare/brandkit/kit-src/out/ty_rows.svg"), ExportType.SVG, o);
d.close(SaveOptions.DONOTSAVECHANGES);
log.join(" | ");
