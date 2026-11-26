import sys
import utils

SILENT = False

CLIP_BOXES = {
    'nl_great': {'bbox': '-20000,275000,300000,650000', 'crs': 'EPSG:28992'},
    'muiden_small': {'bbox': '134000,482000,136000,484000', 'crs': 'EPSG:28992'}
}


def clip_vrt(source, clip_area):
    input_vrt = f'{utils.get_input_path()}/{source}.vrt'
    clipped_vrt = f'{utils.get_input_path()}/{source}-{clip_area}.vrt'
    clip_box = CLIP_BOXES.get(clip_area, None)
    if not clip_box:
        utils.error_exit(f'invalid clip_are name: {clip_area}')
    bbox = clip_box['bbox']
    crs = clip_box['crs']

    print(f'clipping vrt_file={input_vrt} to {clipped_vrt} for bbox={bbox}, crs={crs} ...')
    utils.run_command(
        f'gdal raster clip --overwrite --of VRT --bbox {bbox} --bbox-crs {crs}  --allow-bbox-outside-source -i {input_vrt} -o {clipped_vrt}',
        silent=SILENT)


def main():
    if len(sys.argv) != 3:
        utils.error_exit(
            f'{sys.argv[0]}: source and clip_area argument missing.\nExample: {sys.argv[0]} denrw-1m nl_great')

    source = sys.argv[1]
    clip_area = sys.argv[2]

    utils.verify_path(utils.get_input_path(source))

    clip_vrt(source, clip_area)


if __name__ == '__main__':
    main()
