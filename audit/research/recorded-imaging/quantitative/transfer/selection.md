Stage H. Different data. Exploratory. Decision before downloading any new images.
26 December 2026. Project study, no external preregistration. The same-acquisition
MP2RAGE values, memberships, masks and results were seen. In the retained Zenodo
version 4590281 directory 12 of 29 person-visits at 5 sites have both mp2rage_T1_gdc_brain
and mpm_T1.nii.gz. Count all 12 and every exclusion. Voelker et al section 2.2.5
uses multi-echo gradient echo data for multiparameter mapping (MPM).
Do not conflate maps with rates. Released mpm_T1 is described in seconds.
The rank comparison requires no assumption about the scaling of the MP2RAGE T1 unit.
Both may use common calibration sources. No clinical or physical validation.
Before any new measurement inspect stored headers only from all 12 mpm_T1
files. Range fetch through Zenodo only. Require 12 members with pinned reviewed
size, file ID, byte hashes and CRCs under the same known central directory.
Save no raw data in Git. Require valid lengths and extract just the selected
files locally. Unmasked, distinct measurement. Stop for a new plan before
any analysis if shapes or transforms are ambiguous. Check every q/sform, codes,
slope sign, transform determinant, spacing, axes. Keep all diagnostics and any
mismatch. No access to new voxel values until analysis plan. Limit each to 80 MB
compressed, 64 million grid positions and 2 hours. Terminal attempt if incomplete.
Alternative methods for later analysis including no analysis: use recorded index
if explicitly identical coordinates, physically nearest via exact sform-to-sform,
qform check, trilinear, idealized alignment, estimated rigid/affine/nonrigid
alignment, pooled histograms only, common spatial boxes, independent dataset,
same-visit phantom, stored prealigned pairs. Realistic question is portability of
a band rule across *exported grids*. No guaranteed voxel alignment or accuracy.
Physical registration claim blocked absent external evidence. Compare all
simpler methods in the same-acquisition study plus same denominator to MP2RAGE
uniform contrast. Include failures, changing masks, interpolation effects and
what G2 can certify versus inverse entropy. Choose and bind before measurement.
