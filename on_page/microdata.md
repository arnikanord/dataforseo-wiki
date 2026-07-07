---
type: Concept
title: On page - Microdata
description: Documentation for On page - Microdata
resource: https://docs.dataforseo.com/v3/on_page/microdata
tags: [on_page, microdata]
timestamp: 2026-07-05T18:49:35.515Z
---
<!-- AUTO:breadcrumbs -->
Up: [on page overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint validates structured JSON-LD data and Microdata on a specified page of a target website. It returns extracted microdata parameters alongside detailed validation results, including registered errors, warnings, and information flags.

### Key Parameters
* **`id`** (string, Required): The unique ID of the crawl task, obtained from the Task POST response (e.g., `"07131248-1535-0216-1000-17384017ad04"`).
* **`url`** (string, Required): The URL of the specific resource page to validate, obtained from the Pages endpoint response.
* **`tag`** (string, Optional): A user-defined task identifier (up to 255 characters) used to match the request with the response.

### Constraints & Requirements
* To use this endpoint, the `validate_micromarkup` parameter must have been set to `true` in the initial OnPage Task POST request.
* All payload data must be formatted in JSON with UTF-8 encoding.
* Results are retained and accessible for free within 30 days after task completion.
