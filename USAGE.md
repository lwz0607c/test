# GitHub贡献日历生成器使用说明

这个Python脚本可以帮你生成GitHub贡献记录，让你的GitHub热力图变绿。

## 使用步骤

### 1. 创建GitHub仓库
```bash
# 在GitHub上创建一个新的仓库（比如叫 contributions）
# 然后克隆到本地
git clone https://github.com/yourusername/contributions.git
cd contributions
```

### 2. 运行脚本
```bash
# 基本使用 - 生成过去一年的随机贡献
python3 github_contributions.py

# 指定日期范围
python3 github_contributions.py --start 2024-01-01 --end 2024-12-31

# 指定提交强度
python3 github_contributions.py --intensity heavy --start 2024-01-01 --end 2024-12-31

# 生成后自动推送
python3 github_contributions.py --intensity moderate --push
```

### 3. 参数说明

- `--start`: 开始日期 (格式: YYYY-MM-DD)，默认为一年前
- `--end`: 结束日期 (格式: YYYY-MM-DD)，默认为今天
- `--intensity`: 提交强度，可选值：
  - `light`: 轻度 (50%概率提交，每天1-3次)
  - `moderate`: 中度 (80%概率提交，每天2-6次)
  - `heavy`: 重度 (每天5-15次提交)
  - `random`: 随机 (70%概率提交，随机次数)
- `--push`: 自动推送到远程仓库

## 使用示例

```bash
# 填充2024年全年，中等强度
python3 github_contributions.py --start 2024-01-01 --end 2024-12-31 --intensity moderate

# 填充最近3个月，轻度提交
python3 github_contributions.py --start 2024-07-01 --intensity light

# 重度填充并自动推送
python3 github_contributions.py --intensity heavy --push
```

## 注意事项

⚠️ **重要提示**: 这个脚本仅用于学习和演示目的。过度使用可能违反GitHub的使用条款。

1. 首次运行会自动创建git仓库和README文件
2. 脚本会在`contributions/`目录下创建文件来记录每次提交
3. 每个提交都有对应的时间戳，确保在GitHub上正确显示
4. 建议创建专门的仓库来存放这些贡献记录

## 效果

运行后，你的GitHub个人页面的贡献热力图会显示相应的绿色方块，让你的GitHub看起来更加活跃！