import sys
import utils
from config import TARGET_SRID, CONTOURS_INTERVAL

# See also https://www.bathyl.com/en/blog/gdal-contours-from-dem

SILENT = False

OGR_OPTIONS=f'--output-layer contours --lco GEOMETRY_NAME=geom'
OGR_SQL_OPTIONS=f'-nln contours --config PG_USE_COPY YES -lco GEOMETRY_NAME=geom -lco SRID={TARGET_SRID} -lco COLUMN_TYPES=ele=INTEGER'

def contours(source, s_srs = None, t_srs = None):
    output_dir = f'{utils.get_output_path(source)}'
    if not utils.path_exists(output_dir):
        utils.error_exit(f'output_dir {output_dir} does not exist')

    dem_file = f'{output_dir}/dem.tif'
    contours_gpkg = f'{output_dir}/contours.gpkg'
    contours_sql = f'{output_dir}/contours.sql'

    # Build contours into GeoPackage
    print(f'building contours GPKG from vrt_file={dem_file} into {contours_gpkg}...')
    utils.run_command(f'gdal raster contour --overwrite --elevation-name ele --interval {CONTOURS_INTERVAL}  -f GPKG -i {dem_file} -o {contours_gpkg} {OGR_OPTIONS}', silent=SILENT)
    if s_srs and t_srs:
        contours_gpkg_orig = f'{output_dir}/contours-{s_srs}.gpkg'
        utils.run_command(f'mv {contours_gpkg} {contours_gpkg_orig}', silent=SILENT)
        utils.run_command(
            f'gdal vector reproject --input-crs {s_srs} --output-crs {t_srs} {contours_gpkg_orig} --layer=contours {contours_gpkg} --overwrite', silent=SILENT)

    # Store final result as SQL dump for easy deploy
    print(f'converting {contours_sql} from {contours_gpkg} into ...')
    utils.run_command(f'ogr2ogr -overwrite -f PGDUMP {contours_sql} {OGR_SQL_OPTIONS} {contours_gpkg}', silent=SILENT)


def main():
    source = None
    s_srs = None
    t_srs = None
    if len(sys.argv) < 2:
        utils.error_exit(f'{sys.argv[0]}: source argument missing')

    source = sys.argv[1]
    if len(sys.argv) == 4:
        s_srs = sys.argv[2]
        t_srs = sys.argv[3]

    utils.verify_data_dir()
    contours(source, s_srs, t_srs)


if __name__ == '__main__':
    main()
