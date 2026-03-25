import torch
print("PyTorch 版本:", torch.__version__)
print("CUDA 是否可用:", torch.cuda.is_available())

# 测试创建张量
x = torch.rand(2, 2)
print("随机张量：")
print(x)