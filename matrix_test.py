import torch

# 定义矩阵
A = torch.tensor([[1.0, 2.0], [3.0, 4.0]])
B = torch.tensor([[5.0, 6.0], [7.0, 8.0]])

# 矩阵乘法
C = torch.matmul(A, B)

print("矩阵 A：")
print(A)
print("矩阵 B：")
print(B)
print("矩阵相乘结果：")
print(C)