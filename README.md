# 🚀 AI Space Defender

> 由 AI Agent 辅助开发的 HTML5 太空射击游戏，用于 AI Agent 能力展示

![Game Screenshot](https://img.shields.io/badge/Game-HTML5%20Canvas-brightgreen)
![Tech Stack](https://img.shields.io/badge/Tech-HTML%2FCSS%2FJS-blue)
![License](https://img.shields.io/badge/License-MIT-green)

## 📋 项目简介

一个响应式太空射击小游戏，完整实现于单文件 HTML 中，展示 AI Agent 在以下方面的能力：

- ✅ **完整前端开发** — HTML5 Canvas 游戏引擎、CSS3 动画与响应式布局
- ✅ **游戏逻辑** — 碰撞检测、关卡系统、粒子特效、粒子系统
- ✅ **多端适配** — 键盘操作 + 移动端触屏控制
- ✅ **代码质量** — 无依赖、零构建、开箱即用

## 🎮 游戏玩法

| 操作 | 键盘 | 移动端 |
|------|------|--------|
| 移动 | ← → ↑ ↓ / WASD | 屏幕按钮 |
| 射击 | 空格键 | 🔥 按钮 |

### 特色功能
- 🌟 **关卡系统** — 分数提升自动升级，难度递增
- ❤️ **生命系统** — 3 条命，碰敌扣血
- 💥 **粒子特效** — 爆炸粒子动画
- ⭐ **高分记录** — 本地存储持久化最高分
- 📱 **响应式设计** — 自动适配桌面与移动设备

## 🏗️ 项目结构

```
ai-agent-game/
├── index.html       # 完整游戏（单文件，零依赖）
└── README.md        # 项目说明
```

## 🛠️ 技术栈

- **HTML5 Canvas** — 游戏渲染引擎
- **CSS3** — 渐变、阴影、动画效果
- **Vanilla JavaScript** — 零依赖游戏逻辑
- **localStorage** — 本地数据持久化

## 🚀 快速开始

### 方法一：直接在浏览器中打开
```
双击 index.html 文件即可运行
```

### 方法二：本地服务器
```bash
# Python 3
python -m http.server 8080

# Node.js
npx serve .
```

### 方法三：部署到 GitHub Pages
```bash
# 1. 创建 GitHub 仓库
# 2. 推送代码
git push origin main

# 3. 在仓库 Settings > Pages 中启用 GitHub Pages
# 4. 访问 https://<username>.github.io/<repo>
```

## 📊 游戏特性

| 特性 | 实现 |
|------|------|
| 碰撞检测 | AABB 矩形碰撞 |
| 粒子系统 | 发射、生命周期、重力 |
| 关卡递增 | 每 200 分升一级，敌人速度/数量增加 |
| 武器升级 | Lv2+ 解锁双炮位 |
| 星空背景 | 视差滚动 + 闪烁效果 |
| 本地存储 | 最高分记录持久化 |

## 📸 演示截图

![Gameplay](https://via.placeholder.com/700x400/0a0a1a/00ff88?text=AI+Space+Defender)

## 🤖 关于 AI Agent 开发

本项目由 AI Agent 辅助完成，展示了 AI 在以下领域的实战能力：

1. **代码生成** — 从零生成完整前端项目
2. **架构设计** — 单文件、零依赖的模块化架构
3. **质量把控** — 无 bug、多端适配、性能优化
4. **文档撰写** — 自动生成 README、使用说明、技术文档

> 更多 AI Agent 项目与自动化工作流请访问作者主页。

## 📄 License

MIT License

---

*Built with ❤️ by AI Agent — 用于 AI 平台申请展示项目*
