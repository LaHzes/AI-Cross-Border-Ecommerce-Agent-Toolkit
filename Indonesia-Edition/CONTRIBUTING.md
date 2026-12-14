# Contributing · Indonesia Edition

本仓库当前只支持 **Shopee Indonesia**（`shopee_id`）和 **TikTok Shop Indonesia**（`tiktok_shop_id`）。贡献内容必须真实、脱敏、可复现，并以当前平台规则为准。

## 可以贡献

| 类型 | 示例 | 要求 |
|---|---|---|
| Indonesia case study | 某类目从调研到上架/投放的闭环 | 必须来自真实导出并脱敏；明确日期、来源、平台和口径 |
| Seller Center fee schema | 费率/订单费/活动费导出字段 | 记录账号类型、类目、适用条件和核验日期；不提交账号隐私 |
| Category compliance | SNI/BPOM/halal/进口许可的适用性说明 | 必须注明具体类目、官方来源和适用范围；不泛化 |
| Prompt improvement | Bahasa Indonesia Listing / 图片 / 视频脚本 | 保留输入契约、合规检查和 `spec_table` 事实来源 |
| Script/test improvement | IDR parsing, fee calculation, validation | 添加可复现测试；不能把测试夹具写成真实市场数据 |
| Documentation | 修正错误、补充平台规则 | 提供官方来源、核验日期和不确定性 |

## 不接受

- 刷单、刷评、评价操纵、规避风控或恶意举报指引。
- 伪造销量、GMV、评价、认证、质保、产品功能或达人背书。
- 未经授权的品牌、图片、音乐、声音或肖像。
- 真实店铺、账号、买家、订单、地址、电话等个人或账户信息。
- 将巴西样本、BRL 费率或 PT-BR 文案当作印尼市场证据。
- 没有官方来源的“全站统一”费率、标题长度、图片规格或视频时长。

## 提交 Indonesia 案例

至少包括：

1. 平台与类目（`shopee_id` / `tiktok_shop_id`）。
2. 数据来源、导出日期、时间范围、币种和指标定义。
3. 脱敏后的原始输入或可复核字段。
4. 使用的 Agent、Prompt 和脚本版本。
5. 实际输出、计算结果和关键中间步骤。
6. 缺失字段、估算口径、样本限制和不确定性。
7. 结论、下一步与复测结果（若有）。

Synthetic fixtures are for tests only. Do not add them as market case studies.

## Prompt / script requirements

- Buyer-facing content defaults to natural Bahasa Indonesia.
- Currency and numeric locale default to IDR / `id-ID`.
- Missing fees/tax/product facts must remain missing; do not silently set to zero or guess.
- Dynamic platform limits must be sourced from current Seller Center/Shop Academy.
- All numeric product claims must trace to `spec_table` or verified evidence.
- Tests should cover Indonesian number formats and both platform keys.

## Tests

Run from `Indonesia-Edition/`. For each code change, run relevant tests and the full suite whenever feasible. Record commands, results and gaps. Failing tests block completion and review readiness.

```bash
python -m compileall -q Agents shared tests
python -m unittest discover -s tests -v
```

## Commit message

```text
<type>: <short description>

types: feat | fix | docs | prompt | test | chore
```

## Before submitting

- [ ] Active platform key is one of the two Indonesia platforms.
- [ ] No Brazil/BRL/PT-BR default or legacy platform key is introduced.
- [ ] All data is real or clearly labelled synthetic.
- [ ] Sources and dates are included for policy/fee claims.
- [ ] Tests pass and `git diff --check` is clean.
- [ ] No private seller/buyer data or unauthorized assets are included.
