app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
try { app.documents.getByName("tc_probe.pdf").close(SaveOptions.DONOTSAVECHANGES); } catch (e) {}
var d = app.documents.add(DocumentColorSpace.RGB, 1600, 1400);
var f = app.textFonts.getByName("NovantiqueSerifDisplay-Bold");
var blk = new RGBColor(); blk.red = 17; blk.green = 17; blk.blue = 17;
var rows = [["LUNARE", -60], ["Lunare", -60], ["Lunare", -30], ["Lunare", 0], ["Lunare", 20]];
var log = [];
for (var i = 0; i < rows.length; i++) {
  var t = d.textFrames.add(); t.contents = rows[i][0];
  var ca = t.textRange.characterAttributes; ca.textFont = f; ca.size = 200; ca.tracking = rows[i][1]; ca.fillColor = blk;
  ca.kerningMethod = AutoKernType.AUTO;
  t.position = [100, 1300 - i * 260];
  var g = t.createOutline(); g.name = "row" + i;
  log.push(rows[i][0] + rows[i][1] + ":" + [Math.round(g.left), Math.round(g.top), Math.round(g.width), Math.round(g.height)].join("/"));
}
var o = new ExportOptionsSVG(); o.fontType = SVGFontType.OUTLINEFONT; o.coordinatePrecision = 3; o.cssProperties = SVGCSSPropertyLocation.PRESENTATIONATTRIBUTES; o.documentEncoding = SVGDocumentEncoding.UTF8;
d.exportFile(new File("/private/tmp/claude-501/-Users-don-Work-Lunare/7c93f41e-395d-49d1-90f7-e0baf07de10a/scratchpad/v6/tc_rows.svg"), ExportType.SVG, o);
d.close(SaveOptions.DONOTSAVECHANGES);
log.join(" | ");
