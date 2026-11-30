# Hamiltonian Mechanics 图示与转录说明

三份 Markdown 通过逐页查看 PDF 渲染图像转录，正文保留原稿英文，公式改为 LaTeX，并按 `Format.md` 整理标题、目录与图注。章节标注 PDF 页码，便于核对。原稿中的重复跨页公式合并，语言和标点作了规范化处理；实质性修正及补充在正文以 `Transcription correction`、`Clarification` 或 `Added` 标出。

- [A：相空间、哈密顿方程与变分推导](../08HamiltonianMechanics-A.md)：PDF 第 1–9 页；第 10 页为空白。
- [B：时间依赖、旋转约束与能量](../09HamiltonianMechanics-B.md)：PDF 第 1–12 页；第 13 页为空白。
- [C：泊松括号、相图与微分推导](../10HamiltonianMechanics-C.md)：PDF 第 1–9 页，无空白页。

## 运行方法

依赖 Python 3、NumPy 和 Matplotlib，依赖列表见 [requirements.txt](requirements.txt)。当前工作环境中已运行验证。

在讲义目录执行：

```bash
python HamiltonianMechanicsImage/make_figures.py
```

也可通过脚本绝对路径从任何目录执行。输出始终写入脚本旁的 `generated/`，每幅图同时生成 PNG 与矢量 PDF。Markdown 引用 PNG，矢量 PDF 可用于排版。无需 LaTeX 安装，也无需图形界面。

可单独重绘一幅图：

```bash
python HamiltonianMechanicsImage/make_figures.py --figure parabolic-bead-phase
python HamiltonianMechanicsImage/make_figures.py --help
```

## 图与原稿的对应关系

所有图均由 [make_figures.py](make_figures.py) 中对应函数绘制，无原稿截图依赖。图形保留原稿物理含义，布局、配色和示意参数重新设计。

| 原稿 | 内容 | 脚本函数 | 输出文件名（PNG / PDF） |
| --- | --- | --- | --- |
| A，第 2 页 | 微观状态与相空间、不可压缩概率流体 | `phase_space_states` | `phase-space-states` |
| A，第 6 页 | 相空间路径的独立变分 | `action_variation` | `action-variation` |
| A，第 8 页 | 两条变分推导路线 | `variational_routes` | `variational-routes` |
| B，第 2 页 | 旋转抛物线导线与珠子 | `rotating_parabolic_wire` | `rotating-parabolic-wire` |
| B，第 5 页 | 临界转速两侧的有效势 | `rotating_effective_potential` | `rotating-effective-potential` |
| C，第 5 页 | 相空间中的光滑轨迹 | `phase_space_flow` | `phase-space-flow` |
| C，第 6 页 | 简谐振子的椭圆相图 | `harmonic_oscillator_phase` | `harmonic-oscillator-phase` |
| C，第 7 页 | 固定抛物线导线上的珠子 | `fixed_parabolic_wire` | `fixed-parabolic-wire` |
| C，第 8 页 | 抛物线珠子的相图及数值轨迹 | `parabolic_bead_phase` | `parabolic-bead-phase` |

## 参数与数值验证

- 相空间概率流体示意图使用行列式为 1 的剪切变换，表现面积保持；三维盒子仅示意高维相空间。
- 变分图中两条路径的坐标、动量端点均重合，便于对照原稿；推导只要求坐标端点固定。
- 旋转导线几何图取 `alpha=0.55`、瞬时方位角 `phi=0.65`，只用于示意。有效势图使用无量纲纵轴，转速比取 `0.6, 1, 1.3`。
- 一般相空间流示意图使用 `H=p-f(q)`，其中 `f(q)=0.5*sin(0.8*q)+0.13*q`，曲线严格满足其哈密顿方程。初始条件标签到各初态的引线不是动力学轨迹。
- 简谐振子取 `m=1, k=0.5`，展示 `E=0.35, 0.8, 1.4` 的解析椭圆；脚本验证各椭圆上的能量。
- 固定抛物线的几何尺度取 `a=1`；一般有量纲关系是 `y=x^2/(2a)`。珠子相图取 `m=g=a=1, E=2`。
- RK4 初态为 `(x,p_x)=(2,0)`，步长 `0.01`，积分 4000 步，总时间 40；再以步长 `0.005` 积分并在相同时刻比较。
- 脚本还以 Hamiltonian 的数值梯度独立核对运动方程，并核对解析能量等高线。

本次运行最大相对能量误差约为 `1.36e-9`，步长减半后的最大状态差约为 `1.17e-8`。每次重绘相图均会重新检查阈值，并将结果保存到 [numerical-validation.json](generated/numerical-validation.json)。RK4 并非辛积分算法；这些数值只验证本次指定区间与步长。

## 主要原稿修正

| 原稿位置 | 修正或明确的含义 |
| --- | --- |
| A，第 3 页 | 区分真正的变量代换与把速度符号机械替换为动量符号；偏导不等式是一般情况。 |
| A，第 5 页 | 链式法则中消失项的系数应为 `∂L/∂q`。 |
| A，第 6–8 页 | `δS=0` 表示驻值，不必为最小值；注明坐标端点条件。 |
| A，第 9 页 | 位置变化率为 `p/m`，不是 `p`。 |
| B，第 2 页；C，第 6 页 | `dH/dt=-∂L/∂t`，补回负号。 |
| B，第 4、9 页 | 统一 `p_rho` 与 `alpha*rho^2` 的符号。 |
| B，第 8 页 | 移动约束不必在每个状态都导致 `H≠E`，准确条件由点积项决定。 |
| B，第 9–10 页 | 功应取时间区间内的能量差，注明积分常数。 |
| C，第 3–4 页 | 按原稿对易子定义，海森堡方程系数为 `1/(i*hbar)`；补全对应规则系数。 |
| C，第 3 页 | 有限时间增量公式注明一阶近似。 |
| C，第 5 页 | 说明哈密顿流与普通梯度流的区别。 |
| C，第 6–8 页 | 注明负动量截距符号、抛物线的长度尺度，以及正动量分支局部极值的含义。 |
