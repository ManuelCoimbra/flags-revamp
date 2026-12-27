Borders of the 308 municipalities and the 3,259 parishes of Portugal, for the map in `dist/map.html`.

From the Carta Administrativa Oficial de Portugal, CAOP 2025, by the Direção-Geral do Território, licence CC BY 4.0:
https://www.dgterritorio.gov.pt/atividades/cartografia/cartografia-tematica/caop. Changed: simplified, joined into one
file, and the islands moved closer to the mainland, at the same scale.

`limits.json` (municipalities) and `parishes.json` were made with [mapshaper](https://github.com/mbloch/mapshaper) and
`limits.py`, from the GeoPackages for 2025. The municipalities are joined from the simplified parishes, so both have the
same lines. In a folder for the results, for each file, layer, interval (m) and result:

    Continente_CAOP2025.gpkg                    cont_freguesias          160  c.json
    ArqAcores_GCentral_GOriental_CAOP2025.gpkg  raa_cen_ori_freguesias    90  a.json
    ArqAcores_GOcidental_CAOP2025.gpkg          raa_oci_freguesias        60  o.json
    ArqMadeira_CAOP2025.gpkg                    ram_freguesias            80  m.json

    mapshaper FILE layers=LAYER -filter-fields dtmnfr,municipio,distrito_ilha,designacao_simplificada \
      -simplify visvalingam weighted keep-shapes interval=INTERVAL -clean -o pRESULT format=topojson no-quantization \
      -each 'dtmn=dtmnfr.slice(0,4)' -dissolve dtmn copy-fields=municipio,distrito_ilha -o RESULT format=topojson no-quantization

then `python3 limits.py FOLDER`.
