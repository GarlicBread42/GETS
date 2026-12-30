# GETS
**German Extrazoom Trainset for OTTD**

**What is this?**

GETS is a newgrf for the Open Source Transport Simulation OpenTTD.
It is an Extrazoom-grf, which contains 4x-Zoom sprites. Although it is technically 32bpp, it aims to stay close to the original colours.
Trains are carefully modelled after their real-life models using Magica Voxel and Timberwolfs GoRender.
Compatible with OpenTTD 13.0 and after, the grf makes use of the new variants feature, displaying most trains in historic and up-to-date liveries 
of either German State or Privately owned railway companies.

The trains in this grf are longer than standard and do not contain a Company-Colour Option. Multiple-Units are fixed length and try to resemble those consists found on german rails. 

**How to build from source?**

The pre-compiled grf is only available via OpenTTD's online content downloader at the moment.
This grf uses StarRaids NML-Patcher to build. To build from source, install Python 3.11 and the packages in `requirements.txt`, then run `python scripts/build.py`. The output filename is derived from `VERSION`.

Pull requests run the automated source checks and build the GRF. A successful push to `main` or `master` publishes a GitHub release when the version in `VERSION` does not already have a release. Pushes to `feat/**` also build and publish a prerelease such as `0.8-beta.feat-example.42`; the branch name and workflow run number make each beta release unique. Bump `VERSION` to publish the next stable release; manual runs are also available through GitHub Actions.

**Licensing and Thanks**

This grf is licensed under GPL v2.0. Non-comercial redistribution, decompiling, and modifying are all encouraged.

The Team wants to thank:

Timberwolf for creating, providing and teaching the Voxel-to-Sprite-Toolchain.
StarRaid for his NML-patcher.
andythenorth, 2TallTyler, EmperorJake, and countless other Dev's for advice, remarks and suggestions - but most of all for patient answers on tons of questions.
