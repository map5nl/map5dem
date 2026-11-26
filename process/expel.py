import sys
import utils
from glob import glob
from multiprocessing import Pool

# Exclude TIFFs from BBOX 'expel' - delete outside bbox.
# gdal raster info --of json nlmuiden-5m/2023_M5_25HZ1.tif | jq  '.cornerCoordinates.lowerLeft,.cornerCoordinates.upperRight | @csv'

SILENT = True


def expel_outside_bbox(filepath, target_bbox, dryrun):
    """Delete single file if completely outside bbox. Keep if partly in"""

    tiff_bbox_coords = utils.get_tiff_bbox(filepath)

    # Keep if at least one of the four corners of the TIFF falls within the bbox
    for coords in tiff_bbox_coords:
        if (target_bbox[0] <= coords[0] <= target_bbox[2]) and (target_bbox[1] <= coords[1] <= target_bbox[3]):
            print(f'KEEP {filepath.split("/")[-1]} for tiff_bbox_ll={tiff_bbox_coords[0]} tiff_bbox_ur={tiff_bbox_coords[2]} ')
            return
        # else:
        #     print(f'OUTSIDE BBOX {filepath.split("/")[-1]} coords {coords} for target_bbox={target_bbox} ')
        #     continue

    print(f'EXPEL {filepath.split("/")[-1]} for tiff_bbox_ll={tiff_bbox_coords[0]} tiff_bbox_ur={tiff_bbox_coords[2]} ')
    if dryrun:
        return
    utils.run_command(f'/bin/rm {filepath}')

def main():
    if len(sys.argv) != 5 and len(sys.argv) != 6:
        utils.error_exit(
            f'{sys.argv[0]}: wrong arguments.\nExample: {sys.argv[0]} EPSG:28992 -20000,275000,300000,650000 beflanders-1m EPSG:31370 [dryrun]')

    crs = sys.argv[1]
    bbox = sys.argv[2]
    target = sys.argv[3]
    target_crs = sys.argv[4]
    dryrun = None
    if len(sys.argv) > 5:
        dryrun = sys.argv[5]

    # Transform bbox coordinates to CRS of target.
    bbox_arr = [float(i) for i in bbox.split(',')]
    target_bbox = [0, 0, 0, 0]
    target_bbox[0], target_bbox[1] = utils.transform_xy(crs, target_crs, [bbox_arr[0], bbox_arr[1]])
    target_bbox[2], target_bbox[3] = utils.transform_xy(crs, target_crs, [bbox_arr[2], bbox_arr[3]])
    print(f'BBOX={bbox} CRS={crs} TARGET_BBOX={target_bbox} TARGET_CRS={target_crs}')

    target_folder = utils.get_input_path(target)
    utils.verify_path(target_folder)

    # Gather all arguments
    filepaths = []
    filepaths += glob(f'{target_folder}/*.tif')
    argument_tuples = []
    for filepath in filepaths:
        argument_tuples.append((filepath, target_bbox, dryrun))

    with Pool() as pool:
        pool.starmap(expel_outside_bbox, argument_tuples, chunksize=1)


if __name__ == '__main__':
    main()
