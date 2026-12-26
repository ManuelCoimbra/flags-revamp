Borders of the 308 municipalities of Portugal, for the map in `dist/map.html`.

From the Carta Administrativa Oficial de Portugal, CAOP 2025, by the Direção-Geral do Território, licence CC BY 4.0:
https://www.dgterritorio.gov.pt/atividades/cartografia/cartografia-tematica/caop. Changed: simplified, joined into one
file, and the islands moved closer to the mainland, at the same scale.

`limits.json` was made with [mapshaper](https://github.com/mbloch/mapshaper) and `limits.py`, from the GeoPackages for
2025. In a folder for the results, for each file, layer, interval (m) and result:

    Continente_CAOP2025.gpkg                    cont_municipios          250  c.json
    ArqAcores_GCentral_GOriental_CAOP2025.gpkg  raa_cen_ori_municipios   120  a.json
    ArqAcores_GOcidental_CAOP2025.gpkg          raa_oci_municipios        80  o.json
    ArqMadeira_CAOP2025.gpkg                    ram_municipios           100  m.json

    mapshaper FILE layers=LAYER -filter-fields dtmn,municipio,distrito_ilha \
      -simplify visvalingam weighted keep-shapes interval=INTERVAL -clean -o RESULT format=topojson no-quantization

then `python3 limits.py FOLDER`.
