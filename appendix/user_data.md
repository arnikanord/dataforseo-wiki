---
type: Concept
title: Appendix - User data
description: Documentation for Appendix - User data
resource: https://docs.dataforseo.com/v3/appendix/user_data
tags: [appendix, user_data]
timestamp: 2026-07-05T19:36:20.527Z
---
<!-- AUTO:breadcrumbs -->
Up: [index](../index.md)
<!-- /AUTO:breadcrumbs -->

# DataForSEO User Data API

This API provides detailed information about your DataForSEO account, including current API usage, prices, overall spending, limits, and active subscription details. It allows you to monitor remaining account funds, check rate limits dynamically, and track API usage grouped by day or minute.

## Endpoint Information
- **HTTP Method:** `GET`
- **URL:** `https://api.dataforseo.com/v3/appendix/user_data`
- **Cost:** Free (your account will not be charged for using this API)
- **Authentication:** Basic Auth (using your API login and password/token as the password)

## Constraints & Key Structuring
- **Rate Grouping:** Rate limits and call statistics are grouped dynamically and can be structured by `day` (format: `yyyy-MM-dd`) or `minute` (format: `yyyy-MM-dd HH:mm`).
- **Subscription Formats:** Expiry dates for subscription-based products (such as Backlinks API and LLM Mentions API) are returned in UTC format: `yyyy-mm-dd hh-mm-ss +00:00` (returns `null` if no active subscription exists).

## Important Response Fields

| Field Name | Type | Description |
| :--- | :--- | :--- |
| `tasks.result.login` | string | Your account login identifier. |
| `tasks.result.timezone` | string | Your set time zone (configured in your profile settings). |
| `tasks.result.money.total` | float | Total cumulative amount of USD deposited into your account. |
| `tasks.result.money.balance` | float | Current available USD balance left in your account. |
| `tasks.result.rates.limits` | object | Configured rate limits for API calls structured by timeframe and function. |
| `tasks.result.statistics` | object | Real-time statistics of API calls made over the grouped interval. |
| `tasks.result.price` | object | Cost model containing specific pricing rules, including charge types (`per_result` or `per_request`) and normal/high priority rates in USD. |
| `tasks.result.backlinks_subscription_expiry_date` | string | Expiry date of the Backlinks API subscription (`null` if inactive). |
| `tasks.result.llm_mentions_subscription_expiry_date` | string | Expiry date of the LLM Mentions API subscription (`null` if inactive). |
