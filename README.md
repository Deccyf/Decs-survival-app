# The picture studio

This branch makes the pictures for the Survival app. It isn't part of the app or the website, which live on `main`.

It builds each scene in Blender from free models, materials and light: the MakeHuman body (CC0), Poly Haven and ambientCG (CC0). Face detail comes from GFPGAN 1.4 (Apache 2.0). Lettering is Archivo (Open Font License, in `fonts/OFL.txt`).

A push to this branch makes the pictures listed in `jobs.json` and puts them on the branch `pictures-out`. Both branches can be deleted at any time.
