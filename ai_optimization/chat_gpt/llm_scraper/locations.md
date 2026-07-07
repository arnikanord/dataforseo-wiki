---
type: Concept
title: Ai optimization - Chat gpt - Llm scraper - Locations
description: Documentation for Ai optimization - Chat gpt - Llm scraper - Locations
resource: https://docs.dataforseo.com/v3/ai_optimization/chat_gpt/llm_scraper/locations
tags: [ai_optimization, chat_gpt, llm_scraper, locations]
timestamp: 2026-07-05T18:01:10.640Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm scraper overview](overview.md) · [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### ChatGPT LLM Scraper Locations API

This API endpoints allows users to retrieve the comprehensive list of locations supported by the ChatGPT LLM Scraper. It helps developers determine valid geographic targeting parameters when setting up AI search and scraping optimization tasks.

---

### Important Parameters

* **`country`** (Query/Path Parameter | String | Optional): A 2-character country ISO code used to filter the returned list of locations (e.g., `us`).

---

### Constraints

* **Geographic Exclusion:** All locations in Russia and Belarus are unsupported and excluded from the retrieved list.
* **Pricing/Cost:** Calls to this helper metadata endpoint do not incur charges to the user's account.
