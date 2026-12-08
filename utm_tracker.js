/* ============================================================
   EASYTRIP / VIETNAM VISA PASS — UTM ATTRIBUTION TRACKER v1.0
   Tự động lưu nguồn Marketing (UTM / gclid / fbclid / referrer)
   và gắn mã nguồn [Ref: source/campaign] vào link đặt chỗ Telegram / WhatsApp
   để đồng bộ chính xác cột Nguồn (Channel) trên Lark Base & tính ROAS.
   ============================================================ */
(function () {
  var STORAGE_KEY = "easytrip_utm_attribution_v1";
  var TTL_MS = 30 * 24 * 60 * 60 * 1000; // Lưu dấu vết 30 ngày

  function parseQuery() {
    var params = {};
    try {
      var sp = new URLSearchParams(window.location.search);
      ["utm_source", "utm_medium", "utm_campaign", "utm_content", "gclid", "fbclid"].forEach(function (k) {
        var v = sp.get(k);
        if (v) params[k] = v.trim();
      });
    } catch (e) {}
    return params;
  }

  function loadStored() {
    try {
      var raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return null;
      var obj = JSON.parse(raw);
      if (obj && obj.ts && Date.now() - obj.ts < TTL_MS) return obj;
    } catch (e) {}
    return null;
  }

  function saveAttribution() {
    var q = parseQuery();
    var hasUtm = q.utm_source || q.utm_campaign || q.gclid || q.fbclid;
    var existing = loadStored();

    if (hasUtm) {
      var source = q.utm_source || (q.gclid ? "google_ads" : q.fbclid ? "meta_ads" : "direct");
      var data = {
        source: source,
        medium: q.utm_medium || (q.gclid || q.fbclid ? "cpc" : "referral"),
        campaign: q.utm_campaign || "general",
        landing: window.location.pathname || "/",
        ts: Date.now(),
      };
      try { localStorage.setItem(STORAGE_KEY, JSON.stringify(data)); } catch (e) {}
      return data;
    }

    if (!existing && document.referrer) {
      try {
        var refHost = new URL(document.referrer).hostname.replace(/^www\./, "");
        if (refHost && refHost !== window.location.hostname.replace(/^www\./, "")) {
          var refData = {
            source: refHost,
            medium: "organic_ref",
            campaign: "website",
            landing: window.location.pathname || "/",
            ts: Date.now(),
          };
          localStorage.setItem(STORAGE_KEY, JSON.stringify(refData));
          return refData;
        }
      } catch (e) {}
    }

    return existing || { source: "website_direct", medium: "direct", campaign: "organic", landing: "/", ts: Date.now() };
  }

  function getRefTag(attr) {
    var src = (attr && attr.source) || "website";
    var cmp = (attr && attr.campaign) || "organic";
    return "[Ref: " + src + "/" + cmp + "]";
  }

  var attribution = saveAttribution();
  window.EasyTripUTM = {
    get: function () { return attribution; },
    tag: function () { return getRefTag(attribution); },
  };

  // Tự động gắn [Ref: source/campaign] vào các nút bấm Telegram / WhatsApp
  document.addEventListener("click", function (ev) {
    var a = ev.target && ev.target.closest ? ev.target.closest("a[href]") : null;
    if (!a) return;
    var href = a.getAttribute("href") || "";
    var isTg = href.indexOf("t.me/") !== -1 || href.indexOf("telegram.me/") !== -1;
    var isWa = href.indexOf("wa.me/") !== -1 || href.indexOf("api.whatsapp.com/") !== -1;
    if (!isTg && !isWa) return;

    try {
      var u = new URL(href, window.location.origin);
      var tag = getRefTag(attribution);
      var curText = u.searchParams.get("text") || "";
      if (curText.indexOf("[Ref:") === -1) {
        var nextText = curText ? (curText + "\n" + tag) : ("Hi EasyTrip, I would like to inquire about Visa Run / E-Visa. " + tag);
        u.searchParams.set("text", nextText);
        a.setAttribute("href", u.toString());
      }
    } catch (e) {}
  }, true);
})();
