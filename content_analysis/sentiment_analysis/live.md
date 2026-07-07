---
type: Concept
title: Content analysis - Sentiment analysis - Live
description: Documentation for Content analysis - Sentiment analysis - Live
resource: https://docs.dataforseo.com/v3/content_analysis/sentiment_analysis/live
tags: [content_analysis, sentiment_analysis, live]
timestamp: 2026-07-05T18:59:55.924Z
---
<!-- AUTO:breadcrumbs -->
Up: [content analysis overview](../overview.md) · [index](../../index.md)
<!-- /AUTO:breadcrumbs -->

### Sentiment Analysis API

This API endpoint provides real-time sentiment analysis and connotation distribution data for citations matching a specified target keyword. Users can filter results by page types, keyword locations, and specific sentiment thresholds to analyze positive, negative, or neutral brand perceptions.

### Important Parameters

* **`keyword`** (string, **Required**): The target keyword to retrieve sentiment analysis for (converts to lowercase; exact phrases require escaped double quotes).
* **`keyword_fields`** (object, Optional): Filters target keywords to search only within specific fields, such as `title`, `main_title`, `previous_title`, or `snippet`.
* **`page_type`** (array, Optional): Filters the dataset by web page formats (e.g., `"ecommerce"`, `"news"`, `"blogs"`, `"message-boards"`, `"organization"`).
* **`positive_connotation_threshold`** (float, Optional): The probability index threshold (from `0` to `1`, default `0.4`) for positive sentiment filtering.
* **`sentiments_connotation_threshold`** (float, Optional): The probability index threshold (from `0` to `1`, default `0.4`) for individual emotional reactions (e.g., anger, happiness, love).
* **`initial_dataset_filters`** (array, Optional): Initial dataset filtering parameters supporting up to 8 logical filter conditions and operators.

### Constraints

* **Rate Limits**: Up to 2,000 API calls per minute with a maximum of 30 simultaneous requests.
* **Limits & Scaling**: The `internal_list_limit` for internal array items ranges from a default of `1` to a maximum of `20`. The optional request `tag` supports a maximum limit of 255 characters.
* **Format**: All POST request payloads must be encoded in UTF-8 JSON format.

<!-- AUTO:sibling-links -->
## Related methods

_No related methods._
<!-- /AUTO:sibling-links -->
