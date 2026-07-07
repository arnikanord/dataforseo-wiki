---
type: Concept
title: Business data - Google - Questions and answers - Task get
description: Documentation for Business data - Google - Questions and answers - Task get
resource: https://docs.dataforseo.com/v3/business_data/google/questions_and_answers/task_get
tags: [business_data, google, questions_and_answers, task_get]
timestamp: 2026-07-05T19:27:45.812Z
---
<!-- AUTO:breadcrumbs -->
Up: [google overview](../overview.md) · [business data overview](../../overview.md) · [index](../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This endpoint retrieves comprehensive queries, responses, and associated metadata for a specific Google My Business entity using a previously generated task identifier. It allows users to access detailed questions, answers, user profiles, and timestamps for up to 30 days after setting the task.

### Key Parameters

* **`id`** *(path parameter, string, required)*: The unique task identifier in UUID format returned when the task was initially set.

### Constraints

* **Validity Period**: Results can only be requested and retrieved within **30 days** of task creation.
* **Maximum Answers**: The API returns a maximum of **5 answers** (`google_business_answer_element` items) for each question.
* **Sandbox Testing**: Free testing of dummy data can only be accessed using the static UUID: `00000000-0000-0000-0000-000000000000`.

<!-- AUTO:sibling-links -->
## Related methods

- [live](live.md)
- [task post](task_post.md)
- [tasks ready](tasks_ready.md)
<!-- /AUTO:sibling-links -->
