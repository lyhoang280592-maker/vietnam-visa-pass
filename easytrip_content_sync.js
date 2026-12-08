/* ============================================================
   EASY TRIP & VISA — LIVE 4-MARKET CONTENT & PRICING SYNC v1.0
   Đồng bộ 100% bảng giá, dịch vụ Expat, pháp lý MST 4202051389,
   3 điểm đón GPS và 4 video thực tế từ easytripvisa.com
   (/english, /russian, /korean, /arabic) sang vietnamvisapass.com.
   ============================================================ */
(function () {
  "use strict";

  const PRICING_4M = {
    en: {
      boy_45d: 1400000, boy_45d_ret: 1300000, boy_90d: 4000000,
      mocbai_45d: 1400000, mocbai_90d_cam: 5000000, mocbai_multi_cam: 6000000,
      dn_45d: 950000, dn_90d: 3800000, dn_90d_early: 3550000,
      hn_limo: 1200000, hn_90d: 3400000,
      ev_1h: 4600000, ev_2h: 3400000, ev_4h: 2600000, ev_1d: 2200000, ev_2d: 2150000, ev_3_5d: 1810000, ev_kids: 1480000, multi: 1000000,
      ft_sgn_han: 1200000, ft_vip: 1855000, ft_laos: 300000,
      bike_1d: 340000, bike_7d: 1820000, bike_14d: 2940000, bike_1m: 4100000,
      tgUrl: "https://t.me/visaEASYTRIP", tgHandle: "@visaEASYTRIP"
    },
    ru: {
      boy_45d: 1400000, boy_45d_ret: 1300000, boy_90d: 3400000,
      mocbai_45d: 1400000, mocbai_90d_cam: 4400000, mocbai_multi_cam: 5400000,
      dn_45d: 950000, dn_90d: 3800000, dn_90d_early: 3550000,
      hn_limo: 1200000, hn_90d: 3000000,
      ev_1h: 4600000, ev_2h: 3400000, ev_4h: 2000000, ev_1d: 1810000, ev_2d: 1760000, ev_3_5d: 1610000, ev_kids: 1480000, multi: 1000000,
      ft_sgn_han: 1200000, ft_vip: 1855000, ft_laos: 300000,
      bike_1d: 340000, bike_7d: 1820000, bike_14d: 2940000, bike_1m: 4100000,
      tgUrl: "https://t.me/easytripvisa_co_ltd", tgHandle: "@easytripvisa_co_ltd"
    },
    kr: {
      boy_45d: 1400000, boy_45d_ret: 1300000, boy_90d: 4000000,
      mocbai_45d: 1400000, mocbai_90d_cam: 5000000, mocbai_multi_cam: 6000000,
      dn_45d: 950000, dn_90d: 3800000, dn_90d_early: 3550000,
      hn_limo: 1200000, hn_90d: 3400000,
      ev_1h: 4600000, ev_2h: 3400000, ev_4h: 2600000, ev_1d: 2200000, ev_2d: 2150000, ev_3_5d: 1810000, ev_kids: 1480000, multi: 1000000,
      ft_sgn_han: 1200000, ft_vip: 1855000, ft_laos: 300000,
      bike_1d: 340000, bike_7d: 1820000, bike_14d: 2940000, bike_1m: 4100000,
      tgUrl: "https://t.me/visaEASYTRIP", tgHandle: "@visaEASYTRIP"
    },
    ar: {
      boy_45d: 1400000, boy_45d_ret: 1300000, boy_90d: 5500000,
      mocbai_45d: 1400000, mocbai_90d_cam: 6500000, mocbai_multi_cam: 7500000,
      dn_45d: 950000, dn_90d: 5300000, dn_90d_early: 4950000,
      hn_limo: 1200000, hn_90d: 4510000,
      ev_1h: 6100000, ev_2h: 4900000, ev_4h: 4100000, ev_1d: 3700000, ev_2d: 3650000, ev_3_5d: 3310000, ev_kids: 2980000, multi: 1000000,
      ft_sgn_han: 1200000, ft_vip: 1855000, ft_laos: 300000,
      bike_1d: 340000, bike_7d: 1820000, bike_14d: 2940000, bike_1m: 4100000,
      tgUrl: "https://t.me/visaEASYTRIP", tgHandle: "@visaEASYTRIP"
    },
    vi: {
      boy_45d: 1400000, boy_45d_ret: 1300000, boy_90d: 3400000,
      mocbai_45d: 1400000, mocbai_90d_cam: 5000000, mocbai_multi_cam: 6000000,
      dn_45d: 950000, dn_90d: 3800000, dn_90d_early: 3550000,
      hn_limo: 1200000, hn_90d: 3400000,
      ev_1h: 4600000, ev_2h: 3400000, ev_4h: 2600000, ev_1d: 2200000, ev_2d: 2150000, ev_3_5d: 1810000, ev_kids: 1480000, multi: 1000000,
      ft_sgn_han: 1200000, ft_vip: 1855000, ft_laos: 300000,
      bike_1d: 340000, bike_7d: 1820000, bike_14d: 2940000, bike_1m: 4100000,
      tgUrl: "https://t.me/easytripvisa_co_ltd", tgHandle: "@easytripvisa_co_ltd"
    }
  };

  const COPY = {
    en: {
      expatBadge: "🌐 FULL EXPAT ECOSYSTEM · EASY TRIP & VISA CO., LTD",
      expatTitle: "Beyond Visa Run: Complete Expat & Family Support",
      expatDesc: "Licensed company (Tax ID: 4202051389 · Operating since 2015). Full legal documentation, flights, motorbike rentals, and family childcare privileges.",
      cards: [
        { ic: "🛠️", t: "E-Visa Error Correction", d: "Fast correction of wrong passport number, typo in name, or entry port on existing Vietnam E-Visa so you board and clear immigration smoothly." },
        { ic: "🏛️", t: "5-Year Visa Exemption", d: "5-year visa-free permit for foreigners with Vietnamese spouse or family (including cases with a common child without official marriage)." },
        { ic: "📜", t: "Criminal Record (Police Check)", d: "Official Vietnamese Certificate of No Criminal Record for all nationalities — required for Work Permits, TRC, or immigration." },
        { ic: "✈️", t: "Flight Tickets & Airport Taxi", d: "Affordable domestic & Southeast Asia flight tickets plus fixed-price Cam Ranh Airport Taxi (340.000 ₫) with name-board pickup." },
        { ic: "🛵", t: "Nha Trang Motorbike Rental", d: "1 day: 340.000 ₫ · 7 days: 1.820.000 ₫ · 14 days: 2.940.000 ₫ · 1 month: 4.100.000 ₫. Delivered directly to your hotel/apartment." },
        { ic: "👶", t: "Babysitter Vietnam (-25% Privilege)", d: "Sister company (Tax ID: 4202015912). 100% salaried in-house nannies in 7 cities. Babysitter clients enjoy 25% OFF Visa & Fast Track; kids < 9 ride Visa Run bus FREE!" }
      ],
      locBadge: "📍 VERIFIED LEGAL OFFICE, PICKUP POINTS & REAL TRIPS",
      locTitle: "Licensed Company · Real Fleet · Transparent Operations",
      locStory: "EASY TRIP & VISA CO., LTD (Tax ID: 4202051389) — Built by a dedicated team operating since 2015 to bring safety, legal transparency, and zero-scam reliability to expats across Vietnam."
    },
    ru: {
      expatBadge: "🌐 ПОЛНАЯ ЭКОСИСТЕМА ДЛЯ ЭКСПАТОВ · EASY TRIP & VISA CO., LTD",
      expatTitle: "Не только Визаран: Полная поддержка экспатов и семей",
      expatDesc: "Официальная компания (ИНН: 4202051389 · Опыт с 2015 года). Юридические документы, авиабилеты, аренда байков и привилегии для семей.",
      cards: [
        { ic: "🛠️", t: "Исправление ошибок в E-Visa", d: "Срочное исправление опечаток в имени, номере паспорта или КПП въезда для гарантированного прохождения границы." },
        { ic: "🏛️", t: "5-летний безвиз во Вьетнам", d: "Оформление 5-летнего освобождения от визы (включая случаи с общим ребёнком без официального брака)." },
        { ic: "📜", t: "Справка о несудимости", d: "Официальная справка для всех гражданств — для Work Permit, ВНЖ (TRC) и иммиграционных процедур." },
        { ic: "✈️", t: "Авиабилеты и Такси в аэропорт", d: "Выгодные билеты по Вьетнаму/ЮВА и фиксированное такси Аэропорт Камрань ⇄ Нячанг (340.000 ₫)." },
        { ic: "🛵", t: "Аренда байков в Нячанге", d: "1 день: 340.000 ₫ · 7 дней: 1.820.000 ₫ · 14 дней: 2.940.000 ₫ · 1 месяц: 4.100.000 ₫. Доставка к отелю." },
        { ic: "👶", t: "Babysitter Vietnam (Скидка -25%)", d: "Сестринская компания (ИНН: 4202015912). Штатные няни в 7 городах. Клиентам нянь скидка -25% на визы; дети до 9 лет едут на визаран БЕСПЛАТНО!" }
      ],
      locBadge: "📍 ОФИЦИАЛЬНЫЙ ОФИС, ТОЧКИ ПОСАДКИ И РЕАЛЬНЫЕ ВИДЕО",
      locTitle: "Легальная компания · Реальный автопарк · 100% Прозрачность",
      locStory: "EASY TRIP & VISA CO., LTD (ИНН: 4202051389) — Мы работаем с 2015 года, чтобы защитить экспатов от мошенников и обеспечить безопасный и быстрый визаран."
    },
    kr: {
      expatBadge: "🌐 교민 토탈 케어 생태계 · EASY TRIP & VISA CO., LTD",
      expatTitle: "비자런 그 이상: 베트남 체류 & 가족 토탈 지원",
      expatDesc: "정식 등록 법인 (사업자번호: 4202051389 · 2015년 설립). 비자 오류 수정, 5년 면제, 범죄경력증명서, 항공권, 오토바이 렌탈까지 원스톱 지원.",
      cards: [
        { ic: "🛠️", t: "E-비자 오류 긴급 수정", d: "여권번호·영문명·입국공항 오기입 시 입국 가능하도록 신속 수정 지원." },
        { ic: "🏛️", t: "베트남 5년 비자 면제", d: "베트남 배우자/가족 동반 장기 체류자를 위한 5년 비자 면제서 대행." },
        { ic: "📜", t: "범죄경력증명서 발급", d: "워크퍼밋(WP)·임시거주증(TRC) 신청용 베트남 범죄경력증명서 전 국적 대행." },
        { ic: "✈️", t: "항공권 & 공항 정찰제 택시", d: "베트남 국내선/동남아 특가 항공권 및 깜란 공항 픽업 택시(340.000 ₫)." },
        { ic: "🛵", t: "나트랑 오토바이 렌탈", d: "1일 340.000 ₫ · 7일 1.820.000 ₫ · 14일 2.940.000 ₫ · 1개월 4.100.000 ₫." },
        { ic: "👶", t: "Babysitter Vietnam (25% 할인)", d: "자매회사(4202015912) 정규직 보모 서비스 이용 시 비자·패스트트랙 25% 할인, 만 9세 미만 비자런 버스 무료!" }
      ],
      locBadge: "📍 정식 오피스, 탑승 위치 & 실제 비자런 영상",
      locTitle: "합법 정식 법인 · 전용 슬리핑 버스 · 투명한 운영",
      locStory: "EASY TRIP & VISA CO., LTD (사업자번호: 4202051389) — 2015년부터 축적된 노하우로 안전하고 정확한 비자 서비스를 제공합니다."
    },
    ar: {
      expatBadge: "🌐 منظومة خدمات متكاملة للمقيمين · EASY TRIP & VISA CO., LTD",
      expatTitle: "أكثر من مجرد فيزا ران: دعم شامل للمقيمين والعائلات",
      expatDesc: "شركة مرخصة رسمياً (الرقم الضريبي: 4202051389 · منذ 2015). تصحيح أخطاء التأشيرة، الإعفاء لمدة 5 سنوات، السجل الجنائي، وتأجير الدراجات.",
      cards: [
        { ic: "🛠️", t: "تصحيح أخطاء التأشيرة الإلكترونية", d: "تصحيح سريع لأخطاء رقم الجواز أو الاسم أو منفذ الدخول لضمان دخول سلس إلى فيتنام." },
        { ic: "🏛️", t: "إعفاء من التأشيرة لمدة 5 سنوات", d: "استخراج تصريح الإعفاء من التأشيرة لمدة 5 سنوات للعائلات والمقيمين." },
        { ic: "📜", t: "شهادة حسن السيرة والسلوك", d: "استخراج السجل الجنائي الفيتنامي لجميع الجنسيات لتصاريح العمل والإقامة (TRC)." },
        { ic: "✈️", t: "تذاكر الطيران وتاكسي المطار", d: "تذاكر طيران بأسعار مناسبة وتاكسي مطار كام رانه بسعر ثابت (340.000 ₫)." },
        { ic: "🛵", t: "تأجير الدراجات في نها ترانج", d: "يوم: 340.000 ₫ · أسبوع: 1.820.000 ₫ · أسبوعان: 2.940.000 ₫ · شهر: 4.100.000 ₫." },
        { ic: "👶", t: "Babysitter Vietnam (خصم 25%)", d: "شركتنا الشقيقة (4202015912) لرعاية الأطفال. خصم 25% على خدمات التأشيرة والمسار السريع، والأطفال أقل من 9 سنوات مجاناً في الحافلة!" }
      ],
      locBadge: "📍 المكتب الرسمي ونقاط الانطلاق وفيديوهات حقيقية",
      locTitle: "شركة مرخصة · أسطول حقيقي · شفافية 100%",
      locStory: "EASY TRIP & VISA CO., LTD (الرقم الضريبي: 4202051389) — خبرة منذ عام 2015 لخدمة المسافرين والمقيمين في فيتنام بأمان وسرعة."
    },
    vi: {
      expatBadge: "🌐 HỆ SINH THÁI HỖ TRỢ EXPAT TOÀN DIỆN · EASY TRIP & VISA CO., LTD",
      expatTitle: "Hơn cả Visa Run: Hỗ trợ Pháp lý, Di chuyển & Gia đình",
      expatDesc: "Doanh nghiệp hợp pháp (MST: 4202051389 · Hoạt động từ 2015). Xử lý trọn gói thủ tục cư trú, sửa lỗi E-Visa, vé máy bay, thuê xe máy và ưu đãi Babysitter Vietnam.",
      cards: [
        { ic: "🛠️", t: "Sửa lỗi E-Visa khẩn cấp", d: "Hỗ trợ sửa nhanh sai số hộ chiếu, sai tên hoặc sai cửa khẩu nhập cảnh để kịp chuyến bay." },
        { ic: "🏛️", t: "Miễn thị thực 5 năm", d: "Thủ tục miễn thị thực 5 năm cho người nước ngoài có gia đình Việt Nam (kể cả có con chung chưa đăng ký kết hôn)." },
        { ic: "📜", t: "Lý lịch tư pháp (Mọi quốc tịch)", d: "Làm Lý lịch tư pháp số 1 & số 2 phục vụ Giấy phép lao động (Work Permit) và Thẻ tạm trú (TRC)." },
        { ic: "✈️", t: "Vé máy bay & Taxi sân bay", d: "Đặt vé nội địa/Đông Nam Á giá tốt và Taxi sân bay Cam Ranh ⇄ Nha Trang giá cố định (340.000 ₫)." },
        { ic: "🛵", t: "Thuê xe máy Nha Trang", d: "1 ngày: 340.000 ₫ · 7 ngày: 1.820.000 ₫ · 14 ngày: 2.940.000 ₫ · 1 tháng: 4.100.000 ₫." },
        { ic: "👶", t: "Babysitter Vietnam (Giảm 25%)", d: "Công ty song hành (MST: 4202015912) — 100% bảo mẫu toàn thời gian tại 7 thành phố. Giảm 25% phí Visa/Fast Track; trẻ < 9 tuổi đi xe Visa Run MIỄN PHÍ!" }
      ],
      locBadge: "📍 VĂN PHÒNG PHÁP LÝ, 3 ĐIỂM ĐÓN GPS & VIDEO THỰC TẾ",
      locTitle: "Công ty Hợp pháp (MST 4202051389) · Minh bạch 100%",
      locStory: "Công ty TNHH Easy Trip & Visa (MST: 4202051389) — Trụ sở tại 21 Phan Vinh, Nha Trang, hoạt động từ năm 2015, cam kết an toàn, tốc độ và minh bạch tuyệt đối."
    }
  };

  function fmt(n) {
    return Number(n || 0).toLocaleString("vi-VN") + " ₫";
  }

  function syncOfficialPricingAndContent(lang) {
    const k = PRICING_4M[lang] ? lang : "en";
    const p = PRICING_4M[k];
    const c = COPY[k] || COPY.en;

    // 1. Cập nhật động các giá trên 4 thẻ Pricing Card chính (#pricing)
    const setTxt = (id, val) => { const el = document.getElementById(id); if (el) el.textContent = val; };
    setTxt("pr-nt-45d-cam", fmt(p.mocbai_45d));
    setTxt("pr-nt-45d-lao", fmt(p.boy_45d));
    setTxt("pr-nt-90d-lao", fmt(p.boy_90d));
    setTxt("pr-nt-90d-cam", fmt(p.mocbai_90d_cam));
    setTxt("pr-nt-kids", fmt(p.ev_kids) + " (Free Bus)");

    setTxt("pr-dn-45d", fmt(p.dn_45d));
    setTxt("pr-dn-90d", fmt(p.dn_90d));
    setTxt("pr-dn-90d-early", fmt(p.dn_90d_early));
    setTxt("pr-hn-limo", fmt(p.hn_limo));
    setTxt("pr-hn-90d", fmt(p.hn_90d));

    setTxt("pr-ev-3-5d", fmt(p.ev_3_5d));
    setTxt("pr-ev-2d", fmt(p.ev_2d));
    setTxt("pr-ev-1d", fmt(p.ev_1d));
    setTxt("pr-ev-4h", fmt(p.ev_4h));
    setTxt("pr-ev-2h", fmt(p.ev_2h));
    setTxt("pr-ev-1h", fmt(p.ev_1h));
    setTxt("pr-ev-multi", "+" + fmt(p.multi));

    setTxt("pr-ft-sgn-han", fmt(p.ft_sgn_han));
    setTxt("pr-ft-vip", fmt(p.ft_vip));
    setTxt("pr-ft-laos", fmt(p.ft_laos));

    // 2. Render khối Dịch vụ Expat & Hệ sinh thái (#expat-services)
    const expatWrap = document.getElementById("expat-cards-grid");
    if (expatWrap) {
      setTxt("expat-badge", c.expatBadge);
      setTxt("expat-title", c.expatTitle);
      setTxt("expat-desc", c.expatDesc);
      expatWrap.innerHTML = c.cards.map(card => `
        <div class="pricing-card" style="padding:20px;display:flex;flex-direction:column;gap:8px;">
          <div style="font-size:28px;line-height:1;">${card.ic}</div>
          <h3 style="margin:4px 0 0;font-size:16px;">${card.t}</h3>
          <p style="margin:0;font-size:13.5px;opacity:0.86;line-height:1.55;">${card.d}</p>
        </div>
      `).join("");
    }

    // 3. Render tiêu đề Pháp lý, 3 điểm đón & Video (#legal-locations)
    setTxt("loc-badge", c.locBadge);
    setTxt("loc-title", c.locTitle);
    setTxt("loc-story", c.locStory);
    const tgBtn = document.getElementById("loc-tg-direct");
    if (tgBtn) {
      tgBtn.href = p.tgUrl;
      tgBtn.textContent = "Telegram " + p.tgHandle;
    }
  }

  // Hook vào window.switchLanguage để mỗi khi đổi ngôn ngữ thì tự đồng bộ giá + nội dung ngay
  document.addEventListener("DOMContentLoaded", function () {
    const origSwitch = window.switchLanguage;
    if (typeof origSwitch === "function") {
      window.switchLanguage = function (lang) {
        origSwitch(lang);
        syncOfficialPricingAndContent(lang);
      };
    }
    let initL = "en";
    try { initL = localStorage.getItem("vvp_lang") || "en"; } catch (e) {}
    syncOfficialPricingAndContent(initL);
  });
})();
