---
name: talkport-cn-helper
description: >-
  Browser-automation workflow for Chinese mainland fans purchasing Japanese
  Talkport 1on1 online talk tickets (with bundled CD/merch shipping) via
  Leyifan (乐一番) Japan forwarding warehouse. Use when a user with a
  browser-capable agent wants to check Talkport slot availability and
  cost-per-second, prepare Talkport registration (recommending mobile signup
  with a Hong Kong +852 number such as 无忧行 when +86 SMS fails), complete
  Leyifan address and real-name certification, obtain a Japan warehouse
  address (LYF member code), fill Talkport shipping details safely without
  triggering landline MFA lockouts, and verify final ticket booking.
---

# Talkport 1on1 购票 & 乐一番日本转运助手

本 Skill 面向**具备浏览器操作能力的 AI Agent**（例如内置浏览器代理、Playwright / Chrome DevTools MCP 或 CUA 工具），用于协助中国大陆粉丝安全、完整地跑通「乐一番日本仓实名认证 → 获取专属日本仓库地址 → Talkport 锁票与填写转运地址 → 预约成功二次验收」全流程。

> **能力前提检查**：执行前先确认当前会话具备网页交互工具。若当前 Agent 仅具备纯文本能力，应直接向用户说明无法接管浏览器，并切换为按本 Skill 与参考文档逐步人工引导模式，切勿假装执行网页操作。

## 强硬安全与隐私护栏（全流程生效）

1. **敏感凭据与支付交由用户本人**：绝不猜测、生成并自动提交账号密码（若用户主动要求生成强密码，仅在对话中提供给用户自行粘贴）、绝不输入银行卡/支付密码/CVV、绝不代点购买点数或最终扣点锁单按钮（`同意并预定`）。
2. **绝不绕过安全验证**：遇到登录、短信验证码（SMS）、邮件验证、Google reCAPTCHA 或其他风控校验时，暂停并清晰告知用户接管操作。
3. **Talkport 邮寄页严禁把手机号改成日本仓座机**：Talkport 的邮寄表单修改的是账户本体的 `user[phone_number]`，改成乐一番日本仓座机（`03-xxxx-xxxx`）会立刻触发向座机发送 MFA 短信验证而卡死。**必须保留用户本人可收短信的手机号（如香港 `+852` 号）**。详见 [Talkport 实战细则](./references/talkport-guide.md)。
4. **下单前必须逐字人工核对**：Talkport 附带商品的订单**提交后不可修改收货地址**，投递失败超期会被废弃且不退款。填好地址后必须停下来列出全部字段请用户核对。
5. **双重完成验收**：不要把「完成手机短信验证」或「停留在 `/bookings/done`」直接等同于万事大吉；必须核对 `/bookings` 预约列表已扣点并显示**精确到秒的分配通话时段**。

---

## 执行流程（5 阶段）

按需加载参考文档，避免一次性堆砌全部细节：
* 乐一番表单、截图审查、证件方向与网页暗坑 → 读取 [leyifan-guide.md](./references/leyifan-guide.md)
* Talkport 注册、无忧行香港号、比价、MFA 脱困与锁票验收 → 读取 [talkport-guide.md](./references/talkport-guide.md)
* 信息采集与交付卡片模板 → 读取 [templates.md](./references/templates.md)

### 阶段 0：前置核查（先查余票，再备材料）

1. **先用浏览器检查目标 Talkport 场次状态**：
   * 打开用户提供的目标 `live_detail` 链接（必要时同时检查发布者主页全部部数和备选场次）。
   * 实时核实：**是否仍有余票**、**真实通话时长**（勿轻信口头印象，以页面实时显示为准）、**对应盘型/商品内容**、**含日本国内运费的 `pt` 总价**、**每秒单价对比**，以及 **日本时间（JST）与北京时间（CST）** 的换算。
   * 若目标场次已售罄，第一时间汇报可用备选场次，避免用户白做转运认证。
2. **核对并预检用户准备材料**（参考 [templates.md](./references/templates.md)）：
   * **乐一番所需**：乐一番账号邮箱、真实姓名与英文拼音、性别与出生日期、国内实名手机号、国内收货地址与 6 位邮编、18 位身份证号与正反面照片；若身份证住址 ≠ 国内收货地址，还需**居住地证明截图**（淘宝/京东已完成或已签收订单截图，**必须提前检查是否已点开闭眼图标露出完整姓名和手机号**；若用户给的是无姓名/门牌打码的支付宝水电回单，立刻指出不合格并引导重截，详见 [leyifan-guide.md](./references/leyifan-guide.md)）。
   * **Talkport 所需**：询问用户是否已有 Talkport 账号。

### 阶段 1：引导 Talkport 注册（推荐手机端 + 香港号）

如果用户尚未注册 Talkport：
1. **强烈推荐用户在手机上完成注册**（使用最新版 Talkport App 或手机自带浏览器），避开桌面内置浏览器或高风控代理节点触发 reCAPTCHA 或后端静默报 `登録できませんでした`。
2. **手机号避坑建议**：Talkport 注册需填写可接收验证码的手机号，中国大陆 `+86` 号码常收不到国际短信或直接被后端拦截。**推荐用户下载中国移动「无忧行」App 开通一个香港地区手机号（`+852`）专门用于接收验证短信**（也可在登录页尝试 Apple / LINE / X 等第三方授权登录，但后续邮寄与 MFA 仍建议绑定可收短信的号码）。
3. **打消用户顾虑**：明确说明 1on1 视频通话全程在手机 **Talkport App 内通过网络音视频进行**，**不会拨打普通语音电话**；香港号只要能正常收短信、不要求能接语音电话。

### 阶段 2：完成乐一番（Leyifan）实名与地址认证，获取日本仓地址

详细步骤与防踩坑规则见 [leyifan-guide.md](./references/leyifan-guide.md)，核心执行顺序：
1. 打开乐一番官网引导用户登录并选择 **日本仓**；保持桌面视口（≥1280×800），防止 `crm.leyifan.cn` 窄屏自动跳转手机版 `h5-crm.leyifan.cn` 清空未保存弹窗。
2. **前置提取日本仓地址**：登录后即可在首页或「转运管理 → 仓库地址」先完整记录专属日本仓信息（`郵便番号`、`都道府県`、`市区町村`、`番地`、仓库电话、以及 **`LYF` 开头的会员识别码**）。
3. **处理图片材料**：
   * 复核居住地证明截图是否同时包含完整姓名、完整地址、完成/签收状态且 ≤10MB（jpg/png）；
   * 若用户上传的身份证照片为竖拍旋转图，先在本地临时目录无损旋正为正向横图再上传（不污染用户项目目录）。
4. **原子完成「收件人信息」第 1 步**：
   * 所在地区必须精确选择 **`中华人民共和国（不含港澳台地区）`**（切勿模糊匹配「中国」误选香港）；
   * 等待 `.el-loading-mask` 加载遮罩完全消失后再选省/市/区，填入街道地址、收件姓名、国内手机号、邮编、18 位身份证号，上传居住地证明并在同一步点击 **「完成」** 进入第 2 步。
5. **完成第 2 步「三要素实名认证」**：
   * 注意乐一番约定：**「身份证正面（国徽面）」传国徽面**、**「身份证反面（人像面）」传人像面**，传完核对预览方向与正反无误；
   * 暂停并请用户在浏览器里点击 **「发送」** 获取国内手机短信验证码，填入后点击 **「完成」** 提交。
6. **验证保存与补齐「我的资料」**：
   * 确认「收货地址」表格出现该地址且审核结果为 **`认证成功`**（或记录审核中状态）；
   * 打开「我的资料（个人中心）」，等待异步数据加载完后核对并更正性别（新账号默认可能是「女」）与出生日期。

### 阶段 3：Talkport 锁票与安全填写日本仓地址

详细步骤与 MFA 脱困方法见 [talkport-guide.md](./references/talkport-guide.md)，核心执行顺序：
1. 确认用户在浏览器中已登录 Talkport，并已由用户本人完成点数（`pt`）购买或进入目标场次预约流。
2. 打开目标场次 → 点击「去预约」→ 进入邮寄信息页（`/bookings/shipping`）：
   * **电话号码（`user[phone_number]`）**：**保持用户注册时绑定的香港手机号（或其他可收 SMS 的个人号）不变！绝不要改成乐一番日本仓座机 `03-xxxx-xxxx`！**
   * **姓 / 名**：填写真实姓名（严禁昵称），使用日文常用汉字或英文拼音（若中文名包含日文汉字库缺失的纯简体字，直接改填英文拼音 `Last` / `First`）。
   * **邮编**：填入乐一番日本仓 7 位数字邮编（去连字符），可用「自动输入地址」交叉验证都道府県与市区町村。
   * **都道府県 / 市区町村 / 街道号码**：按乐一番日本仓日文地址逐段准确填入，避免重复拼接。
   * **公寓、小区名（`user[address2]`）**：原样填入 **`LYFxxxxxxx` 会员识别码**（若无独立大楼/房间栏，则加空格拼在街道号码末尾，绝不可漏填）。
3. **保存邮寄信息并停在最终锁单前**：
   * 点击邮寄页「完成」返回 `/bookings/reserve`（若此时弹出 SMS 验证，核对号码为用户本人的 `+852` 手机号后请用户自行收码验证；若误改过仓库座机导致卡死，按 [talkport-guide.md](./references/talkport-guide.md) 立即通过 `Edit` 改回香港号脱困）。
   * 在 `/bookings/reserve` 核对全部显示字段无误（点数足够、地址含 `LYFxxxxxxx`、姓名与电话无误），**暂停并提醒用户存在 3 分钟锁定时效**，由用户亲自核对后点击 **「同意并预定」**。

### 阶段 4：最终双重验收与收尾交付

用户反馈点击完成后，**必须执行只读验收**（不可省略）：
1. 读取 `/bookings/done` 的确认信息，并将日文发货/参会注意事项翻译成中文告知用户。
2. **必须核查 `https://talkport.com/bookings` 预约列表**：
   * **验收断言 1**：`持有积分点` 已正确扣除对应 `pt`；
   * **验收断言 2**：预约列表中已出现目标艺人、场次名称，以及**精确到秒的分配通话时段**（换算并同时标出北京时间与日本时间）。
   * 如果 `/bookings` 显示「目前还没有预约中的交谈」且点数未扣（常见于过完 MFA 短信验证后自动跳回空列表），**立刻提示用户尚未锁票成功**，重新带回目标场次 `/bookings/reserve` 完成锁单！
3. 按 [templates.md](./references/templates.md) 输出最终交付备忘（精确通话时段、App 更新与禁录屏/避 VPN 提醒、双邮箱查收提醒、发货日后留意乐一番到仓入库通知）。
