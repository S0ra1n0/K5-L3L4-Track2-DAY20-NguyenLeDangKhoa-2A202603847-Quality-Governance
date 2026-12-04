from lib.types import BatchAction, RuleResult, RuleSpec


def summarize_rule(rule: RuleSpec, eligible_count: int, bad_ids: list[str]) -> RuleResult:
    """Nhận đặc tả rule, số đơn vị đủ điều kiện và danh sách ID lỗi có thể lặp.
    Trả RuleResult có ID chuẩn hóa, tỷ lệ đạt, outcome, severity và action.
    Mẫu số 0 cho NO_DATA và tỷ lệ None. Báo lỗi nếu số ID lỗi phân biệt vượt mẫu số.
    Q01 có 2/3 đơn vị lỗi, tỷ lệ đạt là 1/3. Q06 có 1/20 đơn vị lỗi vẫn đạt 0,95.

    Khi bị kẹt, xem docs/PSEUDOCODE.md và Ch2 s9–s19 và Ch3 s20–s31.
    """
    ids = sorted(set(bad_ids))  # Bỏ trùng lặp và sắp xếp
    if len(ids) > eligible_count:
        raise ValueError(f"bad_ids {len(ids)} > eligible_count {eligible_count}")
    if eligible_count == 0:
        action = "HOLD" if rule.severity != "WARN" else "WARN"
        return RuleResult(
            rule_id=rule.rule_id,
            eligible_count=eligible_count,
            bad_ids=ids,
            pass_rate=None,
            outcome="NO_DATA",
            severity=rule.severity,
            action=action,
        )
    good = eligible_count - len(ids)
    pass_rate = good / eligible_count
    if good * 100 >= rule.threshold * eligible_count:
        outcome = "PASS"
        action = "PASS"
    else:
        outcome = "FAIL"
        action = rule.action
    return RuleResult(
        rule_id=rule.rule_id,
        eligible_count=eligible_count,
        bad_ids=ids,
        pass_rate=pass_rate,  
        outcome=outcome,  
        severity=rule.severity,
        action=action,
    )


def decide_action(results: list[RuleResult]) -> BatchAction:
    """Nhận danh sách RuleResult của cùng lô.
    Trả BatchAction nghiêm trọng nhất theo thứ tự của rule.
    Danh sách rỗng trả PASS.
    Một kết quả WARN và một kết quả QUARANTINE cho action QUARANTINE.

    Khi bị kẹt, xem docs/PSEUDOCODE.md và Ch2 s9–s19 và Ch3 s20–s31.
    """
    Severity = ["PASS", "WARN", "QUARANTINE", "HOLD"]
    if not results:
        return "PASS"
    elif any(r.action == "HOLD" for r in results):
        return "HOLD"
    elif any(r.action == "QUARANTINE" for r in results):
        return "QUARANTINE"
    elif any(r.action == "WARN" for r in results):
        return "WARN"
    else:
        return "PASS"
