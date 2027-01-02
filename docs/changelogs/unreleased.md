---
{
    "type": "changelog",
    "hidden": true
}
---

## Fixed

* HTTP/1.1: Fixed some cleanup stuff that could theoretically be problematic in the future. Right now, the resetting at a request level is aggresive enough that it's unlikely to come up
* HTTP/1.1: Better error handling on invalid methods
