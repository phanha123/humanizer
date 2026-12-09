"""Bilingual demo samples combining README.md examples and Vietnamese AI-writing cases."""

from __future__ import annotations

from webapp.skill_parser import SkillSpec


VIETNAMESE_SAMPLES = [
    {
        "id": "vi-feature-launch",
        "language": "vi",
        "title_en": "Vietnamese: AI Product Launch Post",
        "title_vi": "Tiếng Việt: Thông báo ra mắt tính năng",
        "before": (
            "Câu hỏi rất hay! Dưới đây là bản giới thiệu tính năng mới:\n\n"
            "Tôi rất vui mừng được thông báo rằng tính năng chỉnh sửa cộng tác đã chính thức ra mắt! 🚀 "
            "Đây không chỉ là một công cụ mới, mà còn là một bước ngoặt lớn giúp nâng tầm trải nghiệm làm việc nhóm. "
            "Hãy cùng tìm hiểu những điểm nổi bật.\n\n"
            "- **Trải nghiệm người dùng:** Trải nghiệm người dùng đã được tối ưu hóa để mang lại sự mượt mà.\n"
            "- **Hiệu năng:** Hiệu năng đã được cải thiện đáng kể giúp phản hồi nhanh chóng, hiệu quả và liền mạch.\n\n"
            "Về bản chất, điều thực sự quan trọng là sự kết nối giữa các thành viên — điều này cho thấy tầm quan trọng của việc làm việc cùng nhau — "
            "qua đó thể hiện cam kết không ngừng đổi mới, cảm hứng và góc nhìn chuyên sâu. "
            "Hãy suy ngẫm về điều đó. Hy vọng điều này hữu ích! Nếu bạn muốn tôi mở rộng thêm bất kỳ phần nào hãy cho tôi biết nhé."
        ),
        "reference_after": "",
    },
    {
        "id": "vi-travel-review",
        "language": "vi",
        "title_en": "Vietnamese: Travel Essay (Dalat)",
        "title_vi": "Tiếng Việt: Bài viết du lịch Đà Lạt",
        "before": (
            "Thành thật mà nói, chuyến đi Đà Lạt 3 ngày vừa qua đã hoàn toàn chinh phục trái tim tôi. "
            "Tọa lạc tại vùng đất tuyệt đẹp của cao nguyên Lâm Viên, thành phố này đóng vai trò như một viên ngọc ẩn mình với vẻ đẹp thiên nhiên đẹp đến ngỡ ngàng.\n\n"
            "Bất chấp những thách thức về thời tiết se lạnh, các quán cà phê địa phương vẫn tiếp tục phát triển mạnh mẽ, phản ánh sâu sắc nhịp sống chậm rãi của người dân nơi đây. "
            "Đây không chỉ là một điểm đến không thể bỏ qua, mà còn là nơi để bạn tìm lại sự bình yên. Tương lai tươi sáng đang chờ đón ngành du lịch địa phương."
        ),
        "reference_after": "",
    },
    {
        "id": "vi-work-reply",
        "language": "vi",
        "title_en": "Vietnamese: Technical / Work Update",
        "title_vi": "Tiếng Việt: Báo cáo kỹ thuật & phản hồi",
        "before": (
            "Chắc chắn rồi! Dưới đây là tổng quan về bản cập nhật hệ thống:\n\n"
            "## Hiệu Năng Hệ Thống\n\n"
            "Tốc độ rất quan trọng.\n\n"
            "Hàm này được thêm vào để thay thế cách duyệt tuần tự trước đây. "
            "Không cần tệp cấu hình. Ngoài ra, hệ thống tự hào sở hữu khả năng xử lý `async` ổn định — điều này giúp giảm độ trễ xuống 120ms — qua đó thể hiện sự cải tiến vượt bậc. "
            "Các chuyên gia tin rằng đây là bước đi đúng hướng. Cuối cùng thì, mọi thứ đều hoạt động ổn định."
        ),
        "reference_after": "",
    },
]


def get_all_samples(spec: SkillSpec) -> list[dict[str, str]]:
    """Combine parsed README.md examples with Vietnamese samples."""
    en_extra = [
        {
            "id": "en-chatbot-technical",
            "language": "en",
            "title_en": "English: Chatbot Technical Overview",
            "title_vi": "Tiếng Anh: Phản hồi kỹ thuật từ Chatbot",
            "before": (
                "Great question! Here is an overview of the caching update.\n\n"
                "## Strategic Performance And Caching\n\n"
                "Speed matters.\n\n"
                "Let's dive into how it works. It's not just a speed boost; it's a pivotal shift in how our API serves traffic. "
                "The new layer serves as a robust shield for our database — reducing read latency by 45% — while meticulously preserving data consistency, showcasing our commitment to reliability.\n\n"
                "- **User Experience:** The user experience has been enhanced with faster page loads.\n"
                "- **Reliability:** Reliability has been bolstered across 3 regions.\n\n"
                "The report is high-quality and the rollout is long-term. Let that sink in. "
                "I hope this helps! Let me know if you'd like me to expand on any section."
            ),
            "reference_after": "",
        }
    ]
    return [*spec.readme_examples, *en_extra, *VIETNAMESE_SAMPLES]
