---
type: Concept
title: Appendix - Sandbox
description: Documentation for Appendix - Sandbox
resource: https://docs.dataforseo.com/v3/appendix/sandbox
tags: [appendix, sandbox]
timestamp: 2026-07-05T19:36:51.415Z
---
<!-- AUTO:breadcrumbs -->
Up: [index](../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
The DataForSEO Sandbox is a free testing environment that allows developers to integrate and test API endpoints without incurring costs. By replacing the production hostname with `sandbox.dataforseo.com`, users receive structurally identical responses populated with dummy data.

### Important Parameters
* **`path`** *(string, required)*: The dynamic API path corresponding to the production endpoint you want to test (e.g., `serp/google/organic/task_post`).
* **`id`** *(string, conditional)*: The task identifier used in GET requests to retrieve results for asynchronously processed tasks.
* **`00000000-0000-0000-0000-000000000000`** *(string, optional)*: A dummy task ID used to retrieve a complete sample payload showing all available features for a specific SERP endpoint.

### Constraints
* **Rate Limits**: Maximum of 2,000 API calls per minute.
* **POST Task Limit**: Up to 100 tasks per POST request (compared to the production "Live" method limit of 1 task per POST request).
* **Data Validity**: All responses returned within the sandbox environment contain simulated/dummy data.
