"""
Easy Trip & Visa — Marketing Image Design Database Builder
Builds:
  - catalog.json (machine-readable master DB for marketing & AI design workflows)
  - catalog.csv  (spreadsheet-ready DB for Lark / Google Sheets / Airtable)
  - gallery.html (interactive offline visual browser with filters)
Also scans raw/meta_facebook/ automatically whenever Meta/Facebook images are added.
"""

import os
import json
import csv
import hashlib
from collections import Counter
from datetime import datetime
from PIL import Image

DB_ROOT = r"c:\Projects\easytripvisa\marketing_image_db"
PROJECT_ROOT = r"c:\Projects\easytripvisa"
MANIFEST_PATH = os.path.join(DB_ROOT, "raw_download_manifest.json")
META_DIR = os.path.join(DB_ROOT, "raw", "meta_facebook")
IG_DIR = os.path.join(DB_ROOT, "raw", "meta_instagram")
GMAPS_DIR = os.path.join(DB_ROOT, "raw", "google_maps")
os.makedirs(META_DIR, exist_ok=True)
os.makedirs(IG_DIR, exist_ok=True)
os.makedirs(GMAPS_DIR, exist_ok=True)

# Curated visual classification for all 101 internet-scraped assets (visually verified via contact sheets)
# Tuple: (category, design_tier, language, title, tags, marketing_use_cases, notes)
CURATED_META = {
    # --- WEBSITE (etv_001 .. etv_020) ---
    "etv_001": ("brand_identity", "tier_1_master_brand", "en", "Horizontal Brand Lockup (Light BG)",
                ["logo", "lockup", "emblem", "babysitter-vietnam", "cyan", "royal-blue"],
                ["website_header", "og_share_card", "presentation_cover", "meta_cover"],
                "Official 1200x630 horizontal lockup: circular emblem + EASY TRIP & VISA + Babysitter Vietnam Co. Ltd tagline"),
    "etv_002": ("real_operations_trust", "tier_1_master_brand", "en", "Nha Trang Office Exterior (21 Phan Vinh)",
                ["office", "storefront", "nha-trang", "21-phan-vinh", "signage", "trust"],
                ["trust_social_proof", "meta_story_reel", "google_maps", "about_us"],
                "High-res real photo of Easy Trip Visa & Babysitter Vietnam office storefront (originally from FB CDN)"),
    "etv_003": ("infographic_guide", "tier_2_marketing_ready", "ru", "Border Arrival/Departure Card Guide (RU)",
                ["border-form", "guide", "laos", "immigration-card", "tutorial"],
                ["telegram_post", "carousel_infographic", "customer_onboarding"],
                "Annotated immigration card filling guide with Russian instructions"),
    "etv_004": ("promo_campaign_ad", "tier_1_master_brand", "ru", "EASY TRIP SKIDKI — Red Bus Promo Poster",
                ["promo", "discount", "skidki", "sleeper-bus", "lien-hung", "red-gold"],
                ["meta_feed_ad", "telegram_post", "flash_sale"],
                "High-impact red/gold promo poster with sleeper bus & bold Cyrillic headline"),
    "etv_005": ("real_operations_trust", "tier_2_marketing_ready", "en", "Vietnam E-Visa Official Document Sample",
                ["e-visa", "document", "sample", "proof", "immigration"],
                ["carousel_infographic", "trust_social_proof", "website_section"],
                "Clean sample of official Vietnam Electronic Visa approval PDF"),
    "etv_006": ("ui_flag_icon", "exclude_noise", "none", "UK Flag Language Icon",
                ["flag", "ui-icon", "english"], ["website_ui_only"], "Language switcher icon, not for ad creative"),
    "etv_007": ("ui_flag_icon", "exclude_noise", "none", "Russia Flag Language Icon",
                ["flag", "ui-icon", "russian"], ["website_ui_only"], "Language switcher icon, not for ad creative"),
    "etv_008": ("brand_identity", "tier_1_master_brand", "en", "Official Circular Emblem Logo (500x500)",
                ["logo", "emblem", "badge", "nha-trang", "estd-2015", "transparent-png"],
                ["brand_watermark", "avatar", "poster_corner_badge", "merchandise"],
                "Primary circular retro badge logo: Nha Trang ESTD 2015, cyan bg, coral sun, palm, blue bus"),
    "etv_009": ("real_operations_trust", "tier_3_reference_only", "none", "Airplane Over Landmark Thumbnail",
                ["airplane", "flight", "low-res"], ["reference_only"], "Small 386x240 image, too low-res for primary ads"),
    "etv_010": ("promo_campaign_ad", "tier_2_marketing_ready", "multi", "Vertical Roll-Up Standee Banner",
                ["standee", "vertical", "multilingual", "visarun", "e-visa", "red-yellow"],
                ["offline_print", "meta_story_reel", "reference_layout"],
                "Official roll-up standee design featuring border monument, EN/RU/KR text, Vietnam star"),
    "etv_011": ("promo_campaign_ad", "tier_1_master_brand", "ru", "EASY TRIP TRANSFER — Airport Car Poster",
                ["transfer", "airport", "car", "xpander", "illustrated", "russian"],
                ["meta_feed_ad", "telegram_post", "service_card"],
                "Clean illustrated airport transfer poster featuring branded Mitsubishi Xpander"),
    "etv_012": ("real_operations_trust", "tier_1_master_brand", "en", "Real Branded Airport Transfer Car (79A-478.00)",
                ["car", "transfer", "xpander", "real-photo", "branded-paddle"],
                ["trust_social_proof", "meta_feed_ad", "service_card"],
                "Authentic photo of Easy Trip black MPV pickup car with branded windshield sign"),
    "etv_013": ("promo_campaign_ad", "tier_1_master_brand", "en", "VIP Fast Track Airport Split-Screen Ad ($70)",
                ["fast-track", "vip", "airport", "split-screen", "before-after", "70-usd"],
                ["meta_feed_ad", "carousel_cover", "landing_page_hero"],
                "High-converting 1:1 contrast creative: crowded immigration queue vs golden VIP Fast Track lane"),
    "etv_014": ("real_operations_trust", "tier_1_master_brand", "none", "Real Red Sleeper Bus Front View (Portrait)",
                ["sleeper-bus", "fleet", "real-photo", "red-bus", "vertical"],
                ["meta_story_reel", "trust_social_proof", "background_photo"],
                "High-res 1064x1890 vertical photo of red sleeper bus with Easy Trip watermark"),
    "etv_015": ("real_operations_trust", "tier_1_master_brand", "en", "Real Easy Trip & Visa Staff Team Photo (1920x1081)",
                ["team", "staff", "office", "21-phan-vinh", "real-photo", "trust", "hd"],
                ["website_hero", "meta_cover", "trust_social_proof", "about_us", "pr_press"],
                "Signature 16:9 HD photo of 4 Easy Trip & Visa team members in front of office & standee"),
    "etv_016": ("ui_flag_icon", "exclude_noise", "none", "Arab League Language Icon",
                ["flag", "ui-icon", "arabic"], ["website_ui_only"], "Language switcher icon"),
    "etv_017": ("ui_flag_icon", "exclude_noise", "none", "South Korea Flag Language Icon",
                ["flag", "ui-icon", "korean"], ["website_ui_only"], "Language switcher icon"),
    "etv_018": ("brand_identity", "tier_1_master_brand", "en", "Gold/White Dark-Mode Brand Lockup (800x800)",
                ["logo", "dark-mode", "gold", "lockup", "transparent-png"],
                ["dark_bg_watermark", "video_outro", "vip_promo_header"],
                "Premium gold-and-white monochrome lockup ideal for dark backgrounds and luxury/VIP creatives"),
    "etv_019": ("brand_identity", "tier_2_marketing_ready", "en", "White Stamp Brand Lockup (256x256)",
                ["logo", "white-monochrome", "watermark"],
                ["dark_bg_watermark"], "Small white monochrome lockup variant"),
    "etv_020": ("brand_identity", "tier_2_marketing_ready", "none", "Parent Brand Logo — Babysitter Vietnam",
                ["logo", "parent-company", "babysitter-vietnam"],
                ["co_branding", "footer_trust"], "Parent company Babysitter Vietnam Co. Ltd emblem"),

    # --- YOUTUBE (etv_021 .. etv_030) ---
    "etv_021": ("lifestyle_destination", "tier_1_master_brand", "none", "Nha Trang Beach Sunrise Wide Banner",
                ["nha-trang", "beach", "sunrise", "banner", "lifestyle", "youtube"],
                ["youtube_banner", "meta_cover", "website_hero_bg"],
                "Warm golden sunrise on Nha Trang beach with palm trees and expats"),
    "etv_022": ("brand_identity", "tier_3_reference_only", "en", "YouTube Avatar (Duplicate of etv_008)",
                ["logo", "avatar", "duplicate"], ["reference_only"], "Lower-res duplicate of etv_008"),
    "etv_023": ("youtube_video_thumb", "tier_2_marketing_ready", "en", "YT Thumb: Red Sleeper Bus at Border Station (@visaEASYTRIP)",
                ["youtube", "bus", "border", "video-thumb"], ["video_thumbnail", "trust_social_proof"], "Video thumbnail showing red bus at border"),
    "etv_024": ("youtube_video_thumb", "tier_2_marketing_ready", "none", "YT Thumb: Sleeper Bus Cabin Interior",
                ["youtube", "bus-interior", "sleeper-cabin", "comfort"], ["video_thumbnail", "service_proof"], "Sleeper bus aisle/cabin interior view"),
    "etv_025": ("youtube_video_thumb", "tier_2_marketing_ready", "ru", "YT Thumb: Happy Expats on Laos Visa Run",
                ["youtube", "customers", "expats", "social-proof", "laos"], ["trust_social_proof", "video_thumbnail"], "Real happy foreign passengers during visa run"),
    "etv_026": ("youtube_video_thumb", "tier_2_marketing_ready", "en", "YT Thumb: Official Policy Announcement Spokesperson",
                ["youtube", "announcement", "spokesperson", "office"], ["video_thumbnail", "announcement"], "Staff spokesperson with Easy Trip emblem overlay"),
    "etv_027": ("youtube_video_thumb", "tier_2_marketing_ready", "en", "YT Thumb: Da Nang to Lao Bao 90-Min Visa Run Cabin",
                ["youtube", "danang", "lao-bao", "bus-interior"], ["video_thumbnail"], "Sleeper cabin interior for Da Nang - Lao Bao route"),
    "etv_028": ("youtube_video_thumb", "tier_2_marketing_ready", "en", "YT Thumb: Da Nang Visarun Bus Cabin",
                ["youtube", "danang", "bus-interior"], ["video_thumbnail"], "Da Nang Visa Run bus cabin interior"),
    "etv_029": ("youtube_video_thumb", "tier_2_marketing_ready", "en", "YT Thumb: Nha Trang Visarun Night Bus Neon",
                ["youtube", "nhatrang", "night-bus", "lien-hung"], ["video_thumbnail", "night_departure"], "Night sleeper bus exterior/interior montage"),
    "etv_030": ("youtube_video_thumb", "tier_2_marketing_ready", "ru", "YT Thumb: Bus Convoy to Laos Border Highway",
                ["youtube", "highway", "laos", "convoy", "tuesday-trip"], ["video_thumbnail", "route_visual"], "Aerial highway view with sleeper buses heading to Laos"),

    # --- TELEGRAM SOCIAL (etv_031 .. etv_101) ---
    "etv_031": ("brand_identity", "tier_3_reference_only", "en", "Telegram Channel Avatar (320x320)",
                ["logo", "avatar", "duplicate"], ["reference_only"], "Lower-res avatar duplicate of etv_008"),
    "etv_032": ("brand_identity", "tier_3_reference_only", "en", "Telegram Bot Avatar Lockup (320x320)",
                ["logo", "avatar", "duplicate"], ["reference_only"], "Lower-res avatar duplicate of etv_001"),
    "etv_033": ("brand_identity", "tier_3_reference_only", "en", "Telegram @visaEASYTRIP Avatar (320x320)",
                ["logo", "avatar", "duplicate"], ["reference_only"], "Lower-res avatar duplicate of etv_008"),
    "etv_034": ("brand_identity", "tier_3_reference_only", "en", "Telegram Small Avatar (160x160)",
                ["logo", "avatar", "duplicate"], ["reference_only"], "Small thumbnail duplicate of etv_008"),
    "etv_035": ("real_operations_trust", "tier_2_marketing_ready", "none", "Real Red Sleeper Bus Parked at Border Checkpoint",
                ["sleeper-bus", "border", "real-photo", "driver"], ["trust_social_proof", "telegram_post"], "Real field photo of red bus at border"),
    "etv_036": ("promo_campaign_ad", "tier_1_master_brand", "en", "Vietnam Reunification Day E-Visa Promo ($160)",
                ["promo", "e-visa", "holiday", "april-30", "illustrated", "celebration"],
                ["meta_feed_ad", "holiday_campaign", "telegram_post"],
                "Festive 1:1 illustrated holiday campaign ad with clear pricing & deadline bar"),
    "etv_037": ("promo_campaign_ad", "tier_3_reference_only", "en", "VIP Fast Track Ad (800x800 duplicate of etv_013)",
                ["fast-track", "duplicate"], ["reference_only"], "Smaller 800x800 version of etv_013 (use etv_013 1080x1080 instead)"),
    "etv_038": ("real_operations_trust", "exclude_noise", "none", "Red Bus Low-Res Video Thumb (180x320)",
                ["low-res", "duplicate"], ["exclude"], "Tiny video thumbnail of etv_014"),
    "etv_039": ("infographic_guide", "tier_1_master_brand", "ru", "Bus Rules & Etiquette Infographic (RU)",
                ["infographic", "bus-rules", "russian", "safety", "checklist"],
                ["telegram_post", "carousel_infographic", "customer_onboarding"],
                "Clean blue-and-white passenger rules infographic with bus header & Easy Trip badge"),
    "etv_040": ("holiday_schedule_notice", "tier_1_master_brand", "ru", "Vietnam National Day Sept 2 Schedule (RU)",
                ["holiday", "sept-2", "schedule", "russian", "red-white"],
                ["holiday_campaign", "telegram_post", "meta_feed_ad"],
                "Well-structured holiday operating schedule card in Russian"),
    "etv_041": ("off_brand_news", "exclude_noise", "none", "News Repost — Government Meeting",
                ["news", "off-brand"], ["exclude"], "External news repost on Telegram channel"),
    "etv_042": ("infographic_guide", "tier_1_master_brand", "ru", "Vietnam Visa Services Overview (TT, LD, TRC — RU)",
                ["infographic", "tt-visa", "ld-visa", "trc", "russian", "blue-theme"],
                ["meta_feed_ad", "carousel_infographic", "telegram_post", "service_catalog"],
                "High-value branded service overview poster for long-term visas (TT, LD, TRC)"),
    "etv_043": ("off_brand_news", "exclude_noise", "none", "News Repost — Immigration Police Office",
                ["news", "off-brand"], ["exclude"], "External news repost"),
    "etv_044": ("off_brand_news", "tier_3_reference_only", "multi", "Khanh Hoa Travel Assistance Gov Flyer",
                ["khanh-hoa", "gov-flyer", "travel-info"], ["reference_only"], "Local tourism authority info flyer"),
    "etv_045": ("off_brand_news", "exclude_noise", "none", "Small Graphic Snippet (240x320)",
                ["low-res", "off-brand"], ["exclude"], "Low-res non-brand graphic"),
    "etv_046": ("infographic_guide", "tier_3_reference_only", "ru", "Temporary Residence Registration App Guide (RU)",
                ["residence-registration", "app", "russian", "gov-guide"], ["reference_only"], "Third-party residence registration guide"),
    "etv_047": ("infographic_guide", "tier_3_reference_only", "ru", "Ministry of Public Security App Download Flyer (RU)",
                ["gov-app", "qr", "russian"], ["reference_only"], "External gov app download graphic"),
    "etv_048": ("off_brand_news", "exclude_noise", "none", "Video Thumbnail Frame (320x240)",
                ["low-res", "video-thumb"], ["exclude"], "Low-res video frame"),
    "etv_049": ("real_operations_trust", "exclude_noise", "none", "Blurry Office Sign Video Thumb (180x320)",
                ["low-res", "office"], ["exclude"], "Too low-res (180x320)"),
    "etv_050": ("operational_payment", "exclude_noise", "vi", "VRB Bank VietQR Payment Card (Easy Trip & Visa)",
                ["vietqr", "payment", "sensitive", "internal-ops"], ["customer_checkout_only"], "Operational payment QR — do NOT use in public ad creatives"),
    "etv_051": ("off_brand_news", "exclude_noise", "vi", "External Police/News Post",
                ["news", "off-brand"], ["exclude"], "Unrelated news repost"),
    "etv_052": ("off_brand_news", "exclude_noise", "ru", "Whiteboard Video Frame (320x240)",
                ["low-res", "whiteboard"], ["exclude"], "Low-res video frame"),
    "etv_053": ("holiday_schedule_notice", "tier_1_master_brand", "multi", "Vietnam Culture Day (Nov 24) Trilingual Notice (EN/KR/RU)",
                ["holiday", "trilingual", "en-kr-ru", "schedule", "navy-blue"],
                ["holiday_campaign", "meta_feed_ad", "telegram_post"],
                "Excellent trilingual (EN/KR/RU) holiday notice template with cultural illustration"),
    "etv_054": ("infographic_guide", "tier_1_master_brand", "ru", "Illustrated Map-Checklist: Preparing for Laos Visa Run (RU)",
                ["infographic", "checklist", "laos", "visarun", "illustrated-map", "russian"],
                ["carousel_infographic", "telegram_post", "customer_onboarding", "meta_feed_ad"],
                "Standout illustrated infographic showing everything to bring & expect on a Laos Visa Run"),
    "etv_055": ("off_brand_news", "exclude_noise", "ru", "Telegram Text Screenshot Repost",
                ["screenshot", "off-brand"], ["exclude"], "Screenshot of external community announcement"),
    "etv_056": ("brand_identity", "tier_3_reference_only", "en", "Horizontal Lockup (800x420 duplicate of etv_001)",
                ["logo", "duplicate"], ["reference_only"], "Smaller version of etv_001 (use etv_001 1200x630)"),
    "etv_057": ("off_brand_news", "exclude_noise", "none", "News Photo — Police", ["news", "off-brand"], ["exclude"], "External news photo"),
    "etv_058": ("off_brand_news", "exclude_noise", "none", "News Photo — Traffic Police", ["news", "off-brand"], ["exclude"], "External news photo"),
    "etv_059": ("off_brand_news", "exclude_noise", "none", "News Photo — Nha Trang Square Parade", ["news", "off-brand"], ["exclude"], "External news photo"),
    "etv_060": ("holiday_schedule_notice", "tier_1_master_brand", "ru", "Tet 2026 Bus & Visa Run Schedule (RU)",
                ["tet-2026", "holiday", "schedule", "moc-bai", "bo-y", "red-gold", "russian"],
                ["holiday_campaign", "telegram_post", "meta_feed_ad"],
                "Festive Lunar New Year red-and-gold schedule table template with Easy Trip logo"),
    "etv_061": ("real_operations_trust", "tier_2_marketing_ready", "none", "Real Border Gate Queue Comparison Photo",
                ["border", "crowd", "real-photo", "pain-point"],
                ["before_after_ad", "telegram_post", "storytelling"],
                "Authentic photo of border crossing crowd — strong visual hook for Fast-Track / guided visa run ads"),
    "etv_062": ("lifestyle_destination", "tier_2_marketing_ready", "none", "Expats / Travelers Exploring Vietnam Landscape",
                ["travelers", "expats", "lifestyle", "vietnam", "backpacks"],
                ["meta_feed_ad", "blog_header", "background_photo"],
                "Warm lifestyle visual of foreign travelers overlooking coastal Vietnam"),
    "etv_063": ("off_brand_news", "exclude_noise", "ru", "Vietnam-USSR Friendship Poster Repost", ["off-brand", "cultural"], ["exclude"], "Historical cultural repost"),
    "etv_064": ("off_brand_news", "exclude_noise", "ru", "Political Anniversary Infographic Repost", ["off-brand", "news"], ["exclude"], "External repost"),
    "etv_065": ("promo_campaign_ad", "tier_2_marketing_ready", "en", "Passport + Airplane E-Visa Clean Banner",
                ["e-visa", "passport", "airplane", "clean-banner", "blue"],
                ["website_section", "meta_feed_ad", "blog_header"],
                "Clean minimalist E-Visa visual with passport and airplane model on soft cyan background"),
    "etv_066": ("off_brand_news", "exclude_noise", "none", "Low-Res Night Cityscape (320x180)", ["low-res"], ["exclude"], "Too low-res"),
    "etv_067": ("real_operations_trust", "exclude_noise", "none", "Boarding Sleeper Bus Video Thumb (180x320)", ["low-res", "bus"], ["exclude"], "Too low-res"),
    "etv_068": ("poster_illustrated_visarun", "tier_1_master_brand", "en", "EASY TRIP VISARUN — Angkor Wat Tropical Bus Poster",
                ["illustrated-poster", "visarun", "cambodia", "angkor-wat", "tropical", "teal-orange"],
                ["meta_feed_ad", "meta_story_reel", "telegram_post", "brand_style_reference"],
                "SIGNATURE BRAND ARTWORK: Retro tropical poster with palm trees, Angkor Wat, turquoise sky & sleeper bus"),
    "etv_069": ("promo_campaign_ad", "tier_1_master_brand", "ru", "FLASH SALE — Vietnam Flag Lightning Promo (RU)",
                ["flash-sale", "promo", "red-yellow", "urgency", "russian", "easytripvisa-url"],
                ["meta_feed_ad", "flash_sale", "telegram_post"],
                "High-urgency Flash Sale template with Vietnam flag backdrop & bold lightning CTA"),
    "etv_070": ("lifestyle_destination", "tier_2_marketing_ready", "none", "Nha Trang Coastal Skyline & Beach View",
                ["nha-trang", "skyline", "beach", "destination", "scenic"],
                ["background_photo", "meta_story_reel", "website_section"],
                "Clean scenic photo of Nha Trang beachfront skyline"),
    "etv_071": ("poster_illustrated_visarun", "tier_1_master_brand", "none", "Illustrated Lien Hung Sleeper Bus on Tropical Coast (No Text)",
                ["illustrated-poster", "sleeper-bus", "lien-hung", "tropical", "clean-no-text"],
                ["ad_template_background", "meta_feed_ad", "meta_story_reel", "reusable_key_visual"],
                "CLEAN TEXT-FREE KEY VISUAL! Ready for overlaying any language (EN/RU/KR/AR/VI) headline & price!"),
    "etv_072": ("real_operations_trust", "exclude_noise", "none", "Real Red Bus Video Thumb (208x320)", ["low-res", "bus"], ["exclude"], "Too low-res"),
    "etv_073": ("lifestyle_destination", "tier_2_marketing_ready", "none", "Illustrated Family with Vietnam Flag",
                ["illustrated", "family", "vietnam-flag", "warm-tone"],
                ["family_visa_ad", "tt_visa_promo", "holiday_campaign"],
                "Warm editorial illustration ideal for Family/TT Visa and Babysitter Vietnam cross-promo"),
    "etv_074": ("poster_illustrated_visarun", "tier_1_master_brand", "en", "Easy Trip — Illustrated Red Sleeper Bus Coastal Poster",
                ["illustrated-poster", "sleeper-bus", "easy-trip", "tropical", "palm-trees"],
                ["meta_feed_ad", "telegram_post", "brand_style_reference"],
                "Signature coastal retro-illustrated bus poster with 'Easy Trip' script header"),
    "etv_075": ("poster_illustrated_visarun", "tier_1_master_brand", "en", "EASY TRIP — Golden Sunset Sleeper Bus Poster (1:1)",
                ["illustrated-poster", "sleeper-bus", "sunset", "square-1x1", "lien-hung"],
                ["meta_feed_ad", "instagram_post", "telegram_post"],
                "Warm sunset 1:1 illustrated sleeper bus poster with 'EASY TRIP' destination board"),
    "etv_076": ("off_brand_news", "exclude_noise", "none", "TV News Screenshot (320x180)", ["news", "low-res"], ["exclude"], "External TV clip thumb"),
    "etv_077": ("poster_illustrated_visarun", "tier_1_master_brand", "ru", "EASYTRIP ДАНАНГ - ЛАОС Vintage Travel Poster (RU)",
                ["illustrated-poster", "danang", "laos", "vintage-poster", "russian", "blue-bus"],
                ["meta_feed_ad", "telegram_post", "route_campaign_danang"],
                "Gorgeous mid-century vintage travel poster for Da Nang ↔ Laos Visa Run route!"),
    "etv_078": ("operational_payment", "exclude_noise", "vi", "BIDV Bank VietQR Payment Card (Internal Ops)",
                ["vietqr", "payment", "sensitive", "internal-ops"], ["customer_checkout_only"], "Personal/ops bank QR — do NOT use in marketing"),
    "etv_079": ("infographic_guide", "tier_1_master_brand", "ru", "Visa-Free Countries to Vietnam (30 & 45 Days — RU)",
                ["infographic", "visa-free", "30-days", "45-days", "flags", "russian"],
                ["carousel_infographic", "telegram_post", "seo_blog", "meta_feed_ad"],
                "High-save educational infographic listing 30-day & 45-day visa-exempt countries with flags"),
    "etv_080": ("infographic_guide", "tier_1_master_brand", "ru", "Popular Vietnam Visa Types for Foreigners (DL/DN/DT/LD/TT/E-Visa — RU)",
                ["infographic", "visa-types", "dl-dn-ld-tt", "e-visa", "russian"],
                ["carousel_infographic", "telegram_post", "lead_magnet"],
                "Comprehensive visual cheat-sheet of all Vietnam visa types in clean blue card layout"),
    "etv_081": ("off_brand_news", "exclude_noise", "none", "Weather/Typhoon Radar Map", ["weather", "off-brand"], ["exclude"], "Temporary weather alert"),
    "etv_082": ("real_operations_trust", "tier_3_reference_only", "none", "Laos Border Temple Building Photo", ["laos", "border", "reference"], ["reference_only"], "Annotated field photo with red circle"),
    "etv_083": ("lifestyle_destination", "tier_2_marketing_ready", "en", "Vietnam Cultural Landmarks Collage Card",
                ["landmarks", "culture", "collage", "blue-theme"], ["blog_header", "storytelling"], "Cultural travel collage"),
    "etv_084": ("lifestyle_destination", "tier_3_reference_only", "vi", "Nha Trang Tourism Banner", ["nha-trang", "tourism", "third-party"], ["reference_only"], "External Nha Trang tourism graphic"),
    "etv_085": ("infographic_guide", "tier_3_reference_only", "ru", "Border Form Guide (800x635 duplicate of etv_003)",
                ["border-form", "duplicate"], ["reference_only"], "Slightly smaller version of etv_003 (use etv_003 1068x848)"),
    "etv_086": ("off_brand_news", "exclude_noise", "vi", "Motion Sickness Medicine Photo (Vomina Plus)", ["medicine", "utility"], ["exclude"], "Operational tip photo, not brand creative"),
    "etv_087": ("infographic_guide", "tier_1_master_brand", "ru", "How to Get VNeID — 4-Step Guide (RU)",
                ["infographic", "vneid", "4-steps", "russian", "easytripvisa-copyright"],
                ["carousel_infographic", "telegram_post", "meta_feed_ad"],
                "Branded 4-step VNeID guide with Easy Trip copyright footer — high-engagement expat content"),
    "etv_088": ("off_brand_news", "tier_3_reference_only", "en", "LIES / Anti-Scam Warning Illustration",
                ["scam-warning", "illustration", "educational"], ["storytelling", "telegram_post"], "Used for anti-scam / myth-busting posts"),
    "etv_089": ("real_operations_trust", "exclude_noise", "none", "Night Red Bus Video Thumb (180x320)", ["low-res", "bus"], ["exclude"], "Too low-res"),
    "etv_090": ("poster_illustrated_visarun", "tier_1_master_brand", "none", "Illustrated Red/Orange Sleeper Bus Tropical Road (No Text)",
                ["illustrated-poster", "sleeper-bus", "lien-hung", "tropical", "clean-no-text"],
                ["ad_template_background", "meta_feed_ad", "meta_story_reel", "reusable_key_visual"],
                "CLEAN TEXT-FREE KEY VISUAL! Vertical 533x800 tropical coastal bus art ready for any campaign copy"),
    "etv_091": ("holiday_schedule_notice", "tier_1_master_brand", "en", "Vietnam National Day 02.09 Announcement (EN)",
                ["holiday", "sept-2", "english", "dark-red-gold", "e-visa", "visarun"],
                ["holiday_campaign", "meta_feed_ad", "instagram_post"],
                "Clean 1:1 dark crimson/gold English holiday notice with Easy Trip badge & URL"),
    "etv_092": ("promo_campaign_ad", "tier_3_reference_only", "ru", "Airport Transfer Poster (533x800 duplicate of etv_011)",
                ["transfer", "duplicate"], ["reference_only"], "Smaller version of etv_011 (use etv_011 853x1280)"),
    "etv_093": ("promo_campaign_ad", "tier_1_master_brand", "ru", "EASYTRIP & VISA — E-Visa + Airport + Taxi 3-in-1 Combo (RU)",
                ["promo", "combo", "e-visa", "airport", "taxi", "illustrated", "russian"],
                ["meta_feed_ad", "telegram_post", "service_card"],
                "Clean modern illustrated bundle ad (E-Visa + Flight + Private Taxi) on soft cream/teal palette"),
    "etv_094": ("poster_illustrated_visarun", "tier_1_master_brand", "vi", "Illustrated Moc Bai International Border Gate",
                ["illustrated-poster", "moc-bai", "cambodia-border", "clean-no-text"],
                ["ad_template_background", "route_campaign_mocbai", "carousel_infographic"],
                "Clean editorial illustration of Cửa Khẩu Quốc Tế Mộc Bài — ideal for Moc Bai route ads"),
    "etv_095": ("off_brand_news", "exclude_noise", "ru", "Telegram Chat Screenshot (Anti-Scam Evidence 1)", ["screenshot", "internal"], ["exclude"], "Chat screenshot"),
    "etv_096": ("off_brand_news", "exclude_noise", "ru", "Telegram Chat Screenshot (Anti-Scam Evidence 2)", ["screenshot", "internal"], ["exclude"], "Chat screenshot"),
    "etv_097": ("off_brand_news", "exclude_noise", "ru", "Telegram Chat Screenshot (Anti-Scam Evidence 3)", ["screenshot", "internal"], ["exclude"], "Chat screenshot"),
    "etv_098": ("off_brand_news", "exclude_noise", "ru", "Telegram Chat Screenshot (Anti-Scam Evidence 4)", ["screenshot", "internal"], ["exclude"], "Chat screenshot"),
    "etv_099": ("brand_identity", "tier_1_master_brand", "ru", "Russian Brand Badge — 'EASY TRIP С НАМИ ПРОСТО'",
                ["logo", "badge", "russian", "tagline", "cyan"],
                ["russian_campaign_watermark", "telegram_avatar", "poster_corner_badge"],
                "Localized Russian circular emblem ('Easy Trip — It's Simple With Us' in Cyrillic)"),
    "etv_100": ("infographic_guide", "tier_2_marketing_ready", "ru", "Sleeper Bus Seat Map Diagram (Lower/Upper Deck — RU)",
                ["seat-map", "bus-layout", "diagram", "russian", "booking"],
                ["customer_onboarding", "telegram_post", "booking_guide"],
                "Clean sleeper bus seat layout diagram (нижний ярус / верхний ярус)"),
    "etv_101": ("real_operations_trust", "tier_2_marketing_ready", "en", "Branded @visaEASYTRIP Bus Avatar/Square Card",
                ["sleeper-bus", "telegram-handle", "square-1x1", "real-photo"],
                ["telegram_promo", "avatar"], "Square branded photo with @visaEASYTRIP handle & RU logo"),
}

# Local high-res studio & real brand assets in c:\Projects\easytripvisa (not yet in raw/)
LOCAL_STUDIO_ASSETS = [
    ("assets_real/real-border-1.jpg", "real_operations_trust", "tier_1_master_brand", "none", "Real Border Crossing Photo 1", ["border", "real-photo", "visarun"]),
    ("assets_real/real-border-2.jpg", "real_operations_trust", "tier_1_master_brand", "none", "Real Border Crossing Photo 2", ["border", "real-photo", "visarun"]),
    ("assets_real/real-bus-1.jpg", "real_operations_trust", "tier_1_master_brand", "none", "Real Sleeper Bus Photo 1", ["sleeper-bus", "fleet", "real-photo"]),
    ("assets_real/real-bus-2.jpg", "real_operations_trust", "tier_1_master_brand", "none", "Real Sleeper Bus Photo 2", ["sleeper-bus", "fleet", "real-photo"]),
    ("assets_real/real-evisa.png", "real_operations_trust", "tier_1_master_brand", "en", "High-Res Vietnam E-Visa Approval Sample", ["e-visa", "document", "hd"]),
    ("assets_real/real-fleet-1.jpg", "real_operations_trust", "tier_1_master_brand", "none", "Real Fleet Photo 1 (1:1)", ["fleet", "bus", "real-photo", "square-1x1"]),
    ("assets_real/real-fleet-2.jpg", "real_operations_trust", "tier_1_master_brand", "none", "Real Fleet Photo 2 (Portrait)", ["fleet", "bus", "real-photo", "vertical"]),
    ("3d_step1_bus.jpg", "studio_3d_maps", "tier_1_master_brand", "none", "3D Journey Step 1 — Luxury Sleeper Bus Departure", ["3d-render", "step-1", "sleeper-bus", "storytelling"]),
    ("3d_step2_exit.jpg", "studio_3d_maps", "tier_1_master_brand", "none", "3D Journey Step 2 — Vietnam Border Exit", ["3d-render", "step-2", "border-exit", "storytelling"]),
    ("3d_step3_neutral.jpg", "studio_3d_maps", "tier_1_master_brand", "none", "3D Journey Step 3 — Neutral Zone / Laos-Cambodia Stamp", ["3d-render", "step-3", "border-stamp", "storytelling"]),
    ("3d_step4_evisa.jpg", "studio_3d_maps", "tier_1_master_brand", "none", "3D Journey Step 4 — New 90-Day E-Visa Re-Entry", ["3d-render", "step-4", "e-visa", "storytelling"]),
    ("hero_background_1780544702935.png", "studio_3d_maps", "tier_1_master_brand", "none", "Studio Hero Background Visual (1024x1024)", ["hero-bg", "studio", "key-visual"]),
    ("visa_run_service_1780544749476.png", "studio_3d_maps", "tier_1_master_brand", "none", "Studio Visa Run Service Key Visual (1024x1024)", ["visarun", "service-card", "studio"]),
    ("visa_service_img_1780544722790.png", "studio_3d_maps", "tier_1_master_brand", "none", "Studio Visa Service Key Visual (1024x1024)", ["visa-service", "service-card", "studio"]),
    ("apartment_rental_1780544765071.png", "studio_3d_maps", "tier_2_marketing_ready", "none", "Studio Apartment Rental Service Visual (1024x1024)", ["apartment", "relocation", "cross-sell"]),
    ("vve_bo_y_border.png", "studio_3d_maps", "tier_1_master_brand", "none", "Studio Visual — Bo Y International Border Gate (1280x720)", ["bo-y", "laos-border", "route-visual", "hd"]),
    ("vve_lao_bao_border.png", "studio_3d_maps", "tier_1_master_brand", "none", "Studio Visual — Lao Bao International Border Gate (1280x720)", ["lao-bao", "danang-route", "route-visual", "hd"]),
    ("vve_moc_bai_border.png", "studio_3d_maps", "tier_1_master_brand", "none", "Studio Visual — Moc Bai International Border Gate (1280x720)", ["moc-bai", "cambodia-border", "route-visual", "hd"]),
    ("vve_border_station.png", "studio_3d_maps", "tier_1_master_brand", "none", "Studio Visual — International Border Station (1280x720)", ["border-station", "route-visual", "hd"]),
    ("vve_evisa.png", "studio_3d_maps", "tier_1_master_brand", "none", "Studio Visual — Vietnam E-Visa Approval (1024x1024)", ["e-visa", "service-card", "studio"]),
    ("vve_fast_track.png", "studio_3d_maps", "tier_1_master_brand", "none", "Studio Visual — Airport VIP Fast Track (1024x1024)", ["fast-track", "airport", "vip", "studio"]),
    ("vve_office.png", "studio_3d_maps", "tier_1_master_brand", "none", "Studio Visual — Visa Consultation Office (1024x1024)", ["office", "consultation", "studio"]),
    ("vve_sleeper_bus.png", "studio_3d_maps", "tier_1_master_brand", "none", "Studio Visual — Luxury Sleeper Bus Cabin (1024x1024)", ["sleeper-bus", "luxury-cabin", "studio"]),
    ("vietnam_satellite_nhatrang_boy.jpg", "studio_3d_maps", "tier_1_master_brand", "none", "Satellite Route Map — Nha Trang to Bo Y (Laos)", ["map", "satellite", "nhatrang-boy", "route"]),
    ("vietnam_satellite_nhatrang_mocbai.jpg", "studio_3d_maps", "tier_1_master_brand", "none", "Satellite Route Map — Nha Trang to Moc Bai (Cambodia)", ["map", "satellite", "nhatrang-mocbai", "route"]),
    ("vietnam_satellite_hanoi_huunghi.jpg", "studio_3d_maps", "tier_1_master_brand", "none", "Satellite Route Map — Hanoi to Huu Nghi", ["map", "satellite", "hanoi-huunghi", "route"]),
    ("vietnam_satellite_indochina.jpg", "studio_3d_maps", "tier_1_master_brand", "none", "Satellite Overview Map — Indochina Borders", ["map", "satellite", "indochina", "route"]),
    ("vietnam_satellite_night_map_expanded.jpg", "studio_3d_maps", "tier_1_master_brand", "none", "Satellite Night Map — Vietnam Visa Run Network", ["map", "satellite", "night-mode", "route"]),
]

def get_dominant_colors(img_path, k=4):
    try:
        with Image.open(img_path) as im:
            im = im.convert("RGB").resize((48, 48))
            pixels = list(im.getdata())
            quant = [((r // 24) * 24, (g // 24) * 24, (b // 24) * 24) for r, g, b in pixels]
            return [f"#{r:02x}{g:02x}{b:02x}" for (r, g, b), _ in Counter(quant).most_common(k)]
    except Exception:
        return []

def classify_aspect(w, h):
    if not w or not h:
        return "unknown"
    ratio = w / h
    if ratio >= 2.2:
        return "banner_wide"
    if ratio >= 1.2:
        return "landscape_16x9"
    if ratio <= 0.85:
        return "portrait_4x5_9x16"
    return "square_1x1"

def file_sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def build_catalog():
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        raw_manifest = json.load(f)

    catalog = []
    seen_hashes = {}

    # 1. Process all internet raw manifest items
    for item in raw_manifest:
        aid = item["id"]
        abs_path = item["absolute_path"].replace("/", os.sep)
        if not os.path.exists(abs_path):
            continue
        try:
            with Image.open(abs_path) as im:
                w, h = im.size
                fmt = im.format or "UNKNOWN"
        except Exception:
            w, h, fmt = 0, 0, "ERR"

        sha = item.get("sha256") or file_sha256(abs_path)
        dup_of = seen_hashes.get(sha)
        if not dup_of:
            seen_hashes[sha] = aid

        meta = CURATED_META.get(aid, (
            "uncategorized", "tier_2_marketing_ready", "unknown",
            item["filename"], [item["source_group"]], ["general"], ""
        ))
        cat, tier, lang, title, tags, use_cases, notes = meta

        catalog.append({
            "id": aid,
            "title": title,
            "category": cat,
            "design_tier": tier,
            "language": lang,
            "source_group": item["source_group"],
            "source_url": item.get("source_url", ""),
            "found_on_pages": item.get("found_on_pages", []),
            "relative_path": item["relative_path"],
            "absolute_path": abs_path.replace("\\", "/"),
            "width": w,
            "height": h,
            "aspect_group": classify_aspect(w, h),
            "format": fmt,
            "bytes": os.path.getsize(abs_path),
            "sha256": sha,
            "duplicate_of": dup_of,
            "dominant_colors": get_dominant_colors(abs_path, 4),
            "tags": tags,
            "marketing_use_cases": use_cases,
            "notes": notes,
        })

    # 2. Scan raw/meta_facebook/ for any imported Meta/Facebook images
    meta_files = sorted([
        f for f in os.listdir(META_DIR)
        if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))
    ])
    meta_idx = 1
    for fname in meta_files:
        abs_path = os.path.join(META_DIR, fname)
        sha = file_sha256(abs_path)
        dup_of = seen_hashes.get(sha)
        aid = f"fb_{meta_idx:03d}"
        meta_idx += 1
        if not dup_of:
            seen_hashes[sha] = aid
        try:
            with Image.open(abs_path) as im:
                w, h = im.size
                fmt = im.format or "UNKNOWN"
        except Exception:
            w, h, fmt = 0, 0, "ERR"
        catalog.append({
            "id": aid,
            "title": f"Meta Facebook Asset — {fname}",
            "category": "meta_facebook_import",
            "design_tier": "tier_2_marketing_ready" if w >= 500 else "tier_3_reference_only",
            "language": "unknown",
            "source_group": "meta_facebook",
            "source_url": "https://www.facebook.com/EasyTripVisa",
            "found_on_pages": ["https://www.facebook.com/EasyTripVisa"],
            "relative_path": f"raw/meta_facebook/{fname}",
            "absolute_path": abs_path.replace("\\", "/"),
            "width": w,
            "height": h,
            "aspect_group": classify_aspect(w, h),
            "format": fmt,
            "bytes": os.path.getsize(abs_path),
            "sha256": sha,
            "duplicate_of": dup_of,
            "dominant_colors": get_dominant_colors(abs_path, 4),
            "tags": ["meta", "facebook", "EasyTripVisa"],
            "marketing_use_cases": ["meta_feed_ad", "brand_style_reference"],
            "notes": "Imported from Easy Trip & Visa Facebook Page",
        })

    # 2b. Scan raw/meta_instagram/ for imported Instagram images
    ig_files = sorted([
        f for f in os.listdir(IG_DIR)
        if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))
    ])
    ig_idx = 1
    for fname in ig_files:
        abs_path = os.path.join(IG_DIR, fname)
        sha = file_sha256(abs_path)
        dup_of = seen_hashes.get(sha)
        aid = f"ig_{ig_idx:03d}"
        ig_idx += 1
        if not dup_of:
            seen_hashes[sha] = aid
        try:
            with Image.open(abs_path) as im:
                w, h = im.size
                fmt = im.format or "UNKNOWN"
        except Exception:
            w, h, fmt = 0, 0, "ERR"
        catalog.append({
            "id": aid,
            "title": f"Instagram @easytrip_visa — {fname}",
            "category": "meta_instagram_import",
            "design_tier": "tier_2_marketing_ready" if w >= 400 else "tier_3_reference_only",
            "language": "en",
            "source_group": "meta_instagram",
            "source_url": "https://www.instagram.com/easytrip_visa/",
            "found_on_pages": ["https://www.instagram.com/easytrip_visa/"],
            "relative_path": f"raw/meta_instagram/{fname}",
            "absolute_path": abs_path.replace("\\", "/"),
            "width": w,
            "height": h,
            "aspect_group": classify_aspect(w, h),
            "format": fmt,
            "bytes": os.path.getsize(abs_path),
            "sha256": sha,
            "duplicate_of": dup_of,
            "dominant_colors": get_dominant_colors(abs_path, 4),
            "tags": ["meta", "instagram", "easytrip_visa"],
            "marketing_use_cases": ["meta_feed_ad", "instagram_post", "meta_story_reel"],
            "notes": "Imported from Easy Trip & Visa Instagram (@easytrip_visa)",
        })

    # 2c. Scan raw/google_maps/ for imported Google Maps photos
    GMAPS_META = {
        "gmaps_001.jpg": ("Google Maps: Office Storefront 21 Phan Vinh with Standees", "real_operations_trust", "tier_1_master_brand", ["office", "storefront", "21-phan-vinh", "google-maps", "real-photo"]),
        "gmaps_002.jpg": ("Google Maps: Happy Expat & Staff Inside Sleeper Bus (EASYTRIPVISA.COM)", "real_operations_trust", "tier_1_master_brand", ["customers", "social-proof", "sleeper-bus", "google-maps", "real-photo"]),
        "gmaps_003.jpg": ("Google Maps: Bo Y International Border Gate Golden Hour (HD)", "real_operations_trust", "tier_1_master_brand", ["bo-y", "laos-border", "clean-no-text", "google-maps", "hd"]),
        "gmaps_004.jpg": ("Google Maps: Night Departure Boarding Luxury Sleeper Bus", "real_operations_trust", "tier_1_master_brand", ["night-bus", "sleeper-bus", "departure", "google-maps", "real-photo"]),
        "gmaps_005.jpg": ("Google Maps: Office Storefront Duplicate of gmaps_001", "real_operations_trust", "tier_3_reference_only", ["office", "duplicate", "google-maps"]),
        "gmaps_006.jpg": ("Google Maps: Waiting Coffee Lounge with EasyTrip Standee", "real_operations_trust", "tier_1_master_brand", ["lounge", "office", "standee", "google-maps", "real-photo"]),
        "gmaps_007.jpg": ("Google Maps: Easy Trip & Visa Office Interior Nha Trang", "real_operations_trust", "tier_1_master_brand", ["office", "interior", "21-phan-vinh", "google-maps", "real-photo"]),
        "gmaps_008.jpg": ("Google Maps: Staff with Branded Easy Trip Desk Paddle", "real_operations_trust", "tier_2_marketing_ready", ["team", "staff", "logo-paddle", "google-maps", "real-photo"]),
        "gmaps_009.jpg": ("Google Maps: Lien Hung Limousine Sleeper Bus at Night (Nha Trang)", "real_operations_trust", "tier_1_master_brand", ["sleeper-bus", "lien-hung", "night-bus", "clean-no-text", "google-maps"]),
        "gmaps_010.jpg": ("Google Maps: International Border Gate Crossing (Real Photo)", "real_operations_trust", "tier_1_master_brand", ["border", "visarun", "clean-no-text", "google-maps", "real-photo"]),
    }
    gm_files = sorted([
        f for f in os.listdir(GMAPS_DIR)
        if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))
    ])
    gm_idx = 1
    for fname in gm_files:
        abs_path = os.path.join(GMAPS_DIR, fname)
        sha = file_sha256(abs_path)
        dup_of = seen_hashes.get(sha)
        aid = f"gm_{gm_idx:03d}"
        gm_idx += 1
        if not dup_of:
            seen_hashes[sha] = aid
        try:
            with Image.open(abs_path) as im:
                w, h = im.size
                fmt = im.format or "UNKNOWN"
        except Exception:
            w, h, fmt = 0, 0, "ERR"
        title, cat, tier, tags = GMAPS_META.get(
            fname, (f"Google Maps Photo — {fname}", "real_operations_trust", "tier_2_marketing_ready", ["google-maps", "real-photo"])
        )
        catalog.append({
            "id": aid,
            "title": title,
            "category": cat,
            "design_tier": tier,
            "language": "none",
            "source_group": "google_maps",
            "source_url": "https://maps.app.goo.gl/RfDdFu17PwAC18Ld7",
            "found_on_pages": ["https://maps.app.goo.gl/RfDdFu17PwAC18Ld7"],
            "relative_path": f"raw/google_maps/{fname}",
            "absolute_path": abs_path.replace("\\", "/"),
            "width": w,
            "height": h,
            "aspect_group": classify_aspect(w, h),
            "format": fmt,
            "bytes": os.path.getsize(abs_path),
            "sha256": sha,
            "duplicate_of": dup_of,
            "dominant_colors": get_dominant_colors(abs_path, 4),
            "tags": tags,
            "marketing_use_cases": ["meta_feed_ad", "trust_social_proof", "meta_story_reel", "website_hero"],
            "notes": "Imported from Google Maps listing: Visa Run | Border Run by easytripvisa.com (4.9 stars)",
        })

    # 3. Index local studio & real brand assets (deduplicated against raw/)
    loc_idx = 1
    for rel_proj, cat, tier, lang, title, tags in LOCAL_STUDIO_ASSETS:
        abs_path = os.path.join(PROJECT_ROOT, rel_proj.replace("/", os.sep))
        if not os.path.exists(abs_path):
            continue
        sha = file_sha256(abs_path)
        if sha in seen_hashes:
            continue
        aid = f"loc_{loc_idx:03d}"
        loc_idx += 1
        seen_hashes[sha] = aid
        try:
            with Image.open(abs_path) as im:
                w, h = im.size
                fmt = im.format or "UNKNOWN"
        except Exception:
            w, h, fmt = 0, 0, "ERR"
        catalog.append({
            "id": aid,
            "title": title,
            "category": cat,
            "design_tier": tier,
            "language": lang,
            "source_group": "local_brand_studio",
            "source_url": "",
            "found_on_pages": [],
            "relative_path": f"../{rel_proj}",
            "absolute_path": abs_path.replace("\\", "/"),
            "width": w,
            "height": h,
            "aspect_group": classify_aspect(w, h),
            "format": fmt,
            "bytes": os.path.getsize(abs_path),
            "sha256": sha,
            "duplicate_of": None,
            "dominant_colors": get_dominant_colors(abs_path, 4),
            "tags": tags,
            "marketing_use_cases": ["meta_feed_ad", "website_hero", "carousel_infographic", "ad_template_background"],
            "notes": "Local high-res studio / real brand asset in c:/Projects/easytripvisa",
        })

    # Summary stats
    by_tier = Counter(x["design_tier"] for x in catalog)
    by_cat = Counter(x["category"] for x in catalog)
    by_src = Counter(x["source_group"] for x in catalog)

    db_payload = {
        "brand": "Easy Trip & Visa (Babysitter Vietnam Co., Ltd.)",
        "website": "https://www.easytripvisa.com",
        "facebook_page": "https://www.facebook.com/EasyTripVisa",
        "telegram_channels": ["https://t.me/visaEASYTRIP", "https://t.me/easytripvisa_co_ltd"],
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "stats": {
            "total_assets": len(catalog),
            "marketing_ready_total": by_tier["tier_1_master_brand"] + by_tier["tier_2_marketing_ready"],
            "by_tier": dict(by_tier),
            "by_category": dict(by_cat),
            "by_source": dict(by_src),
        },
        "assets": catalog,
    }

    # Write catalog.json
    json_path = os.path.join(DB_ROOT, "catalog.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(db_payload, f, ensure_ascii=False, indent=2)

    # Write catalog.csv
    csv_path = os.path.join(DB_ROOT, "catalog.csv")
    fieldnames = [
        "id", "title", "design_tier", "category", "language", "source_group",
        "width", "height", "aspect_group", "format", "bytes",
        "dominant_colors", "tags", "marketing_use_cases", "relative_path", "source_url", "notes"
    ]
    with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in catalog:
            flat = dict(row)
            flat["dominant_colors"] = ", ".join(row["dominant_colors"])
            flat["tags"] = ", ".join(row["tags"])
            flat["marketing_use_cases"] = ", ".join(row["marketing_use_cases"])
            writer.writerow({k: flat.get(k, "") for k in fieldnames})

    # Write interactive gallery.html
    write_gallery_html(db_payload, os.path.join(DB_ROOT, "gallery.html"))

    print(f"BUILT DATABASE SUCCESSFULLY!")
    print(f"  Total assets: {len(catalog)}")
    print(f"  By tier: {dict(by_tier)}")
    print(f"  By source: {dict(by_src)}")
    print(f"  By category: {dict(by_cat)}")

def write_gallery_html(db_payload, out_path):
    data_json = json.dumps(db_payload, ensure_ascii=False)
    html = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Easy Trip & Visa — Marketing Image Design Database</title>
<style>
  :root {{
    --cyan: #48D8D8; --blue: #0048A8; --navy: #0B1220; --card: #131C2E;
    --border: #22314F; --text: #EAF2FF; --muted: #94A3B8; --gold: #F59E0B;
  }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; font-family: 'Segoe UI', system-ui, sans-serif; background: var(--navy); color: var(--text); }}
  header {{ padding: 20px 28px; background: linear-gradient(135deg, #091529, #0E2A5C); border-bottom: 1px solid var(--border); }}
  h1 {{ margin: 0 0 6px; font-size: 22px; display: flex; align-items: center; gap: 10px; }}
  .badge {{ background: var(--cyan); color: #042038; font-size: 12px; font-weight: 700; padding: 3px 10px; border-radius: 999px; }}
  .sub {{ color: var(--muted); font-size: 13px; }}
  .stats {{ display: flex; gap: 12px; flex-wrap: wrap; margin-top: 14px; }}
  .stat {{ background: rgba(255,255,255,0.06); border: 1px solid var(--border); border-radius: 10px; padding: 8px 14px; font-size: 13px; }}
  .stat b {{ color: var(--cyan); font-size: 16px; margin-right: 4px; }}
  .controls {{ position: sticky; top: 0; z-index: 10; background: rgba(11,18,32,0.95); backdrop-filter: blur(8px);
    padding: 14px 28px; border-bottom: 1px solid var(--border); display: flex; gap: 10px; flex-wrap: wrap; align-items: center; }}
  select, input {{ background: var(--card); color: var(--text); border: 1px solid var(--border); border-radius: 8px;
    padding: 8px 12px; font-size: 13px; outline: none; }}
  input {{ flex: 1; min-width: 220px; }}
  .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(270px, 1fr)); gap: 16px; padding: 24px 28px; }}
  .card {{ background: var(--card); border: 1px solid var(--border); border-radius: 12px; overflow: hidden; display: flex; flex-direction: column; transition: transform .15s, border-color .15s; }}
  .card:hover {{ transform: translateY(-2px); border-color: var(--cyan); }}
  .thumb-wrap {{ height: 210px; background: #070C16; display: flex; align-items: center; justify-content: center; overflow: hidden; position: relative; cursor: pointer; }}
  .thumb-wrap img {{ max-width: 100%; max-height: 100%; object-fit: contain; }}
  .tier-pill {{ position: absolute; top: 8px; left: 8px; font-size: 11px; font-weight: 700; padding: 3px 8px; border-radius: 6px; }}
  .t1 {{ background: #10B981; color: #042419; }}
  .t2 {{ background: #38BDF8; color: #042038; }}
  .t3 {{ background: #F59E0B; color: #2B1700; }}
  .ex {{ background: #475569; color: #E2E8F0; }}
  .dim-pill {{ position: absolute; bottom: 8px; right: 8px; background: rgba(0,0,0,0.72); font-size: 11px; padding: 2px 7px; border-radius: 5px; }}
  .body {{ padding: 12px 14px; flex: 1; display: flex; flex-direction: column; gap: 6px; }}
  .title {{ font-weight: 600; font-size: 14px; line-height: 1.3; }}
  .meta {{ font-size: 12px; color: var(--muted); }}
  .swatches {{ display: flex; gap: 5px; margin-top: 2px; }}
  .sw {{ width: 16px; height: 16px; border-radius: 4px; border: 1px solid rgba(255,255,255,0.2); }}
  .tags {{ display: flex; flex-wrap: wrap; gap: 4px; margin-top: 4px; }}
  .tag {{ font-size: 11px; background: rgba(72,216,216,0.12); color: var(--cyan); padding: 2px 7px; border-radius: 999px; }}
  .actions {{ display: flex; gap: 6px; margin-top: auto; padding-top: 8px; }}
  button {{ background: #1D2C49; color: var(--text); border: 1px solid var(--border); border-radius: 6px; padding: 6px 10px; font-size: 12px; cursor: pointer; flex: 1; }}
  button:hover {{ background: var(--blue); border-color: var(--cyan); }}
  #modal {{ display: none; position: fixed; inset: 0; background: rgba(0,0,0,0.86); z-index: 100; align-items: center; justify-content: center; padding: 24px; }}
  #modal.open {{ display: flex; }}
  #modal img {{ max-width: 90vw; max-height: 85vh; border-radius: 10px; }}
</style>
</head>
<body>
<header>
  <h1>Easy Trip &amp; Visa — Marketing Image Design Database <span class="badge" id="countBadge">0 assets</span></h1>
  <div class="sub">Cơ sở dữ liệu hình ảnh thiết kế cho luồng Marketing (Website, Telegram, YouTube, Local Studio &amp; Meta Facebook slot)</div>
  <div class="stats" id="statsBar"></div>
</header>
<div class="controls">
  <input id="q" placeholder="Tìm theo tên, tag, chiến dịch (vd: visarun, fast-track, bus, laos, logo, infographic)..." />
  <select id="tier">
    <option value="marketing_ready">Marketing Ready (Tier 1 + Tier 2)</option>
    <option value="tier_1_master_brand">Tier 1 — Master Brand</option>
    <option value="tier_2_marketing_ready">Tier 2 — Marketing Ready</option>
    <option value="tier_3_reference_only">Tier 3 — Reference Only</option>
    <option value="exclude_noise">Excluded / Noise</option>
    <option value="all">Tất cả (All)</option>
  </select>
  <select id="cat"><option value="all">Tất cả danh mục</option></select>
  <select id="src"><option value="all">Tất cả nguồn</option></select>
  <select id="aspect">
    <option value="all">Tất cả tỷ lệ</option>
    <option value="square_1x1">Vuông (1:1)</option>
    <option value="portrait_4x5_9x16">Dọc (4:5 / 9:16)</option>
    <option value="landscape_16x9">Ngang (16:9)</option>
    <option value="banner_wide">Banner rộng</option>
  </select>
  <select id="lang">
    <option value="all">Tất cả ngôn ngữ</option>
    <option value="none">Không chữ (Clean Visual)</option>
    <option value="en">English</option>
    <option value="ru">Russian</option>
    <option value="multi">Multilingual</option>
    <option value="vi">Vietnamese</option>
  </select>
</div>
<div class="grid" id="grid"></div>
<div id="modal" onclick="this.classList.remove('open')"><img id="modalImg" src="" /></div>

<script>
const DB = {data_json};
const catEl = document.getElementById('cat');
const srcEl = document.getElementById('src');
[...new Set(DB.assets.map(a => a.category))].sort().forEach(c => {{
  catEl.innerHTML += `<option value="${{c}}">${{c}}</option>`;
}});
[...new Set(DB.assets.map(a => a.source_group))].sort().forEach(s => {{
  srcEl.innerHTML += `<option value="${{s}}">${{s}}</option>`;
}});

document.getElementById('statsBar').innerHTML = `
  <div class="stat"><b>${{DB.stats.total_assets}}</b> Tổng ảnh</div>
  <div class="stat"><b>${{DB.stats.marketing_ready_total}}</b> Dùng thiết kế ngay</div>
  <div class="stat"><b>${{DB.stats.by_tier.tier_1_master_brand || 0}}</b> Tier 1 Master</div>
  <div class="stat"><b>${{DB.stats.by_source.telegram_social || 0}}</b> Telegram</div>
  <div class="stat"><b>${{DB.stats.by_source.website_easytripvisa || 0}}</b> Website</div>
  <div class="stat"><b>${{DB.stats.by_source.youtube || 0}}</b> YouTube</div>
  <div class="stat"><b>${{DB.stats.by_source.local_brand_studio || 0}}</b> Local Studio</div>
  <div class="stat"><b>${{DB.stats.by_source.meta_facebook || 0}}</b> Meta Facebook</div>
  <div class="stat"><b>${{DB.stats.by_source.meta_instagram || 0}}</b> Instagram</div>
  <div class="stat"><b>${{DB.stats.by_source.google_maps || 0}}</b> Google Maps</div>
`;

function tierClass(t) {{
  return t === 'tier_1_master_brand' ? ['t1','TIER 1'] :
         t === 'tier_2_marketing_ready' ? ['t2','TIER 2'] :
         t === 'tier_3_reference_only' ? ['t3','REF'] : ['ex','EXCL'];
}}

function copyText(txt, btn) {{
  navigator.clipboard.writeText(txt);
  const old = btn.textContent;
  btn.textContent = 'Copied!';
  setTimeout(() => btn.textContent = old, 1000);
}}

function render() {{
  const q = document.getElementById('q').value.toLowerCase().trim();
  const tier = document.getElementById('tier').value;
  const cat = catEl.value;
  const src = srcEl.value;
  const aspect = document.getElementById('aspect').value;
  const lang = document.getElementById('lang').value;

  const list = DB.assets.filter(a => {{
    if (tier === 'marketing_ready' && !['tier_1_master_brand','tier_2_marketing_ready'].includes(a.design_tier)) return false;
    else if (tier !== 'all' && tier !== 'marketing_ready' && a.design_tier !== tier) return false;
    if (cat !== 'all' && a.category !== cat) return false;
    if (src !== 'all' && a.source_group !== src) return false;
    if (aspect !== 'all' && a.aspect_group !== aspect) return false;
    if (lang !== 'all' && a.language !== lang) return false;
    if (q) {{
      const hay = (a.id + ' ' + a.title + ' ' + a.category + ' ' + a.tags.join(' ') + ' ' + a.notes).toLowerCase();
      if (!hay.includes(q)) return false;
    }}
    return true;
  }});

  document.getElementById('countBadge').textContent = `${{list.length}} / ${{DB.assets.length}} assets`;
  const grid = document.getElementById('grid');
  grid.innerHTML = list.map(a => {{
    const [tc, tl] = tierClass(a.design_tier);
    const sw = (a.dominant_colors || []).map(c => `<span class="sw" style="background:${{c}}" title="${{c}}"></span>`).join('');
    const tags = (a.tags || []).slice(0,5).map(t => `<span class="tag">#${{t}}</span>`).join('');
    return `
      <div class="card">
        <div class="thumb-wrap" onclick="document.getElementById('modalImg').src='${{a.relative_path}}';document.getElementById('modal').classList.add('open')">
          <img src="${{a.relative_path}}" loading="lazy" alt="${{a.title}}" />
          <span class="tier-pill ${{tc}}">${{tl}}</span>
          <span class="dim-pill">${{a.width}}×${{a.height}}</span>
        </div>
        <div class="body">
          <div class="title">${{a.id}} — ${{a.title}}</div>
          <div class="meta">${{a.category}} · ${{a.source_group}} · lang: ${{a.language}}</div>
          <div class="swatches">${{sw}}</div>
          <div class="tags">${{tags}}</div>
          <div class="actions">
            <button onclick="copyText('${{a.absolute_path}}', this)">Copy Path</button>
            <button onclick="copyText('[Ref: ${{a.id}} | ${{a.title}} | Palette: ' + '${{(a.dominant_colors||[]).join(\", \")}}' + ']', this)">Copy Prompt Ref</button>
          </div>
        </div>
      </div>`;
  }}).join('');
}}

['q','tier','cat','src','aspect','lang'].forEach(id => document.getElementById(id).addEventListener('input', render));
render();
</script>
</body>
</html>"""
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)

if __name__ == "__main__":
    build_catalog()
