# pointcloud_only.py
from omegaconf import OmegaConf  # OmegaConf merges YAML + CLI overrides
from main import GUI             # import the GUI class without running __main__

# Load base config and override from CLI extras (e.g., input=..., save_path=..., outdir=..., gui=false)
opt = OmegaConf.merge(OmegaConf.load("configs/image.yaml"), OmegaConf.from_cli())

# Build and initialize once, then save ONLY the Gaussian point cloud
gui = GUI(opt)
gui.save_model(mode="model")     # writes <outdir>/<save_path>_model.ply and exits
