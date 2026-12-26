# 显化壁纸工厂 · xianhua-wallpaper-studio

把「一个主题」做成「一套全设备壁纸」，并在电商 / 二手 / 内容平台上真实卖出、真实交付的端到端 Skill。

不是「教你画壁纸」，而是把整条生意跑完：**先验平台类目准入 → 再出图 → 再上架 → 最后用一条不会白送的链路交付**。

## 它解决什么问题

| 常见坑 | 本 Skill 的处理 |
| --- | --- |
| 做了 10 张图才发现虚拟类目对个人新号锁死 | 第 0 步先做 5 分钟类目准入核查，锁死就换平台，不白干 |
| 一张图裁成 5 个尺寸，贴着设备全是变形 | 同一主题按 9:16 / 3:4 / 16:9 / 1:1 / 3:7 分别出图，构图重排 |
| 主图放裸图，点击率低 | 统一出设备样机图（手机锁屏 / 折叠屏双机 / 三件套），主图第 1 张必须体现「套装张数」 |
| 发货链接写进公开描述，被人白拿 | 铁律：链接与提取码只进私信和台账；交付前必须用未登录浏览器实测 |
| 卖了三单不知道为什么有单 | 台账 + 曝光/浏览/成交三率 + 每日擦亮，先改主图再改标题最后降价 |

## 六步流程

1. **类目准入核查（5 分钟）**：用个人号进发布页，确认虚拟 / 电子资源 / 电子模版素材类目可选；不可选就立刻换平台。
2. **选题（15 分钟）**：具体意象 + 结果祝福（月下折桂、柿柿如意、offer 到手…），一次做 1–2 个主题。
3. **出图（同主题 5 尺寸）**：每张单独生成，手机版上方留 1/5 净空给锁屏时间，长边 ≥ 2000px。
4. **样机图 + 商品主图**：2–5 张，顺序固定；第一张就让买家看懂「买的是 10 张」。
5. **上架**：标题结构 `风格 + 主题 + 套装 + 全设备 + 高清原创`；描述四段式；三档价格锚点。
6. **交付与运营**：打包脚本生成 zip → 加密网盘永久链接 → 未登录自检 → 私信发货 → 擦亮 + 台账 + 复盘。

细则在 `references/`，命令在 `scripts/`。

## 目录结构

```text
xianhua-wallpaper-studio/
├── SKILL.md                      # 主流程（Agent 入口）
├── agents/doubao.yaml            # 宿主展示名：显化壁纸工厂
├── references/
│   ├── prompts.md                # 出图 / 样机 / 主图提示词与负面词
│   ├── copywriting.md            # 标题、描述、笔记、发货与售后话术
│   ├── listing-sop.md            # 平台类目门槛实测与上架步骤
│   ├── publish-playbook.md       # 打包→网盘→上架的完整 SOP 与踩坑
│   └── ops.md                    # 定价、台账模板、日报指标、放量路径
└── scripts/
    └── make_delivery_pack.py     # 一条命令生成交付 zip（重命名+使用说明+校验）
```

## 安装

**豆包工作（推荐）**：在技能市场 / 插件页搜索「显化壁纸工厂」安装，直接在对话里说「我想做一套显化壁纸卖」即可触发。

**其他支持 `SKILL.md` 的宿主**：把整个 `xianhua-wallpaper-studio/` 目录放进宿主的技能目录，例如

- 豆包工作本机：`<User Data>/.doubao/agent_mode/workspace/.user_skills/xianhua-wallpaper-studio/`
- Claude / 其他 Agent：对应 `skills/xianhua-wallpaper-studio/` 目录

目录必须保留 `SKILL.md` 与 `agents/doubao.yaml`，否则部分宿主不认展示名。

## 快速开始

```text
用户：我想做一套「offer 到手」主题的显化壁纸，卖到闲鱼上
Agent：（按 SKILL.md）先查类目 → 出 5 尺寸图 → 出样机与主图 → 写标题描述 → 打包 → 给发货话术
```

打包交付包（脚本只依赖标准库）：

```bash
python scripts/make_delivery_pack.py --src "./offer到手" --theme "offer到手" --out "./dist"
# 双主题套装：
python scripts/make_delivery_pack.py --src "./月下折桂" --src "./offer到手" --theme "ShuangZhuti" --out "./dist"
```

输出：`dist/交付包/`（重命名后的壁纸 + 样机 + 使用说明.txt）与 `dist/<主题>_全设备套装.zip`，并打印 5 个比例是否齐全、体积是否超 100MB。

## 效果示例

![手机锁屏样机](https://aka.doubaocdn.com/s/tjJkLIwcQj)
![三件套样机](https://aka.doubaocdn.com/s/l8e0HaFCk8)
![折叠屏双机样机](https://aka.doubaocdn.com/s/ODedIgnTC1)

## 合规红线

- 只用原创或 AI 生成图，不碰明星 / 动漫 IP / 品牌 logo / 他人摄影作品。
- 宣传张数、尺寸、分辨率必须与交付包一致；写明「虚拟商品不支持退款」。
- 站内不写「加微信 / 私信下单」等导流话术。
- 平台若提示需要资质或保证金，先算回本周期再决定，不硬上。

## 许可

MIT，见 `LICENSE`。
