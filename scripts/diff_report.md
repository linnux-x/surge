# Surge Rule Diff Report
Generated: 2026-12-08T13:14:36.867454

## Summary

| Metric | Count |
|--------|-------|
| Files changed | 9 |
| Rules added | 0 |
| Rules removed | 28 |
| Source attribution changed | 0 |

## Per-File Changes

| File | Prev | Curr | Added | Removed | Source Δ |
|------|------|------|-------|---------|----------|
| ChinaMedia.list | 343 | 338 | +0 | -5 | ~0 |
| Disney.list | 142 | 140 | +0 | -2 | ~0 |
| GlobalMedia.list | 1256 | 1244 | +0 | -12 | ~0 |
| HKMedia.list | 27 | 23 | +0 | -4 | ~0 |
| Netflix.list | 28 | 27 | +0 | -1 | ~0 |
| Spotify.list | 29 | 28 | +0 | -1 | ~0 |
| TWMedia.list | 21 | 20 | +0 | -1 | ~0 |
| Telegram.list | 39 | 38 | +0 | -1 | ~0 |
| USMedia.list | 33 | 32 | +0 | -1 | ~0 |

## ChinaMedia.list

**Removed: 5** (showing first 5)
```
  - [blackmatrix7 ChinaMedia] 1317f5fe6bd5  PROCESS-NAME,com.bilibili.comic
  - [blackmatrix7 ChinaMedia] 2519b791c3fa  PROCESS-NAME,com.bilibili.app.in
  - [blackmatrix7 ChinaMedia] ab04056c358a  PROCESS-NAME,tv.danmaku.bili
  - [blackmatrix7 ChinaMedia] e76f15d0e38c  PROCESS-NAME,com.bilibili.app.blue
  - [blackmatrix7 ChinaMedia] f22a9a8e8086  PROCESS-NAME,tv.danmaku.bilibilihd
```

## Disney.list

**Removed: 2** (showing first 2)
```
  - [blackmatrix7 Disney] 0f8ab3cb58f3  PROCESS-NAME,com.disney.datg.videoplatforms.android.abc
  - [blackmatrix7 Disney] f107dc1fd676  PROCESS-NAME,com.disney.disneyplus
```

## GlobalMedia.list

**Removed: 12** (showing first 12)
```
  - [SukkaW Stream] 164d6caaf9da  PROCESS-NAME,com.hktve.viutv
  - [blackmatrix7 GlobalMedia] 330b25e0b1ae  PROCESS-NAME,com.vuclip.viu
  - [SukkaW Stream] 4b79d93a30ad  PROCESS-NAME,com.tencent.ibg.joox
  - [blackmatrix7 GlobalMedia] 62fa4d62ca24  PROCESS-NAME,com.viu.pad
  - [SukkaW Stream] 74e63db43f57  PROCESS-NAME,com.hulu.plus
  - [SukkaW Stream] 7ddbccefbd67  PROCESS-NAME,tv.twitch.android.app
  - [SukkaW Stream] 839b197a5047  PROCESS-NAME,com.amazon.avod.thirdpartyclient
  - [SukkaW Stream] 83f2d78aaf5c  PROCESS-NAME,com.netflix.mediaclient
  - [SukkaW Stream] 8d7a9c71c1a8  PROCESS-NAME,com.twgood.android
  - [blackmatrix7 GlobalMedia] b097cf554dec  PROCESS-NAME,com.viu.phone
  - [Manual Rules] b21fa1a4dc84  PROCESS-NAME,com.bilibili.comic.intl
  - [SukkaW Stream] c7ea69824750  PROCESS-NAME,com.linecorp.linetv
```

## HKMedia.list

**Removed: 4** (showing first 4)
```
  - [SukkaW Stream HK] 164d6caaf9da  PROCESS-NAME,com.hktve.viutv
  - [SukkaW Stream HK] 330b25e0b1ae  PROCESS-NAME,com.vuclip.viu
  - [SukkaW Stream HK] 62fa4d62ca24  PROCESS-NAME,com.viu.pad
  - [SukkaW Stream HK] b097cf554dec  PROCESS-NAME,com.viu.phone
```

## Netflix.list

**Removed: 1** (showing first 1)
```
  - [blackmatrix7 Netflix] 83f2d78aaf5c  PROCESS-NAME,com.netflix.mediaclient
```

## Spotify.list

**Removed: 1** (showing first 1)
```
  - [blackmatrix7 Spotify] 8c19017d2809  PROCESS-NAME,com.spotify.music
```

## TWMedia.list

**Removed: 1** (showing first 1)
```
  - [SukkaW Stream TW] c7ea69824750  PROCESS-NAME,com.linecorp.linetv
```

## Telegram.list

**Removed: 1** (showing first 1)
```
  - [Manual Rules] b00bf63e31ac  AND,((PROCESS-NAME,telegram-desktop),(NOT,((OR,((DOMAIN,dns.google),(DOMAIN,dns.google.com),(IP-CIDR,8.8.8.8/32,no-resolve),(IP-CIDR,8.8.4.4/32,no-resolve),(IP-CIDR6,2001:4860:4860::8888/128,no-resolve),(IP-CIDR6,2001:4860:4860::8844/128,no-resolve))))))
```

## USMedia.list

**Removed: 1** (showing first 1)
```
  - [SukkaW Stream US] 74e63db43f57  PROCESS-NAME,com.hulu.plus
```
