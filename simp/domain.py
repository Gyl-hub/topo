import numpy as np
import pandas as pd
########################### 读取设计域大小 ############################
nums = np.loadtxt(r"simp\data\settings\domain.txt")
length, width = nums

############################## 划分网格 ##############################
# 节点数量
Nx = 501
Ny = 401

# 创建节点
croodinate_x = np.linspace(0, length, Nx)
croodinate_y = np.linspace(0, width, Ny)
X, Y = np.meshgrid(croodinate_x, croodinate_y)
x_col = X.ravel()
y_col = Y.ravel()

# 保存节点
n = x_col.size
ids = np.arange(1, n + 1)
data = np.column_stack([ids, x_col, y_col])
df = pd.DataFrame({
    "id": np.arange(1, n + 1),   # 单元编号，1 开始
    "x": x_col,
    "y": y_col,
})
df.to_csv(r"simp\data\trans\nodes.csv")

# 单元编号
