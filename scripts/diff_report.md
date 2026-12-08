# Surge Rule Diff Report
Generated: 2026-12-08T16:48:34.249139

## Summary

| Metric | Count |
|--------|-------|
| Files changed | 8 |
| Rules added | 24 |
| Rules removed | 125 |
| Source attribution changed | 0 |

## Per-File Changes

| File | Prev | Curr | Added | Removed | Source Δ |
|------|------|------|-------|---------|----------|
| Apple.list | 39 | 38 | +0 | -1 | ~0 |
| Apple_CN.list | 226 | 245 | +19 | -0 | ~0 |
| China.list | 112482 | 112479 | +0 | -3 | ~0 |
| Global.list | 26014 | 26007 | +4 | -11 | ~0 |
| Google.list | 685 | 659 | +0 | -26 | ~0 |
| Microsoft.list | 464 | 447 | +0 | -17 | ~0 |
| Microsoft_CDN.list | 81 | 82 | +1 | -0 | ~0 |
| WeChat.list | 95 | 28 | +0 | -67 | ~0 |

## Apple.list

**Removed: 1** (showing first 1)
```
  - [Manual Rules] ab649c510245  DOMAIN-SUFFIX,apple.news
```

## Apple_CN.list

**Added: 19** (showing first 19)
```
  + [Manual Rules] 40b45a7a0b62  DOMAIN,gspe85-cn-ssl.ls.apple.com
  + [Manual Rules] 42a3d5093309  DOMAIN,api-edge.apps.apple.com
  + [Manual Rules] 5a7f98a811e9  DOMAIN,init.gc.apple.com
  + [Manual Rules] 66c882a4c390  DOMAIN-SUFFIX,captive.apple.com
  + [Manual Rules] 67cd5f1bb368  DOMAIN,amp-api-edge.apps.apple.com
  + [Manual Rules] 78a3a04e729a  DOMAIN,sh-pod3-smp-device.apple.com
  + [Manual Rules] 7c15114b6d00  DOMAIN,amp-api-updates.apps.apple.com
  + [Manual Rules] 8eafee3d22d3  DOMAIN,cdn-cn.apple-mapkit.com
  + [Manual Rules] 93db7170b73f  DOMAIN,tj-pod3-smp-device.apple.com
  + [Manual Rules] 9e0038d81bf1  DOMAIN,init.gc-lb.apple.com.akadns.net
  + [Manual Rules] 9e82bf67dd24  DOMAIN,sh-pod1-smp-device.apple.com
  + [Manual Rules] a03115c97e62  DOMAIN,init-p01st.push.apple.com
  + [Manual Rules] a7149228c22e  DOMAIN,amp-api-search-edge.apps.apple.com
  + [Manual Rules] cc25d3d5432c  DOMAIN,amp-api.apps.apple.com
  + [Manual Rules] ce3334223f20  DOMAIN,tj-pod2-smp-device.apple.com
  + [Manual Rules] ceab03dfbe39  DOMAIN,init-s01st.push.apple.com
  + [Manual Rules] f838382ea37c  DOMAIN,configuration.ls.apple.com
  + [Manual Rules] f8af3f0b2a06  DOMAIN,gspe12-cn-ssl.ls.apple.com
  + [Manual Rules] ff1079351626  DOMAIN,discussionschinese.apple.com
```

## China.list

**Removed: 3** (showing first 3)
```
  - [Rabbit-Spec China] 78b6a8952b7d  domain,crl-lb.apple.com.akadns.net
  - [blackmatrix7 ChinaMaxNoIP Domain] ad4f1a0f7732  DOMAIN,cn.windowssearch.com
  - [Rabbit-Spec China] dc5fa6b2b274  domain,certs-lb.apple.com.akadns.net
```

## Global.list

**Added: 4** (showing first 4)
```
  + [blackmatrix7 Global] 398285b01a56  DOMAIN-SUFFIX,kumo.com
  + [blackmatrix7 Global] 6f18bd6c49d9  DOMAIN-SUFFIX,public-trust.com
  + [blackmatrix7 Global] d0298bc73b5d  DOMAIN-SUFFIX,fabric.io
  + [blackmatrix7 Global] ec4b1f4be9ab  DOMAIN-SUFFIX,omniroot.com
```

**Removed: 11** (showing first 11)
```
  - [blackmatrix7 Global] 007c3dcffa52  IP-CIDR,203.208.43.0/24,no-resolve
  - [blackmatrix7 Global] 26247e7d3025  IP-CIDR,203.208.50.0/24,no-resolve
  - [blackmatrix7 Global] 2884460cefff  DOMAIN-SUFFIX,airport-gov-cn.com
  - [blackmatrix7 Global] 28daf08af5d7  DOMAIN-SUFFIX,longbridge.cn
  - [blackmatrix7 Global] 3a4e498930b5  DOMAIN-SUFFIX,taoil-cn.sbs
  - [blackmatrix7 Global] 7d08daced9a8  DOMAIN-SUFFIX,typcn.com
  - [blackmatrix7 Global] 829384e225b6  DOMAIN-SUFFIX,hpcodewarsbcn.com
  - [blackmatrix7 Global] 989c7929d06e  IP-CIDR,203.208.40.0/23,no-resolve
  - [blackmatrix7 Global] c2d8c953196d  IP-CIDR,203.208.39.0/24,no-resolve
  - [blackmatrix7 Global] d9b4be445e24  DOMAIN-SUFFIX,youtubecn.com
  - [blackmatrix7 Global] edcbc0e7247f  DOMAIN-SUFFIX,thaicn.com
```

## Google.list

**Removed: 26** (showing first 26)
```
  - [blackmatrix7 Google] 01b32a6f1544  DOMAIN-SUFFIX,gonglchuangl.net
  - [blackmatrix7 Google] 04608cd39900  DOMAIN-SUFFIX,doubleclick-cn.net
  - [blackmatrix7 Google] 06cf013e22e6  DOMAIN-SUFFIX,qiao-cn.com
  - [blackmatrix7 Google] 117b2b557205  DOMAIN-SUFFIX,google-analytics-cn.com
  - [blackmatrix7 Google] 13630acb3c33  DOMAIN-SUFFIX,googleapis-cn.com
  - [blackmatrix7 Google] 14914b3af992  DOMAIN-SUFFIX,gcr.io
  - [blackmatrix7 Google] 18c9c82d778a  DOMAIN-SUFFIX,gvt1-cn.com
  - [blackmatrix7 Google] 23c2ab9d9f5e  DOMAIN-SUFFIX,2mdn-cn.net
  - [blackmatrix7 Google] 25e0b341b5ec  DOMAIN-SUFFIX,admob-cn.com
  - [blackmatrix7 Google] 304802f8abad  DOMAIN-SUFFIX,googlesyndication-cn.com
  - [blackmatrix7 Google] 374f645185a3  DOMAIN-SUFFIX,googlevads-cn.com
  - [blackmatrix7 Google] 3a9a751bafda  DOMAIN-SUFFIX,gongyichuangyi.net
  - [blackmatrix7 Google] 559f3793dcac  DOMAIN-SUFFIX,doubleclick.net
  - [blackmatrix7 Google] 707d3ea2001f  DOMAIN-SUFFIX,googleoptimize-cn.com
  - [blackmatrix7 Google] 7a0cd1481ba1  DOMAIN-SUFFIX,googleapps-cn.com
  - [blackmatrix7 Google] 809af24ee490  DOMAIN-SUFFIX,app-measurement-cn.com
  - [blackmatrix7 Google] 834bfaf1d975  DOMAIN-SUFFIX,googleflights-cn.net
  - [blackmatrix7 Google] 978cd5fad29a  DOMAIN-SUFFIX,dartsearch-cn.net
  - [blackmatrix7 Google] 9f81f7d97759  DOMAIN-SUFFIX,googletagmanager-cn.com
  - [blackmatrix7 Google] a90f97f3cd1b  DOMAIN-SUFFIX,googleadservices-cn.com
  - [blackmatrix7 Google] b3e1a2170a2f  DOMAIN-SUFFIX,googlesyndication.com
  - [blackmatrix7 Google] c1484cf93bbe  DOMAIN-SUFFIX,265.com
  - [blackmatrix7 Google] d3ec12df511e  DOMAIN-SUFFIX,googletagservices-cn.com
  - [blackmatrix7 Google] d8c59cf9b48c  DOMAIN-SUFFIX,gvt2-cn.com
  - [blackmatrix7 Google] e05a5a5435cf  DOMAIN-SUFFIX,googletraveladservices-cn.com
  - [blackmatrix7 Google] e1331e8242a5  DOMAIN-SUFFIX,gstatic-cn.com
```

## Microsoft.list

**Removed: 17** (showing first 17)
```
  - [blackmatrix7 Microsoft] 05bac412f8e5  DOMAIN-SUFFIX,a122.dscg3.akamai.net
  - [blackmatrix7 Microsoft] 0c54eccc22a5  DOMAIN-SUFFIX,a767.dscg3.akamai.net
  - [blackmatrix7 Microsoft] 0dfbc10e1087  DOMAIN-SUFFIX,msxiaoice.com
  - [blackmatrix7 Microsoft] 11a1b46510b0  DOMAIN-SUFFIX,microsoftuwp.com
  - [blackmatrix7 Microsoft] 22433cea3d21  DOMAIN-SUFFIX,joinmva.com
  - [blackmatrix7 Microsoft] 398285b01a56  DOMAIN-SUFFIX,kumo.com
  - [blackmatrix7 Microsoft] 505cb0a89ef7  DOMAIN-SUFFIX,cs9.wac.phicdn.net
  - [blackmatrix7 Microsoft] 6f18bd6c49d9  DOMAIN-SUFFIX,public-trust.com
  - [blackmatrix7 Microsoft] 7d6936384652  DOMAIN-SUFFIX,msa.akadns6.net
  - [blackmatrix7 Microsoft] 8461b9e92486  DOMAIN-SUFFIX,a1158.g.akamai.net
  - [blackmatrix7 Microsoft] 87c7efba781c  DOMAIN-SUFFIX,localytics.com
  - [blackmatrix7 Microsoft] a5797a6787c9  DOMAIN-SUFFIX,msxiaobing.com
  - [blackmatrix7 Microsoft] b0f6988d66bf  DOMAIN-SUFFIX,uservoice.com
  - [blackmatrix7 Microsoft] d0298bc73b5d  DOMAIN-SUFFIX,fabric.io
  - [blackmatrix7 Microsoft] d948da477998  DOMAIN-SUFFIX,cs11.wpc.v0cdn.net
  - [blackmatrix7 Microsoft] ec4b1f4be9ab  DOMAIN-SUFFIX,omniroot.com
  - [blackmatrix7 Microsoft] fe91d07c3135  DOMAIN-SUFFIX,hockeyapp.net
```

## Microsoft_CDN.list

**Added: 1** (showing first 1)
```
  + [Manual Rules] 5b8da9f6e8f5  DOMAIN,download.microsoft.com
```

## WeChat.list

**Removed: 67** (showing first 67)
```
  - [blackmatrix7 WeChat] 07563a74cffb  IP-CIDR6,2409:8c20:818:110::/60,no-resolve
  - [blackmatrix7 WeChat] 07f3080627d2  IP-CIDR6,2408:8711:10:10::/112,no-resolve
  - [blackmatrix7 WeChat] 0adcce08a67b  IP-CIDR6,240e:ff:f100::/44,no-resolve
  - [blackmatrix7 WeChat] 0e96eadb3869  IP-CIDR6,2408:8752:0:30::/64,no-resolve
  - [blackmatrix7 WeChat] 1f457db333c9  IP-CIDR6,240e:e1:a800::/46,no-resolve
  - [blackmatrix7 WeChat] 1f65d07eabde  IP-CIDR6,2409:8c1e:8f60::/60,no-resolve
  - [blackmatrix7 WeChat] 217298330d17  IP-CIDR6,2409:8754:f111::/60,no-resolve
  - [blackmatrix7 WeChat] 245e8e34d238  IP-CIDR6,2409:8c34:d00:200::/60,no-resolve
  - [blackmatrix7 WeChat] 26743930a14b  IP-CIDR6,240e:cf:8800::/56,no-resolve
  - [blackmatrix7 WeChat] 27263d64ffd2  IP-CIDR6,2409:8c54:810:208:2d::/112,no-resolve
  - [blackmatrix7 WeChat] 2819c6646112  IP-CIDR,112.53.11.0/24,no-resolve
  - [blackmatrix7 WeChat] 2c4ac13eb208  IP-CIDR6,2409:8c54:2000:400::/60,no-resolve
  - [blackmatrix7 WeChat] 313c77e4a406  IP-CIDR6,240e:97d:2010:100::/60,no-resolve
  - [blackmatrix7 WeChat] 319f95a56f3e  IP-CIDR6,240e:96c:6400:700::/60,no-resolve
  - [blackmatrix7 WeChat] 44ab3c8d4329  IP-CIDR6,2408:8756:f50::/48,no-resolve
  - [blackmatrix7 WeChat] 44c28ba2a612  IP-CIDR6,240e:e1:aa00::/48,no-resolve
  - [blackmatrix7 WeChat] 462a90bb2c93  IP-CIDR6,2409:8c34:22a0:10::/60,no-resolve
  - [blackmatrix7 WeChat] 4df640538825  IP-CIDR6,240e:e1:a900::/48,no-resolve
  - [blackmatrix7 WeChat] 53da0216825c  IP-CIDR6,2409:8c54:871::/60,no-resolve
  - [blackmatrix7 WeChat] 55dcbfafe674  IP-CIDR6,2409:8c54:1801:10::/60,no-resolve
  - [blackmatrix7 WeChat] 56174a7dd000  IP-CIDR6,240e:97d:4:1e00::/60,no-resolve
  - [blackmatrix7 WeChat] 5a4343d67330  IP-CIDR6,2409:8c34:2220:20::/60,no-resolve
  - [blackmatrix7 WeChat] 622226928640  IP-CIDR6,2409:8c54:1050:10::/112,no-resolve
  - [blackmatrix7 WeChat] 648c5005dc5b  IP-CIDR,111.30.160.0/20,no-resolve
  - [blackmatrix7 WeChat] 64b59b0b2836  IP-CIDR6,240e:965:802:620::/60,no-resolve
  - [blackmatrix7 WeChat] 656bff24bdb9  IP-CIDR6,240e:97c:18:601::/64,no-resolve
  - [blackmatrix7 WeChat] 6768e4f8a8ef  IP-CIDR6,2409:8c5c:110:63::/72,no-resolve
  - [blackmatrix7 WeChat] 69f1edf307c5  IP-CIDR6,2408:8752:0:2:30::/112,no-resolve
  - [blackmatrix7 WeChat] 6c0371e41b37  IP-CIDR6,2409:8702:4860:10::/112,no-resolve
  - [blackmatrix7 WeChat] 6fa46e0a9275  IP-CIDR6,2409:8c54:1821:70::/60,no-resolve
  - [blackmatrix7 WeChat] 710dbbb63764  IP-CIDR6,2402:4e00:8020:101::2:0/112,no-resolve
  - [blackmatrix7 WeChat] 72ad26f4e71d  IP-CIDR6,240e:97c:18:910::/60,no-resolve
  - [blackmatrix7 WeChat] 72afbdfde793  IP-CIDR6,2402:4e00:8010::/112,no-resolve
  - [blackmatrix7 WeChat] 7487950567b4  IP-CIDR6,2409:8c1e:8f60:bb::/72,no-resolve
  - [blackmatrix7 WeChat] 7c92aa568d72  IP-CIDR6,240e:97f:3000:1102::/64,no-resolve
  - [blackmatrix7 WeChat] 87aec3cb6ac7  IP-CIDR6,240e:928:1400:10::/112,no-resolve
  - [blackmatrix7 WeChat] 906905b95ef1  IP-CIDR6,240e:f7:a070:100::/60,no-resolve
  - [blackmatrix7 WeChat] 915b631141cc  IP-CIDR6,2409:8c54:1003:10::/112,no-resolve
  - [blackmatrix7 WeChat] 98171bd45a3f  IP-CIDR6,240e:e9:6003::/48,no-resolve
  - [blackmatrix7 WeChat] 9ea80528dfd1  IP-CIDR6,2408:8763:0:200::/60,no-resolve
  - [blackmatrix7 WeChat] 9f0bd6fb9f03  IP-CIDR,112.53.20.0/24,no-resolve
  - [blackmatrix7 WeChat] a2bcc820bb91  IP-CIDR6,240e:f7:4f00:1f10::/60,no-resolve
  - [blackmatrix7 WeChat] a5da9b75c8d7  IP-CIDR6,2408:8756:3af0:2013::/112,no-resolve
  - [blackmatrix7 WeChat] a6571bb55acb  IP-CIDR6,2409:8c1e:75b0:1010::/112,no-resolve
  - [blackmatrix7 WeChat] a96e569f1800  IP-CIDR6,2409:8c38:80:150::/72,no-resolve
  - [blackmatrix7 WeChat] b2a516f7872b  IP-CIDR6,2409:8c50:2400::/60,no-resolve
  - [blackmatrix7 WeChat] b47f77386d86  IP-CIDR6,240e:97c:2f::/60,no-resolve
  - [blackmatrix7 WeChat] bb267b2c9b01  IP-CIDR6,2408:8752:0:f::/64,no-resolve
  - [blackmatrix7 WeChat] bf4c92296538  IP-CIDR6,2408:8752:0:10::/60,no-resolve
  - [blackmatrix7 WeChat] bff43cb6ac8e  IP-CIDR6,2402:4e00:1430:2264:0:9467::/96,no-resolve
  - [blackmatrix7 WeChat] c3bfe82cd41c  IP-CIDR6,2409:8c54:5100::/56,no-resolve
  - [blackmatrix7 WeChat] c75ac6dd2476  IP-CIDR6,2409:8c50:a00:2122::/72,no-resolve
  - [blackmatrix7 WeChat] c7799d5f37da  IP-CIDR6,2408:8756:2cff:10::/60,no-resolve
  - [blackmatrix7 WeChat] c8465174d849  IP-CIDR6,2409:8c54:2800:9110::/60,no-resolve
  - [blackmatrix7 WeChat] c859a5e3fd23  IP-CIDR6,2409:8c02:24c:45::/72,no-resolve
  - [blackmatrix7 WeChat] cb1508315410  IP-CIDR6,240e:ff:9018:100::/60,no-resolve
  - [blackmatrix7 WeChat] cc28e0dabd81  IP-CIDR6,2402:4e00:1020:10fb:0:9466::/112,no-resolve
  - [blackmatrix7 WeChat] ccbb3ff2b24a  IP-CIDR6,2408:80f1:21::/48,no-resolve
  - [blackmatrix7 WeChat] ce84db136592  IP-CIDR6,2408:8756:3af0:10::/112,no-resolve
  - [blackmatrix7 WeChat] d62efd4ef212  IP-CIDR6,2409:8c1e:8fd0::/56,no-resolve
  - [blackmatrix7 WeChat] d9fd42b19fbf  IP-CIDR6,2408:8756:2cf2:19::/112,no-resolve
  - [blackmatrix7 WeChat] e04e7c55d292  IP-CIDR6,2402:4e00:1900:1700:0:9554:1ad0:140a/128,no-resolve
  - [blackmatrix7 WeChat] ecd2531c4844  IP-CIDR6,2409:8c54:1003:1019::/112,no-resolve
  - [blackmatrix7 WeChat] f31e4c454bec  IP-CIDR6,240e:95c:2003:20::/60,no-resolve
  - [blackmatrix7 WeChat] f5b69a7aef3e  IP-CIDR6,2409:8c1e:75b0:13::/112,no-resolve
  - [blackmatrix7 WeChat] f74f393992f1  IP-CIDR6,240e:93c:8:10::/60,no-resolve
  - [blackmatrix7 WeChat] fca7dc6c2b15  IP-CIDR6,2408:80f1:31::/48,no-resolve
```
