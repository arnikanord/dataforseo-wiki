---
type: Concept
title: Ai optimization - Chat gpt - Llm responses - Task get
description: Documentation for Ai optimization - Chat gpt - Llm responses - Task get
resource: https://docs.dataforseo.com/v3/ai_optimization/chat_gpt/llm_responses/task_get
tags: [ai_optimization, chat_gpt, llm_responses, task_get]
timestamp: 2026-07-05T18:00:36.017Z
---
<!-- AUTO:breadcrumbs -->
Up: [llm responses overview](overview.md) · [ai optimization overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API endpoint retrieves structured AI responses from a specific Chat GPT model using a previously created task identifier. Output data contains token usage metrics, LLM reasoning steps, generated content, and web-search reference annotations if web search was enabled.

---

### Important Parameters

#### Request Parameters
*   **`id`** *(string, Required)*: A unique task identifier in UUID format. It must be appended directly to the URL path to retrieve the results.

#### Key Response Fields
*   **`model_name`** *(string)*: The name of the specific AI model used to generate the response.
*   **`money_spent`** *(float)*: The actual API token cost charged in USD by the third-party AI provider.
*   **`items`** *(array)*: Contains the core generated output, split by `reasoning` chains and main text `message` sections.
*   **`annotations`** *(array)*: Source citations containing `title` and `url` references, populated if `web_search` was active.

---

### Constraints
*   **Task Validity**: Results are available for retrieval for a maximum of **30 days** after the task is posted.
*   **Completion Timeout**: Standard tasks can take up to **72 hours** to process. If they exceed this window, they are marked as failed and the $0.01 advance is refunded.
*   **Account Balance**: Results cannot be retrieved if the user's account balance is negative, even if the task was completed successfully.

<!-- AUTO:sibling-links -->
## Related methods

- [overview](overview.md)
- [live](live.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
