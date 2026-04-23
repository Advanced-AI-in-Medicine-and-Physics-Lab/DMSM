# Dual-domain Multi-path Self-supervised Diffusion Model for Accelerated MRI Reconstruction

This is the official tensorflow implementation of the deep leraning model DMSM for accelerated MRI reconstruction

## Abstract
Magnetic resonance imaging (MRI) is a vital diagnostic tool, but its inherently long acquisition times reduce clinical efficiency and patient comfort. Recent advancements in deep learning, particularly diffusion models, have improved accelerated MRI reconstruction. However, existing diffusion models' training often relies on fully sampled data, models incur high computational costs, and often lack uncertainty estimation, limiting their clinical applicability. To overcome these challenges, we propose a novel framework, called Dual-domain Multi-path Self-supervised Diffusion Model (DMSM), that integrates a self-supervised dual-domain diffusion model training scheme, a lightweight hybrid attention network for the reconstruction diffusion model, and a multi-path inference strategy, to enhance reconstruction accuracy, efficiency, and explainability. Unlike traditional diffusion-based models, DMSM eliminates the dependency on training from fully sampled data, making it more practical for real-world clinical settings. We evaluated DMSM on two human MRI datasets, demonstrating that it achieves favorable performance over several supervised and self-supervised baselines, particularly in preserving fine anatomical structures and suppressing artifacts under high acceleration factors. Additionally, our model generates uncertainty maps that correlate reasonably well with reconstruction errors, offering valuable clinically interpretable guidance and potentially enhancing diagnostic confidence.
## Prerequisites
Required packages can be installed through:

`conda env create -f environment.yml`

Then activate the environment:

`conda activate ssdiffrecon_env`

## Datasets and Checkpoints
- [IXI dataset](https://brain-development.org/ixi-dataset/)
- [fastMRI Brain dataset](https://fastmri.med.nyu.edu/)

The Coil-sensitivities-maps are generated through [ESPIRIT](http://people.eecs.berkeley.edu/~mlustig/Software.html)

The IXI images we used are 256x256, and fastMRI images are 2x512x512([real,imag]).

The dataset generation settings are designed in `Data/CreateDataset.py`. You can run `Data/DatasetPrep.py` to convert source HDF5/MAT data into TFRecords.

Expected project-local dataset root:

`DMSM/Data/datasets/`

Typical subfolders used by the training/evaluation code:

- `Data/datasets/tfrecords_dataset/IXI/test/test_us_8x/`
- `Data/datasets/tfrecords_dataset/IXI/test/test_map_8x/`
- `Data/datasets/tfrecords_dataset/fastMRI/ssdiff/ssdiff_train_us/`
- `Data/datasets/tfrecords_dataset/fastMRI/ssdiff/ssdiff_train_mask/`
- `Data/datasets/tfrecords_dataset/fastMRI/ssdiff/ssdiff_train_coil_maps/`
- `Data/datasets/tfrecords_dataset/fastMRI/test/T1/test_us_4x/`
- `Data/datasets/tfrecords_dataset/fastMRI/test/T1/test_map_4x/`
- `Data/datasets/tfrecords_dataset/fastMRI/test/T1/test_coil_maps/`

The datasets and checkpoints we use will be shared through Google Drive soon.

## Training
`Run.py` supports two modes: `--train` and `--eval`, and two datasets: `ixi` (single-coil) and `fastMRI` (multi-coil).

To train the single-coil model (IXI):

`python Run.py --train --dataset ixi --gpu 0 --exp_name ixi_run_1`

To train the multi-coil model (fastMRI):

`python Run.py --train --dataset fastMRI --gpu 0 --exp_name fastmri_run_1`

Useful optional arguments:

- `--batch_size` (default: 1)
- `--lr` (default: 1e-5)
- `--num_diffusion_timesteps` (default: 1000 for training)
- `--results_dir` (default: `../Results/`)
- `--optimizer` (`adam` by default)

Training flow in `Run.py`:

1. Build dataset loader with `datasets.get_dataset(..., phase='train')`.
2. Build diffusion model with `GaussianDiffusion2` and dataset-specific backbone.
3. For self-supervised training, generate partial masks via `PartialMask.partial_mask_creator` and build masked inputs.
4. Optimize reconstruction diffusion loss using dataset-specific SSDU loss functions.

## Evaluation
To evaluate from a checkpoint:

`python Run.py --eval --dataset fastMRI --gpu 0 --eval_checkpoint <path_to_checkpoint> --results_dir ./Results/fastMRI_eval`

or

`python Run.py --eval --dataset ixi --gpu 0 --eval_checkpoint <path_to_checkpoint> --results_dir ./Results/ixi_eval`

Evaluation flow in `Run.py`:

1. Build test dataset with `datasets.get_dataset(..., phase='test')`.
2. Construct the same model structure as training.
3. Set `num_diffusion_timesteps=5` in eval mode for faster sampling.
4. Run `EvalWorker` and write outputs to `--results_dir`.

## Notes

- Class names used by this repo are `DMSM_Model` (single-coil) and `DMSM_Model_Multicoil` (multi-coil).
- Paths in data utilities are configured as project-relative paths under `DMSM/Data/datasets/`.


## Citation
`@article{zhang2025dual,
  title={Dual-domain Multi-path Self-supervised Diffusion Model for Accelerated MRI Reconstruction},
  author={Zhang, Yuxuan and Hao, Jinkui and Zhou, Bo},
  journal={arXiv preprint arXiv:2503.18836},
  year={2025}
}
`