---
type: Concept
title: Serp - Ai summary
description: Documentation for Serp - Ai summary
resource: https://docs.dataforseo.com/v3/serp/ai_summary
tags: [serp, ai_summary]
timestamp: 2026-07-05T17:11:00.626Z
---
<!-- AUTO:breadcrumbs -->
Up: [serp overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Live SERP API AI Summary

The Live SERP API AI Summary endpoint analyzes content from search engine results pages (SERPs) and generates a tailored summary based on a user's specific prompt. By submitting a previously completed SERP task ID, users can leverage AI to synthesize search results, optionally extracting content from individual landing pages and linking back to the source materials.

#### Important Parameters

* **`task_id`** (string, **Required**): The unique UUID of the associated SERP task. This identifier must be used within 30 days of the original search task request.
* **`prompt`** (string, Optional): Custom text or instructions for the AI summarizer, relevant to the original search keyword. Maximum length is 2,000 characters.
* **`support_extra`** (boolean, Optional): When set to `true` (default), the AI incorporates extra SERP features like the Answer Box, Knowledge Graph, and Featured Snippets.
* **`fetch_content`** (boolean, Optional): If set to `true`, the API retrieves the full HTML/text content of pages listed in the SERP to produce a deeper summary. Default is `false`.
* **`include_links`** (boolean, Optional): If set to `true`, the generated summary will include source links pointing to the reference pages. Default is `false`.

#### Constraints

* **Formatting**: All POST payload data must be formatted in JSON with UTF-8 encoding.
* **Relevancy**: The optional `prompt` text must directly relate to the keyword or query used in the original referenced SERP task.
* **Pricing**: Each request to this endpoint yields a charge of $0.01.
