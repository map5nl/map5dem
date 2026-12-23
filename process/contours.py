import sys
import utils
from config import TARGET_SRS, CONTOURS_INTERVAL

# See also https://www.bathyl.com/en/blog/gdal-contours-from-dem

SILENT = False

OGR_OPTIONS=f'--output-layer contours --lco GEOMETRY_NAME=geom'
OGR_SQL_OPTIONS=f'-nln contours --config PG_USE_COPY YES -lco GEOMETRY_NAME=geom -lco SRID={TARGET_SRS} -lco COLUMN_TYPES=ele=INTEGER'

def contours(source):
    output_dir = f'{utils.get_output_path(source)}'
    if not utils.path_exists(output_dir):
        utils.error_exit(f'output_dir {output_dir} does not exist')

    dem_file = f'{output_dir}/dem.tif'
    contours_gpkg = f'{output_dir}/contours.gpkg'
    contours_sql = f'{output_dir}/contours.sql'

    # Build contours into GeoPackage
    print(f'building contours GPKG from vrt_file={dem_file} into {contours_gpkg}...')
    utils.run_command(f'gdal raster contour --overwrite --elevation-name ele --interval {CONTOURS_INTERVAL}  -f GPKG -i {dem_file} -o {contours_gpkg} {OGR_OPTIONS}', silent=SILENT)

    # Store final result as SQL dump for easy deploy
    print(f'converting {contours_sql} from {contours_gpkg} into ...')
    utils.run_command(f'ogr2ogr -overwrite -f PGDUMP {contours_sql} {OGR_SQL_OPTIONS} {contours_gpkg}', silent=SILENT)


def main():
    source = None
    if len(sys.argv) > 1:
        source = sys.argv[1]
    else:
        utils.error_exit(f'{sys.argv[0]}: source argument missing')

    utils.verify_data_dir()
    contours(source)


if __name__ == '__main__':
    main()
