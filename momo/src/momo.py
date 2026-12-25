"""MoMo edition: changes on top of content.py for the Senior Team Leader - Product (public services) role.

The base texts stay in content.py; everything specific to this application is here.
"""
SCHOOL_PHOTO = "assets/img/public-sector/school-visit-hai-phong.jpg"

PUBLIC_MEDIA = {
    "slug": "public-media", "tag": ("Edmicro · 2021 – 2022", "Edmicro · 2021 – 2022"),
    "title": ("Educational video for public and social projects", "Video giáo dục cho các dự án công và xã hội"),
    "summary": ("I set up a new video production line and led a team of 15, turning specialist topics into videos that anyone can follow.",
                "Tôi xây dựng mảng sản xuất video mới và dẫn dắt đội 15 người, biến chủ đề chuyên môn thành video ai cũng hiểu."),
    "lead": ("Edmicro grouped its lesson videos and its work for outside organisations into one new project. I started as the coordinator, was promoted to Media Production Manager, and handed over a stable team before moving on to harder projects.",
             "Edmicro gom mảng video bài giảng và video cho các tổ chức thành một dự án mới. Tôi bắt đầu với vai trò điều phối, được thăng chức Media Production Manager, rồi bàn giao đội ngũ đã ổn định để nhận những dự án khó hơn."),
    "facts": [(("Role", "Vai trò"), ("Project coordinator → Media Production Manager", "Điều phối dự án → Media Production Manager")),
              (("Time", "Thời gian"), ("2021 – 2022", "2021 – 2022")), (("Team", "Đội ngũ"), ("15 people, 4 sub-teams", "15 người, 4 nhóm"))],
    "sections": [
        {"h": ("Projects", "Các dự án"),
         "ul": [("<b>Growing-area codes for farmers:</b> a how-to video series that guides farmers and traders through the codes that identify where mangoes and durians are grown.",
                 "<b>Mã vùng trồng cho nông dân:</b> series video hướng dẫn định danh vùng trồng xoài, sầu riêng, dành cho nông dân và thương lái."),
                ("<b>Sex education:</b> 200+ videos for the WeShare programme, with the Vietnam National Institute of Educational Sciences and UNICEF.", "<b>Giáo dục giới tính:</b> hơn 200 video cho chương trình WeShare, cùng Viện Khoa học Giáo dục Việt Nam và UNICEF."),
                ("<b>Digital footprint:</b> videos for a Facebook project that helps people understand the traces they leave on social media.",
                 "<b>Dấu chân số:</b> video cho dự án của Facebook, giúp người dùng hiểu dấu vết mình để lại trên mạng xã hội.")]},
        {"h": ("What I did", "Tôi đã làm gì"),
         "ul": [("Recruited the team and allocated the budget.", "Tuyển dụng nhân sự và phân bổ ngân sách."),
                ("Agreed quality requirements with state bodies and partner organisations, and turned them into clear briefs.", "Thống nhất yêu cầu chất lượng với phía nhà nước và các tổ chức, chuyển thành đề bài rõ ràng."),
                ("Coordinated content, script, AI, design and video-editing teams from script to final delivery.", "Phối hợp đội nội dung, kịch bản, AI, thiết kế và dựng hình từ kịch bản đến bàn giao.")]},
    ],
    "thumb": "assets/img/weshare/4.jpg",
    "gallery": [], "gallery_title": ("Images", "Hình ảnh"),
}


def apply(SITE, HOME, PROJECTS, ACTIVITY_PAGES):
    by = {p["slug"]: p for p in PROJECTS}
    SITE["cv"] = "assets/Pham_Thi_Tam_CV_MoMo.pdf"

    # ---- Hero ----
    HOME["title"] = ("Tâm Phạm · Profile for MoMo", "Phạm Thị Tâm · Hồ sơ dành cho MoMo")
    HOME["desc"] = "Tâm Phạm's profile for MoMo: Product Team Leader with 6 years in product, experienced in rolling out digital products with schools and education departments, and in lending and payments at MoMo."
    HOME["pill"] = ("For MoMo · Senior Team Leader, Product (Public Services)", "Dành cho MoMo · Senior Team Leader, Product (Dịch vụ công)")
    HOME["h1"] = ("Hi, I'm Tâm. I build solutions for millions of people, to help Vietnam move forward.",
                  "Xin chào, tôi là Tâm. Tôi xây dựng giải pháp cho hàng triệu người dân, góp phần đưa đất nước đi lên.")
    HOME["lead"] = (
        "At Edmicro, I worked with schools and education departments to bring online learning to nearly 2 million users. At MoMo, I led lending and payment products. With 6 years in product and a heart for community, I now want to make public services simple for every citizen.",
        "Tại Edmicro, tôi cùng nhà trường và các sở giáo dục đưa việc học trực tuyến đến gần 2 triệu người dùng. Tại MoMo, tôi dẫn dắt sản phẩm vay và thanh toán. Với 6 năm làm sản phẩm và tinh thần vì cộng đồng, tôi muốn giúp dịch vụ công trở nên đơn giản với mọi người dân.")
    HOME["proof"] = [
        ("6 yrs", ("in product development, from 0 to 1 and optimisation", "phát triển sản phẩm, từ 0 đến 1 và tối ưu")),
        ("30K", ("students in online exams at the same time, for schools and education departments", "học sinh thi trực tuyến cùng lúc, cho nhà trường và sở giáo dục")),
        ("~2M", ("users on Onluyen.vn, a K-12 learning platform", "người dùng Onluyen.vn, nền tảng học tập phổ thông")),
        ("3–15", ("people in the teams I have led", "người trong các đội tôi từng dẫn dắt")),
        ("3 / 3", ("years rated “Exceeds Expectations” at MoMo", "năm liền được đánh giá “Vượt kỳ vọng” tại MoMo")),
    ]

    # ---- Work: public sector first ----
    momo, edmicro = HOME["work_groups"]
    momo.pop("anchor", None)
    momo["intro"] = (
        "Since 2023 I have led lending and repayment products that connect banks and finance companies with MoMo users, including flows with face verification and contract signing. Business figures are confidential, so these pages focus on the product and my role.",
        "Từ năm 2023, tôi dẫn dắt các sản phẩm vay và thanh toán khoản vay kết nối ngân hàng, công ty tài chính với người dùng MoMo, gồm cả luồng xác thực khuôn mặt và ký hợp đồng. Số liệu kinh doanh được bảo mật, vì vậy các trang này tập trung vào sản phẩm và vai trò của tôi.")
    public = {
        "anchor": True,
        "eyebrow": ("Public sector &amp; community", "Khu vực công &amp; cộng đồng"),
        "title": ("Working with schools and government bodies", "Làm việc với nhà trường và cơ quan nhà nước"),
        "intro": ("At Edmicro I worked with education departments, schools, a national institute and UNICEF to bring digital products to students, teachers and communities.",
                  "Tại Edmicro, tôi làm việc với các sở giáo dục, nhà trường, viện nghiên cứu quốc gia và UNICEF để đưa sản phẩm số đến học sinh, giáo viên và cộng đồng."),
        "field": {
            "img": SCHOOL_PHOTO,
            "alt": "Tâm and colleagues at Lương Thế Vinh High School, Hải Phòng",
            "tag": ("In the field", "Đi thực tế"),
            "title": ("I go where the users are", "Tôi đến tận nơi có người dùng"),
            "text": ("I visited schools with our business development team to present solutions, listen to school leaders and teachers, and agree how to roll out. This photo is from Lương Thế Vinh High School in Hải Phòng.",
                     "Tôi cùng đội BD đến các trường để giới thiệu giải pháp, lắng nghe ban giám hiệu, giáo viên và thống nhất cách triển khai. Ảnh chụp tại Trường THPT Lương Thế Vinh, Hải Phòng."),
            "points": [
                ("Understand the needs of students, teachers and administrators", "Hiểu nhu cầu của học sinh, giáo viên và nhà quản lý"),
                ("Turn those needs into features with tech and design", "Cùng tech và design biến nhu cầu thành tính năng"),
                ("Pilot, gather feedback and improve", "Thử nghiệm, lấy phản hồi và cải tiến"),
            ]},
        "slugs": ["onluyen", "ielts-dual-teachers", "weshare", "public-media"],
    }
    edmicro["slugs"] = ["edmicro-ielts", "chatgpt-ielts-writing"]
    edmicro["title"] = ("Building products from 0 to 1", "Xây dựng sản phẩm từ 0 đến 1")
    edmicro["intro"] = ("As Lead Product Manager of Edmicro's Learning SaaS (2021–2023), I built Edmicro IELTS from zero and brought ChatGPT into IELTS feedback.",
                        "Trên vai trò Lead Product Manager mảng Learning SaaS của Edmicro (2021–2023), tôi xây dựng Edmicro IELTS từ con số 0 và đưa ChatGPT vào chấm bài IELTS.")
    edmicro["more_slugs"] = [s for s in edmicro["more_slugs"] if s not in public["slugs"]]
    HOME["work_groups"] = [public, momo, edmicro]

    # ---- Case studies ----
    p = by["onluyen"]
    p["title"] = ("Onluyen.vn: keeping schools learning through COVID-19", "Onluyen.vn: giữ nhịp học cho nhà trường trong COVID-19")
    p["summary"] = ("Online homework and exams for schools and education departments. MAU grew from 100K to 600K in 6 months.",
                    "Giao bài và thi trực tuyến cho nhà trường, sở giáo dục. MAU tăng từ 100K lên 600K trong 6 tháng.")
    p["sections"] = [
        {"h": ("Context", "Bối cảnh"),
         "p": [("Vietnamese schools first closed from February to early May 2020. The longest disruption came in the 2021–2022 school year: at the end of September 2021, 25 of 63 provinces were teaching only online or on TV, and 13 more were mixing formats. All 63 provinces were back to in-person classes by April 2022.",
                "Trường học Việt Nam đóng cửa lần đầu từ tháng 2 đến đầu tháng 5/2020. Giai đoạn gián đoạn dài nhất là năm học 2021–2022: cuối tháng 9/2021, 25/63 tỉnh thành chỉ dạy trực tuyến và qua truyền hình, 13 tỉnh thành khác kết hợp nhiều hình thức. Đến tháng 4/2022, cả 63 tỉnh thành đã dạy học trực tiếp trở lại."),
               ("Students still needed homework, teachers still needed material, and schools and education departments still had to run exams.",
                "Học sinh vẫn cần bài tập, thầy cô vẫn cần học liệu, nhà trường và các sở vẫn phải tổ chức thi.")]},
        {"h": ("What I did", "Tôi đã làm gì"),
         "ul": [("<b>Worked with education departments and schools</b> to understand their needs and roll out the platform as a B2B solution for students.", "<b>Làm việc với các sở giáo dục và nhà trường</b> để hiểu nhu cầu và triển khai nền tảng như một giải pháp B2B cho học sinh."),
                ("<b>Online exams:</b> optimised the feature for schools and education departments in northern provinces, and supported online contests at school and department level, handling 30K concurrent students.", "<b>Thi trực tuyến:</b> tối ưu tính năng cho nhà trường và sở giáo dục các tỉnh phía Bắc, phục vụ các cuộc thi cấp trường và cấp sở, đáp ứng 30 nghìn học sinh cùng lúc."),
                ("<b>Homework:</b> improved the teacher assignment feature so work and progress were easier to manage; its users grew 20% in 2 months.", "<b>Giao bài:</b> cải tiến tính năng giao bài để giáo viên dễ quản lý bài tập và tiến độ; số người dùng tăng 20% trong 2 tháng."),
                ("<b>Stability and quality at scale:</b> worked with tech on system performance as usage surged, and with the content team on lesson quality.", "<b>Ổn định và chất lượng khi tăng trưởng nhanh:</b> cùng đội tech đảm bảo hiệu năng hệ thống, cùng đội nội dung đảm bảo chất lượng bài học."),
                ("<b>Roadmap and research:</b> prioritised with the board, sales and marketing, and ran research with teachers and students.", "<b>Roadmap và nghiên cứu:</b> sắp xếp ưu tiên cùng ban giám đốc, sales, marketing; nghiên cứu cùng giáo viên và học sinh.")]},
    ]

    p = by["ielts-dual-teachers"]
    p["summary"] = ("A pilot with schools in Hải Phòng: expert teachers online, local teachers in class.",
                    "Thí điểm cùng các trường tại Hải Phòng: giáo viên giỏi dạy trực tuyến, giáo viên tại chỗ hỗ trợ lớp.")
    p["facts"] = p["facts"] + [(("Pilot", "Thí điểm"), ("Schools in Hải Phòng", "Các trường tại Hải Phòng"))]
    p["sections"] = [{"h": ("What I did", "Tôi đã làm gì"),
        "ul": [("Presented the programme to schools together with the business development team.", "Cùng đội BD giới thiệu chương trình đến nhà trường."),
               ("Planned resources, recruited and assigned teachers, and hired content and operations staff.", "Sắp xếp nguồn lực, tuyển và phân bổ giáo viên, tuyển nhân sự nội dung và vận hành."),
               ("Built the curriculum with the content team.", "Xây dựng chương trình học cùng đội nội dung."),
               ("Worked with the pilot schools to run online and offline classes, and used feedback to improve delivery.", "Phối hợp với các trường thí điểm để vận hành lớp online kết hợp offline, và cải tiến từ phản hồi."),
               ("Worked with the tech team on features and tools.", "Phối hợp với đội kỹ thuật về tính năng và công cụ.")]}]
    p["gallery"] = [SCHOOL_PHOTO] + p["gallery"][:3]
    p["gallery_title"] = ("Images", "Hình ảnh")

    p = by["weshare"]
    p["summary"] = ("200+ videos and 9 e-books on sex education, with the Vietnam National Institute of Educational Sciences and UNICEF.",
                    "Hơn 200 video và 9 ebook giáo dục giới tính, cùng Viện Khoa học Giáo dục Việt Nam và UNICEF.")
    p["facts"] = [(("Role", "Vai trò"), ("Project Manager", "Project Manager")), (("Time", "Thời gian"), ("11/2021 – 06/2022", "11/2021 – 06/2022")),
                  (("Partners", "Đối tác"), ("Vietnam National Institute of Educational Sciences, UNICEF", "Viện Khoa học Giáo dục Việt Nam, UNICEF"))]
    p["sections"] = [{"h": ("What I did", "Tôi đã làm gì"),
        "ul": [("Managed the project from curriculum to final delivery.", "Quản lý dự án từ chương trình học đến bàn giao."),
               ("Hired team members to keep the project on schedule.", "Tuyển thành viên để dự án đúng tiến độ."),
               ("Checked the quality of videos, e-books and questions; wrote scripts and storyboards.", "Kiểm duyệt chất lượng video, ebook và câu hỏi; viết kịch bản và storyboard."),
               ("Worked with the tech team on the website.", "Phối hợp với đội kỹ thuật xây dựng website.")]}]
    PROJECTS.append(PUBLIC_MEDIA)
    order = public["slugs"] + momo["slugs"] + edmicro["slugs"] + ["product-team-edmicro"] + edmicro["more_slugs"]
    PROJECTS.sort(key=lambda x: order.index(x["slug"]))

    # ---- How I lead & work, matched to the role ----
    HOME["leadership"]["title"] = ("What I bring to public-service products", "Điều tôi mang đến cho sản phẩm dịch vụ công")
    HOME["leadership"]["pillars"] = [
        ("search", ("Users", "Người dùng"), ("Find the real problem", "Tìm đúng vấn đề"), [
            ("Field visits, interviews and usability tests", "Đi thực tế, phỏng vấn, kiểm thử"),
            ("Simple flows for mass users", "Luồng đơn giản cho người dùng đại trà")]),
        ("compass", ("Stakeholders", "Các bên liên quan"), ("Bring many parties to one plan", "Đưa nhiều bên về một kế hoạch"), [
            ("Schools, education departments, a national institute, UNICEF", "Nhà trường, sở giáo dục, viện nghiên cứu quốc gia, UNICEF"),
            ("Banks and finance partners at MoMo", "Ngân hàng, công ty tài chính tại MoMo")]),
        ("flask", ("Delivery", "Triển khai"), ("From 0 to 1, then optimise", "Từ 0 đến 1, rồi tối ưu"), [
            ("Edmicro IELTS: built from zero", "Edmicro IELTS: xây từ con số 0"),
            ("MoMo A/B tests: winners lifted metrics &gt;20%", "A/B test tại MoMo: phương án thắng tăng chỉ số &gt;20%")]),
        ("people", ("People", "Con người"), ("Build teams that run well", "Xây đội ngũ vận hành tốt"), [
            ("Led teams of 3–15; clear docs and processes", "Dẫn dắt đội 3–15 người; tài liệu, quy trình rõ ràng"),
            ("Shared AI skills; onboarding time cut by ~50%", "AI skill dùng chung; giảm ~50% thời gian onboard")]),
    ]
    HOME["journey"] = [
        (w, r, ("Started as project coordinator for a new video line, then promoted to lead a team of 15.", "Bắt đầu là điều phối dự án mảng video mới, sau đó được thăng chức dẫn dắt đội 15 người.")) if r[0].startswith("Media") else (w, r, d)
        for w, r, d in HOME["journey"]]
    HOME["skill_tags"] = [
        ("Product strategy &amp; roadmap", "Chiến lược &amp; roadmap"), ("User research", "Nghiên cứu người dùng"),
        ("School &amp; government partnerships", "Hợp tác với nhà trường &amp; nhà nước"), ("Stakeholder alignment", "Thống nhất các bên liên quan"),
        ("Project management", "Quản lý dự án"), ("0→1 &amp; optimisation", "0→1 &amp; tối ưu"), ("Wireframes &amp; prototypes", "Wireframe &amp; prototype"),
        ("A/B testing &amp; product analytics", "A/B testing &amp; phân tích sản phẩm"), ("AI-powered workflows", "Quy trình làm việc với AI"),
        ("Team leadership &amp; coaching", "Lãnh đạo &amp; kèm cặp đội ngũ"), ("English: TOEIC 940/990", "Tiếng Anh: TOEIC 940/990")]

    # ---- Union ----
    lead = ("I was a core member who helped build the company's labour union from the ground up and bring benefits to employees. I served 2 years on its executive board as the accountant and received certificates of merit.",
            "Tôi là thành viên cốt cán, góp phần xây dựng công đoàn công ty từ A đến Z và mang lại quyền lợi cho người lao động. Tôi có 2 năm trong Ban Chấp hành với vai trò kế toán và được tặng Giấy khen.")
    for a in ACTIVITY_PAGES:
        if a["slug"] == "union-board":
            a["lead"] = lead
            a["summary"] = ("Helped build the company union from the ground up.", "Góp phần xây dựng công đoàn từ A đến Z.")
    HOME["activities"] = [
        (i, t, ("Helped build the company union from the ground up; 2 years on its executive board.", "Góp phần xây dựng công đoàn từ A đến Z; 2 năm trong Ban Chấp hành."), s) if s == "union-board" else (i, t, d, s)
        for i, t, d, s in HOME["activities"]]
