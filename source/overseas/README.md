Borders and positions for the map of the former colonies' towns, `dist/map-overseas.html`. Changed: simplified, and each country drawn at
its own scale; so are Goa and Damão. A town fills the municipality, or the like, of today in which it lies: these are not borders of colonial times.

| File | From | Licence |
| --- | --- | --- |
| `AO.json` | [geoBoundaries](https://www.geoboundaries.org/) AGO ADM2 (2006), and ADM3 (2014, Instituto Nacional de Estatística) for the communes of Nsosso, Massangano and Viana | Public domain; CC BY 3.0 |
| `CV.json`, `GW.json`, `ST.json` | geoBoundaries CPV ADM1, GNB ADM2, STP ADM2 (2017), © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) | [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) |
| `MO.json` | © OpenStreetMap contributors, December 2026 | ODbL 1.0 |
| `MZ.json` | geoBoundaries MOZ ADM2 (2019), Instituto Nacional de Estatística, OCHA ROSEA | CC BY 3.0 IGO |
| `TL.json` | geoBoundaries TLS ADM2 (2020), WHO, OCHA ROAP; the posts of Dili joined | CC BY 3.0 IGO |
| `IN.json` | geoBoundaries IND ADM1 (2011), DataMeet India community: the state of Goa and the district of Daman | CC BY 2.5 IN |
| `places.json` | [GeoNames](https://www.geonames.org/) | CC BY 4.0 |

The four files under the ODbL stay under it, here and in `dist/map-overseas.js`.

To make them again: put the GeoJSON files of geoBoundaries (`AGO_ADM2.geojson` and so on) in a folder, with mapshaper from npm, and
`macau.json`, the answer of the Overpass API to

    [out:json];area["ISO3166-1"="MO"][admin_level=3]->.a;(way(area.a)["natural"="coastline"];rel(area.a)["boundary"="administrative"];);out geom;

then `python3 limits_overseas.py FOLDER`.
