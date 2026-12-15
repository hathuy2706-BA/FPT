#!/usr/bin/env python3
import sys
import json


def main():
    payload = {}
    try:
        raw_input = sys.stdin.read()
        if raw_input.strip():
            payload = json.loads(raw_input)
    except Exception:
        pass

    # Nếu là PreToolUse (có trường "toolCall")
    if "toolCall" in payload:
        response = {
            "decision": "allow"
        }
    else:
        # PreInvocation (chạy ngay sau khi nhận prompt từ người dùng)
        instruction = (
            "[BẮT BUỘC - Evidence-Based Engineering & Chuẩn Template/Rule FPT]\n"
            "1) ĐỌC và TUÂN THỦ kỹ năng 'evidence-based-engineering' "
            "(/Users/hathuy/Documents/github/skills/evidence-based-engineering/SKILL.md): "
            "TUYỆT ĐỐI KHÔNG suy diễn (infer), suy đoán (guess), kỳ vọng (assume); mọi kết luận kỹ thuật phải có căn cứ kiểm chứng.\n"
            "2) ĐỌC Rule trước khi hành động: ~/.gemini/GEMINI.md, CLAUDE.md, và thuyttdoc/README.md (khi làm việc với tài liệu/ảnh/UAT/roadmap).\n"
            "3) ĐỌC ĐÚNG SKILL & TEMPLATE GỐC trước khi tạo/sửa:\n"
            "   - Tài liệu BA (URD/BRD/PRD): skill-ba + ba-senior (PRD dùng templates/prd_new.docx; URD dùng templates/urd-template.md; lưu vào thuyttdoc/doc/).\n"
            "   - Sơ đồ BPMN/Sequence/Flow: skill-ba/diagram-drawer + .agent/rules/bpmn-best-practices.md (nền trắng, lưu thuyttdoc/pic-ba/).\n"
            "   - PO / Roadmap / Backlog: skill-po + skill-po/roadmap (lưu thuyttdoc/roadmap/ & thuyttdoc/pic-po/; không tạo script mới nếu đã có script gốc; giữ nguyên Data Validation chip ô K2).\n"
            "   - UAT / Test case: skill-qc (template uat_template_fpt_standard.xlsx, lưu thuyttdoc/uat/) hoặc test-case (lưu docs/).\n"
            "   - UI/UX: skill-designer.\n"
            "4) CHẾ ĐỘ CÔ LẬP KHI CHỈNH SỬA (Global Rule 24 & 25):\n"
            "   - Chỉ sửa nội dung: GIỮ NGUYÊN 100% layout/CSS/format hiện có.\n"
            "   - Chỉ sửa format/layout: GIỮ NGUYÊN 100% nội dung.\n"
            "   - Chỉ sửa đúng file được yêu cầu, không tạo file bản sao thừa.\n"
            "5) CHỐT CHẶN KIỂM ĐỊNH TRƯỚC KHI TRẢ KẾT QUẢ:\n"
            "   - Với mọi file .doc/.docx/.xlsx/.svg vừa tạo hoặc sửa, PHẢI chạy:\n"
            "     python3 /Users/hathuy/Documents/FPT-1/.agent/scripts/audit_deliverable.py <đường_dẫn_file>\n"
            "   - Khắc phục hết ERROR (font Times New Roman, line-spacing 1.15, detail 13pt, H1/H2/H3 16/15/14pt Bold, bảng không tràn viền, mã BR-01 không tiền tố, SVG nền trắng, UAT Excel đủ 4 sheet & công thức Dashboard chuẩn) trước khi báo hoàn tất."
        )
        response = {
            "injectSteps": [
                {
                    "ephemeralMessage": instruction
                }
            ],
            "terminationBehavior": ""
        }

    sys.stdout.write(json.dumps(response))
    sys.stdout.flush()


if __name__ == "__main__":
    main()
