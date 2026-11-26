import sys
import utils

SILENT = False


def merge_vrts(src_vrts, dest_vrt):
    src_vrts_args = ''
    for src_vrt in src_vrts:
        src_vrts_args += f'-i {src_vrt} '

    print(f'merging vrt_files {src_vrts_args} to {dest_vrt}...')
    utils.run_command(f'gdal raster mosaic --overwrite --of VRT  {src_vrts_args} -o {dest_vrt}', silent=SILENT)


def main():
    if len(sys.argv) < 3:
        utils.error_exit(
            f'{sys.argv[0]}: wrong number of arguments.\nExample: {sys.argv[0]} beflanders-5m.vrt bewallonie-5m.vrt ... nl-5m.vrt nlgreat-5m.vrt')

    dest_vrt = sys.argv[-1]
    src_vrts = sys.argv[1:-1]
    src_vrt_paths = []
    for src_vrt in src_vrts:
        src_vrt_path = utils.get_input_path(src_vrt)
        utils.verify_path(src_vrt_path)
        src_vrt_paths.append(src_vrt_path)

    merge_vrts(src_vrt_paths, utils.get_input_path(dest_vrt))


if __name__ == '__main__':
    main()