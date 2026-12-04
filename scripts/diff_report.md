# Surge Rule Diff Report
Generated: 2026-12-04T19:44:52.660821

## Summary

| Metric | Count |
|--------|-------|
| Files changed | 3 |
| Rules added | 19 |
| Rules removed | 1 |
| Source attribution changed | 0 |

## Per-File Changes

| File | Prev | Curr | Added | Removed | Source Δ |
|------|------|------|-------|---------|----------|
| Apple.list | 1362 | 1363 | +2 | -1 | ~0 |
| Global.list | 24594 | 24610 | +16 | -0 | ~0 |
| Microsoft.list | 473 | 474 | +1 | -0 | ~0 |

## Apple.list

**Added: 2** (showing first 2)
```
  + [Manual Rules] 2474306aa10d  AND,((DOMAIN-SUFFIX,safebrowsing.apple),(NOT,((DOMAIN,token.safebrowsing.apple))))
  + [Manual Rules] c629e85ea024  DOMAIN-SUFFIX,ampaeservices.com
```

**Removed: 1** (showing first 1)
```
  - [blackmatrix7 Apple] b4d6ca05cee5  DOMAIN-SUFFIX,safebrowsing.apple
```

## Global.list

**Added: 16** (showing first 16)
```
  + [Manual Rules] 1700dd36529f  DOMAIN-SUFFIX,lowendrack.com
  + [Manual Rules] 20648deb272c  DOMAIN-SUFFIX,ipfinal.com
  + [Manual Rules] 22f204ddb269  DOMAIN-SUFFIX,pmv.sh
  + [Manual Rules] 28674ab58261  DOMAIN,api-flowercloud.com
  + [Manual Rules] 28cc04e69957  DOMAIN-SUFFIX,gamer.org
  + [Manual Rules] 34eb7189ccd1  DOMAIN-SUFFIX,braze-images.com
  + [Manual Rules] 3b7e98e10a6c  DOMAIN,token.safebrowsing.apple
  + [Manual Rules] 3cb250a71e48  DOMAIN-SUFFIX,captcha-delivery.com
  + [Manual Rules] 525c5f71aa09  DOMAIN-SUFFIX,flowercloud.net
  + [Manual Rules] 6a2b0f631e33  DOMAIN-SUFFIX,ippure.com
  + [Manual Rules] 7816ae53dbe0  DOMAIN-SUFFIX,mojeek.com
  + [Manual Rules] 7cb3f107af2a  DOMAIN-SUFFIX,pickmyvps.com
  + [Manual Rules] 8df2252d9806  DOMAIN,cacerts.digicert.com
  + [Manual Rules] a3dd30a7511e  DOMAIN-SUFFIX,ip-api.com
  + [Manual Rules] a61e95969b3b  DOMAIN-SUFFIX,leikwanhost.com
  + [Manual Rules] b433d6df1ce3  DOMAIN-SUFFIX,fontshare.com
```

## Microsoft.list

**Added: 1** (showing first 1)
```
  + [Manual Rules] 3d4740520f2d  DOMAIN-SUFFIX,officeppe.com
```
