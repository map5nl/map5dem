from glob import glob
import sys
import utils
from multiprocessing import Pool
from set_crs import set_crs
from config import TIFF_ARGS, TIFF_TILED_ARGS, LERC_COMPRESS_ARGS, RD_PROJ_STR_AS_PARM

SILENT = False
CO_ARGS=f'{TIFF_ARGS} {TIFF_TILED_ARGS} {LERC_COMPRESS_ARGS} '


def warp(filepath, dest_path, s_srs, t_srs, reso):
    outfile_path = dest_path
    if not dest_path.endswith('.tif'):
        file_name = filepath.split("/")[-1]
        outfile_path = f'{dest_path}/{file_name}'
    infile_path = filepath
    if infile_path == outfile_path:
        utils.run_command(f'mv "{infile_path}" "{filepath}.bak"', silent=SILENT)
        infile_path = f'{filepath}.bak'
    # bbox_corners = utils.get_tiff_bbox(infile_path)
    # bbox_llx, bbox_lly  = utils.transform_xy(s_srs, t_srs, bbox_corners[0])
    # bbox_urx, bbox_ury = utils.transform_xy(s_srs, t_srs, bbox_corners[2])
    t_srs_orig = ''
    if t_srs == 'EPSG:28992':
        t_srs = RD_PROJ_STR_AS_PARM
        t_srs_orig = 'EPSG:28992'
    if s_srs == 'EPSG:28992':
        s_srs = RD_PROJ_STR_AS_PARM

    command = 'gdalwarp -overwrite '
    command += CO_ARGS
    command += f'-s_srs {s_srs} -t_srs {t_srs} '
    reso_args = ''
    if reso is not None:
        reso_args = f'-tr {reso} {reso} -tap '
    command += reso_args

    # command += f'-te {bbox_llx} {bbox_lly} {bbox_urx} {bbox_ury} '
    command += '-r bilinear '
    command += '-dstnodata -9999 '
    command += f'{infile_path} {outfile_path}'

    utils.run_command(command, silent=SILENT)
    if infile_path == f'{filepath}.bak':
        utils.run_command(f'rm "{infile_path}"', silent=SILENT)
    if t_srs_orig == 'EPSG:28992':
        set_crs(outfile_path, t_srs_orig)


if __name__ == '__main__':

    if len(sys.argv) < 5:
        utils.error_exit(f'wrong number of arguments: usage: {sys.argv[0]} source dest s_srs t_s_srs [resolution]')

    source = sys.argv[1]
    dest = sys.argv[2]
    s_srs = sys.argv[3]
    t_srs = sys.argv[4]
    reso = None
    if len(sys.argv) == 6:
        reso = sys.argv[5]

    utils.verify_data_dir()
    source_path = utils.get_input_path(source)
    utils.verify_path(source_path)

    dest_path = utils.get_input_path(dest)
    if dest_path != source_path and not dest_path.endswith('.tif'):
        utils.create_folder(dest_path, True)
        utils.verify_path(dest_path)

    filepaths = []
    if source_path.endswith('.tif'):
        filepaths.append(source_path)
    else:
        filepaths += glob(f'{source_path}/*.tif')

    argument_tuples = []
    for filepath in filepaths:
        argument_tuples.append((filepath, dest_path, s_srs, t_srs, reso))

    with Pool() as pool:
        pool.starmap(warp, argument_tuples, chunksize=1)
