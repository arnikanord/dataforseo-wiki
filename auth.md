---
type: Concept
title: Auth
description: Documentation for Auth
resource: https://docs.dataforseo.com/v3/auth
tags: [auth]
timestamp: 2026-07-05T17:10:15.631Z
---
<!-- AUTO:breadcrumbs -->
Up: [index](index.md)
<!-- /AUTO:breadcrumbs -->

### Description
This API documentation details how to securely authenticate with the DataForSEO API using standard HTTP Basic Authentication. It outlines how to generate credentials from your dashboard and format them into the request header for every API call.

### Important Parameters
* **`Authorization`** *(Header)*: The required standard HTTP authentication header. It must contain the prefix `Basic ` followed by your base64-encoded `login:password` credentials.
* **`login`**: Your unique API login retrieved from the DataForSEO API Access dashboard.
* **`password`**: Your automatically generated API password, which is distinct from your main account password.

### Constraints
* Credentials **must** be sent in the `Authorization` header and cannot be passed as URL query parameters.
* Separate authentication calls to obtain session tokens are not supported; basic authentication is required for every request.
* The API login and password string must be encoded in Base64 format (e.g., `login:password` converts to `bG9naW46cGFzc3dvcmQ=`).
