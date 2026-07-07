---
type: Concept
title: Databases - Backlink summary
description: Documentation for Databases - Backlink summary
resource: https://docs.dataforseo.com/v3/databases/backlink_summary
tags: [databases, backlink_summary]
timestamp: 2026-07-05T19:32:06.214Z
---
<!-- AUTO:breadcrumbs -->
Up: [databases overview](overview.md) · [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### DataForSEO Backlink Summary Database

The DataForSEO Backlink Summary Database provides a comprehensive overview of a domain’s backlink profile, including referring domains, link types, and domain authority metrics. Available in JSON and CSV formats, it allows users to analyze backlink distributions, spam scores, and domain health across millions of crawled targets.

#### Important Parameters

*   **`target` (string, Required)**: The target domain or IP address being analyzed.
*   **`rank` (integer)**: The proprietary SEO rank score associated with the target domain.
*   **`backlinks` (integer)**: The total number of incoming backlinks pointing to the target.
*   **`referring_domains` (integer)**: The total number of unique referring domains, including subdomains.
*   **`referring_links_types` (object)**: Breakdowns of link counts categorized by type (e.g., `anchor`, `image`, `redirect`, `canonical`).
*   **`referring_links_flags` (object)**: Counts of link attributes associated with backlink profiles (e.g., `nofollow`, `ugc`, `sponsored`).
*   **`target_spam_score` (integer)**: The average spam score calculated across all pages of the target domain.
*   **`broken_pages` (integer)**: The count of target pages returning `4xx` or `5xx` status codes.

#### Constraints & Details

*   **Format Constraints**: The database is deliverable and queryable in either compressed **JSON** (`.json.gz`) or **CSV** formatting.
*   **Cost Factor**: Pricing is variable and determined dynamically based on the total volume of domains contained within your requested dataset.
*   **IP Targets**: If `info.is_ip` is `true`, the target functions purely as an IP address and will not yield standard domain-name fields.
