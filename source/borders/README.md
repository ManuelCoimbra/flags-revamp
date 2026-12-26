Borders and positions for the map, `dist/map.html`, in degrees. Changed: simplified, and joined or cut as `borders.py` says.
Portugal is apart, in `source/caop/`.

`world.json` and the countries not in this table are from [Natural Earth](https://www.naturalearthdata.com/), 1:10,000,000, in the public
domain; so are the provinces of Angola and Mozambique. In `GB.json`, only the nations are; its counties are the historic ones. This project
made use of data provided by the [Historic County Borders Project](https://county-borders.co.uk) (definition A), which is free to use
and asks for that sentence.

- Crimea is in Ukraine and the Golan Heights are in Syria, as the United Nations see them. Northern Cyprus is in Cyprus, Somaliland in
  Somalia. Kosovo, Palestine, Taiwan and Western Sahara have flags in the font, so they are places of their own.
- Sark, which Natural Earth does not have, is a circle.

In the former colonies of Portugal, a town fills the municipality, or the like, of today in which it lies: these are not borders of colonial times.

| File | From | Licence |
| --- | --- | --- |
| `AO-past.json` | [geoBoundaries](https://www.geoboundaries.org/) AGO ADM2 (2006), and ADM3 (2014, Instituto Nacional de Estatística) for the communes of Nsosso, Massangano and Viana | Public domain; CC BY 3.0 |
| `CV-past.json`, `GW-past.json`, `ST-past.json` | geoBoundaries CPV ADM1, GNB ADM2, STP ADM2 (2017), © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) | [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) |
| `MO-past.json` | © OpenStreetMap contributors, December 2026 | ODbL 1.0 |
| `MZ-past.json` | geoBoundaries MOZ ADM2 (2019), Instituto Nacional de Estatística, OCHA ROSEA | CC BY 3.0 IGO |
| `TL-past.json` | geoBoundaries TLS ADM2 (2020), WHO, OCHA ROAP; the posts of Dili joined | CC BY 3.0 IGO |
| `IN-past.json` | geoBoundaries IND ADM1 (2011), DataMeet India community: the state of Goa and the districts of Daman and Diu | CC BY 2.5 IN |
| `places.json` | [GeoNames](https://www.geonames.org/) | CC BY 4.0 |

The four files with OpenStreetMap's data under the ODbL stay under it, here and in `dist/atlas/`, where they are files of their own.

To make them again, put in one folder: mapshaper from npm; `counties.geojson`, the Historic County Borders Project's shapefile converted
by mapshaper; from Natural Earth `ne_10m_admin_0_countries`, `ne_10m_admin_0_map_subunits`, `ne_10m_admin_0_disputed_areas` and
`ne_10m_admin_1_states_provinces`, as `.geojson`; the GeoJSON files of geoBoundaries (`AGO_ADM2.geojson` and so on); and
`macau.json`, the answer of the Overpass API to

    [out:json];area["ISO3166-1"="MO"][admin_level=3]->.a;(way(area.a)["natural"="coastline"];rel(area.a)["boundary"="administrative"];);out geom;

then `python3 borders.py FOLDER`, or `python3 borders.py FOLDER ES FR` for some of them.
