"""
Rebuild OPETIA's 19 subcortical ROI masks from FSL's Harvard-Oxford
subcortical probabilistic atlas (HarvardOxford-sub-prob-2mm.nii.gz).

FSL stores probabilities as 0-100 (%), so the threshold below is in percent.
10% matches the threshold used for OPETIA's cortical masks.

Usage (from this folder, with FSL installed):
    python build_subcortical_masks.py
"""
import os
import glob
import numpy as np
import nibabel as nib

THRESHOLD_PERCENT = 10

here = os.path.dirname(os.path.abspath(__file__))
fsldir = os.environ.get("FSLDIR", os.path.expanduser("~/fsl"))
prob_path = os.path.join(fsldir, "data", "atlases", "HarvardOxford", "HarvardOxford-sub-prob-2mm.nii.gz")
prob = nib.load(prob_path).get_fdata()

# OPETIA ROI number -> volume index (0-based) in the FSL subcortical 4D atlas
opetia_to_fsl = {
    1: 1,    # Left Cerebral Cortex
    2: 2,    # Left Lateral Ventricle
    3: 3,    # Left Thalamus
    4: 4,    # Left Caudate
    5: 5,    # Left Putamen
    6: 6,    # Left Pallidum
    7: 7,    # Brain-Stem
    8: 8,    # Left Hippocampus
    9: 9,    # Left Amygdala
    10: 10,  # Left Accumbens
    11: 12,  # Right Cerebral Cortex
    12: 13,  # Right Lateral Ventricle
    13: 14,  # Right Thalamus
    14: 15,  # Right Caudate
    15: 16,  # Right Putamen
    16: 17,  # Right Pallidum
    17: 18,  # Right Hippocampus
    18: 19,  # Right Amygdala
    19: 20,  # Right Accumbens
}

for roi, vol in opetia_to_fsl.items():
    out_path = glob.glob(os.path.join(here, f"{roi}_*.nii.gz"))[0]  # keep existing file name
    ref = nib.load(out_path)  # keep existing geometry and data type
    mask = (prob[..., vol] >= THRESHOLD_PERCENT).astype(ref.get_data_dtype())
    nib.save(nib.Nifti1Image(mask, ref.affine, ref.header), out_path)
    print(f"{os.path.basename(out_path)}: {int(mask.sum())} voxels")
