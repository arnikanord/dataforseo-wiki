---
type: Concept
title: Appendix - Webhook resend
description: Documentation for Appendix - Webhook resend
resource: https://docs.dataforseo.com/v3/appendix/webhook_resend
tags: [appendix, webhook_resend]
timestamp: 2026-07-05T19:37:47.017Z
---
<!-- AUTO:breadcrumbs -->
Up: [index](../index.md)
<!-- /AUTO:breadcrumbs -->

# Webhook Resend API

This API endpoint allows you to trigger a reissue of pingback and postback webhooks for up to 100 historical tasks. Running this endpoint does not incur any additional API charges on your account.

* **Endpoint:** `POST https://api.dataforseo.com/v3/appendix/webhook_resend`
* **Format:** JSON (UTF-8)

---

### Request Parameters

| Parameter | Type | Required | Description |
| :--- | :--- | :---: | :--- |
| `id` | string | Yes | Unique task identifier represented in UUID format. |

---

### Constraints

* **Payload Structure:** Must be formatted as an array of JSON objects contained within the root configuration.
* **Maximum Limit:** You can specify a maximum of `100` task ID objects per single HTTP POST request.
* **ID Format:** Every single `id` value must adhere strictly to the standard UUID validation format.
