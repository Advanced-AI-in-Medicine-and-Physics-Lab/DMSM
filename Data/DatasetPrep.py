#COMPLEX AND MAGNITUDE TFRECORDS DATA PREPARATION TOOL, CONFIGURE ACCORDINGLY
import warnings
import os
from pathlib import Path
warnings.filterwarnings("ignore")

try:
	from Data.CreateDataset import create_from_hdf5_magnitude
	from Data.CreateDataset import create_from_hdf5_complex
	from Data.CreateDataset import create_from_hdf5_coil_maps
except ImportError:
	from CreateDataset import create_from_hdf5_magnitude
	from CreateDataset import create_from_hdf5_complex
	from CreateDataset import create_from_hdf5_coil_maps

BASE_DIR = Path(__file__).resolve().parent
DATASETS_ROOT = BASE_DIR / "datasets"


"""h5_path = DATASETS_ROOT / "h5_dataset" / "fastMRI" / "test" / "FLAIR" / "FLAIR_downsampled_test.mat"
tf_path = DATASETS_ROOT / "tfrecords_dataset" / "fastMRI" / "test" / "FLAIR" / "test_map_8x"
#tf_path = DATASETS_ROOT / "tfrecords_dataset" / "fastMRI" / "test" / "FLAIR" / "test_us_8x"
#create_from_hdf5_complex(str(tf_path), str(h5_path), h5_key="image_8x", label_index=0, shuffle=0)
create_from_hdf5_magnitude(str(tf_path), str(h5_path), h5_key="map_8x", label_index=0, shuffle=0)"""

h5_path = DATASETS_ROOT / "IXI" / "HDF5" / "data_US.mat"
tf_path = DATASETS_ROOT / "tfrecords_dataset" / "IXI" / "test" / "test_map_8x"
#create_from_hdf5_complex(str(tf_path), str(h5_path), h5_key="image_4x", label_index=0, shuffle=0)
create_from_hdf5_magnitude(str(tf_path), str(h5_path), h5_key="map_8x", label_index=0, shuffle=0)
#create_from_hdf5_coil_maps(str(tf_path), str(h5_path), h5_key="coil_maps", label_index=0, shuffle=0)