---
type: Concept
title: Appendix - Errors
description: Documentation for Appendix - Errors
resource: https://docs.dataforseo.com/v3/appendix/errors
tags: [appendix, errors]
timestamp: 2026-07-05T19:36:45.725Z
---
<!-- AUTO:breadcrumbs -->
Up: [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description

This API endpoint retrieves a complete list of possible DataForSEO API HTTP response codes and internal status codes along with their associated messages. It provides developers with a reference utility to systemize error-handling and logging directly within their integrated applications.

### Important Parameters

* **`Authorization`** *(Header, String)*: **Required.** Basic authentication credential formatted as a base64-encoded string of your `login:password`.
* **`Content-Type`** *(Header, String)*: **Required.** Must be set to `application/json`.
* **`tasks`** *(Response, Array)*: The array containing the specific task information, inside which you will find individual error records mapping **`code`** *(Integer)* to its corresponding diagnostic **`message`** *(String)*.

### Constraints

* **Rate Limits:** System interaction is restricted to a maximum rate-limit of 2,000 requests per minute and a maximum of 30 simultaneous queries per single user.
* **Pricing/Cost:** This endpoint is completely free of charge, and your account balance will not be billed for calling it.
* **Server Default:** DataForSEO web servers default to returning an HTTP `200` status code for most responses, meaning integration logic must look inside the payload's `status_code` field to identify internal application errors.
