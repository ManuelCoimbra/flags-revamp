Borders and positions for the map, `dist/map.html`, in degrees. Changed: simplified, and joined or cut as `borders.py` says.
Portugal is apart, in `source/caop/`.

`world.json`, its finer copy `world-fine.json` and the countries not in this table are from [Natural Earth](https://www.naturalearthdata.com/), 1:10,000,000, in the public
domain; so are the provinces of Angola and Mozambique. In `GB.json`, only the nations are; its counties are the historic ones. This project
made use of data provided by the [Historic County Borders Project](https://county-borders.co.uk) (definition A), which is free to use
and asks for that sentence.

- Crimea is in Ukraine and the Golan Heights are in Syria, as the United Nations see them. Northern Cyprus is in Cyprus, Somaliland in
  Somalia. Kosovo, Palestine, Taiwan and Western Sahara have flags in the font, so they are places of their own.
- Antarctica is cut along the meridians that limit the claims of seven countries; where three of them overlap, each has a third.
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
| `BH.json`, `BW.json`, `CD.json`, `CV.json`, `CY.json`, `EE.json`, `FI.json`, `GH.json`, `GQ.json`, `GT.json`, `GW.json`, `IR.json`, `IS.json`, `KH.json`, `KI.json`, `KN.json`, `LA.json`, `LK.json`, `LU.json`, `MA.json`, `MU.json`, `MV.json`, `MW.json`, `PL.json`, `RS.json`, `SO.json`, `TH.json`, `TJ.json`, `TN.json`, `TV.json`, `TW.json`, `UG.json`, `YE.json` | geoBoundaries ADM1, © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) | ODbL 1.0 |
| `AF.json`, `BD.json`, `BI.json`, `DO.json`, `KE.json`, `LB.json`, `LC.json`, `PK.json`, `SB.json`, `TM.json`, `VN.json` | geoBoundaries ADM1, after Wikimedia Commons, Natural Earth (`DO`, `SB`) and RCMRD (`KE`); the 5 provinces of Burundi (2025) and the 34 of Vietnam (2025) are joined from the older ones | Public domain, CC0 |
| `BS.json`, `CI.json`, `CZ.json`, `LV.json`, `QA.json`, `SC.json`, `TD.json`, `TZ.json` | geoBoundaries ADM1: Haiti GeoPortal; World Bank and OCHA Côte d’Ivoire; Czech Office for Surveying; Geoportal of Latvia; Qatar Open Data Portal; Simple Maps; UNHCR; Tanzania National Bureau of Statistics | CC BY 4.0 |
| `GN.json`, `LR.json`, `MD.json`, `NP.json`, `PG.json`, `ZA.json` | geoBoundaries ADM1: World Food Programme and OCHA ROWCA; UNMIL and OCHA ROWCA; UNHCR and OCHA FISS; Survey Department of Nepal; National Statistics Office of Papua New Guinea and OCHA ROAP; Municipal Demarcation Board and OCHA ROSEA | CC BY 3.0 IGO |
| `GL.json` | geoBoundaries GRL ADM1 (2020), after Wikipedia | CC BY-SA 3.0 |
| `AO.json`, `BF.json`, `CG.json`, `DZ.json`, `ET.json`, `MG.json`, `ML.json`, `MM.json`, `MR.json`, `MZ.json`, `NA.json`, `OM.json`, `PA.json`, `PH.json`, `SD.json`, `ST.json`, `TL.json`, `TT.json` | © OpenStreetMap contributors, December 2026, by way of the [country files of OpenStreetMap France](https://download.openstreetmap.fr/extracts/). The 17 regions of Burkina Faso (2025) are joined from its provinces; Darién in `PA` is Natural Earth's | ODbL 1.0 |
| `KZ.json`, `ME.json`, `SI.json`, `SL.json`, `XK.json` | geoBoundaries ADM1 (`SI`: ADM2; `SL`: Government of Sierra Leone, OCHA ROWCA, CC BY 3.0 IGO), © OpenStreetMap contributors; the regions made since 2017 are from OpenStreetMap, December 2026 | ODbL 1.0 |
| `ID.json` | geoBoundaries IDN ADM1 (2017), © OpenStreetMap contributors; the six provinces of Papua (2022) are joined from ADM2 (2020), Badan Pusat Statistik, WFP | ODbL 1.0; CC BY 3.0 IGO |
| `AZ.json` | geoBoundaries AZE ADM2 (2020), after Wikipedia | CC BY-SA 3.0 |
| `GR.json`, `MK.json` | geoBoundaries ADM2 (2016), EuroGeographics; the five old municipalities of Kičevo are joined | CC BY 4.0 |
| `PS.json` | geoBoundaries PSE ADM2 (2017), Open Data Watch | CC BY 4.0 |
| `KP.json` | geoBoundaries PRK ADM1 (2018), World Food Programme, OCHA ROAP; Rason is Natural Earth's | CC BY 3.0 IGO |
| `LY.json` | geoBoundaries LBY ADM1, after Natural Earth | Public domain |
| `places.json` | [GeoNames](https://www.geonames.org/) | CC BY 4.0 |
| `XL.json`, `XB.json` | The Catalan and Basque lands: geoBoundaries ESP ADM3 (Instituto Geográfico Nacional) and ITA ADM3 (ISTAT), and the communes of geo.api.gouv.fr, joined by `lands.py`, and the municipalities in them (`XL-*.js`, `XB-*.js`); which comarca a municipality is in: [Wikidata](https://www.wikidata.org/) | CC BY 4.0; CC BY 3.0; Licence Ouverte 2.0; CC0 |

`codes.json` says which code each of geoBoundaries' names has, and `names.json` has names that Unicode does not have yet. All of these are cut
at Natural Earth's coast, so that they fit the map of the world.

The files with OpenStreetMap's data under the ODbL stay under it, and `AZ.json` and `GL.json` under their own licence, here and in `dist/atlas/`, where they are files of their own.

To make them again, put in one folder: mapshaper from npm; `counties.geojson`, the Historic County Borders Project's shapefile converted
by mapshaper; from Natural Earth `ne_10m_admin_0_countries`, `ne_10m_admin_0_map_subunits`, `ne_10m_admin_0_disputed_areas` and
`ne_10m_admin_1_states_provinces`, as `.geojson`; the GeoJSON files of geoBoundaries (`AGO_ADM2.geojson` and so on); in a folder `geo`, for each country of `codes.json`, its parts as `XX.geojson`
with their names there as `shapeName`; and
`macau.json`, the answer of the Overpass API to

    [out:json];area["ISO3166-1"="MO"][admin_level=3]->.a;(way(area.a)["natural"="coastline"];rel(area.a)["boundary"="administrative"];);out geom;

then `python3 borders.py FOLDER`, or `python3 borders.py FOLDER ES FR` for some of them.
