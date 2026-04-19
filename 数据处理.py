# 功能实现：电位滴定曲线绘制 + 一阶/二级微商计算 + 滴定终点自动识别
# 主要编写：豆包
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

# 数据（按顺序对应填写个人实验数据）
V = np.array([0, 2, 4, 6, 8, 10, 12, 12.2, 12.4, 12.6, 12.7, 12.8, 13,15, 17, 19, 21, 23, 25, 27, 27.2, 27.4, 27.6, 27.8, 28, 29,29.2, 29.4, 29.6, 29.7, 29.8, 29.9, 30])
E = np.array([-211, -195, -180, -167, -154, -136, -105, -97, -92, -83, -81,-74, -63, -3, 18, 32, 45, 58, 77, 112, 122,134, 156, 190, 211,244, 247, 252, 255, 255, 257, 258, 259])
# 微商计算
def calc_derivatives(V, y):
 dy_dV = np.diff(y) / np.diff(V)
 V_mid1 = (V[:-1] + V[1:]) / 2
 
 d2y_dV2 = np.diff(dy_dV) / np.diff(V_mid1)
 V_mid2 = (V_mid1[:-1] + V_mid1[1:]) / 2
 
 sign = np.sign(d2y_dV2)
 change_idx = np.where(np.diff(sign) != 0)[0]
 endpoints = []
 for idx in change_idx:
 v0, v1 = V_mid2[idx], V_mid2[idx+1]
 y0, y1 = d2y_dV2[idx], d2y_dV2[idx+1]
 v_eq = v0 - y0 * (v1 - v0) / (y1 - y0)
 endpoints.append(v_eq)
 return V_mid1, dy_dV, V_mid2, d2y_dV2, np.array(endpoints)

V1, dE_dV, V2, d2E_dV2, endpoints = calc_derivatives(V, E)
v_end = endpoints[0]

# 绘图
plt.figure(figsize=(14, 10))

# 1. E-V 滴定曲线
plt.subplot(2, 2, 1)
plt.plot(V, E, 'bo-', label='E-V 曲线', markersize=6)
#滴定终点
#plt.axvline(v_end, color='red', linestyle='--', linewidth=2, label=f'终点：{v_end:.2f} mL')
plt.xlabel('滴定剂体积 V / mL')
plt.ylabel('电位 E / mV')
plt.title('电位滴定曲线')
plt.legend()
plt.grid(alpha=0.3)

# 2. 一级微商 ΔE/ΔV
plt.subplot(2, 2, 2)
plt.plot(V1, dE_dV, 'ro-', label='ΔE/ΔV', markersize=5)
#滴定终点
#plt.axvline(v_end, color='red', linestyle='--', linewidth=2)
plt.xlabel('V / mL')
plt.ylabel('一级微商 ΔE/ΔV / (mV/mL)')
plt.title('一级微商曲线')
plt.legend()
plt.grid(alpha=0.3)

# 3. 二级微商 Δ²E/ΔV²
plt.subplot(2, 2, 3)
plt.plot(V2, d2E_dV2, 'go-', label='Δ²E/ΔV²', markersize=5)
#滴定终点
#plt.axvline(v_end, color='red', linestyle='--', linewidth=2)
plt.axhline(0, color='k', linewidth=1)
plt.xlabel('V / mL')
plt.ylabel('二级微商 Δ²E/ΔV² / (mV/mL²)')
plt.title('二级微商曲线')
plt.legend()
plt.grid(alpha=0.3)

plt.tight_layout()
plt.show()

print(f'滴定终点体积：{v_end:.2f} mL')
# 主要编写：豆包
