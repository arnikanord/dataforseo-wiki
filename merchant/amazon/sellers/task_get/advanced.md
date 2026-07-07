---
type: Concept
title: Merchant - Amazon - Sellers - Task get - Advanced
description: Documentation for Merchant - Amazon - Sellers - Task get - Advanced
resource: https://docs.dataforseo.com/v3/merchant/amazon/sellers/task_get/advanced
tags: [merchant, amazon, sellers, task_get, advanced]
timestamp: 2026-07-05T19:03:25.514Z
---
<!-- AUTO:breadcrumbs -->
Up: [amazon overview](../../overview.md) · [merchant overview](../../../overview.md) · [index](../../../../index.md)
<!-- /AUTO:breadcrumbs -->

### Amazon Sellers Results API

This API endpoint retrieves details about sellers offering a specified product on Amazon by using a unique task identifier. The returned data provides deep insights into each seller, including product conditions, pricing, shipment options, and seller rating details.

---

### API Endpoint

* **HTTP Method:** `GET`
* **Production URL:** `https://api.dataforseo.com/v3/merchant/amazon/sellers/task_get/advanced/$id`
* **Sandbox URL:** `https://sandbox.dataforseo.com/v3/merchant/amazon/sellers/task_get/advanced/00000000-0000-0000-0000-000000000000`

---

### Important Request Parameters

| Parameter | Type | Required | Description / Constraints |
| :--- | :--- | :--- | :--- |
| `id` | string | **Yes** | The unique task identifier in **UUID** format. You can retrieve results for free using this ID for up to **30 days** after creating the task. |

---

### Important Response Fields

| Field Name | Type | Description |
| :--- | :--- | :--- |
| `tasks.result.asin` | string | The Amazon Standard Identification Number (ASIN) associated with the task. |
| `tasks.result.items` | array | Contains structured search engine results page (SERP) items, classified as either `amazon_seller_main_item` or `amazon_seller_item`. |
| `items.seller_name` | string | The business name of the merchant listing the product. |
| `items.price` | object | Details the product's pricing data, covering `current` (discounted) price, `regular` price, and voucher details. |
| `items.rating` | object | Seller's average score out of `rating_max` and the total number of feedback votes (`votes_count`). |
| `items.delivery_info` | object | Shipping detail metrics including delivery date ranges (`delivery_date_from` to `delivery_date_to`) and specific delivery fees. |

<!-- AUTO:sibling-links -->
## Related methods

- [live · advanced](../live/advanced.md)
- [live · html](../live/html.md)
- [task get · html](html.md)
- [task post](../task_post.md)
- [tasks ready](../tasks_ready.md)
<!-- /AUTO:sibling-links -->
