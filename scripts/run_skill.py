#!/usr/bin/env python3
"""Python runner and input validator for ceo-time-audit-decision-matrix."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "497",
  "slug": "ceo-time-audit-decision-matrix",
  "title": "Kiểm toán thời gian CEO và áp dụng khung ra quyết định 1-way / 2-way door",
  "description": "Giải phóng 10-15 giờ mỗi tuần cho CEO thông qua kiểm toán lịch làm việc thực tế, phân loại việc theo Ma trận Giá trị - Năng lượng (DRIP) và áp dụng khung ra quyết định Cửa 1 chiều / Cửa 2 chiều của Jeff Bezos để tăng tốc độ tổ chức.",
  "category": "Chiến lược CEO, Quản trị & Khởi nghiệp",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Nhật ký lịch làm việc 2 tuần gần nhất",
      "detail": "Toàn bộ các cuộc họp, đầu việc CEO đã dành thời gian trong 10-14 ngày vừa qua."
    },
    {
      "field": "Danh sách các quyết định đang tồn đọng",
      "detail": "Các đề xuất từ phòng ban đang nằm chờ trên bàn CEO."
    },
    {
      "field": "Đội ngũ hỗ trợ hiện có",
      "detail": "Trợ lý điều hành (EA), các trưởng phòng/C-level có thể tiếp nhận việc bàn giao."
    },
    {
      "field": "Giá trị giờ công mục tiêu của CEO",
      "detail": "Ước lượng giá trị mỗi giờ của CEO (ví dụ theo mục tiêu lợi nhuận / 2.000 giờ làm việc năm)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm toán thời gian 14 ngày và gắn thẻ Ma trận DRIP",
      "actions": [
        "Liệt kê toàn bộ đầu việc trong 2 tuần qua theo từng khung 30 phút và phân loại vào 4 ô: Delegate (Việc giá trị thấp, không thích -> Giao ngay), Replace (Việc giá trị thấp, nhưng thích -> Thay thế dần), Invest (Việc giá trị cao, chưa thích/cần học -> Đầu tư thời gian), Produce (Việc giá trị cao nhất & tạo năng lượng -> Dồn toàn lực).",
        "Tính tỷ lệ % thời gian CEO đang dành cho nhóm Produce (mục tiêu phải đạt >= 50-60%)."
      ]
    },
    {
      "stepTitle": "Phân loại quyết định theo Khung Cửa 1 chiều / Cửa 2 chiều",
      "actions": [
        "Type 1 (Cửa 1 chiều - Không thể đảo ngược hoặc sửa sai cực đắt: M&A, vay nợ lớn, sa thải C-level, đổi mô hình lõi): Đích thân CEO quyết định chậm, chắc, đủ dữ liệu.",
        "Type 2 (Cửa 2 chiều - Có thể sửa sai nhanh nếu chọn nhầm: thử nghiệm chiến dịch ads, đổi giao diện web, quy trình nội bộ nhỏ): Giao thẳng cho cấp dưới tự quyết nhanh khi có 70% thông tin."
      ]
    },
    {
      "stepTitle": "Thiết kế lại Lịch tuần lý tưởng (Ideal Week & Time Blocking)",
      "actions": [
        "Khóa cứng ít nhất 2-3 khối Deep Work (mỗi khối 90-120 phút vào buổi sáng) để làm chiến lược, viết tài liệu hoặc gặp khách hàng lớn; tắt hoàn toàn thông báo chat trong giờ này.",
        "Gom toàn bộ các cuộc họp ngắn (1-on-1, duyệt việc) vào các khung giờ cố định trong ngày hoặc các ngày cố định trong tuần (Meeting Batching)."
      ]
    },
    {
      "stepTitle": "Xây dựng cơ chế Trợ lý / Bộ lọc đầu vào (Gatekeeping)",
      "actions": [
        "Thiết lập quy tắc gửi đề xuất 1 trang (1-Page Memo) cho mọi quyết định trình CEO: phải nêu rõ Bối cảnh, 3 Phương án, Phương án đề xuất và Lý do (cấm hỏi sếp câu mở 'việc này làm sao ạ').",
        "Bàn giao việc quản lý lịch, lọc email và nhắc việc lặp lại cho Trợ lý hoặc công cụ tự động."
      ]
    },
    {
      "stepTitle": "Đánh giá lại hàng tháng để chống tái phát ôm đồm",
      "actions": [
        "Cuối mỗi tháng kiểm tra lại xem có đầu việc nào đã bàn giao nhưng bị 'đẩy ngược' về lại bàn CEO hay không.",
        "Liên tục nâng chuẩn giá trị giờ công của CEO theo đà tăng trưởng của doanh nghiệp."
      ]
    }
  ],
  "rules": [
    "Quy tắc 70% thông tin của Jeff Bezos: Với quyết định Cửa 2 chiều (Type 2), hãy ra quyết định ngay khi có khoảng 70% thông tin; nếu đợi đủ 90% thường đã quá muộn.",
    "Công thức Mua lại thời gian (Buyback Rate): Nếu một việc có thể thuê người làm tốt tương đương với chi phí thấp hơn 1/4 giá trị giờ công của CEO, bắt buộc phải giao việc.",
    "Tỷ lệ vàng lịch tuần CEO: Tối thiểu 50% thời gian cho Chiến lược, Khách hàng trọng điểm và Nhân tài (Produce); tối đa 20% cho họp hành sự vụ."
  ],
  "pitfalls": [
    "Đối xử với mọi quyết định Cửa 2 chiều như Cửa 1 chiều, bắt phòng ban làm báo cáo dày đặc và họp 3 vòng chỉ để duyệt một thay đổi nhỏ.",
    "Kiểm toán thời gian xong nhưng không dám giao việc vì suy nghĩ 'mình làm 15 phút là xong, chỉ người khác mất cả tiếng'.",
    "Để lịch họp bị vỡ vụn thành các khoảng trống 30 phút rải rác cả ngày khiến không làm được việc sâu."
  ],
  "checklist": [
    "Bảng Kiểm toán thời gian 14 ngày phân loại theo 4 nhóm Ma trận DRIP.",
    "Danh mục phân quyền quyết định Type 1 (CEO giữ) và Type 2 (Ủy quyền cấp dưới).",
    "Mẫu Lịch tuần lý tưởng (Ideal Week) với các khối Deep Work được khóa cứng.",
    "Mẫu Đề xuất 1-Page Memo chuẩn hóa cho nhân sự khi trình CEO phê duyệt."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
