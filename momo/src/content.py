"""All site copy. Each text is an (English, Vietnamese) pair.

TODO(...) marks text Tâm still needs to confirm or provide; it shows as a yellow
highlight on the page so nothing unconfirmed goes live by accident.
"""


def TODO(en, vi=None):
    return (f'<span class="todo">{en}</span>', f'<span class="todo">{vi or en}</span>')


SITE = {
    "email": "ph.tam10@gmail.com",
    "phone": "0359 125 467",
    "phone_tel": "+84359125467",
    "linkedin": "https://www.linkedin.com/in/tam-pham-1010-sammy/",
    "cv": "assets/Pham_Thi_Tam_CV_2026.pdf",
    "photo": "assets/img/tam.jpg",
}

HOME = {
    "title": ("Tâm Phạm · Product Team Leader", "Phạm Thị Tâm · Product Team Leader"),
    "desc": "Product Team Leader with 10 years of experience: 6 years building products and leading teams of 3–15 at MoMo and Edmicro. I turn real user problems into products that grow.",
    "pill": ("Open to Product Lead &amp; Head of Product roles", "Sẵn sàng cho vị trí Product Lead &amp; Head of Product"),
    "h1": ("Hi, I'm Tâm. I turn real user problems into products that grow.",
           "Xin chào, tôi là Tâm. Tôi biến vấn đề thật của người dùng thành những sản phẩm tăng trưởng."),
    "lead": ("Product Team Leader with 10 years of experience. I start from the user problem, shape the product with clear strategy, and build teams that grow fast through structured training and AI-powered ways of working.",
             "Product Team Leader với 10 năm kinh nghiệm. Tôi bắt đầu từ vấn đề của người dùng, định hình sản phẩm bằng tư duy chiến lược rõ ràng, và xây dựng đội ngũ phát triển nhanh nhờ đào tạo bài bản và cách làm việc ứng dụng AI."),
    "stats": [
        ("10 yrs", ("in EdTech and Fintech", "trong EdTech và Fintech")),
        ("5 yrs", ("leading product and content teams", "dẫn dắt đội ngũ sản phẩm và nội dung")),
        ("6×", ("MAU growth in 6 months at Onluyen.vn (100K to 600K)", "MAU tăng 6 lần trong 6 tháng tại Onluyen.vn (100K lên 600K)")),
        ("2B VND", ("monthly revenue for Edmicro IELTS, built from 0 to 1", "doanh thu mỗi tháng của Edmicro IELTS, sản phẩm xây từ con số 0")),
        ("80%", ("retention for Edmicro IELTS (industry: 25–60%)", "tỷ lệ giữ chân người dùng Edmicro IELTS (thị trường: 25–60%)")),
        ("50→90%", ("accuracy of AI-graded IELTS Writing with ChatGPT", "độ chính xác chấm IELTS Writing bằng ChatGPT")),
        ("&gt;20%", ("lift from winning A/B tests at MoMo", "mức tăng từ các A/B test thắng cuộc tại MoMo")),
        ("−50%", ("onboarding time with the team training library at MoMo", "thời gian onboard nhờ bộ tài liệu đào tạo tại MoMo")),
    ],
    "proof": [
        ("6 yrs", ("in product development", "phát triển sản phẩm")),
        ("6 yrs", ("leading teams of 3 to 15 people", "dẫn dắt đội ngũ từ 3 đến 15 người")),
        ("3 / 3", ("years rated “Exceeds Expectations” at MoMo", "năm liền được đánh giá “Vượt kỳ vọng” tại MoMo")),
        ("0 → 1", ("built Edmicro IELTS from zero to a growing business", "xây Edmicro IELTS từ con số 0 thành sản phẩm tăng trưởng")),
        ("Founder", ("of FinStart, a free fintech knowledge community", "FinStart, cộng đồng chia sẻ kiến thức fintech miễn phí")),
    ],
    "work_groups": [
        {"anchor": True,
         "eyebrow": ("MoMo e-wallet · 2023 – 2026", "Ví điện tử MoMo · 2023 – 2026"),
         "title": ("Lending &amp; repayment products at MoMo", "Sản phẩm cho vay &amp; thanh toán khoản vay tại MoMo"),
         "intro": ("Since 2023 I have led and contributed to MoMo's lending and repayment products, from discovery to launch and growth. Business figures are confidential, so these pages focus on the product and my role.",
                   "Từ năm 2023, tôi dẫn dắt và tham gia phát triển các sản phẩm cho vay và thanh toán khoản vay của MoMo, từ khám phá nhu cầu đến ra mắt và tăng trưởng. Số liệu kinh doanh được bảo mật, vì vậy các trang này tập trung vào sản phẩm và vai trò của tôi."),
         "slugs": ["momo-vay-nhanh", "momo-trust-score", "momo-repayment"]},
        {"alt": True,
         "eyebrow": ("Edmicro · 2018 – 2023", "Edmicro · 2018 – 2023"),
         "title": ("Learning products at Edmicro", "Sản phẩm học tập tại Edmicro"),
         "intro": ("As Lead Product Manager of Edmicro's Learning SaaS (2021–2023), I grew Onluyen.vn, built Edmicro IELTS from zero and brought ChatGPT into IELTS feedback.",
                   "Trên vai trò Lead Product Manager mảng Learning SaaS của Edmicro (2021–2023), tôi phát triển Onluyen.vn, xây dựng Edmicro IELTS từ con số 0 và đưa ChatGPT vào chấm bài IELTS."),
         "slugs": ["edmicro-ielts", "chatgpt-ielts-writing", "onluyen"],
         "more_title": ("Earlier products and projects", "Các sản phẩm và dự án trước đây"),
         "more_intro": ("Products I led or managed at Edmicro before and alongside the main work above.",
                        "Những sản phẩm tôi dẫn dắt hoặc quản lý tại Edmicro, trước và song song với các dự án chính ở trên."),
         "more_slugs": ["aim-ielts", "learning-games", "ielts-dual-teachers", "enkidu", "onluyen-plus", "weshare"]},
    ],
    "how_title": ("From user problems to products that grow", "Từ vấn đề của người dùng đến những sản phẩm tăng trưởng"),
    "how_intro": ("Four habits I bring to every team and product.", "Bốn thói quen tôi mang đến mọi đội ngũ và sản phẩm."),
    "how": [
        ("search", ("Start with users", "Bắt đầu từ người dùng"),
         ("UX research, interviews and usability tests to find the real problem before building.",
          "Nghiên cứu UX, phỏng vấn và kiểm thử khả năng sử dụng để tìm đúng vấn đề trước khi xây dựng.")),
        ("flask", ("Decide with data", "Quyết định bằng dữ liệu"),
         ("Continuous A/B tests and product analytics; ship what moves the metric, drop what doesn't.",
          "A/B test liên tục và phân tích dữ liệu sản phẩm; giữ lại điều giúp chỉ số tăng, bỏ đi điều không hiệu quả.")),
        ("doc", ("Shape the experience", "Định hình trải nghiệm"),
         ("Turn insight into simple flows and clear UI, tested with real users before launch.",
          "Biến insight thành luồng đơn giản và giao diện rõ ràng, kiểm thử với người dùng thật trước khi ra mắt.")),
        ("spark", ("Work AI-first", "Làm việc với AI"),
         ("Automate repetitive tasks, prototype faster and share reusable AI skills across product teams.",
          "Tự động hóa việc lặp lại, làm prototype nhanh hơn và chia sẻ các AI skill dùng lại được cho các đội sản phẩm.")),
    ],
    "journey_title": ("From teacher to Product Team Leader", "Từ giáo viên đến Product Team Leader"),
    "journey_intro": ("I started in education as an English teacher and academic lead. Understanding learners up close taught me to put users first, and I taught myself product management to build better tools for them. Most recently, I have led product teams at MoMo.",
                      "Tôi bắt đầu sự nghiệp trong ngành giáo dục với vai trò giáo viên tiếng Anh và quản lý học thuật. Thấu hiểu người học từ những điều nhỏ nhất dạy tôi luôn đặt người dùng lên đầu, và tôi đã tự học Product Management để xây dựng những công cụ tốt hơn cho họ. Gần đây nhất, tôi dẫn dắt các đội sản phẩm tại MoMo."),
    "education": ("<b>Education:</b> Bachelor of Auditing, National Economics University (2012 – 2016).",
                  "<b>Học vấn:</b> Cử nhân Kiểm toán, Đại học Kinh tế Quốc dân (bằng Xuất sắc, GPA 3.71/4.0) · TOEIC 940/990 · Chứng chỉ Google UX Design và Google Data Analytics."),
    "journey": [
        ("2025 – 2026", ("Product Team Leader, MoMo", "Product Team Leader, MoMo"),
         ("Led the lending and repayment product team.", "Dẫn dắt đội sản phẩm cho vay và thanh toán khoản vay.")),
        ("2023 – 2025", ("Senior Product Executive → Associate Product Lead, MoMo", "Senior Product Executive → Associate Product Lead, MoMo"),
         ("Started with loan and credit card repayment, then Vay Nhanh and MoMo Trust Score.", "Bắt đầu với thanh toán khoản vay và thẻ tín dụng, sau đó là Vay Nhanh và Điểm tin cậy MoMo.")),
        ("2021 – 2023", ("Lead Product Manager, Edmicro", "Lead Product Manager, Edmicro"),
         ("Built and led the product team for Learning SaaS (web &amp; mobile).", "Xây dựng và dẫn dắt đội sản phẩm Learning SaaS (web &amp; mobile).")),
        ("2021 – 2022", ("Media Production Manager, Edmicro", "Media Production Manager, Edmicro"),
         ("Led a team of 15 across 4 sub-teams producing e-learning content.", "Dẫn dắt đội 15 người, 4 nhóm nhỏ, sản xuất nội dung e-learning.")),
        ("2018 – 2020", ("English Team Lead, Edmicro", "English Team Lead, Edmicro"),
         ("Led the English content team; first product projects.", "Dẫn dắt đội nội dung tiếng Anh; những dự án sản phẩm đầu tiên.")),
        ("2016 – 2020", ("Teacher Relations &amp; Academic roles, HOCMAI and FIRE TOEIC", "Quản lý giáo viên &amp; học thuật, HOCMAI và FIRE TOEIC"),
         ("Where it started: teaching, academic planning and managing teachers.", "Nơi mọi thứ bắt đầu: giảng dạy, xây dựng học liệu và quản lý giáo viên.")),
    ],
    "finstart": {
        "title": ("FinStart &amp; the Fintech Vietnam 101 ebook", "FinStart &amp; ebook Fintech Vietnam 101"),
        "text": ("I founded <b>FinStart</b> (finstart.vn), then organized and led a team of authors to write <i>Fintech Vietnam 101</i>, an ebook that helps the community get started in fintech. Over almost 5 months of writing, editing and reviews, we kept three rules: easy to understand with no jargon, close to the Vietnamese market and its companies, and truly useful to readers.",
                 "Tôi sáng lập <b>FinStart</b> (finstart.vn), rồi tổ chức và dẫn dắt nhóm tác giả viết ebook <i>Fintech Vietnam 101</i> để giúp cộng đồng dễ dàng bước vào ngành fintech. Gần 5 tháng trao đổi, viết, chỉnh sửa và nhờ review, chúng tôi giữ ba tôn chỉ: dễ hiểu, không đao to búa lớn; sát với thị trường và các công ty ở Việt Nam; và thật sự có giá trị cho người đọc."),
        "role": ("The idea came from my teams. Developers wanted to know the value behind the tasks they code. Product people in fintech often see only one part of the domain, and understanding the whole picture builds ownership and confidence. Marketing, growth and CS teams can use it to understand products and users better.",
                 "Ý tưởng đến từ chính đội ngũ của tôi. Các bạn dev muốn hiểu những task mình code mang lại giá trị gì. Các bạn làm product ở fintech thường chỉ chạm vào một mảng, và hiểu rõ domain giúp mình tự tin, có chính kiến và tinh thần owner hơn. Với các bạn MKT, Growth hay CS, đây là tài liệu để hiểu sản phẩm, hiểu người dùng và tư vấn sát hơn."),
        "site": "https://www.finstart.vn/",
        "cover": "assets/img/finstart/ebook-cover.jpg",
    },
    "quote": {
        "text": TODO("[Quote from the Edmicro recommendation letter: please paste the sentence(s) you want here]",
                     "[Trích dẫn từ thư giới thiệu của Edmicro: dán câu bạn muốn dùng vào đây]"),
        "who": "Nguyễn Quý Tiến · Co-founder &amp; COO, Edmicro",
    },
}

MOMO_ROLE = ("Product Team Leader", "Product Team Leader")

PROJECTS = [
    # ---------------- MoMo ----------------
    {"slug": "momo-vay-nhanh",
     "tag": ("MoMo · 2024 – 2026", "MoMo · 2024 – 2026"),
     "title": ("Cash Loan (Vay Nhanh) in the MoMo app", "Vay Nhanh: vay tiền ngay trên ứng dụng MoMo"),
     "summary": ("MoMo's cash-loan product. I set its strategy and led the team behind its growth; winning A/B tests lifted key metrics by more than 20%.",
                 "Sản phẩm vay tiêu dùng của MoMo. Tôi đặt chiến lược và dẫn dắt đội ngũ tăng trưởng sản phẩm; các A/B test thắng giúp chỉ số chính tăng hơn 20%."),
     "lead": ("Vay Nhanh lets MoMo users apply for a small cash loan from licensed partner lenders right inside the app, with a fast decision and money paid into their wallet.",
              "Vay Nhanh giúp người dùng MoMo đăng ký khoản vay nhỏ từ các đối tác cho vay được cấp phép ngay trong ứng dụng, nhận kết quả nhanh và giải ngân về ví."),
     "facts": [(("Role", "Vai trò"), ("Product Team Leader, team of 3–5", "Product Team Leader, đội 3–5 người")), (("Time", "Thời gian"), ("02/2024 – 12/2026", "02/2024 – 12/2026")), (("Platform", "Nền tảng"), ("MoMo app", "Ứng dụng MoMo"))],
     "sections": [
         {"h": ("My responsibilities", "Trách nhiệm của tôi"),
          "ul": [("Set the product strategy and roadmap, and aligned cross-functional stakeholders on one set of business goals, user problems and priorities.", "Đặt chiến lược và lộ trình sản phẩm, thống nhất với các bên liên quan về mục tiêu kinh doanh, vấn đề người dùng và thứ tự ưu tiên."),
                 ("Led a team of 3–5 from discovery to launch and growth, and built the product documentation, processes and guidelines that let the team work independently.", "Dẫn dắt đội 3–5 người từ khám phá nhu cầu đến ra mắt và tăng trưởng; xây dựng tài liệu tổng thể, quy trình và hướng dẫn để đội tự vận hành."),
                 ("Proposed and drove the growth initiatives behind a significant rise in the product's key metrics (figures confidential).", "Đề xuất và dẫn dắt các sáng kiến tăng trưởng giúp các chỉ số chính của sản phẩm tăng mạnh (số liệu được bảo mật)."),
                 ("Built a habit of experimentation: continuous A/B tests on the loan flow and UI, with winning variants lifting key metrics by more than 20%.", "Xây dựng thói quen thử nghiệm: A/B test liên tục trên luồng vay và giao diện, các phương án thắng giúp chỉ số chính tăng hơn 20%."),
                 ("Made user satisfaction a team goal: UX research, usability tests and AI-assisted analysis turned user pain points into product fixes.", "Đưa mức độ hài lòng của người dùng thành mục tiêu chung: nghiên cứu UX, kiểm thử và phân tích bằng AI giúp biến vấn đề của người dùng thành cải tiến sản phẩm.")]},
     ],
     "thumb": "assets/img/momo-vay-nhanh/thumb.jpg",
     "cover": "assets/img/momo-vay-nhanh/cover.jpg",
     "gallery_title": ("App screenshots", "Ảnh chụp ứng dụng"),
     "gallery_style": "phones",
     "gallery": [
         {"img": "assets/img/momo-vay-nhanh/1.jpg", "cap": ("Vay Nhanh on the MoMo home screen", "Vay Nhanh trên trang chủ MoMo")},
         {"img": "assets/img/momo-vay-nhanh/2.jpg", "cap": ("Loan amount and term", "Số tiền và kỳ hạn vay")},
         {"img": "assets/img/momo-vay-nhanh/3.jpg", "cap": ("Personal information", "Thông tin cá nhân")},
         {"img": "assets/img/momo-vay-nhanh/4.jpg", "cap": ("Face verification", "Xác thực khuôn mặt")},
         {"img": "assets/img/momo-vay-nhanh/5.jpg", "cap": ("Loan summary", "Tóm tắt khoản vay")},
         {"img": "assets/img/momo-vay-nhanh/6.jpg", "cap": ("Contract signing", "Ký hợp đồng")},
     ],
     "gallery_note": ("Personal details in the screenshots are hidden.", "Thông tin cá nhân trong ảnh đã được che.")},
    {"slug": "momo-trust-score",
     "tag": ("MoMo · 2024 – 2025", "MoMo · 2024 – 2025"),
     "title": ("MoMo Trust Score (Điểm tin cậy MoMo)", "Điểm tin cậy MoMo"),
     "summary": ("A score that unlocks better financial services for reliable MoMo users. I led the team and brought AI into the scoring models to grow MAU.",
                 "Điểm số giúp người dùng uy tín tiếp cận dịch vụ tài chính tốt hơn. Tôi dẫn dắt đội và đưa AI vào model chấm điểm để tăng MAU."),
     "lead": ("Điểm tin cậy MoMo gives each user a score based on how they use MoMo. A higher score helps users access financial services such as loans more easily. I built the Điểm tin cậy version shown here; the product has since evolved into MoMo Score.",
              "Điểm tin cậy MoMo chấm điểm mỗi người dùng dựa trên cách họ sử dụng MoMo. Điểm càng cao, người dùng càng dễ tiếp cận các dịch vụ tài chính như vay tiền. Tôi là người xây dựng phiên bản Điểm tin cậy trong hình; hiện sản phẩm đã phát triển thành MoMo Score."),
     "facts": [(("Role", "Vai trò"), MOMO_ROLE), (("Time", "Thời gian"), ("02/2024 – 06/2025", "02/2024 – 06/2025"))],
     "sections": [{"h": ("My responsibilities", "Trách nhiệm của tôi"),
                   "ul": [("Led the team to research and build new features, aligning cross-functional partners behind each release.", "Dẫn dắt đội nghiên cứu và phát triển tính năng mới, thống nhất các bên liên quan cho từng lần release."),
                          ("Owned the product roadmap and set release priorities together with stakeholders.", "Chịu trách nhiệm roadmap sản phẩm và cùng stakeholder quyết định thứ tự ưu tiên release."),
                          ("Brought AI into improving the scoring models, helping grow monthly active users (MAU).", "Đưa AI vào cải tiến các model chấm điểm, góp phần tăng chỉ số MAU."),
                          ("Turned user experience issues and customer support tickets into product improvements.", "Biến các vấn đề trải nghiệm và CS ticket thành cải tiến sản phẩm.")]}],
     "thumb": "assets/img/momo-trust-score/thumb.jpg",
     "cover": "assets/img/momo-trust-score/cover.jpg",
     "gallery_style": "phones",
     "gallery": [{"img": "assets/img/momo-trust-score/1.jpg", "cap": ("Score overview with suggested services", "Tổng quan điểm và gợi ý dịch vụ")}]},
    {"slug": "momo-repayment",
     "tag": ("MoMo · 2023 – 2025", "MoMo · 2023 – 2025"),
     "title": ("Loan &amp; credit card repayment", "Thanh toán khoản vay &amp; thẻ tín dụng"),
     "summary": ("Paying loans and credit card bills in a few taps. I led the team that brought in new bank and finance partners and grew the user base.",
                 "Thanh toán khoản vay và thẻ tín dụng chỉ với vài thao tác. Tôi dẫn dắt đội tích hợp thêm đối tác ngân hàng, công ty tài chính và tăng lượng người dùng."),
     "lead": ("MoMo users can pay loan instalments to banks and consumer-finance companies, and their credit card bills, directly from the wallet: on time, from anywhere, without visiting a counter.",
              "Người dùng MoMo có thể thanh toán các kỳ trả góp cho ngân hàng, công ty tài chính và dư nợ thẻ tín dụng ngay từ ví: đúng hạn, mọi lúc mọi nơi, không cần ra quầy."),
     "facts": [(("Role", "Vai trò"), MOMO_ROLE), (("Time", "Thời gian"), ("07/2023 – 06/2025", "07/2023 – 06/2025")), (("Platform", "Nền tảng"), ("MoMo app", "Ứng dụng MoMo"))],
     "sections": [{"h": ("My responsibilities", "Trách nhiệm của tôi"),
                   "ul": [("Set the team's direction, coached members and reviewed their work so each person could own their area.", "Định hướng đội, kèm cặp và review công việc để mỗi thành viên làm chủ phần việc của mình."),
                          ("Coached the team to build the roadmap together with stakeholders.", "Hướng dẫn đội cùng stakeholder xây dựng roadmap."),
                          ("Expanded the product by integrating new bank and finance partners, growing the user base.", "Mở rộng sản phẩm bằng việc tích hợp các ngân hàng và công ty tài chính mới, tăng lượng người dùng."),
                          ("Turned user experience issues and customer support tickets into product improvements.", "Biến các vấn đề trải nghiệm và CS ticket thành cải tiến sản phẩm.")]}],
     "thumb": "assets/img/momo-repayment/thumb.jpg",
     "cover": "assets/img/momo-repayment/cover.jpg",
     "gallery_title": ("App screenshots", "Ảnh chụp ứng dụng"),
     "gallery_style": "phones",
     "gallery": [
         {"img": "assets/img/momo-repayment/1.jpg", "cap": ("1. Open Thanh toán khoản vay from the MoMo home screen", "1. Mở Thanh toán khoản vay từ trang chủ MoMo")},
         {"img": "assets/img/momo-repayment/2.jpg", "cap": ("2. Choose the lender among many partners", "2. Chọn đối tác cần thanh toán")},
         {"img": "assets/img/momo-repayment/3.jpg", "cap": ("3. Pick the amount and pay", "3. Chọn số tiền và thanh toán")},
     ],
     "gallery_note": ("Borrower details in the screenshots are hidden.", "Thông tin người vay trong ảnh đã được che.")},
    # ---------------- Edmicro main ----------------
    {"slug": "edmicro-ielts",
     "tag": ("Edmicro · 2022 – 2023", "Edmicro · 2022 – 2023"),
     "title": ("Edmicro IELTS: from 0 to 1", "Edmicro IELTS: từ 0 đến 1"),
     "summary": ("An AI-assisted IELTS learning app I built from scratch: VND 2B monthly revenue and 80% retention.",
                 "Ứng dụng luyện IELTS có AI hỗ trợ do tôi xây dựng từ đầu: doanh thu 2 tỷ đồng/tháng, giữ chân 80% người học."),
     "lead": ("An IELTS learning solution on web and mobile for students and working adults who want to study at their own pace, with AI feedback on writing.",
              "Giải pháp luyện thi IELTS trên web và mobile cho học sinh, sinh viên và người đi làm muốn tự học theo nhịp của mình, có AI chấm và nhận xét bài viết."),
     "facts": [(("Role", "Vai trò"), ("Lead Product Manager", "Lead Product Manager")), (("Time", "Thời gian"), ("10/2022 – 06/2023", "10/2022 – 06/2023")), (("Platform", "Nền tảng"), ("Web &amp; mobile", "Web &amp; mobile"))],
     "results": [("2B VND", ("monthly revenue 2 months after launch", "doanh thu/tháng sau 2 tháng ra mắt")),
                 ("+50%", ("monthly revenue growth after 2 months", "tăng trưởng doanh thu tháng sau 2 tháng")),
                 ("80%", ("retention, vs 25–60% in the industry", "giữ chân người dùng, so với 25–60% của thị trường"))],
     "sections": [
         {"h": ("Context", "Bối cảnh"),
          "p": [("IELTS learners in Vietnam were choosing between offline centres and online platforms. Building on our earlier product AIM IELTS, we set out to create a self-study experience that learners would actually keep using.",
                 "Người học IELTS tại Việt Nam đang lựa chọn giữa trung tâm offline và các nền tảng học online. Kế thừa sản phẩm AIM IELTS trước đó, chúng tôi đặt mục tiêu tạo ra trải nghiệm tự học mà người học thực sự muốn dùng lâu dài.")]},
         {"h": ("What I did", "Tôi đã làm gì"),
          "ul": [("Researched the market, competitors and learners, together with teachers, to define who we serve and what to build first.", "Nghiên cứu thị trường, đối thủ và người học, cùng với giáo viên, để xác định đối tượng phục vụ và tính năng cần làm trước."),
                 ("Built the roadmap with the board, sales and marketing, and led a product team of 5.", "Xây dựng lộ trình sản phẩm với ban giám đốc, sales và marketing; dẫn dắt đội sản phẩm 5 người."),
                 ("Researched and applied engaging content formats, which drove retention to 80%.", "Nghiên cứu và áp dụng các định dạng nội dung hấp dẫn, giúp tỷ lệ giữ chân đạt 80%."),
                 ("Integrated ChatGPT into IELTS Writing feedback (see the next case study).", "Tích hợp ChatGPT vào chấm và nhận xét IELTS Writing (xem dự án tiếp theo)."),
                 ("Led the academic team that built around 50K questions, 1K videos and 20K other learning activities.", "Dẫn dắt đội học thuật xây dựng khoảng 50 nghìn câu hỏi, 1 nghìn video và 20 nghìn hoạt động học tập khác."),
                 ("Tracked behaviour in Mixpanel and Google Analytics to steer each release.", "Theo dõi hành vi người dùng bằng Mixpanel và Google Analytics để định hướng từng bản phát hành.")]},
     ],
     "gallery": [("Edmicro IELTS screen (from old site)", "Màn hình Edmicro IELTS"), ("Edmicro IELTS screen (from old site)", "Màn hình Edmicro IELTS")]},
    {"slug": "chatgpt-ielts-writing",
     "tag": ("Edmicro · 2023", "Edmicro · 2023"),
     "title": ("AI grading for IELTS Writing with ChatGPT", "Chấm IELTS Writing bằng ChatGPT"),
     "summary": ("Bringing ChatGPT into essay feedback: accuracy from 50% to 90%, cost per call down 20%.",
                 "Đưa ChatGPT vào chấm bài viết: độ chính xác từ 50% lên 90%, chi phí mỗi lần gọi giảm 20%."),
     "lead": ("Learners needed fast, reliable feedback on their IELTS essays without waiting for a teacher. We used ChatGPT to grade and comment on essays, and made it as accurate as a human examiner.",
              "Người học cần nhận xét nhanh và đáng tin cậy cho bài viết IELTS mà không phải chờ giáo viên. Chúng tôi dùng ChatGPT để chấm và nhận xét bài, và đưa độ chính xác tiệm cận giám khảo thật."),
     "facts": [(("Role", "Vai trò"), ("Lead Product Manager", "Lead Product Manager")), (("Time", "Thời gian"), ("2023", "2023")), (("Part of", "Thuộc"), ("Edmicro IELTS", "Edmicro IELTS"))],
     "results": [("50→90%", ("grading accuracy vs. human IELTS teachers", "độ chính xác so với giáo viên IELTS")),
                 ("−20%", ("cost per API call", "chi phí mỗi lần gọi API"))],
     "sections": [
         {"h": ("How we measured accuracy", "Cách chúng tôi đo độ chính xác"),
          "p": [("ChatGPT graded each student essay first. Experienced IELTS teachers then scored the same essays and reviewed the AI's feedback. Accuracy is how closely the AI's band scores matched the teachers' scores.",
                 "ChatGPT chấm từng bài viết của học viên trước. Sau đó giáo viên IELTS giàu kinh nghiệm chấm lại chính những bài đó và đánh giá nhận xét của AI. Độ chính xác là mức độ trùng khớp giữa điểm AI chấm và điểm giáo viên chấm.")]},
         {"h": ("What I did", "Tôi đã làm gì"),
          "ul": [("Chose and evaluated the third-party AI API and the metrics to judge it.", "Lựa chọn, đánh giá API AI bên thứ ba và bộ chỉ số để đo lường."),
                 ("Ran rounds of comparison with human teachers and improved the grading set-up until accuracy reached 90%.", "Tổ chức nhiều vòng so sánh với giáo viên và cải tiến cách chấm cho đến khi độ chính xác đạt 90%."),
                 ("Cut the cost of each API call by 20%.", "Giảm 20% chi phí mỗi lần gọi API.")]},
     ],
     "gallery": []},
    {"slug": "onluyen",
     "tag": ("Edmicro · 2021 – 2023", "Edmicro · 2021 – 2023"),
     "title": ("Onluyen.vn: growing an adaptive learning platform", "Onluyen.vn: phát triển nền tảng học tập thích ứng"),
     "summary": ("Adaptive learning for K-12. MAU grew from 100K to 600K in 6 months; nearly 2M users.",
                 "Nền tảng học tập thích ứng cho học sinh phổ thông. MAU tăng từ 100K lên 600K trong 6 tháng; gần 2 triệu người dùng."),
     "lead": ("An adaptive learning platform for K-12 students, teachers and school administrators. It adapts practice to each student and uses learning data to recommend what to study next.",
              "Nền tảng học tập thích ứng dành cho học sinh, giáo viên và nhà trường. Bài luyện tập được điều chỉnh theo từng học sinh, và dữ liệu học tập được dùng để gợi ý nội dung cần học tiếp."),
     "facts": [(("Role", "Vai trò"), ("Lead Product Manager", "Lead Product Manager")), (("Time", "Thời gian"), ("2021 – 2023", "2021 – 2023")), (("Platform", "Nền tảng"), ("Web &amp; mobile", "Web &amp; mobile"))],
     "results": [("100K→600K", ("MAU in 6 months (2021)", "MAU trong 6 tháng (2021)")),
                 ("30K", ("students taking online exams at the same time", "học sinh thi trực tuyến cùng lúc")),
                 ("+20%", ("users of the teacher assignment feature in 2 months", "người dùng tính năng giao bài trong 2 tháng"))],
     "sections": [
         {"h": ("Context", "Bối cảnh"),
          "p": [("When COVID-19 closed schools, provinces and schools needed a reliable way to run exams and homework online, almost overnight.",
                 "Khi COVID-19 khiến trường học đóng cửa, các sở giáo dục và nhà trường cần một giải pháp tin cậy để tổ chức thi và giao bài trực tuyến gần như ngay lập tức.")]},
         {"h": ("What I did", "Tôi đã làm gì"),
          "ul": [("Optimised the online exam feature for schools and education departments in northern provinces, handling 30K concurrent students.", "Tối ưu tính năng thi trực tuyến cho nhà trường và sở giáo dục các tỉnh phía Bắc, phục vụ 30 nghìn học sinh cùng lúc."),
                 ("Improved the teacher assignment feature so homework and progress were easier to manage.", "Cải tiến tính năng giao bài để giáo viên dễ quản lý bài tập và tiến độ học sinh."),
                 ("Built and prioritised the roadmap with the board, sales and marketing.", "Xây dựng và sắp xếp ưu tiên lộ trình sản phẩm cùng ban giám đốc, sales và marketing."),
                 ("Reorganised navigation as the product grew more complex.", "Sắp xếp lại menu khi sản phẩm ngày càng nhiều tính năng."),
                 ("Added learning games that brought 15% of total MAU organically and 20% longer sessions.", "Bổ sung trò chơi học tập, mang về 15% tổng MAU một cách tự nhiên và tăng 20% thời gian mỗi phiên."),
                 ("Ran research with teachers and students, and shipped with dev and QA.", "Nghiên cứu cùng giáo viên và học sinh, phối hợp với dev và QA để ra mắt tính năng.")]},
     ],
     "gallery": [("Onluyen.vn screen (from old site)", "Màn hình Onluyen.vn"), ("Onluyen.vn screen (from old site)", "Màn hình Onluyen.vn")]},
    {"slug": "product-team-edmicro",
     "tag": ("Edmicro · 2021 – 2023", "Edmicro · 2021 – 2023"),
     "title": ("Building a product team from scratch", "Xây dựng đội sản phẩm từ con số 0"),
     "summary": ("Hiring, training and setting up ways of working for Edmicro's first product team.",
                 "Tuyển dụng, đào tạo và thiết lập cách làm việc cho đội sản phẩm đầu tiên của Edmicro."),
     "lead": ("Edmicro was growing fast but had few product processes. I was asked to build a product team and show the company how great products get made.",
              "Edmicro tăng trưởng nhanh nhưng chưa có nhiều quy trình sản phẩm. Tôi được giao xây dựng đội sản phẩm và giúp công ty hiểu cách tạo ra sản phẩm tốt."),
     "facts": [(("Role", "Vai trò"), ("Lead Product Manager", "Lead Product Manager")), (("Time", "Thời gian"), ("2021 – 2023", "2021 – 2023")), (("Team", "Đội ngũ"), ("5 PMs", "5 PM"))],
     "sections": [
         {"h": ("What I did", "Tôi đã làm gì"),
          "ul": [("Built a shared vision: trained stakeholders on how products are made and why UX research matters.", "Xây dựng tầm nhìn chung: đào tạo các bên liên quan về cách làm sản phẩm và giá trị của nghiên cứu UX."),
                 ("Hired a team of 5 from tech, academic, UI and marketing backgrounds, and trained them to work smoothly within a month.", "Tuyển đội 5 người đến từ kỹ thuật, học thuật, UI và marketing, đào tạo để đội vận hành trơn tru chỉ sau một tháng."),
                 ("Designed workflows with the CEO, dev and QA that stay flexible for fast growth while protecting quality.", "Thiết kế quy trình cùng CEO, dev và QA, đủ linh hoạt cho tăng trưởng nhanh mà vẫn đảm bảo chất lượng."),
                 ("Coached junior PMs to lead 5 more products: IELTS Mobiedu, TOEIC Mobiedu, Truonghocso.org.vn, Onluyen Tiểu học and Học Tiếng Việt.", "Kèm cặp các PM junior dẫn dắt thêm 5 sản phẩm: IELTS Mobiedu, TOEIC Mobiedu, Truonghocso.org.vn, Ôn luyện Tiểu học và Học Tiếng Việt."),
                 ("Kept a light rhythm: two update meetings a week, a weekly training session and a brainstorming corner instead of daily stand-ups.", "Duy trì nhịp làm việc gọn nhẹ: hai buổi cập nhật mỗi tuần, một buổi đào tạo hằng tuần và góc brainstorm thay cho họp daily."),
                 ("Gave each member a growth path, from leading a peer-learning community to owning the question bank.", "Tạo lộ trình phát triển riêng cho từng thành viên, từ dẫn dắt cộng đồng học hỏi lẫn nhau đến phụ trách ngân hàng câu hỏi.")]},
     ],
     "gallery": []},
    # ---------------- Earlier projects ----------------
    {"slug": "aim-ielts", "tag": ("Edmicro · 2021 – 2022", "Edmicro · 2021 – 2022"),
     "title": ("AIM IELTS", "AIM IELTS"),
     "summary": ("A complete IELTS solution for schools, with a test interface like the real computer-based exam.",
                 "Giải pháp IELTS trọn gói cho nhà trường, giao diện thi giống bài thi IELTS trên máy tính."),
     "lead": ("A complete IELTS learning solution for schools and students, built on the core of Onluyen.vn, with an interface that mirrors the computer-delivered IELTS test.",
              "Giải pháp học IELTS trọn gói cho nhà trường và học sinh, xây dựng trên nền tảng Onluyen.vn, với giao diện mô phỏng bài thi IELTS trên máy tính."),
     "facts": [(("Role", "Vai trò"), ("Lead PM &amp; Academic Manager", "Lead PM &amp; Quản lý học thuật")), (("Time", "Thời gian"), ("2021 – 09/2022", "2021 – 09/2022"))],
     "sections": [{"h": ("What I did", "Tôi đã làm gì"),
                   "ul": [("Researched IELTS learners and teachers, drawing on my own experience as an IELTS teacher.", "Nghiên cứu người học và giáo viên IELTS, dựa trên chính kinh nghiệm giảng dạy IELTS của tôi."),
                          ("Defined the problems to solve, built wireframes and worked with a UI designer on prototypes.", "Xác định vấn đề cần giải quyết, vẽ wireframe và cùng UI designer hoàn thiện prototype."),
                          ("Built lessons and questions with the content team; pitched to schools and used feedback to improve.", "Xây dựng bài học và câu hỏi cùng đội nội dung; giới thiệu sản phẩm đến nhà trường và cải tiến từ phản hồi."),
                          ("Helped partners IELTS Mobiedu (MobiFone) and Pass IELTS Online integrate the solution.", "Hỗ trợ đối tác IELTS Mobiedu (MobiFone) và Pass IELTS Online tích hợp giải pháp.")]}],
     "gallery": []},
    {"slug": "learning-games", "tag": ("Edmicro · 2021", "Edmicro · 2021"),
     "title": ("Learning games (Đấu trí)", "Trò chơi học tập (Đấu trí)"),
     "summary": ("Fun review games that brought 15% of total MAU organically and 20% longer sessions.",
                 "Trò chơi ôn tập mang về 15% tổng MAU tự nhiên và tăng 20% thời gian mỗi phiên."),
     "lead": ("Two learning games, Brain Challenge and Treasure Hunt, that make reviewing school knowledge fun and bring students back on their own.",
              "Hai trò chơi học tập Thử thách trí tuệ và Truy tìm kho báu giúp việc ôn bài trở nên thú vị và khiến học sinh tự quay lại."),
     "facts": [(("Role", "Vai trò"), ("Product Manager", "Product Manager")), (("Time", "Thời gian"), ("2021", "2021"))],
     "results": [("15%", ("of Onluyen.vn MAU came organically from the games", "MAU của Onluyen.vn đến tự nhiên từ trò chơi")),
                 ("+20%", ("session duration", "thời gian mỗi phiên"))],
     "sections": [{"h": ("What I did", "Tôi đã làm gì"),
                   "ul": [("Led Brain Challenge end to end: user and competitor research, wireframes, usability tests, launch and a data-driven version 2.", "Dẫn dắt Thử thách trí tuệ từ đầu đến cuối: nghiên cứu người dùng và đối thủ, wireframe, kiểm thử, ra mắt và phiên bản 2 dựa trên dữ liệu."),
                          ("Coached a junior PM to build Treasure Hunt on the same flow.", "Kèm một PM junior xây dựng Truy tìm kho báu theo cùng quy trình."),
                          ("Kept the build low-effort so the games could later be reused in Edmicro IELTS and Ôn luyện Tiểu học.", "Giữ chi phí phát triển thấp để trò chơi được tái sử dụng trong Edmicro IELTS và Ôn luyện Tiểu học.")]}],
     "gallery": []},
    {"slug": "ielts-dual-teachers", "tag": ("Edmicro · 2022 – 2023", "Edmicro · 2022 – 2023"),
     "title": ("IELTS Dual-Teachers", "IELTS Dual-Teachers"),
     "summary": ("An online-merge-offline IELTS course that brings expert teachers to provincial schools.",
                 "Khóa học IELTS kết hợp online và offline, đưa giáo viên giỏi đến các trường ở tỉnh."),
     "lead": ("Experienced IELTS teachers teach online while local schools run the classroom, solving the shortage of qualified IELTS teachers outside big cities. Homework runs on AIM IELTS.",
              "Giáo viên IELTS giàu kinh nghiệm giảng dạy trực tuyến trong khi nhà trường tổ chức lớp học tại chỗ, giải quyết tình trạng thiếu giáo viên IELTS ngoài các thành phố lớn. Bài tập về nhà được giao trên AIM IELTS."),
     "facts": [(("Role", "Vai trò"), ("Project Manager", "Project Manager")), (("Time", "Thời gian"), ("08/2022 – 01/2023", "08/2022 – 01/2023"))],
     "sections": [{"h": ("What I did", "Tôi đã làm gì"),
                   "ul": [("Recruited content and operations staff and teachers, and led the content team on learning materials.", "Tuyển nhân sự nội dung, vận hành và giáo viên; dẫn dắt đội nội dung xây dựng học liệu."),
                          ("Ran a pilot class to test the model, pitched to students and gathered feedback to improve delivery.", "Tổ chức lớp thử nghiệm để kiểm chứng mô hình, giới thiệu đến học sinh và thu thập phản hồi để cải tiến."),
                          ("Worked with the tech team on features and tools.", "Phối hợp với đội kỹ thuật về tính năng và công cụ.")]}],
     "gallery": []},
    {"slug": "enkidu", "tag": ("Edmicro × VNPT · 2022", "Edmicro × VNPT · 2022"),
     "title": ("Enkidu", "Enkidu"),
     "summary": ("An online learning platform built for VNPT to cut tutoring costs and travel time.",
                 "Nền tảng học trực tuyến xây dựng cho VNPT, giúp giảm chi phí học thêm và thời gian đi lại."),
     "lead": ("An online learning platform for K-12 students and adults with three spaces: My Class for homework and concepts, My Course for video courses and My Tests for exam prep.",
              "Nền tảng học trực tuyến cho học sinh và người lớn với ba không gian: My Class cho bài tập và kiến thức, My Course cho khóa học video và My Tests cho luyện thi."),
     "facts": [(("Role", "Vai trò"), ("Lead Product Manager", "Lead Product Manager")), (("Time", "Thời gian"), ("01/2022 – 07/2022", "01/2022 – 07/2022"))],
     "sections": [{"h": ("What I did", "Tôi đã làm gì"),
                   "ul": [("Led the team building wireframes and worked with a UI designer on prototypes.", "Dẫn dắt đội xây dựng wireframe và cùng UI designer làm prototype."),
                          ("Launched with the tech team and prepared platform content with the content team.", "Ra mắt cùng đội kỹ thuật và chuẩn bị nội dung nền tảng cùng đội nội dung.")]}],
     "gallery": []},
    {"slug": "onluyen-plus", "tag": ("Edmicro · 2022", "Edmicro · 2022"),
     "title": ("Onluyen Plus", "Onluyen Plus"),
     "summary": ("A marketplace inside Onluyen for courses, books and international exams.",
                 "Chợ sản phẩm trong Onluyen cho khóa học, sách và các kỳ thi quốc tế."),
     "lead": ("A marketplace feature that offers Onluyen users more than the core features: courses, books and international exams.",
              "Tính năng chợ sản phẩm mang đến cho người dùng Onluyen nhiều hơn các tính năng cốt lõi: khóa học, sách và các kỳ thi quốc tế."),
     "facts": [(("Role", "Vai trò"), ("Lead Product Manager", "Lead Product Manager")), (("Time", "Thời gian"), ("06/2022 – 08/2022", "06/2022 – 08/2022"))],
     "sections": [{"h": ("What I did", "Tôi đã làm gì"),
                   "ul": [("Led the team on wireframes and LMS requirements, and worked with a UI designer on the website.", "Dẫn dắt đội làm wireframe và yêu cầu LMS, cùng UI designer hoàn thiện website."),
                          ("Coordinated tech and QA, and worked with the content team to publish courses and books.", "Điều phối đội kỹ thuật và QA, phối hợp đội nội dung đưa khóa học và sách lên hệ thống.")]}],
     "gallery": []},
    {"slug": "weshare", "tag": ("Edmicro · 2021 – 2022", "Edmicro · 2021 – 2022"),
     "title": ("WeShare: sex education", "WeShare: giáo dục giới tính"),
     "summary": ("200+ videos and 9 e-books on sex education for the Vietnam National Institute of Educational Sciences.",
                 "Hơn 200 video và 9 ebook giáo dục giới tính cho Viện Khoa học Giáo dục Việt Nam."),
     "lead": ("A sex education platform for kindergarten to secondary students, teachers and parents, with videos, e-books, an LMS and a contest website.",
              "Nền tảng giáo dục giới tính cho học sinh từ mầm non đến THCS, giáo viên và phụ huynh, gồm video, ebook, hệ thống LMS và website cuộc thi."),
     "facts": [(("Role", "Vai trò"), ("Media Production Manager", "Media Production Manager")), (("Time", "Thời gian"), ("11/2021 – 06/2022", "11/2021 – 06/2022"))],
     "results": [("200+", ("videos produced", "video được sản xuất")), ("9", ("e-books", "ebook"))],
     "sections": [{"h": ("What I did", "Tôi đã làm gì"),
                   "ul": [("Hired team members to keep the project on schedule.", "Tuyển thành viên để dự án đúng tiến độ."),
                          ("Checked the quality of videos, e-books and questions; wrote scripts and storyboards.", "Kiểm duyệt chất lượng video, ebook và câu hỏi; viết kịch bản và storyboard."),
                          ("Worked with the tech team on the website.", "Phối hợp với đội kỹ thuật xây dựng website.")]}],
     "gallery": []},
]


# Images from the old WordPress portfolio
_IMGS = {'edmicro-ielts': ('assets/img/edmicro-ielts/0.jpg', [1, 2, 3, 4, 5, 6]), 'chatgpt-ielts-writing': ('assets/img/edmicro-ielts/4.jpg', []), 'onluyen': ('assets/img/onluyen/0.jpg', [2, 3, 4, 5, 6]), 'product-team-edmicro': ('assets/img/product-team-edmicro/0.jpg', [1]), 'aim-ielts': ('assets/img/aim-ielts/0.jpg', [2, 4, 5, 6]), 'learning-games': ('assets/img/learning-games/0.jpg', [1, 2, 3, 4, 5, 6, 7]), 'ielts-dual-teachers': ('assets/img/ielts-dual-teachers/0.jpg', [1, 2, 3, 4]), 'enkidu': ('assets/img/enkidu/0.jpg', [1, 2, 3, 4, 5]), 'onluyen-plus': ('assets/img/onluyen-plus/0.jpg', [1, 2, 3]), 'weshare': ('assets/img/weshare/0.jpg', [1, 3, 4, 5, 2, 6])}
for _p in PROJECTS:
    if _p["slug"] in _IMGS:
        _t, _g = _IMGS[_p["slug"]]
        _p["thumb"] = _t
        _folder = _p["slug"] if _p["slug"] != "chatgpt-ielts-writing" else None
        if _folder and _g:
            _p["gallery"] = [f"assets/img/{_folder}/{i}.jpg" for i in _g]


# ---------------- Achievements, skills and activities (from the old site and the CV) ----------------
HOME["skills"] = [
    (("Product strategy &amp; roadmap", "Chiến lược &amp; lộ trình sản phẩm"),
     ("Set product vision and roadmaps with leadership, sales and marketing, grounded in market and user insight.", "Đặt tầm nhìn và lộ trình sản phẩm cùng ban lãnh đạo, sales và marketing, dựa trên hiểu biết thị trường và người dùng.")),
    (("Building &amp; leading teams", "Xây dựng &amp; dẫn dắt đội ngũ"),
     ("Built a product team from scratch and led teams of 3 to 15 across product, media and content.", "Xây đội sản phẩm từ con số 0 và dẫn dắt đội từ 3 đến 15 người ở mảng sản phẩm, media và nội dung.")),
    (("Coaching &amp; people growth", "Kèm cặp &amp; phát triển con người"),
     ("Training libraries, coaching and clear processes that cut onboarding time by about half.", "Thư viện đào tạo, kèm cặp và quy trình rõ ràng giúp giảm khoảng một nửa thời gian onboard.")),
    (("Stakeholder alignment", "Thống nhất các bên liên quan"),
     ("6+ years aligning leadership, internal teams and external partners, in Vietnam and internationally.", "Hơn 6 năm thống nhất ban lãnh đạo, đội ngũ nội bộ và đối tác bên ngoài, trong nước và quốc tế.")),
    (("Discovery &amp; experimentation", "Khám phá &amp; thử nghiệm"),
     ("UX research, usability tests and A/B tests, read through product analytics (Mixpanel, Google Analytics).", "Nghiên cứu UX, kiểm thử khả năng sử dụng và A/B test, phân tích bằng dữ liệu sản phẩm (Mixpanel, Google Analytics).")),
    (("English &amp; global teams", "Tiếng Anh &amp; làm việc quốc tế"),
     ("TOEIC 940/990, TESOL Methodology; worked with people from the Philippines, Japan, Korea, Germany, Australia and the US.", "TOEIC 940/990, chứng chỉ TESOL; làm việc cùng đồng nghiệp đến từ Philippines, Nhật Bản, Hàn Quốc, Đức, Úc và Mỹ.")),
]
HOME["tools"] = "Figma · Jira · Confluence · Mixpanel · Google Analytics · AI tools &amp; agents · Vibe coding"
HOME["awards"] = [
    ("2023 – 2026", ("\"Exceeds Expectations\" (4/5) in annual reviews, 3 years in a row, MoMo", "Đánh giá \"Vượt kỳ vọng\" (4/5) 3 năm liên tiếp tại MoMo")),
    ("2018 – 2023", ("Among Edmicro's top performers in every annual review", "Luôn nằm trong nhóm nhân sự xuất sắc nhất Edmicro qua các kỳ đánh giá")),
    ("2021", ("TESOL Methodology certificate", "Chứng chỉ TESOL Methodology")),
    ("2020", ("Huayu Enrichment Scholarship, Taiwan", "Học bổng Huayu Enrichment, Đài Loan")),
    ("2020", ("TOEIC 940/990", "TOEIC 940/990")),
    ("2017", ("HOCMAI Excellent Employee", "Nhân viên xuất sắc HOCMAI")),
    ("2016", ("Excellent degree, National Economics University (GPA 3.71/4.0)", "Tốt nghiệp loại Xuất sắc, Đại học Kinh tế Quốc dân (GPA 3.71/4.0)")),
    ("2015", ("Third prize, Talented Young Scientists, National Economics University", "Giải Ba \"Nhà khoa học trẻ tài năng\", Đại học Kinh tế Quốc dân")),
    ("2015", ("Excellent Student, School of Accounting &amp; Auditing, NEU", "Sinh viên xuất sắc, Viện Kế toán – Kiểm toán, ĐH Kinh tế Quốc dân")),
    ("2015", ("\"I have a dream\" scholarship", "Học bổng \"I have a dream\"")),
]
HOME["certs"] = ("Product-Led Growth · Google UX Design · Google Data Analytics · Strategic Management &amp; Innovation · Managing the Organization · Product Management · Design Thinking / UX Design · Project Management",
                 "Product-Led Growth · Google UX Design · Google Data Analytics · Quản trị chiến lược &amp; Đổi mới · Quản trị tổ chức · Product Management · Design Thinking / UX Design · Quản lý dự án")
HOME["activities"] = [
    ("assets/img/activities/hackathon-2025.jpg",
     ("Lead organizer, FS BizUp Hackathon 2025", "Trưởng ban tổ chức FS BizUp Hackathon 2025"),
     ("Led a team of 5 to run a hackathon for nearly 40 people at MoMo Financial Services: a playground for new product ideas with AI, data and judges, and a boost for cross-team bonding.",
      "Dẫn dắt đội 5 người tổ chức hackathon cho gần 40 thành viên khối Dịch vụ Tài chính MoMo: sân chơi cho ý tưởng sản phẩm mới với AI, dữ liệu và ban giám khảo, giúp các nhóm gắn kết hơn.")),
    ("assets/img/activities/yep-2025.jpg",
     ("Lead organizer, Product team Year-End Party 2024", "Trưởng ban tổ chức YEP team Product"),
     ("A low-cost but memorable year-end party (12/2024): a warm-up game, a lessons tree, a product debate (Discovery vs Delivery) and heartfelt letters for every teammate.",
      "Buổi YEP chi phí ít mà cực kỳ đáng nhớ (12/2024): game warm-up, cây bài học, debate product (Discovery vs Delivery) và những lá thư tâm tình cho từng thành viên.")),
    ("assets/img/activities/hackathon-2024.jpg",
     ("Lead organizer, Financial Product Hackathon 2024", "Trưởng ban tổ chức Hackathon Financial Product 2024"),
     ("A playground to develop ideas, connect people and find AI solutions that boost productivity, so everyone learned to apply AI in their daily work.",
      "Sân chơi để phát triển ý tưởng, kết nối mọi người và tìm giải pháp AI tăng năng suất, giúp ai cũng học cách áp dụng AI vào công việc hằng ngày.")),
    ("assets/img/activities/peer-learning.jpg",
     ("Peer-to-peer learning", "Lớp học chia sẻ nội bộ"),
     ("A self-running class by and for Edmicro staff: colleagues teach each other anything from Excel, APIs and code flow to painting, blockchain and make-up.",
      "Lớp học tự vận hành của nhân viên Edmicro, do chính đồng nghiệp dạy nhau đủ thứ, từ Excel, API, code flow đến vẽ tranh, blockchain và trang điểm.")),
    ("assets/img/activities/badminton.jpg",
     ("Founder, Edmicro Badminton Club &amp; sports events", "Sáng lập CLB Cầu lông &amp; tổ chức sự kiện thể thao Edmicro"),
     ("Founded and led the company badminton club (2021–2023) and planned company events and sports days (2018–2022) to bring teams closer.",
      "Sáng lập và dẫn dắt CLB cầu lông công ty (2021–2023), tổ chức sự kiện và ngày hội thể thao (2018–2022) để gắn kết các đội.")),
    ("assets/img/activities/union-merit.jpg",
     ("Union Executive Board, Edmicro", "Ban Chấp hành Công đoàn Edmicro"),
     ("Served 2 years on the labour union's executive board as its accountant, putting my auditing degree to use, and received certificates of merit.",
      "2 năm trong Ban Chấp hành Công đoàn với vai trò kế toán, phát huy chuyên ngành kiểm toán, và được tặng Giấy khen.")),
    ("assets/img/activities/career-books.jpg",
     ("Creative corner", "Góc sáng tạo"),
     ("Wrote scripts for sex-education videos, a TVC and career-guidance books, and even made cameos in TikTok videos.",
      "Viết kịch bản video giáo dục giới tính, TVC và sách hướng nghiệp, thậm chí xuất hiện trong các video TikTok.")),
]
HOME["activity_feature"] = {
    "img": "assets/img/activities/hackathon-cover.jpg",
    "tag": ("MoMo Financial Services · Oct 2025", "Khối Dịch vụ Tài chính MoMo · 10/2025"),
    "title": ("Lead organizer, FS BizUp Hackathon 2025", "Trưởng ban tổ chức FS BizUp Hackathon 2025"),
    "text": ("I led a 5-person organizing team to run a hackathon for nearly 40 people across MoMo Financial Services. It was a playground to try new ideas and innovate financial products, boosted with AI, data and a panel of judges.",
             "Tôi dẫn dắt đội tổ chức 5 người, đưa hackathon đến với gần 40 thành viên khối Dịch vụ Tài chính MoMo. Đây là sân chơi để trải nghiệm ý tưởng mới và đổi mới sản phẩm tài chính, kết hợp AI, dữ liệu và ban giám khảo để tiếp thêm năng lượng cho các đội."),
    "points": [
        ("Stronger team bonding and cross-team collaboration", "Đội ngũ gắn kết hơn, phối hợp liên nhóm tốt hơn"),
        ("People learned by working on real product problems", "Mọi người học hỏi từ chính các dự án thực tế"),
    ],
}
HOME["activity_features_unused"] = [HOME["activity_feature"], {
    "img": "assets/img/activities/yep-cover.jpg",
    "alt": "Product team year-end party, MoMo Financial Services",
    "tag": ("MoMo Financial Services · Dec 2024", "Khối Dịch vụ Tài chính MoMo · 12/2024"),
    "title": ("Lead organizer, Product team Year-End Party 2024", "Trưởng ban tổ chức YEP team Product Dịch vụ Tài chính"),
    "text": ("Everyone posts glamorous year-end parties. Our director wanted ours to be warm and personal, with something for each person to take home. I led a low-cost evening away from the office, in a cozy space where people opened up easily, and it turned out more memorable than any fancy party.",
             "Nhà nhà người người đăng ảnh YEP sang chảnh, nhưng sếp muốn YEP của team phải thật ấm cúng, thân tình, và ai cũng mang về được điều gì đó. Tôi đứng ra tổ chức một buổi tiệc rời xa văn phòng, ở một không gian “chill chill” để mọi người dễ chia sẻ. Chi phí rất ít, nhưng độ ấn tượng không hề thua những buổi tiệc sang chảnh."),
    "points": [
        ("A warm-up game that revealed surprising (and funny) facts about every teammate, the biggest hit of the night", "Game warm-up khai phá những điều bất ngờ, “bậy bựa” về từng thành viên, phần thành công nhất của buổi YEP"),
        ("A lessons tree of what we learned this year, and a product debate (Discovery vs Delivery, how to lead product teams) that became a favourite", "Cây bài học ghi lại những bài học quý của cả năm, và màn debate product (Discovery vs Delivery, phong cách lãnh đạo đội product) hóa ra lại được yêu thích nhất"),
        ("Heartfelt letters in a paper bag for each person, a picture-word game, dinner and lucky money envelopes", "Những lá thư tâm tình trong túi giấy của từng người, game Đuổi hình bắt chữ, bữa tối thân mật và lì xì ngẫu nhiên"),
    ],
}, {
    "img": "assets/img/activities/hackathon-2024-cover.jpg",
    "alt": "Financial Product Hackathon 2024, MoMo",
    "tag": ("MoMo Financial Services · Dec 2024", "Khối Dịch vụ Tài chính MoMo · 12/2024"),
    "title": ("Lead organizer, Financial Product Hackathon 2024", "Trưởng ban tổ chức Hackathon Financial Product 2024"),
    "text": ("A hackathon for the Financial Services product team to develop ideas, connect people and find AI solutions that boost our productivity, then bring them into our daily work. I set it up as a playground where everyone could speak up, learn how to use AI and apply it to their own work.",
             "Hackathon dành cho team Product Dịch vụ Tài chính để phát triển ý tưởng, kết nối mọi người và tìm giải pháp AI giúp tăng năng suất, rồi áp dụng ngay vào công việc hằng ngày. Tôi xây dựng một sân chơi nơi ai cũng được thể hiện mình, học cách dùng AI và áp dụng AI vào công việc."),
    "points": [
        ("Teams learned hands-on how to use AI in their own work", "Mọi người học cách dùng AI qua thực hành, ngay trên công việc của mình"),
        ("New ideas, new connections and a stronger team bond", "Thêm ý tưởng mới, thêm kết nối, và đội ngũ gắn kết hơn"),
    ],
}]
HOME["activities_more"] = ("Also: mentor for the H4TF 2026 and HAV 2026 product contests, teaching team leader at Volunteer for Education (2018, 2020), and hands-on roles in marketing, HR, operations, customer support and project coordination in a fast-growing start-up.",
                           "Ngoài ra: mentor cho các cuộc thi sản phẩm H4TF 2026 và HAV 2026, trưởng nhóm giảng dạy chương trình Tình nguyện vì Giáo dục (2018, 2020), và từng tham gia marketing, nhân sự, vận hành, chăm sóc khách hàng, điều phối dự án tại một start-up tăng trưởng nhanh.")
HOME["activities_gallery"] = ["assets/img/activities/painting.jpg", "assets/img/activities/sports-day.jpg", "assets/img/activities/tug-of-war.jpg", "assets/img/activities/team-game.jpg"]

HOME["feature_team"] = "product-team-edmicro"
for _p in PROJECTS:
    if _p["slug"] == "product-team-edmicro":
        _p["cover"] = "assets/img/product-team-edmicro/cover.jpg"
        _p["thumb"] = "assets/img/product-team-edmicro/thumb.jpg"
        _p["gallery"] = []  # "Screens" gallery removed (Tâm comment, 2026-12-21)

# ---------------- Testimonials ----------------
HOME["testimonials"] = {
    "featured": {
        "quote": ("I can confidently say that she is one of the most talented and dedicated professionals I have ever had the privilege of working with.",
                  "Tôi có thể tự tin khẳng định rằng Tâm là một trong những người tài năng và tận tâm nhất mà tôi từng có vinh dự được làm việc cùng."),
        "more": [
            ("One of Tam's key strengths is her ability to learn quickly and adapt to new situations.",
             "Một trong những điểm mạnh nổi bật của Tâm là khả năng học nhanh và thích nghi với tình huống mới."),
            ("Her ability to build strong relationships with team members and stakeholders has been a critical factor in the success of our product development projects.",
             "Khả năng xây dựng mối quan hệ vững chắc với đội ngũ và các bên liên quan là yếu tố then chốt giúp các dự án phát triển sản phẩm của chúng tôi thành công."),
        ],
        "name": "Nguyễn Quý Tiến",
        "role": ("Co-founder &amp; COO, Edmicro · my manager for 7 years", "Đồng sáng lập &amp; COO, Edmicro · quản lý trực tiếp của tôi trong 7 năm"),
        "letter": "assets/img/letter-nguyen-quy-tien.jpg",
    },
    "others": [
        {"group": ("Manager", "Quản lý"), "name": "Trương Viết Tuấn", "role": ("Product Director, Financial Division, MoMo", "Product Director, Khối Tài chính, MoMo"),
         "quote": TODO("[Quote from Tuấn: 1–2 sentences]", "[Trích dẫn từ anh Tuấn: 1–2 câu]")},
        {"group": ("Manager", "Quản lý"), "name": "Trần Thị Thu Hà", "role": ("Head of Donation, MoMo", "Head of Donation, MoMo"),
         "quote": TODO("[Quote from Hà: 1–2 sentences]", "[Trích dẫn từ chị Hà: 1–2 câu]")},
        {"group": ("Peer", "Đồng nghiệp"), "name": TODO("[Name]", "[Tên]")[0], "role": TODO("[Role, company]", "[Vai trò, công ty]"),
         "quote": TODO("[Quote from a peer]", "[Trích dẫn từ đồng nghiệp]")},
        {"group": ("Team member", "Thành viên trong đội"), "name": "Vũ Duy Tùng", "role": ("Senior Product Executive, MoMo", "Senior Product Executive, MoMo"),
         "quote": ("Tâm is a leader I truly admire: she listens, respects every person and always makes room for everyone to share ideas and show their strengths. Tâm sets a clear direction, steps up to carry the load when the team hits trouble, and always recognises each member's effort. Working under Tâm's lead, I not only do my job well but also feel myself growing every day.",
                   "Tâm là một leader khiến anh nể phục: em biết lắng nghe, tôn trọng từng người và luôn tạo không gian để mọi người thoải mái đóng góp ý kiến và thể hiện thế mạnh. Tâm đưa ra định hướng rõ ràng, sẵn sàng đứng ra gánh vác khi team gặp khó khăn, và luôn ghi nhận công sức của từng thành viên. Làm việc dưới sự dẫn dắt của Tâm, anh không chỉ hoàn thành tốt công việc mà còn thấy mình trưởng thành hơn mỗi ngày.")},
        {"group": ("Team member", "Thành viên trong đội"), "name": "Nguyễn Vũ Thùy Linh", "role": ("Ex-Product Manager, Edmicro", "Cựu Product Manager, Edmicro"),
         "quote": ("I had the pleasure of working under Ms. Tâm's management at Edmicro. She is a passionate Product Leader who is deeply committed to building products that address users' needs and deliver meaningful value. Beyond her strong product mindset, she has a genuine passion for teaching, mentoring, and sharing knowledge with her team. I truly appreciate her thoughtful guidance, dedication, and the valuable lessons I gained from working with her.",
                   "Tôi rất vui khi được làm việc dưới sự quản lý của chị Tâm tại Edmicro. Chị là một Product Leader đầy nhiệt huyết, luôn tận tâm xây dựng những sản phẩm giải quyết đúng nhu cầu người dùng và mang lại giá trị thật sự. Không chỉ có tư duy sản phẩm vững vàng, chị còn thực sự đam mê giảng dạy, mentor và chia sẻ kiến thức với đội ngũ. Tôi trân trọng sự hướng dẫn chu đáo, tận tâm của chị và những bài học quý giá có được khi làm việc cùng chị.")},
    ],
}

# ---------------- Activity detail pages (Read more from the Activities section) ----------------
_MFS = ("MoMo Financial Services", "Khối Dịch vụ Tài chính MoMo")
_EDM = ("Edmicro", "Edmicro")
def _g(folder, n):
    return [f"assets/img/activities/{folder}/{i}.jpg" for i in range(1, n + 1)]

ACTIVITY_PAGES = [
    {"slug": "hackathon-2025", "card_img": "assets/img/activities/hackathon-2025.jpg",
     "tag": ("Activity · MoMo · Oct 2025", "Hoạt động · MoMo · 10/2025"),
     "title": ("FS BizUp Hackathon 2025", "FS BizUp Hackathon 2025"),
     "summary": ("A hackathon for nearly 40 people at MoMo Financial Services.", "Hackathon cho gần 40 thành viên khối Dịch vụ Tài chính MoMo."),
     "lead": ("A playground where people across MoMo Financial Services could experience new ideas and innovate financial products together.",
              "Sân chơi để các thành viên khối Dịch vụ Tài chính MoMo cùng trải nghiệm ý tưởng mới và đổi mới sản phẩm tài chính."),
     "facts": [(("Role", "Vai trò"), ("Lead organizer", "Trưởng ban tổ chức")), (("Team", "Đội ngũ"), ("5 organizers", "5 người tổ chức")), (("Participants", "Người tham gia"), ("Nearly 40", "Gần 40"))],
     "cover": "assets/img/activities/hackathon-cover.jpg",
     "sections": [
         {"h": ("What I did", "Tôi đã làm gì"),
          "p": [("I led a team of 5 members to organize the whole hackathon, from the idea and format to the day itself, for nearly 40 participants from MoMo Financial Services.",
                 "Tôi dẫn dắt đội 5 người tổ chức toàn bộ hackathon, từ ý tưởng, thể lệ đến ngày diễn ra, cho gần 40 thành viên khối Dịch vụ Tài chính MoMo.")]},
         {"h": ("The format", "Cách tổ chức"),
          "ul": [("A playground to experience new ideas and develop financial products", "Sân chơi để trải nghiệm ý tưởng mới và phát triển sản phẩm tài chính"),
                 ("AI and data built into the challenge", "Kết hợp AI và dữ liệu vào thử thách"),
                 ("A panel of judges to boost the energy of every team", "Ban giám khảo tiếp thêm năng lượng cho các đội")]},
         {"h": ("What it brought", "Kết quả"),
          "ul": [("Stronger connection and bonding in the team", "Đội ngũ kết nối và gắn kết hơn"),
                 ("More cross-team collaboration", "Tăng phối hợp liên nhóm"),
                 ("People learned by working on real projects", "Mọi người học hỏi từ chính các dự án thực tế")]},
     ],
     "gallery": []},
    {"slug": "year-end-party-2025", "card_img": "assets/img/activities/yep-2025.jpg",
     "tag": ("Activity · MoMo · Dec 2024", "Hoạt động · MoMo · 12/2024"),
     "title": ("Product team Year-End Party 2024", "YEP team Product Dịch vụ Tài chính 2024"),
     "summary": ("A warm, low-cost year-end party for the Financial Services product team.", "Buổi YEP ấm cúng, chi phí ít cho team Product Dịch vụ Tài chính."),
     "lead": ("Everyone posts glamorous year-end parties, but our Financial Services product team did it differently. Our director wanted it warm and personal, with something for everyone to take home.",
              "Nhà nhà người người đăng hình YEP sang chảnh, nhưng ở team Product Financial Services của MoMo thì khác lắm. Sếp muốn buổi YEP phải thật ấm cúng, thân tình, và mỗi người đều mang về được điều gì đó."),
     "facts": [(("Role", "Vai trò"), ("Lead organizer", "Trưởng ban tổ chức")), (("Team", "Đội"), ("Product, Financial Services", "Product, Dịch vụ Tài chính")), (("Budget", "Chi phí"), ("Very low", "Rất ít"))],
     "cover": "assets/img/activities/yep-cover.jpg",
     "sections": [
         {"h": ("The program", "Chương trình"),
          "ul": [("<b>The space:</b> away from the office, in a cozy, chill place where people open up easily.", "<b>Không gian:</b> rời xa văn phòng, ở một nơi “chill chill”, ấm cúng để mọi người dễ chia sẻ."),
                 ("<b>Warm-up game</b> about each member, the biggest hit of the night: many surprising and funny facts came out for the first time.", "<b>Game warm-up</b> về đặc điểm từng thành viên, phần thành công nhất: bao điều bất ngờ và “bậy bựa” giờ mới được khai phá."),
                 ("<b>Lessons tree:</b> we wrote down the most valuable lessons of the year and shared them with each other.", "<b>Cây bài học:</b> ghi lại những bài học quý báu trong năm và chia sẻ cùng nhau."),
                 ("<b>Debate:</b> everyone asked why a party needs brain work, yet it became a favourite. Two hot product topics: Discovery vs Delivery, and how to lead a product team.", "<b>Debate:</b> ai cũng than đi YEP mà còn hack não, nhưng hóa ra lại là phần được yêu thích. Hai chủ đề gay cấn: Discovery vs Delivery, và phong cách lãnh đạo đội product."),
                 ("<b>Picture-word game</b> (Đuổi hình bắt chữ) just for fun.", "<b>Game Đuổi hình bắt chữ</b> vui vẻ."),
                 ("<b>Heartfelt letters:</b> each person had a paper bag, everyone wrote letters into it, and the owner took it home to read, often in tears.", "<b>Những lá thư tâm tình:</b> mỗi người một túi giấy, mọi người viết thư bỏ vào, chủ túi mang về đọc trong nước mắt."),
                 ("<b>Dinner and lucky money</b> envelopes prepared by the team, with movie tickets from MoMo's Cinema team as prizes.", "<b>Bữa tối thân mật và lì xì</b> ngẫu nhiên do anh em tự chuẩn bị, phần thưởng là vé xem phim từ team Cinema của MoMo.")]},
         {"h": ("What it brought", "Kết quả"),
          "p": [("A very small budget, yet just as memorable as any fancy party, and everyone left with something personal.",
                 "Chi phí rất ít nhưng độ ấn tượng không hề thua những buổi tiệc sang chảnh, và ai cũng mang về một điều riêng.")]},
     ],
     "gallery": []},
    {"slug": "hackathon-2024", "card_img": "assets/img/activities/hackathon-2024.jpg",
     "tag": ("Activity · MoMo · Dec 2024", "Hoạt động · MoMo · 12/2024"),
     "title": ("Financial Product Hackathon 2024", "Hackathon Financial Product 2024"),
     "summary": ("A hackathon to find AI solutions that boost productivity.", "Hackathon tìm giải pháp AI giúp tăng năng suất."),
     "lead": ("A hackathon for the Financial Services product team to develop ideas, connect people and find AI solutions that boost our productivity in daily work.",
              "Hackathon cho team Product Dịch vụ Tài chính để phát triển ý tưởng, kết nối mọi người và tìm giải pháp AI tăng năng suất trong công việc hằng ngày."),
     "facts": [(("Role", "Vai trò"), ("Lead organizer", "Trưởng ban tổ chức")), (("Focus", "Trọng tâm"), ("AI for productivity", "AI tăng năng suất"))],
     "cover": "assets/img/activities/hackathon-2024-cover.jpg",
     "sections": [
         {"h": ("What I did", "Tôi đã làm gì"),
          "p": [("I led the organization of the hackathon and set it up as a playground where people could express themselves, learn how to use AI and apply it to their own work.",
                 "Tôi dẫn dắt việc tổ chức hackathon, xây dựng một sân chơi nơi mọi người được thể hiện bản thân, học cách dùng AI và áp dụng AI vào công việc của mình.")]},
         {"h": ("What it brought", "Kết quả"),
          "ul": [("New ideas and AI solutions applied to daily work", "Ý tưởng mới và giải pháp AI áp dụng vào công việc hằng ngày"),
                 ("Everyone learned hands-on how to use AI", "Mọi người học dùng AI qua thực hành"),
                 ("Stronger connections and team bonding", "Kết nối và gắn kết đội ngũ hơn")]},
     ],
     "gallery": []},
    {"slug": "peer-learning", "card_img": "assets/img/activities/peer-learning.jpg",
     "tag": ("Activity · Edmicro", "Hoạt động · Edmicro"),
     "title": ("Peer-to-peer learning", "Lớp học chia sẻ nội bộ"),
     "summary": ("A self-running class by and for Edmicro staff.", "Lớp học tự vận hành của nhân viên Edmicro."),
     "lead": ("A self-running class by and for Edmicro staff, where colleagues teach each other.", "Lớp học tự vận hành, nơi đồng nghiệp Edmicro dạy nhau."),
     "facts": [(("Company", "Công ty"), ("Edmicro", "Edmicro"))],
     "cover": "assets/img/activities/peer-learning.jpg",
     "sections": [{"h": ("About", "Giới thiệu"),
                   "p": [("Anyone could teach what they know best, from Excel, APIs and code flow to painting, blockchain and make-up. It helped people learn across teams and get to know each other beyond their daily work.",
                          "Ai cũng có thể dạy điều mình giỏi nhất, từ Excel, API, code flow đến vẽ tranh, blockchain và trang điểm. Lớp học giúp mọi người học hỏi liên nhóm và hiểu nhau hơn ngoài công việc.")]}],
     "gallery": ["assets/img/activities/painting.jpg"], "gallery_title": ("Photos", "Hình ảnh")},
    {"slug": "badminton-club", "card_img": "assets/img/activities/badminton.jpg",
     "tag": ("Activity · Edmicro · 2018–2023", "Hoạt động · Edmicro · 2018–2023"),
     "title": ("Edmicro Badminton Club &amp; sports events", "CLB Cầu lông &amp; sự kiện thể thao Edmicro"),
     "summary": ("Founded the company badminton club and planned sports days.", "Sáng lập CLB cầu lông và tổ chức ngày hội thể thao."),
     "lead": ("I founded and led the company badminton club (2021–2023) and planned company events and sports days (2018–2022) to bring teams closer.",
              "Tôi sáng lập và dẫn dắt CLB cầu lông công ty (2021–2023), tổ chức sự kiện và ngày hội thể thao (2018–2022) để gắn kết các đội."),
     "facts": [(("Role", "Vai trò"), ("Founder &amp; organizer", "Sáng lập &amp; tổ chức"))],
     "cover": "assets/img/activities/badminton.jpg",
     "sections": [],
     "gallery": ["assets/img/activities/sports-day.jpg", "assets/img/activities/team-game.jpg", "assets/img/activities/tug-of-war.jpg"], "gallery_title": ("Photos", "Hình ảnh")},
    {"slug": "union-board", "card_img": "assets/img/activities/union-merit.jpg",
     "tag": ("Activity · Edmicro", "Hoạt động · Edmicro"),
     "title": ("Union Executive Board, Edmicro", "Ban Chấp hành Công đoàn Edmicro"),
     "summary": ("2 years on the labour union's executive board.", "2 năm trong Ban Chấp hành Công đoàn."),
     "lead": ("I served 2 years on the labour union's executive board as its accountant, putting my auditing degree to use, and received certificates of merit.",
              "2 năm trong Ban Chấp hành Công đoàn với vai trò kế toán, phát huy chuyên ngành kiểm toán, và được tặng Giấy khen."),
     "facts": [(("Role", "Vai trò"), ("Accountant, executive board", "Kế toán, Ban Chấp hành"))],
     "cover": "assets/img/activities/union-merit.jpg",
     "sections": [],
     "gallery": []},
    {"slug": "creative-corner", "card_img": "assets/img/activities/career-books.jpg",
     "tag": ("Activity · Edmicro", "Hoạt động · Edmicro"),
     "title": ("Creative corner", "Góc sáng tạo"),
     "summary": ("Scripts, books and cameos.", "Kịch bản, sách và vai khách mời."),
     "lead": ("I wrote scripts for sex-education videos, a TVC and career-guidance books, and even made cameos in TikTok videos.",
              "Tôi viết kịch bản video giáo dục giới tính, TVC và sách hướng nghiệp, thậm chí xuất hiện trong các video TikTok."),
     "facts": [(("Company", "Công ty"), ("Edmicro", "Edmicro"))],
     "cover": "assets/img/activities/career-books.jpg",
     "sections": [], "gallery": []},
]
_ACT_BY_IMG = {a["card_img"]: a["slug"] for a in ACTIVITY_PAGES}
for _a in ACTIVITY_PAGES:
    _a["gallery_title"] = ("Photos", "Hình ảnh")
    _a["gallery_style"] = "photos"
HOME["activities"] = [(img, a, b, _ACT_BY_IMG.get(img)) for img, a, b, *_ in HOME["activities"]]

# Short card texts for the Activities grid (Tâm: keep them about half as long)
_SHORT = {
    "hackathon-2025": ("Led 5 organizers to run a hackathon for ~40 people, with AI, data and judges.",
                       "Dẫn dắt đội 5 người tổ chức hackathon cho ~40 người, kết hợp AI, dữ liệu và giám khảo."),
    "year-end-party-2025": ("A low-cost, warm year-end party with games, a debate and heartfelt letters.",
                            "YEP chi phí ít mà ấm cúng: game, debate và những lá thư tâm tình."),
    "hackathon-2024": ("A playground to find AI solutions that boost our daily productivity.",
                       "Sân chơi tìm giải pháp AI giúp tăng năng suất công việc hằng ngày."),
    "peer-learning": ("A self-running class where colleagues teach each other, from Excel to painting.",
                      "Lớp học tự vận hành, đồng nghiệp dạy nhau từ Excel đến vẽ tranh."),
    "badminton-club": ("Founded the company badminton club and planned sports days to bring teams closer.",
                       "Sáng lập CLB cầu lông và tổ chức ngày hội thể thao để gắn kết các đội."),
    "union-board": ("2 years as the labour union's accountant, with certificates of merit.",
                    "2 năm làm kế toán Ban Chấp hành Công đoàn, được tặng Giấy khen."),
    "creative-corner": ("Scripts for education videos, a TVC and career books, plus TikTok cameos.",
                        "Viết kịch bản video giáo dục, TVC, sách hướng nghiệp và đóng TikTok."),
}
HOME["activities"] = [(img, a, _SHORT.get(slug, b), slug) for img, a, b, slug in HOME["activities"]]
HOME["testimonials"]["others"][4:4] = [
    {"group": ("Team member", "Thành viên trong đội"), "name": "Đỗ Quỳnh Mai", "role": ("Ex-Product Manager, Edmicro", "Cựu Product Manager, Edmicro"),
     "quote": ("Working with Tam was a great experience. She is progressive, creative, responsible, and truly dares to think big and take action. What I admire most is her genuine curiosity: she always digs deep into problems and is never afraid to learn new things. She consistently brings creative solutions to every challenge, not only within her core expertise in product development, but also across other areas (such as personal growth, networking tips, and more). Beyond driving the work itself, she genuinely invests in developing people, proactively seeking out new approaches and leveraging her network to organize training classes for the team and capability-building workshops for the company. I'm grateful to have worked with her and would gladly recommend her to any team.",
               "Làm việc cùng chị Tâm là một trải nghiệm tuyệt vời. Chị cầu tiến, sáng tạo, có trách nhiệm, và thực sự dám nghĩ lớn, dám hành động. Điều tôi ngưỡng mộ nhất là sự tò mò thật sự của chị: chị luôn đào sâu vấn đề và không bao giờ ngại học điều mới. Chị luôn mang đến giải pháp sáng tạo cho mọi thử thách, không chỉ trong chuyên môn phát triển sản phẩm mà cả ở những lĩnh vực khác (như phát triển bản thân, kinh nghiệm networking...). Không chỉ thúc đẩy công việc, chị còn thật lòng đầu tư phát triển con người: chủ động tìm cách mới và tận dụng mạng lưới quan hệ để tổ chức các lớp đào tạo cho đội và workshop nâng cao năng lực cho công ty. Tôi biết ơn vì đã được làm việc cùng chị và sẵn lòng giới thiệu chị cho bất kỳ đội ngũ nào.")},
    {"group": ("Team member", "Thành viên trong đội"), "name": "Phạm Như Uyên Nhi", "role": ("Product Executive, MoMo", "Product Executive, MoMo"),
     "quote": ("Having reported directly to chị Tâm, I have found working with her to be a valuable experience. She is a manager who genuinely supports her teammates and empowers them to take ownership of their work. She is also one of the most hardworking and dedicated professionals I have ever worked with, consistently leading by example. She gives me the autonomy to explore solutions, take on new challenges, and grow professionally, while always being available to provide guidance when needed. Her leadership has helped me become more confident, independent, and proactive in approaching challenges.",
               "Được báo cáo trực tiếp cho chị Tâm là một trải nghiệm đáng giá với em. Chị là người quản lý thật sự hỗ trợ đồng đội và trao quyền để mọi người làm chủ công việc của mình. Chị cũng là một trong những người chăm chỉ và tận tâm nhất em từng làm việc cùng, luôn làm gương cho cả đội. Chị cho em sự tự chủ để tìm giải pháp, nhận thử thách mới và phát triển chuyên môn, đồng thời luôn sẵn sàng hướng dẫn khi cần. Sự dẫn dắt của chị giúp em tự tin, độc lập và chủ động hơn khi đối mặt với thử thách.")},
]
# Show filled-in testimonials before the ones still waiting for a quote
HOME["testimonials"]["others"].sort(key=lambda o: isinstance(o["quote"], tuple) and "todo" in o["quote"][0])

# Tâm (2026-12-21): English only for now. Vietnamese texts stay here; set to False to bring back the language switch.
SITE["english_only"] = True
# Tâm (2026-12-21): hide testimonial slots that still have no quote.
HOME["testimonials"]["others"] = [o for o in HOME["testimonials"]["others"] if not (isinstance(o["quote"], tuple) and "todo" in o["quote"][0])]

# Testimonials: short key line (verbatim excerpt) + theme, full quote behind "Read full quote" (2026-12-21 review)
_TKEY = {
    "Phạm Như Uyên Nhi": (("Empowers the team", "Trao quyền cho đội ngũ"),
        ("She is a manager who genuinely supports her teammates and empowers them to take ownership of their work.",
         "Chị là người quản lý thật sự hỗ trợ đồng đội và trao quyền để mọi người làm chủ công việc của mình.")),
    "Vũ Duy Tùng": (("Clear direction", "Định hướng rõ ràng"),
        ("Tâm sets a clear direction, steps up to carry the load when the team hits trouble, and always recognises each member's effort.",
         "Tâm đưa ra định hướng rõ ràng, sẵn sàng đứng ra gánh vác khi team gặp khó khăn, và luôn ghi nhận công sức của từng thành viên.")),
    "Nguyễn Vũ Thùy Linh": (("User value first", "Giá trị cho người dùng"),
        ("She is a passionate Product Leader who is deeply committed to building products that address users' needs and deliver meaningful value.",
         "Chị là một Product Leader đầy nhiệt huyết, luôn tận tâm xây dựng những sản phẩm giải quyết đúng nhu cầu người dùng và mang lại giá trị thật sự.")),
    "Đỗ Quỳnh Mai": (("Thinks big, grows people", "Dám nghĩ lớn, phát triển con người"),
        ("She is progressive, creative, responsible, and truly dares to think big and take action.",
         "Chị cầu tiến, sáng tạo, có trách nhiệm, và thực sự dám nghĩ lớn, dám hành động.")),
}
_TORDER = ["Phạm Như Uyên Nhi", "Vũ Duy Tùng", "Nguyễn Vũ Thùy Linh", "Đỗ Quỳnh Mai"]
HOME["testimonials"]["others"].sort(key=lambda o: _TORDER.index(o["name"]) if o["name"] in _TORDER else 99)
for _o in HOME["testimonials"]["others"]:
    if _o["name"] in _TKEY:
        _o["theme"], _o["key"] = _TKEY[_o["name"]]

# "How I lead & work": merged Leadership + How I work, short wording (Tâm, 2026-12-21)
HOME["leadership"] = {
    "eyebrow": ("How I lead &amp; work", "Cách tôi dẫn dắt &amp; làm việc"),
    "title": ("From user problems to products that grow", "Từ vấn đề của người dùng đến những sản phẩm tăng trưởng"),
    "intro": ("Four things I bring to every team.", "Bốn điều tôi mang đến mọi đội ngũ."),
    "pillars": [
        ("search", ("Users", "Người dùng"), ("Start from the real problem", "Bắt đầu từ vấn đề thật"), [
            ("UX research, interviews, usability tests", "Nghiên cứu UX, phỏng vấn, kiểm thử"),
            ("Simple flows, tested before launch", "Luồng đơn giản, kiểm thử trước khi ra mắt"),
        ]),
        ("compass", ("Strategy", "Chiến lược"), ("Direction tied to business goals", "Định hướng gắn với mục tiêu kinh doanh"), [
            ("Roadmaps aligned with leaders and partners", "Roadmap thống nhất với lãnh đạo và đối tác"),
            ("Edmicro IELTS built from 0 to 1", "Xây Edmicro IELTS từ 0 đến 1"),
        ]),
        ("people", ("People", "Con người"), ("Teams that take ownership", "Đội ngũ dám làm chủ"), [
            ("Built a product team from scratch; led 3–15", "Xây đội sản phẩm từ 0; dẫn dắt 3–15 người"),
            ("Onboarding time cut by ~50%", "Giảm ~50% thời gian onboard"),
        ]),
        ("spark", ("Ways of working", "Cách làm việc"), ("Data-driven and AI-first", "Dựa trên dữ liệu, ưu tiên AI"), [
            ("A/B tests with winners lifting metrics &gt;20%", "A/B test, phương án thắng tăng chỉ số &gt;20%"),
            ("Clear docs, processes and shared AI skills", "Tài liệu, quy trình rõ ràng và AI skill dùng chung"),
        ]),
    ],
}

# Skills & recognition, shortened (Tâm, 2026-12-21): skill tags instead of cards, recent awards only
HOME["leadership"]["intro"] = ("The principles behind every product and team I lead.", "Những nguyên tắc đằng sau mọi sản phẩm và đội ngũ tôi dẫn dắt.")
HOME["skill_tags"] = [
    ("Product strategy", "Chiến lược sản phẩm"), ("Roadmapping", "Xây dựng roadmap"), ("Team leadership", "Lãnh đạo đội ngũ"),
    ("Coaching", "Kèm cặp"), ("Stakeholder alignment", "Thống nhất các bên liên quan"), ("UX research", "Nghiên cứu UX"),
    ("A/B testing", "A/B testing"), ("Product analytics", "Phân tích sản phẩm"), ("AI-powered workflows", "Quy trình làm việc với AI"),
    ("English: TOEIC 940/990", "Tiếng Anh: TOEIC 940/990"),
]
HOME["certs"] = ("Product-Led Growth · Google UX Design · Google Data Analytics · Strategic Management &amp; Innovation",
                 "Product-Led Growth · Google UX Design · Google Data Analytics · Quản trị chiến lược &amp; Đổi mới")
HOME["awards"] = [a for a in HOME["awards"] if a[0] in ("2023 – 2026", "2018 – 2023", "2017", "2016")]
# Tâm asked to add these back (2026-12-21 08:22)
_extra = [
    ("2020", ("Huayu Enrichment Scholarship from the Republic of China (Taiwan)", "Học bổng Huayu Enrichment của Đài Loan")),
    ("2015", ("Third prize, \"Talented Young Scientists\", National Economics University", "Giải Ba \"Nhà khoa học trẻ tài năng\", Đại học Kinh tế Quốc dân")),
    ("2015", ("Excellent Student, School of Accounting &amp; Auditing, National Economics University", "Sinh viên xuất sắc, Viện Kế toán – Kiểm toán, ĐH Kinh tế Quốc dân")),
    ("2015", ("\"I have a dream\" scholarship, Ms. Hoa TOEIC Center", "Học bổng \"I have a dream\", Ms. Hoa TOEIC")),
]
HOME["awards"] = HOME["awards"][:2] + [_extra[0]] + HOME["awards"][2:] + _extra[1:]

# FinStart text shortened (Tâm comment "shorten", 2026-12-21)
HOME["finstart"]["text"] = (
    "I founded <b>FinStart</b> (finstart.vn) and led a team of authors to write <i>Fintech Vietnam 101</i>, a free ebook that helps people get started in fintech: easy to read, close to the Vietnamese market and truly useful.",
    "Tôi sáng lập <b>FinStart</b> (finstart.vn) và dẫn dắt nhóm tác giả viết ebook miễn phí <i>Fintech Vietnam 101</i>, giúp mọi người bước vào ngành fintech: dễ hiểu, sát thị trường Việt Nam và thật sự hữu ích.")
HOME["finstart"]["role"] = (
    "The idea came from my teams: developers, product, marketing and CS people who wanted to see the whole fintech picture behind their daily work.",
    "Ý tưởng đến từ chính đội ngũ của tôi: dev, product, marketing và CS đều muốn hiểu bức tranh fintech đằng sau công việc hằng ngày.")

# Trust Score gallery title aligned with other MoMo pages (review fix 11)
for _p in PROJECTS:
    if _p["slug"] == "momo-trust-score":
        _p["gallery_title"] = ("App screenshots", "Ảnh chụp ứng dụng")

# Featured review from Trần Thị Thu Hà, shown before Tiến's (Tâm, 2026-12-22)
HOME["testimonials"]["featured_ha"] = {
    "quote": ("I see clear potential in Tam to take on more senior leadership roles.",
              "Tôi thấy rõ tiềm năng của Tâm để đảm nhận những vai trò lãnh đạo cấp cao hơn."),
    "more": [
        ("Tam was someone I could confidently rely on to take initiative, deliver results, and see responsibilities through to completion.",
         "Tâm là người tôi hoàn toàn có thể tin tưởng để chủ động, mang lại kết quả và theo đuổi trách nhiệm đến cùng."),
        ("This dedication to both results and people makes Tam a trusted colleague and a dependable leader.",
         "Sự tận tâm với cả kết quả lẫn con người khiến Tâm trở thành một đồng nghiệp đáng tin cậy và một người lãnh đạo vững vàng."),
    ],
    "full": [
        ("During the time I managed Tam, I valued the combination of a strong sense of ownership, thoughtful problem-solving, and genuine care for the team. Tam was someone I could confidently rely on to take initiative, deliver results, and see responsibilities through to completion.", ""),
        ("One of Tam’s strengths is a thorough approach to problem-solving: asking the right questions, clearly defining the issue, identifying root causes, and proposing solutions that address them effectively. A commitment to continuous learning, natural curiosity, and the ability to connect ideas enable Tam to offer creative, well-founded suggestions that improve how work gets done.", ""),
        ("As a team leader, Tam demonstrates qualities I value in a manager: listening attentively, caring about colleagues, and readily offering support. Tam takes time to understand each team member’s needs, aspirations, and perspectives, while actively building a collaborative and supportive team. This dedication to both results and people makes Tam a trusted colleague and a dependable leader.", ""),
        ("I see clear potential in Tam to take on more senior leadership roles. With strong problem-solving skills, a commitment to growth, and the ability to bring people together, I am confident Tam can lead larger teams and make increasingly valuable contributions to an organization.", ""),
    ],
    "name": "Trần Thị Thu Hà",
    "role": ("Ex-Senior Product Manager, Financial Services Division, MoMo · my manager", "Cựu Senior Product Manager, Khối Dịch vụ Tài chính, MoMo · quản lý của tôi"),
    "now": ("Now: Head of Donation, MoMo", "Hiện tại: Head of Donation, MoMo"),
}

# ---------------- MoMo edition ----------------
import momo  # noqa: E402
momo.apply(SITE, HOME, PROJECTS, ACTIVITY_PAGES)
