# Surge Rule Diff Report
Generated: 2026-12-16T20:17:11.135044

## Summary

| Metric | Count |
|--------|-------|
| Files changed | 4 |
| Rules added | 1 |
| Rules removed | 9 |
| Source attribution changed | 0 |

## Per-File Changes

| File | Prev | Curr | Added | Removed | Source Δ |
|------|------|------|-------|---------|----------|
| Apple.list | 38 | 36 | +0 | -2 | ~0 |
| Apple_CN.list | 245 | 240 | +0 | -5 | ~0 |
| Download.list | 79 | 80 | +1 | -0 | ~0 |
| GlobalMedia.list | 594 | 592 | +0 | -2 | ~0 |

## Apple.list

**Removed: 2** (showing first 2)
```
  - [Manual Rules] 0d5c27e6148e  DOMAIN,push-apple.com.akadns.net
  - [Manual Rules] a54c02c2df09  DOMAIN,courier-push-apple.com.akadns.net
```

## Apple_CN.list

**Removed: 5** (showing first 5)
```
  - [SukkaW Apple CDN] 62111e9a69e2  DOMAIN-SUFFIX,init-p01md-lb.push-apple.com.akadns.net
  - [SukkaW Apple CDN] 921f0bdafbc8  DOMAIN-SUFFIX,init-p01st-lb.push-apple.com.akadns.net
  - [SukkaW Apple CDN] 9801be7ecc23  DOMAIN-SUFFIX,init-s01st-lb.push-apple.com.akadns.net
  - [Manual Rules] a03115c97e62  DOMAIN,init-p01st.push.apple.com
  - [Manual Rules] ceab03dfbe39  DOMAIN,init-s01st.push.apple.com
```

## Download.list

**Added: 1** (showing first 1)
```
  + [Manual Rules] d95486b2a808  DOMAIN,edgedl.me.gvt1.com
```

## GlobalMedia.list

**Removed: 2** (showing first 2)
```
  - [Manual Rules] 77627133e378  IP-ASN,40027,no-resolve
  - [Manual Rules] 928097bfb6c2  IP-ASN,2906,no-resolve
```
