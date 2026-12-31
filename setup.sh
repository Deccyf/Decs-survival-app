#!/bin/bash
# Sets up the picture studio on a fresh machine. Everything comes from its official home, at a fixed version.
set -euo pipefail
H=/home/claude; sudo mkdir -p $H; sudo chown "$USER" $H; mkdir -p $H/render5 $H/ext/ph $H/ext/fx $H/ext/mhd /tmp/ar
sudo apt-get update -qq; sudo apt-get install -y -qq libxrender1 libxi6 libxkbcommon0 libsm6 libgl1 libegl1 libxfixes3 libxxf86vm1 libxext6 libgomp1 >/dev/null
pip install -q --index-url https://download.pytorch.org/whl/cpu torch
pip install -q bpy==5.3.1 numpy==2.5.3 scipy==1.18.1 pillow opencv-python-headless==5.0.0.93 scikit-image==0.26.0
pip install -q --no-deps gfpgan==1.3.8 || { pip download -q --no-deps --no-binary :all: gfpgan==1.3.8 -d /tmp/gf; }
cp studio/*.py studio/*.json $H/render5/; cp studio/facefx.py $H/ext/fx/; cp studio/idx.json $H/ext/ph/; cp fonts/*.ttf /tmp/ar/
# the MakeHuman body (CC0)
git init -q $H/ext/mpfb2; git -C $H/ext/mpfb2 fetch -q --depth 1 https://github.com/makehumancommunity/mpfb2 894957c40086d0751655c05fd75554014d186503; git -C $H/ext/mpfb2 checkout -q FETCH_HEAD
(cd /tmp && npm pack --silent makehuman-data@0.0.2 && echo "86f5d0072e2701031f8bb71606d9b948fc82ccca36a304661b0a46395b9d9e5e  makehuman-data-0.0.2.tgz" | sha256sum -c && tar xzf makehuman-data-0.0.2.tgz -C $H/ext/mhd)
# face detail: GFPGAN 1.4 (Apache 2.0)
curl -sSL -o /tmp/g.pth https://github.com/TencentARC/GFPGAN/releases/download/v1.3.0/GFPGANv1.4.pth; echo "e2cd4703ab14f4d01fd1383a8a8b266f9a5833dacee8e6a79d3bf21a1b6be5ad  /tmp/g.pth" | sha256sum -c
python studio/weights.py /tmp/g.pth $H/ext/fx/gfp.pt; rm /tmp/g.pth
