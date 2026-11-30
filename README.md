# 小红书 · 内容审核队列日志切片

内容审核网关的日志解析与指标回算脚本。网关按审核队列输出单行 JSON 报文，本文档说明报文字段与离线回算口径。

## 目录

```
src/review_log_parse.py              报文解析与指标回算
logs/content-review-2026-11-28.log   网关日志切片
```

## 服务标识

- 业务标识：`小红书`（内容审核网关）
- 出现位置：`README.md` 标题与本节、`src/review_log_parse.py` 的 `APP` 常量与 `XhsReviewLogParser` 类名、`logs/content-review-2026-11-28.log` 每行的 `app=xiaohongshu` 与 `queue=xhs-content-review`

## 使用

```bash
python src/review_log_parse.py --log logs/content-review-2026-11-28.log
```

输出各队列的判定分布、p95 处理耗时与驳回原因 TopN。

## 字段说明

| 字段 | 说明 |
|---|---|
| `trace` | 网关链路 id |
| `reviewer` / `staff_no` | 审核员姓名与工号 |
| `mobile` / `id_no` | 审核员工号档案联系方式 |
| `settle_card` | 计件结算卡号 |
| `note_id` | 笔记 id |
| `author_mobile` | 作者注册手机 |
| `verdict` / `reason` | 判定结果与驳回原因码 |

## 已知问题

1. 网关在超时降级时会写 `verdict=DEFER`，回算时需剔除，否则驳回率偏低。
2. `reason` 为自由文本，聚合前先映射到原因码字典。

## 维护

内容安全数据组 · 日志保留 30 天
