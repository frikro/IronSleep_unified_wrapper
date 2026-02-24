#/bin/bash
git clone git@github.com:frikro/IronSleep_unified_wrapper
cd IronSleep_unified_wrapper/
mkdir external
 git submodule add -b WIP_romeoPhaseUnwrapping   git@gitlab.gwdg.de:cbs-neurophy/image-reconstruction.git   external/image-reconstruction
 git submodule add git@github.com:IronSleep/MPM_bidsification.git external/MPM_bidsification
 git submodule add https://github.com/nkuegler/loraks_reconstruction.git external/loraks_reconstruction
 git submodule add git@gitlab.gwdg.de:cbs-neurophy/nogradwarp external/nogradwarp  
 git submodule add -b main git@gitlab.gwdg.de:cbs-neurophy/gradient-nonlinearity-correction-scripts.git external/gradient-nonlinearity-correction
 git submodule add git@github.com:rordenlab/dcm2niix.git external/dcm2niix