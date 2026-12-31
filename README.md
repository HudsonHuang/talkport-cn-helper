# talkport-cn-helper

面向中国大陆粉丝的 **Talkport 1on1 线上见面会购票 + 乐一番（Leyifan）日本转运** Agent Skill。

适用于所有在日本 Talkport 平台举办、附带 CD / 周边实体发货的声优、乐队、偶像 1on1 线上通话活动（如 BanG Dream!、Love Live!、武士道及其他日系艺人活动）。

<p align="center">
  <img src="./assets/booking-success.png" alt="Talkport 预定成功截图示例" width="680" />
</p>

> [!IMPORTANT]
> **适用对象：本 Skill 专为「具备浏览器自动化 / 网页交互能力」的 AI Agent 设计**（例如 Antigravity 内置浏览器、Claude Code + Chrome DevTools / Playwright MCP、Codex / OpenCode + Browser MCP 等）。
> 如果你的 Agent 仅具备纯文本对话能力，它仍可按本仓库文档充当逐步人工核对助手，但无法自动代填网页表单。

---

## 这个 Skill 能帮你做什么

1. **购票前核查与比价**：实时打开目标 Talkport 场次页核对余票、区分日本时间（JST）与北京时间（CST），并按不同盘型（如通常盘 vs Blu-ray 限定盘）换算含日本国内运费后的**每秒单价**。
2. **乐一番认证与日本仓地址获取**：提前审查你的居住地证明截图是否合格、协助旋正身份证正反面照片、在乐一番后台填写国内地址并交由你本人完成短信验证，最终完整提取专属日本仓库地址与 `LYFxxxxxxx` 会员识别码。
3. **Talkport 锁票填表与避坑**：在 Talkport 预约页自动填入符合要求的日文/英文收件姓名、日本仓库地址与会员识别码，**避开「改填日本仓座机导致 MFA 短信卡死」和「验证跳转空列表导致假锁票」两个高频致命坑**，提交前暂停供你逐字核对，最终确认锁定并查出精确到秒的分配通话时段。
4. **参会与收货收尾**：输出通话当天（手机 Talkport App）与专辑发售发货后（乐一番入库转运）的清晰备忘清单。

---

## 启动前请先准备好（4 件套）

| 准备项 | 具体要求与避坑提示 |
| :--- | :--- |
| **1. Talkport 账号（强烈建议先在手机上注册）** | 网页端尤其是内置浏览器或代理环境下容易触发 Google reCAPTCHA 拦截或直接报 `登録できませんでした`。<br>注册需填写能收验证码的手机号，**国内 `+86` 手机号经常收不到短信或直接被拒**——**推荐下载中国移动「无忧行」App 开通一个香港地区手机号（`+852`）接收验证短信**。<br>*(放心：1on1 视频通话全程在手机 Talkport App 内通过网络音视频进行，不会拨打普通语音电话，香港号只要能收短信即可。)* |
| **2. 身份证号与正反面照片** | 乐一番按日本《犯罪收益转移防止法》要求完成三要素实名认证（国内手机号短信验证 + 身份证正反面）。官方允许在证件照上添加半透明「仅供乐一番身份认证使用」水印，不遮挡关键信息即可。 |
| **3. 居住地证明截图** | **仅当「国内实际收货地址」与「身份证住址」不一致时需要**（支持 jpg/png，≤10MB）。<br>推荐使用**淘宝或京东已签收/完成订单详情截图**，**务必点开手机号/姓名旁的「闭眼隐私图标」露出完整真实姓名、完整手机号和完整地址**。<br>⚠️ 支付宝/微信水电煤缴费回单通常既没有姓名又对门牌号打码，**容易被审核驳回**。 |
| **4. 支付方式 & 邮箱** | 涉及绑卡、买点（`pt`）和最终付款必须由本人操作。若国内 Visa/Mastercard 被拒，请检查是否开通 3D Secure，或改用 JCB 卡、全币种卡或官方说明支持的 Vandle Card 等预付卡。若乐一番与 Talkport 用了不同邮箱，后续记得两边都查邮件。 |

---

## 实战踩过的核心大坑（已内置进 Skill 防护规则）

* **绝不要在 Talkport 邮寄页把手机号改填成乐一番日本仓座机**：Talkport 的邮寄表单直接修改账号本体的 `user[phone_number]`，一旦改成仓库座机（`03-xxxx-xxxx`），保存瞬间会触发强制 SMS 验证往座机发验证码导致彻底卡死。**正确做法是保留你自己能收短信的香港手机号**；乐一番商业转运仓依靠 `LYFxxxxxxx` 会员识别码批量签收入库，不影响包裹送达。
* **过完短信验证或买完点数后，别被空的 `/bookings` 页误导**：验证完成常会跳回「目前还没有预约中的交谈」，其实点数还没扣、票还没锁。必须重新进场次（注意 **3 分钟锁单倒计时**）点「同意并预定」，并在 `/bookings` 确认**点数已扣且出现精确到秒的通话时段**。
* **乐一番身份证正反面定义**：乐一番页面把**国徽面**标为「正面」、把**人像面**标为「反面」，上传时必须对应。
* **乐一番桌面端窄屏跳 H5**：浏览器窗口太窄时 `crm.leyifan.cn` 会自动跳去手机版并清空未保存的弹窗，Skill 已要求 Agent 保持桌面视口并在单次步骤内提交第 1 步表单。
* **Talkport 下单后地址不可修改**：收件人必须用**日文或英文真实姓名**（严禁填昵称；若中文名含日文汉字库没有的纯简体字，建议填英文拼音），并完整带上 `LYFxxxxxxx` 会员识别码。投递失败超期包裹会被废弃且不退款。

---

## 安装与使用

### 方式 1：作为 Skill 安装到你的 Agent

支持遵循 Agent Skills 规范的主流浏览器 Agent（Antigravity、Claude Code、Codex、OpenCode 等）：

```bash
# 使用 skills CLI 一键安装（如已安装 Node.js）
npx skills add HudsonHuang/talkport-cn-helper
```

或手动克隆后，将 `skills/talkport-cn-helper` 目录复制到你所用 Agent 的全局或项目 Skills 目录：

```bash
git clone https://github.com/HudsonHuang/talkport-cn-helper.git
# 示例（按你使用的客户端任选其一）：
cp -r talkport-cn-helper/skills/talkport-cn-helper ~/.agents/skills/
# 或 Claude Code:
# cp -r talkport-cn-helper/skills/talkport-cn-helper ~/.claude/skills/
```

### 方式 2：启动示例 Prompt

安装好 Skill 且你的 Agent 已启用浏览器工具后，直接这样发指令即可（把尖括号内容换成你自己的信息，**不要在公开地方泄露密码、银行卡或证件号**）：

```text
请使用 talkport-cn-helper 帮我完成乐一番日本仓认证和 Talkport 1on1 购票：
- 目标场次链接：https://talkport.com/publishers/<场次ID>/live_detail
- 备选场次链接（可选）：https://talkport.com/publishers/<备选ID>/live_detail
- 乐一番账号邮箱：<你的邮箱>
- 国内收件姓名：<真实姓名>（英文拼音：<First Last>）
- 性别 / 出生日期：<男/女> / <YYYY-MM-DD>
- 国内手机号（乐一番实名用）：<+86 手机号>
- 国内收货地址 & 邮编：<省市区详细地址> / <6位邮编>
- Talkport 账号状态：<已在手机用无忧行香港号注册完成 / 待注册>
（登录密码、短信验证码、银行卡支付和最终下单确认均由我本人接管。）
```

---

## 目录结构

```text
talkport-cn-helper/
├── README.md                                  # 项目首页与中文使用说明
├── LICENSE                                    # MIT 协议
├── assets/
│   └── booking-success.png                    # 脱敏的 Talkport 预定成功展示图
├── skills/
│   └── talkport-cn-helper/
│       ├── SKILL.md                           # 给具备浏览器能力的 Agent 使用的核心执行手册
│       └── references/
│           ├── leyifan-guide.md               # 乐一番实名/地址证明审查/网页自动化避坑细则
│           ├── talkport-guide.md              # Talkport 注册(无忧行香港号)/比价/MFA脱困/锁票验收细则
│           └── templates.md                   # 脱敏信息采集与最终核对卡片模板
└── tests/
    └── check_skill.py                         # 自动化校验脚本（frontmatter、链接、零 PII 泄露检查）
```

## 安全、隐私与本地自检

* **隐私护栏**：Skill 强制要求 Agent 不猜测密码、不绕过人机验证（reCAPTCHA）或短信验证、不接触银行卡信息、不在用户逐字核对前点击最终锁单按钮。
* **本地校验**：修改 Skill 或文档后可运行：

```bash
python3 tests/check_skill.py
```

该脚本会检查 `SKILL.md` frontmatter 格式、所有相对 Markdown 链接有效性、图片白名单，以及全仓库通用 PII 零泄露断言。

## 免责声明

本项目为粉丝开源整理的工作流与避坑指南，与 Talkport、乐一番（Leyifan / Rakuichiban）、中国移动无忧行及任何艺人、唱片或活动主办方均无官方关联。各平台页面结构、认证规则、运费与支付限制可能随时变更，实际操作请以官方页面实时提示为准。
