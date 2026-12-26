/* Minimal first-party consent banner wired to Google Consent Mode v2.
 *
 * Storage:
 *   localStorage["elb_consent"] = "granted" | "denied"  (no expiry; the
 *   visitor changes it through any [data-consent-open] "Cookie settings" button)
 *   Cookie elb_consent mirrors it so AttributionMiddleware can tell, server
 *   side, whether it may store campaign parameters. Remembering the choice
 *   itself is strictly necessary, so the mirror needs no consent.
 *
 * Events we push to dataLayer so GTM can react:
 *   { event: "consent_decision", consent_state: "granted" | "denied" }
 */
(function () {
  "use strict";

  var STORAGE_KEY = "elb_consent";
  var GRANTED = "granted";
  var DENIED = "denied";

  function readDecision() {
    try {
      return window.localStorage.getItem(STORAGE_KEY);
    } catch (e) {
      return null;
    }
  }

  function writeDecision(value) {
    try {
      window.localStorage.setItem(STORAGE_KEY, value);
    } catch (e) {
      /* ignore -- private mode, quota, etc. */
    }
  }

  function readCookie(name) {
    var match = document.cookie.match(new RegExp("(?:^|; )" + name + "=([^;]*)"));
    return match ? match[1] : null;
  }

  // Mirror the decision into a cookie. When that newly grants consent on an ad
  // landing page, re-request the URL so the server can store its parameters.
  function syncConsentCookie(state) {
    var changed = readCookie(STORAGE_KEY) !== state;
    document.cookie =
      STORAGE_KEY + "=" + state + "; Path=/; Max-Age=31536000; SameSite=Lax" +
      (window.location.protocol === "https:" ? "; Secure" : "");
    if (
      changed &&
      state === GRANTED &&
      /[?&](utm_\w+|gclid|gbraid|wbraid|fbclid|li_fat_id|msclkid|ttclid)=/.test(
        window.location.search
      )
    ) {
      window
        .fetch(window.location.href, {
          method: "HEAD",
          credentials: "same-origin",
          keepalive: true,
          referrerPolicy: "no-referrer", // our own URL is not a traffic source
        })
        .catch(function () { /* attribution is best-effort */ });
    }
  }

  // Delete the first-party cookies vendor tags set on our domain. They may sit
  // on the host or on a parent domain, so expire both.
  function clearVendorCookies() {
    var labels = window.location.hostname.split(".");
    document.cookie.split("; ").forEach(function (pair) {
      var name = pair.split("=")[0];
      if (!/^(_ga|_gid|_gcl_|_gac_|_clck|_clsk|_uet|_fbp|_fbc|_ttp|_tt_|li_)/.test(name)) {
        return;
      }
      var expired = name + "=; Path=/; Max-Age=0";
      document.cookie = expired;
      for (var i = 0; i < labels.length - 1; i++) {
        document.cookie = expired + "; Domain=" + labels.slice(i).join(".");
      }
    });
  }

  function pushUetConsent(state) {
    window.uetq = window.uetq || [];
    window.uetq.push("consent", "update", {
      ad_storage: state === GRANTED ? "granted" : "denied",
    });
  }

  // Load the vendor tags held back by the consent gate in
  // partials/_analytics_head.html. Runs last, so the consent updates are
  // already queued when each tag starts. Safe to call more than once.
  function runConsentedTags(state) {
    if (
      state === GRANTED &&
      typeof window.elbrusRunConsented === "function"
    ) {
      window.elbrusRunConsented();
    }
  }

  function pushConsentUpdate(state) {
    if (typeof window.gtag !== "function") {
      window.dataLayer = window.dataLayer || [];
      window.dataLayer.push({
        event: "consent_decision",
        consent_state: state,
      });
      pushUetConsent(state);
      runConsentedTags(state);
      return;
    }
    var payload = state === GRANTED
      ? {
          ad_storage: "granted",
          ad_user_data: "granted",
          ad_personalization: "granted",
          analytics_storage: "granted",
        }
      : {
          ad_storage: "denied",
          ad_user_data: "denied",
          ad_personalization: "denied",
          analytics_storage: "denied",
        };
    window.gtag("consent", "update", payload);
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push({
      event: "consent_decision",
      consent_state: state,
    });
    pushUetConsent(state);
    runConsentedTags(state);
  }

  function hide(banner) {
    banner.setAttribute("hidden", "");
  }

  function show(banner) {
    banner.removeAttribute("hidden");
  }

  document.addEventListener("DOMContentLoaded", function () {
    var banner = document.getElementById("elbrus-consent");
    if (!banner) {
      return;
    }

    var decision = readDecision();
    if (decision === GRANTED || decision === DENIED) {
      // Visitor decided previously; re-apply on every load so Consent Mode
      // is in the right state before any tag fires inside GTM.
      syncConsentCookie(decision);
      if (decision === DENIED) {
        clearVendorCookies();
      }
      pushConsentUpdate(decision);
    } else {
      // No decision on file: show the banner. We rely on the server-rendered
      // `hidden` attribute keeping the banner off-screen during initial paint
      // so it can't cause CLS.
      show(banner);
    }

    document.querySelectorAll("[data-consent-open]").forEach(function (opener) {
      opener.addEventListener("click", function () {
        show(banner);
        banner.querySelector("[data-consent-action]").focus();
      });
    });

    banner.addEventListener("click", function (event) {
      var target = event.target;
      if (!target || target.nodeType !== 1) {
        return;
      }
      var action = target.getAttribute("data-consent-action");
      if (action !== "accept" && action !== "reject") {
        return;
      }
      var state = action === "accept" ? GRANTED : DENIED;
      var previous = decision;
      decision = state;
      hide(banner);
      if (state === previous) {
        return;
      }
      writeDecision(state);
      syncConsentCookie(state);
      pushConsentUpdate(state);
      if (state === DENIED) {
        clearVendorCookies();
        if (previous === GRANTED) {
          // Tags already running can't be unloaded; start a clean page.
          window.location.reload();
        }
      }
    });
  });
})();
