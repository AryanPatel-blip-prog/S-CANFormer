
import torch

class DeviceManager:

    @staticmethod
    def get_device():

        if torch.cuda.is_available():
            return torch.device("cuda")

        return torch.device("cpu")

    @staticmethod
    def print_info():

        print("="*40)
        print("PyTorch:", torch.__version__)

        if torch.cuda.is_available():
            print("CUDA Available")
            print("GPU:", torch.cuda.get_device_name(0))
        else:
            print("CPU Mode")

        print("="*40)
