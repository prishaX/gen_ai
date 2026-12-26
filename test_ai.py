import torch
import numpy as np
import cv2

print("NumPy version:", np.__version__)
print("OpenCV version:", cv2.__version__)
print("PyTorch version:", torch.__version__)

# Check if PyTorch can see an NVIDIA GPU (if your laptop has one)
cuda_available = torch.cuda.is_available()
print("Is CUDA (NVIDIA GPU) available for PyTorch?", cuda_available)

if cuda_available:
    print("GPU Device Name:", torch.cuda.get_device_name(0))
else:
    print("Running on CPU (completely fine for learning basics!).")
    