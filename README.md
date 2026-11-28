# pairwise-motheye-antireflect-nano

## 领域

游戏、图形与多媒体

## 主题

蛾眼纳米柱抗反射微表面

## 说明

曲面柱距重采样、BRDF 能量归一、法线 mip 代际。

初始状态下 `graphics/motheye.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
