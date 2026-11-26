import subprocess
from pathlib import Path
import os
import glob
from pyproj import Transformer, crs
from config import RD_PROJ_STR

DATA_DIR = os.environ.get('DATA_DIR', '/var/map5/data')
DEM_DATA_DIR = f'{DATA_DIR}/dem'
INPUT_STORE = f'{DEM_DATA_DIR}/input'
OUTPUT_STORE = f'{DEM_DATA_DIR}/output'
PROCESS_DIR = os.path.dirname(os.path.realpath(__file__))
CATALOG_DIR = f'{PROCESS_DIR}/../catalog'

def error_exit(msg):
    print(msg)
    sys.exit(1)

SILENT = True


def run_command(command, silent=True, env=None):
    if env is None:
        env = os.environ.copy()
    if not silent:
        print(command)
    p = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    stdout, stderr = p.communicate()
    err = stderr.decode()
    if err != '' and not silent:
        print(err)
    out = stdout.decode()
    if out != '' and not silent:
        print(out)
    return out, err


def get_tiff_bbox(file_path):
    """Returns bbox in TIFF CRS as 4 corners (ll, lu, ur, ul): (xmin,ymin), (xmin,ymax), (xmax,ymax), (xmax,ymin)"""

    # Obtain the TIFF bbox
    result, err = run_command(
        f'gdal raster info --of json {file_path} | jq  ".cornerCoordinates.lowerLeft,.cornerCoordinates.upperRight | @csv"',
        silent=SILENT)

    # Some magic to obtain coordinates
    tiff_bbox_s = result.replace('"', '').split('\n')
    tiff_bbox_ll = [float(i) for i in tiff_bbox_s[0].split(',')]
    tiff_bbox_ur = [float(i) for i in tiff_bbox_s[1].split(',')]
    tiff_bbox_coords = [(tiff_bbox_ll[0], tiff_bbox_ll[1]),
                        (tiff_bbox_ll[0], tiff_bbox_ur[1]),
                        (tiff_bbox_ur[0], tiff_bbox_ur[1]),
                        (tiff_bbox_ur[0], tiff_bbox_ll[1])]

    return tiff_bbox_coords


def transform_xy(from_crs, to_crs, coords):
    # Create transformer from e.g. EPSG:28992 to Web Mercator (meters) EPSG:3857

    # For EPSG:28992 to enforce 7-parm transform outside NL area!
    if from_crs == 'EPSG:28992':
        from_crs = crs.CRS(RD_PROJ_STR)
    if to_crs == 'EPSG:28992':
        to_crs = crs.CRS(RD_PROJ_STR)

    transformer = Transformer.from_crs(from_crs, to_crs, always_xy=True)

    # Transform bbox coordinates to CRS of target.
    return transformer.transform(coords[0], coords[1])


def create_folder(path, make_empty):
    folder_path = Path(path)
    folder_path.parent.mkdir(parents=True, exist_ok=True)
    folder_path.mkdir(parents=True, exist_ok=True)
    if make_empty:
        empty_folder(folder_path)


def create_folder_for_file(path, make_empty):
    folder_path_list = path.split('/')[0:-1]
    folder_path = '/'.join(folder_path_list)
    create_folder(folder_path, make_empty)


def path_exists(path):
    return os.path.exists(path)


def get_basedir():
    return os.path.abspath(os.path.dirname(__file__))


def get_fullpath(path):
    return f'{get_basedir()}/{path}'


def get_folder_path(file_path):
    return os.path.dirname(os.path.abspath(file_path))


def source2path(source=None):
    source = source.split('-')
    if len(source) != 2 or len(source[0]) == 0 or len(source[1]) == 0:
        error_exit(f'source path={source} invalid')

    return f'{source[0]}/{source[1]}'

def get_catalog_path(source=None):
    if not source:
        error_exit(f'catalog source is null')

    return f'{CATALOG_DIR}/{source2path(source)}'

def get_input_path(source=None):
    if not source:
        return f'{INPUT_STORE}'

    if source.startswith('output/') or source.startswith('input/'):
        return f'{DEM_DATA_DIR}/{source}'

    return f'{INPUT_STORE}/{source2path(source)}'


def get_output_path(source=None):
    if not source:
        return f'{OUTPUT_STORE}'
    return f'{OUTPUT_STORE}/{source2path(source)}'


def get_dem_data_dir():
    verify_path(DEM_DATA_DIR)
    return DEM_DATA_DIR


def error_exit(msg):
    print(msg)
    exit(1)


def empty_folder(path):
    if not path_exists(path):
        print(f'empty_folder: {path} does not exist - nothing to do')
        return

    files = glob.glob(f'{path}/*')
    for f in files:
        os.remove(f)


def verify_data_dir():
    if not (os.path.exists(DATA_DIR)):
        error_exit(f'{DATA_DIR} does not exist')


def verify_path(path):
    if not (os.path.exists(path)):
        error_exit(f'{path} does not exist')
