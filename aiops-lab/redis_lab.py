"""第一课：用模拟 Redis 内存采样练习告警触发与恢复。"""

import argparse


def replay(samples, recovery=85):
    firing = False
    for minute, usage in enumerate(samples):
        if not firing and usage >= 90:
            firing = True
            event = "触发告警"
        elif firing and usage < recovery:
            firing = False
            event = "恢复通知"
        elif firing:
            event = "告警中，不重复通知"
        else:
            event = "正常"
        print(f"第 {minute} 分钟   {usage:3d}%   {event}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="模拟 Redis 内存使用率，每分钟一个整数百分比")
    parser.add_argument("samples", nargs="*", type=int, help="例如 70 90 89 92 85 84")
    parser.add_argument("--recovery", type=int, default=85, help="低于此百分比时恢复")
    args = parser.parse_args()
    if not 1 <= args.recovery <= 90:
        parser.error("恢复阈值应在 1 至 90 之间")
    if any(value < 0 for value in args.samples):
        parser.error("内存使用率不能为负数")

    print(f"模拟回放 | 达到 90% 触发，低于 {args.recovery}% 恢复")
    replay(args.samples or [70, 90, 89, 92, 85, 84], args.recovery)
