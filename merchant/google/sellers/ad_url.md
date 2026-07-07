---
type: Concept
title: Merchant - Google - Sellers - Ad url
description: Documentation for Merchant - Google - Sellers - Ad url
resource: https://docs.dataforseo.com/v3/merchant/google/sellers/ad_url
tags: [merchant, google, sellers, ad_url]
timestamp: 2026-07-05T19:09:13.310Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [merchant overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The Google Shopping Sellers Ad URL API resolves a specific ad click referral parameter (`ad_aclk`) into a full, final seller advertisement URL containing all additional parameters. It also tracks and returns up to 10 intermediary redirect URLs traversed before reaching the final destination.

---

### Request Details
* **Endpoint:** `GET https://api.dataforseo.com/v3/merchant/google/sellers/ad_url/$shop_ad_aclk`
* **Headers:** 
  * `Authorization`: Basic Authentication (using your DataForSEO API credentials)
  * `Content-Type`: `application/json`

---

### Important Parameters

#### Path Parameters
* **`shop_ad_aclk`** (*string*, Required): The unique ad click referral parameter obtained prior from Google Shopping Products or Google Shopping Sellers tasks. Must be appended directly to the URL path.

#### Key Response Fields
* **`tasks.result.ad_url`** (*string*): The resolved, final destination URL of the product advertisement.
* **`tasks.result.ad_url_redirects`** (*array of strings*): An array containing up to 10 redirect URLs that the link passes through before reaching the destination.
* **`tasks.result.ad_aclk`** (*string*): The echoed unique ad click referral parameter.

---

### Constraints & Validation Rules
* **Authentication:** Requires valid credentials from your DataForSEO account encoded as a Basic Auth header.
* **Ad URL Track Limits:** Redirect path tracking is capped at a maximum of 10 redirect hops.
