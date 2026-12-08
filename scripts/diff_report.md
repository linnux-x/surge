# Surge Rule Diff Report
Generated: 2026-12-08T12:03:29.309484

## Summary

| Metric | Count |
|--------|-------|
| Files changed | 6 |
| Rules added | 1782 |
| Rules removed | 5334 |
| Source attribution changed | 41 |

## Per-File Changes

| File | Prev | Curr | Added | Removed | Source Δ |
|------|------|------|-------|---------|----------|
| AI.list | 432 | 876 | +444 | -0 | ~0 |
| Apple.list | 1363 | 39 | +0 | -1324 | ~29 |
| Download.list | 1613 | 79 | +0 | -1534 | ~12 |
| Global.list | 24610 | 25948 | +1338 | -0 | ~0 |
| GlobalMedia.list | 2138 | 1256 | +0 | -882 | ~0 |
| Speedtest.list | 1720 | 126 | +0 | -1594 | ~0 |

## AI.list

**Added: 444** (showing first 100)
```
  + [OpenAI ChatGPT Voice] 003db6211d33  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.25.136.71/32,no-resolve))
  + [OpenAI ChatGPT Voice] 0067f5836b50  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,4.151.125.58/32,no-resolve))
  + [OpenAI ChatGPT Voice] 010f7a23069e  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.168.16.99/32,no-resolve))
  + [OpenAI ChatGPT Voice] 0227523d3db5  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,57.154.51.173/32,no-resolve))
  + [OpenAI ChatGPT Voice] 039eeff95b08  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.165.158.214/32,no-resolve))
  + [OpenAI ChatGPT Voice] 040160cb39b2  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,172.196.43.61/32,no-resolve))
  + [OpenAI ChatGPT Voice] 04d9b409ff1a  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.118.36.228/32,no-resolve))
  + [OpenAI ChatGPT Voice] 04f499370cdf  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,138.91.23.93/32,no-resolve))
  + [OpenAI ChatGPT Voice] 054017db361c  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,4.201.104.14/32,no-resolve))
  + [OpenAI ChatGPT Voice] 05a3188ea936  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.211.100.168/32,no-resolve))
  + [OpenAI ChatGPT Voice] 05f4ca2527fd  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,4.151.200.38/32,no-resolve))
  + [OpenAI ChatGPT Voice] 066b5dd965a0  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.125.138.65/32,no-resolve))
  + [OpenAI ChatGPT Voice] 071276f09dcb  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,172.204.26.187/32,no-resolve))
  + [OpenAI ChatGPT Voice] 07426844093a  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,191.232.190.216/32,no-resolve))
  + [OpenAI ChatGPT Voice] 07887c6eea1d  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.219.124.186/32,no-resolve))
  + [OpenAI ChatGPT Voice] 08533a4a0e9e  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,74.7.32.33/32,no-resolve))
  + [OpenAI ChatGPT Voice] 0a55b9e9f925  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.203.144.245/32,no-resolve))
  + [OpenAI ChatGPT Voice] 0a5e49d4905c  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,4.197.185.255/32,no-resolve))
  + [OpenAI ChatGPT Voice] 0a760c4238f1  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,52.243.62.231/32,no-resolve))
  + [OpenAI ChatGPT Voice] 0ab19081873e  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.69.27.102/32,no-resolve))
  + [OpenAI ChatGPT Voice] 0b270a477f15  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,134.138.48.99/32,no-resolve))
  + [OpenAI ChatGPT Voice] 0ba4031674f0  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.215.51.56/32,no-resolve))
  + [OpenAI ChatGPT Voice] 0c46b12537cf  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,172.204.26.194/32,no-resolve))
  + [OpenAI ChatGPT Voice] 0cda6d95a685  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,158.158.35.12/32,no-resolve))
  + [OpenAI ChatGPT Voice] 0da01a5bd008  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.98.94.72/32,no-resolve))
  + [OpenAI ChatGPT Voice] 0fad01020a15  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.66.44.126/32,no-resolve))
  + [OpenAI ChatGPT Voice] 0fd0d46604e5  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,172.173.91.17/32,no-resolve))
  + [OpenAI ChatGPT Voice] 0fe17eb7930e  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,52.140.124.30/32,no-resolve))
  + [OpenAI ChatGPT Voice] 10c2d4e04824  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,9.160.163.154/32,no-resolve))
  + [OpenAI ChatGPT Voice] 12df60c4d103  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,4.242.133.59/32,no-resolve))
  + [OpenAI ChatGPT Voice] 131328ae9781  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.127.120.244/32,no-resolve))
  + [OpenAI ChatGPT Voice] 131a82953220  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,172.203.39.49/32,no-resolve))
  + [OpenAI ChatGPT Voice] 1376c1b1eaa1  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,52.237.113.253/32,no-resolve))
  + [OpenAI ChatGPT Voice] 1416b2ceec7b  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.61.69.127/32,no-resolve))
  + [OpenAI ChatGPT Voice] 1444232bd9fd  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.213.73.163/32,no-resolve))
  + [OpenAI ChatGPT Voice] 14c813c11f0e  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.197.177.17/32,no-resolve))
  + [OpenAI ChatGPT Voice] 15388702eeec  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,70.153.147.96/32,no-resolve))
  + [OpenAI ChatGPT Voice] 169173e87152  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.219.109.3/32,no-resolve))
  + [OpenAI ChatGPT Voice] 179ef1a52a12  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.194.216.186/32,no-resolve))
  + [OpenAI ChatGPT Voice] 186dbb59a15f  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,9.160.35.238/32,no-resolve))
  + [OpenAI ChatGPT Voice] 1a5a68c2e18e  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,68.155.152.41/32,no-resolve))
  + [OpenAI ChatGPT Voice] 1ace2eee6ae4  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,51.116.89.102/32,no-resolve))
  + [OpenAI ChatGPT Voice] 1b37b22076ac  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,172.202.23.232/32,no-resolve))
  + [OpenAI ChatGPT Voice] 1b3a480dd93f  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.89.101.223/32,no-resolve))
  + [OpenAI ChatGPT Voice] 1b49988575dd  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,13.71.25.29/32,no-resolve))
  + [OpenAI ChatGPT Voice] 1b6b90d91e6f  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.9.6.44/32,no-resolve))
  + [OpenAI ChatGPT Voice] 1e8c90e51c50  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.196.195.248/32,no-resolve))
  + [OpenAI ChatGPT Voice] 1ebd66a3e569  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,74.248.120.121/32,no-resolve))
  + [OpenAI ChatGPT Voice] 1fbe96922dc8  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,9.205.94.184/32,no-resolve))
  + [OpenAI ChatGPT Voice] 213cba52221d  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,4.155.146.196/32,no-resolve))
  + [OpenAI ChatGPT Voice] 21b781bf6085  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.225.156.200/32,no-resolve))
  + [OpenAI ChatGPT Voice] 21fd845e331a  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,85.211.193.130/32,no-resolve))
  + [OpenAI ChatGPT Voice] 2200419be158  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,9.205.159.128/32,no-resolve))
  + [OpenAI ChatGPT Voice] 22049bf7c02d  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,51.57.68.153/32,no-resolve))
  + [OpenAI ChatGPT Voice] 2212385cfc2a  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,172.184.136.176/32,no-resolve))
  + [OpenAI ChatGPT Voice] 223217497295  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.234.111.90/32,no-resolve))
  + [OpenAI ChatGPT Voice] 223661aedfb6  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,172.204.24.194/32,no-resolve))
  + [OpenAI ChatGPT Voice] 230e52d8afce  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,51.107.168.125/32,no-resolve))
  + [OpenAI ChatGPT Voice] 232efd68fbd9  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,134.138.48.156/32,no-resolve))
  + [OpenAI ChatGPT Voice] 23338e5cc0ba  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.171.138.58/32,no-resolve))
  + [OpenAI ChatGPT Voice] 23e483c741c1  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.113.195.227/32,no-resolve))
  + [OpenAI ChatGPT Voice] 2472e1a80e51  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,52.150.164.49/32,no-resolve))
  + [OpenAI ChatGPT Voice] 248cfea80942  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,130.131.242.81/32,no-resolve))
  + [OpenAI ChatGPT Voice] 25382918f424  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,9.205.159.144/32,no-resolve))
  + [OpenAI ChatGPT Voice] 254319ebd51e  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.205.234.64/32,no-resolve))
  + [OpenAI ChatGPT Voice] 259c26bcdc2b  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,9.205.94.183/32,no-resolve))
  + [OpenAI ChatGPT Voice] 25db7a43739a  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,72.146.20.246/32,no-resolve))
  + [OpenAI ChatGPT Voice] 2683ce40adb9  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,134.138.49.186/32,no-resolve))
  + [OpenAI ChatGPT Voice] 2700baab159d  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,51.105.39.183/32,no-resolve))
  + [OpenAI ChatGPT Voice] 2751c22cd6bb  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,158.158.96.28/32,no-resolve))
  + [OpenAI ChatGPT Voice] 27d89da8f512  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.113.199.182/32,no-resolve))
  + [OpenAI ChatGPT Voice] 29975eeedade  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.211.207.196/32,no-resolve))
  + [OpenAI ChatGPT Voice] 2a2a1867bccd  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,68.221.176.216/32,no-resolve))
  + [OpenAI ChatGPT Voice] 2aea9e03b279  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,85.211.195.125/32,no-resolve))
  + [OpenAI ChatGPT Voice] 2b308370fbb0  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.125.96.144/32,no-resolve))
  + [OpenAI ChatGPT Voice] 2b701e465c2f  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,172.166.108.88/32,no-resolve))
  + [OpenAI ChatGPT Voice] 2c361b78199b  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,9.205.248.42/32,no-resolve))
  + [OpenAI ChatGPT Voice] 2c8ce2407d20  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.236.64.56/32,no-resolve))
  + [OpenAI ChatGPT Voice] 2d5a060dd0a5  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,52.253.109.199/32,no-resolve))
  + [OpenAI ChatGPT Voice] 2dd1623fdcbf  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.215.254.178/32,no-resolve))
  + [OpenAI ChatGPT Voice] 2def2ea1d511  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.89.130.145/32,no-resolve))
  + [OpenAI ChatGPT Voice] 2e03985dd1ff  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.226.89.95/32,no-resolve))
  + [OpenAI ChatGPT Voice] 2e2751df9ced  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.42.209.232/32,no-resolve))
  + [OpenAI ChatGPT Voice] 2e5f8cdbe69a  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,128.24.89.254/32,no-resolve))
  + [OpenAI ChatGPT Voice] 2f90b97043fb  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.207.202.126/32,no-resolve))
  + [OpenAI ChatGPT Voice] 315cf1f0160b  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,85.211.247.9/32,no-resolve))
  + [OpenAI ChatGPT Voice] 3250017c2c52  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.168.48.117/32,no-resolve))
  + [OpenAI ChatGPT Voice] 327fe8306c22  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,4.151.178.112/32,no-resolve))
  + [OpenAI ChatGPT Voice] 33784d8ab23c  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,134.138.48.201/32,no-resolve))
  + [OpenAI ChatGPT Voice] 349367ed5460  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,52.148.5.163/32,no-resolve))
  + [OpenAI ChatGPT Voice] 3645fc27640f  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.214.225.136/32,no-resolve))
  + [OpenAI ChatGPT Voice] 37bcc11a8496  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.207.197.123/32,no-resolve))
  + [OpenAI ChatGPT Voice] 380ca8d2d6c8  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,4.246.114.35/32,no-resolve))
  + [OpenAI ChatGPT Voice] 3897a682082d  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,4.225.200.166/32,no-resolve))
  + [OpenAI ChatGPT Voice] 395686c30728  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.219.100.169/32,no-resolve))
  + [OpenAI ChatGPT Voice] 3b1ddeedffbd  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,13.78.198.12/32,no-resolve))
  + [OpenAI ChatGPT Voice] 3c563bb9ea23  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,4.151.204.68/32,no-resolve))
  + [OpenAI ChatGPT Voice] 3c95ddef5563  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,172.200.47.199/32,no-resolve))
  + [OpenAI ChatGPT Voice] 3d97ddfa7429  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,85.211.180.16/32,no-resolve))
  + [OpenAI ChatGPT Voice] 3ef81e052db1  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,74.248.35.102/32,no-resolve))
  ... and 344 more
```

## Apple.list

**Removed: 1324** (showing first 100)
```
  - [blackmatrix7 Apple] 0062ecbe624e  DOMAIN-SUFFIX,imoviestage.com
  - [blackmatrix7 Apple] 008e79bbfdd2  DOMAIN-SUFFIX,beatsoutlet.net
  - [blackmatrix7 Apple] 021bd0d801f6  DOMAIN-SUFFIX,beatsheadphonesonline.com
  - [blackmatrix7 Apple] 0250074265ae  DOMAIN-SUFFIX,discountbeatsbydre-us.com
  - [blackmatrix7 Apple] 02667ff9e998  DOMAIN-SUFFIX,itunesstore.co
  - [blackmatrix7 Apple] 0269b28e97b5  DOMAIN-SUFFIX,applestore.cc
  - [blackmatrix7 Apple] 02734a63d94b  DOMAIN-SUFFIX,iphone5casescovers.com
  - [blackmatrix7 Apple] 02883a078462  DOMAIN-SUFFIX,quicktime.eu
  - [blackmatrix7 Apple] 02b39c01a343  DOMAIN-SUFFIX,cheapbeatsbydremonster.com
  - [blackmatrix7 Apple] 02db85da65bd  DOMAIN-SUFFIX,monsterbeatsnegozi.net
  - [blackmatrix7 Apple] 02f8433b4115  DOMAIN-SUFFIX,headphones-outlet-online.com
  - [blackmatrix7 Apple] 03053cfbc08f  DOMAIN-SUFFIX,beatsstudiosite.com
  - [blackmatrix7 Apple] 03b480238896  DOMAIN-SUFFIX,macreach.com
  - [blackmatrix7 Apple] 03d06dd36e14  DOMAIN-SUFFIX,mach-os.net
  - [blackmatrix7 Apple] 03ff0570500d  DOMAIN-SUFFIX,itunes.co
  - [blackmatrix7 Apple] 044f52c4b9e2  DOMAIN-SUFFIX,applemusic.co
  - [blackmatrix7 Apple] 0488b8e3d5d3  DOMAIN-SUFFIX,imovie.eu
  - [blackmatrix7 Apple] 048f449049d8  DOMAIN-SUFFIX,darwinsource.org
  - [blackmatrix7 Apple] 04ac1a0affba  DOMAIN-SUFFIX,icloud.se
  - [blackmatrix7 Apple] 04c68df85ebe  DOMAIN-SUFFIX,ipod.no
  - [blackmatrix7 Apple] 04c749baedfe  DOMAIN-SUFFIX,monsterbeatssydneyaustralia.com
  - [blackmatrix7 Apple] 04c813d7ccda  DOMAIN-SUFFIX,beats4outlets.com
  - [blackmatrix7 Apple] 04cc26b4e8f7  DOMAIN-SUFFIX,iphone-vip2.com
  - [blackmatrix7 Apple] 04e320edc4f4  DOMAIN-SUFFIX,airtunes.com
  - [blackmatrix7 Apple] 04f67294552e  DOMAIN-SUFFIX,apple-expo.com
  - [blackmatrix7 Apple] 04fbebc9b456  DOMAIN-SUFFIX,appleone.website
  - [blackmatrix7 Apple] 050e9cf026f8  DOMAIN-SUFFIX,beatsdrdrekaufenschweiz.net
  - [blackmatrix7 Apple] 05270821c6d3  DOMAIN-SUFFIX,cheapbeatsbydresale.com
  - [blackmatrix7 Apple] 055979fb3b7b  DOMAIN-SUFFIX,beatbydrekopen.com
  - [blackmatrix7 Apple] 05a57881e0a9  DOMAIN-SUFFIX,beatsbydreirelandsonline.com
  - [blackmatrix7 Apple] 05ad4a78e450  DOMAIN-SUFFIX,monsterbeatsbydre-usa.com
  - [blackmatrix7 Apple] 05dd80f2ea73  DOMAIN-SUFFIX,beatsdremonster-uk.com
  - [blackmatrix7 Apple] 05de3dc06ce6  DOMAIN-SUFFIX,monsterbeatsbydrebilligde.com
  - [blackmatrix7 Apple] 06559bbf663a  DOMAIN-SUFFIX,applepay.info
  - [blackmatrix7 Apple] 0683f0e03faa  DOMAIN-SUFFIX,cups.org
  - [blackmatrix7 Apple] 068d79bdad43  DOMAIN-SUFFIX,casque-fr.com
  - [blackmatrix7 Apple] 06909880ca05  DOMAIN-SUFFIX,drdrebeatsale.com
  - [blackmatrix7 Apple] 06b3a428d2ee  DOMAIN-SUFFIX,yourmonsterbeats.com
  - [blackmatrix7 Apple] 06f2bbaa11ed  DOMAIN-SUFFIX,2013cheapestbeats.com
  - [blackmatrix7 Apple] 06f6fecfadf2  DOMAIN-SUFFIX,applestore.de
  - [blackmatrix7 Apple] 07786ec964ba  DOMAIN-SUFFIX,monsterbeatsstore.com
  - [blackmatrix7 Apple] 07ee63f25564  DOMAIN-SUFFIX,myicloud.net
  - [blackmatrix7 Apple] 07f11dbdfe4f  DOMAIN-SUFFIX,negoziomonsterbeats.com
  - [blackmatrix7 Apple] 084562a66309  DOMAIN-SUFFIX,monstershopcheapbeats.net
  - [blackmatrix7 Apple] 086ace642080  DOMAIN-SUFFIX,beatsbysdrdres.com
  - [blackmatrix7 Apple] 08cd5e3a7d18  DOMAIN-SUFFIX,beatsforcheap-usa.com
  - [blackmatrix7 Apple] 08fd79894e10  DOMAIN-SUFFIX,applecomputer.com.tw
  - [blackmatrix7 Apple] 092f6cd33b7e  DOMAIN-SUFFIX,applecentre.info
  - [blackmatrix7 Apple] 093536f6699f  DOMAIN-SUFFIX,applestore.co.uk
  - [blackmatrix7 Apple] 096646dcb285  DOMAIN-SUFFIX,monsterdrebeats-canada.net
  - [blackmatrix7 Apple] 09962c9b7739  DOMAIN-SUFFIX,iphonecollcase.com
  - [blackmatrix7 Apple] 09bf7619042e  DOMAIN-SUFFIX,discussionsapple.com
  - [blackmatrix7 Apple] 0a5ac8276263  DOMAIN-SUFFIX,cheapheadphonessale.com
  - [blackmatrix7 Apple] 0a7322301a14  DOMAIN-SUFFIX,mybeatsbydreuk.com
  - [blackmatrix7 Apple] 0ae34f0992d2  DOMAIN-SUFFIX,emac.co.in
  - [blackmatrix7 Apple] 0ae81ca33c25  DOMAIN-SUFFIX,myappleid.com
  - [blackmatrix7 Apple] 0b35e94ecf26  DOMAIN-SUFFIX,apple.ie
  - [blackmatrix7 Apple] 0bff56caa8db  DOMAIN-SUFFIX,straightouttasomewhere.com
  - [blackmatrix7 Apple] 0c11b17fe9e6  DOMAIN-SUFFIX,beatsbydreaustraliaonlines.com
  - [blackmatrix7 Apple] 0c647da35cea  DOMAIN-SUFFIX,cheapbeatsla.com
  - [blackmatrix7 Apple] 0c70d3934a8d  DOMAIN-SUFFIX,drbeatsukmart.com
  - [blackmatrix7 Apple] 0c79baa884c1  DOMAIN-SUFFIX,ipod.ca
  - [blackmatrix7 Apple] 0c9404950973  DOMAIN-SUFFIX,kobbeatssbydredk.com
  - [blackmatrix7 Apple] 0c9f8cbb71e6  DOMAIN-SUFFIX,monsterbeatscommunity.com
  - [blackmatrix7 Apple] 0d1fb4a298db  DOMAIN-SUFFIX,macbooksale.com
  - [blackmatrix7 Apple] 0d5ac690360c  DOMAIN-SUFFIX,quicktime.net
  - [blackmatrix7 Apple] 0d5c041a3aac  DOMAIN-SUFFIX,macintosh.eu
  - [blackmatrix7 Apple] 0d66916b13d5  DOMAIN-SUFFIX,apple.com.lk
  - [blackmatrix7 Apple] 0e9ac842de71  DOMAIN-SUFFIX,2013beatsbydreshop.com
  - [blackmatrix7 Apple] 0ef4532761b5  DOMAIN-SUFFIX,xn--gtvz22d.xn--hxt814e
  - [blackmatrix7 Apple] 0f1701c544a6  DOMAIN-SUFFIX,applestore.com.ph
  - [blackmatrix7 Apple] 0f372ccc4dc3  DOMAIN-SUFFIX,macruby.com
  - [blackmatrix7 Apple] 0f3f8b61d1f6  DOMAIN-SUFFIX,macbookair.co.uk
  - [blackmatrix7 Apple] 0fd15405ae8b  DOMAIN-SUFFIX,apple.ch
  - [blackmatrix7 Apple] 101ef0c07d18  DOMAIN-SUFFIX,ipod.pk
  - [blackmatrix7 Apple] 104e76bb8d5f  DOMAIN-SUFFIX,headphonesretailer.com
  - [blackmatrix7 Apple] 10525cd824a7  DOMAIN-SUFFIX,drebeats-singaporecheap.com
  - [blackmatrix7 Apple] 10ddfac0f713  DOMAIN-SUFFIX,apple-hk.com
  - [blackmatrix7 Apple] 10f96cd6ac83  DOMAIN-SUFFIX,cheapdrdrebeats8.com
  - [blackmatrix7 Apple] 110320aac1a5  DOMAIN-SUFFIX,buyaapl.com
  - [blackmatrix7 Apple] 113446e9b805  DOMAIN-SUFFIX,apple.com.mg
  - [blackmatrix7 Apple] 114bf8e06740  DOMAIN-SUFFIX,hotbeatsonsale.com
  - [blackmatrix7 Apple] 118abb80eb87  DOMAIN-SUFFIX,applestore.com.gr
  - [blackmatrix7 Apple] 11aa203ce242  DOMAIN-SUFFIX,beats-bydreoutletsale.net
  - [blackmatrix7 Apple] 125db41b4b5f  DOMAIN-SUFFIX,beatsbydrdreus.com
  - [blackmatrix7 Apple] 126c593feaff  DOMAIN-SUFFIX,beatssingaporeshop.com
  - [blackmatrix7 Apple] 12803877e208  DOMAIN-SUFFIX,cozydrdrebeats.com
  - [blackmatrix7 Apple] 12c1ffda2403  DOMAIN-SUFFIX,hellokittybeats.com
  - [blackmatrix7 Apple] 12e1ede542ca  DOMAIN-SUFFIX,drebeatssite.com
  - [blackmatrix7 Apple] 12e3031d3f57  DOMAIN-SUFFIX,foundationdb.org
  - [blackmatrix7 Apple] 13b0d688e05d  DOMAIN-SUFFIX,qwapi.com
  - [blackmatrix7 Apple] 13d3e65e64e6  DOMAIN-SUFFIX,macbook.co
  - [blackmatrix7 Apple] 14027494b642  DOMAIN-SUFFIX,apple.com.jm
  - [blackmatrix7 Apple] 1403112355ed  DOMAIN-SUFFIX,mac.rs
  - [blackmatrix7 Apple] 1409784425e2  DOMAIN-SUFFIX,ipadpro.buzz
  - [blackmatrix7 Apple] 1435997361cf  DOMAIN-SUFFIX,monsterbeatsbydrdre-usa.com
  - [blackmatrix7 Apple] 148505774763  DOMAIN-SUFFIX,beatsbysdrbre.com
  - [blackmatrix7 Apple] 14b3ee20ece6  DOMAIN-SUFFIX,beats-headphones.us
  - [blackmatrix7 Apple] 14b61842560f  DOMAIN-SUFFIX,beatsbydrdrestore.com
  - [blackmatrix7 Apple] 14e32b5276e3  DOMAIN-SUFFIX,texture.com
  ... and 1224 more
```

**Source changed: 29**
```
  ~ 3126f36b03ec: [blackmatrix7 Apple → Manual Rules]
  ~ ab649c510245: [blackmatrix7 Apple → Manual Rules]
  ~ d8b3afcde12a: [blackmatrix7 Apple → Manual Rules]
  ~ ad1e7dd22ac1: [blackmatrix7 Apple → Manual Rules]
  ~ 525321389874: [blackmatrix7 Apple → Manual Rules]
  ~ ab626594522e: [blackmatrix7 Apple → Manual Rules]
  ~ 0480432952b0: [blackmatrix7 Apple → Manual Rules]
  ~ 2eb0b7769ff9: [blackmatrix7 Apple → Manual Rules]
  ~ 5827ed70a668: [blackmatrix7 Apple → Manual Rules]
  ~ 039a9064f7c8: [blackmatrix7 Apple → Manual Rules]
  ~ 35be3bc4efaf: [blackmatrix7 Apple → Manual Rules]
  ~ 954da857e005: [blackmatrix7 Apple → Manual Rules]
  ~ 92e7d95b6102: [blackmatrix7 Apple → Manual Rules]
  ~ 7bad26ee08ba: [blackmatrix7 Apple → Manual Rules]
  ~ a8f99aaf6698: [blackmatrix7 Apple → Manual Rules]
  ~ 4ca022f94669: [blackmatrix7 Apple → Manual Rules]
  ~ ff81e6f9a515: [blackmatrix7 Apple → Manual Rules]
  ~ d88894af4194: [blackmatrix7 Apple → Manual Rules]
  ~ 64ab018d447d: [blackmatrix7 Apple → Manual Rules]
  ~ 96b2ce69f573: [blackmatrix7 Apple → Manual Rules]
  ~ 4be0dc2f9da1: [blackmatrix7 Apple → Manual Rules]
  ~ 2d7d996ffb15: [blackmatrix7 Apple → Manual Rules]
  ~ 452f6d7d2d02: [blackmatrix7 Apple → Manual Rules]
  ~ a08e819f2412: [blackmatrix7 Apple → Manual Rules]
  ~ aa6c50afc888: [blackmatrix7 Apple → Manual Rules]
  ~ 90f592e65f86: [blackmatrix7 Apple → Manual Rules]
  ~ 6d9a4d1c4c8c: [blackmatrix7 Apple → Manual Rules]
  ~ f9f6ca96d280: [blackmatrix7 Apple → Manual Rules]
  ~ c83e7ebbc49b: [blackmatrix7 Apple → Manual Rules]
```

## Download.list

**Removed: 1534** (showing first 100)
```
  - [SukkaW Download] 00178a94004e  DOMAIN,mirrors.opensource.is
  - [SukkaW Download] 00858a2b59f5  DOMAIN,gpl.savoirfairelinux.net
  - [SukkaW Download] 00c522178f3d  DOMAIN,ftp.u-strasbg.fr
  - [SukkaW Download] 00c6f77817a8  DOMAIN,ftp.klid.dk
  - [SukkaW Download] 018926ff65cb  DOMAIN,download.gimp.org
  - [SukkaW Download] 01b59f0a86d9  DOMAIN,cdn.fwupd.org
  - [SukkaW Download] 02236092fd9c  DOMAIN,downloads.cloudflareclient.com
  - [SukkaW Download] 02949d640076  DOMAIN,mirror.hep.gg
  - [SukkaW Download] 029b315c2cb8  DOMAIN,repos.del.extreme-ix.org
  - [SukkaW Download] 031465ad6e6b  DOMAIN,mirror.yannic-bonenberger.com
  - [SukkaW Download] 034f4c06b470  DOMAIN,mirror.xtom.ee
  - [SukkaW Download] 03bebd7c3a14  DOMAIN-SUFFIX,mirrors.ionfish.org
  - [SukkaW Download] 03c02e1aff96  DOMAIN,addins.deepl.com
  - [SukkaW Download] 03f25cbd7369  DOMAIN,cran.nic.cz
  - [SukkaW Download] 04277c4b9356  DOMAIN,ca.dyi.ng
  - [SukkaW Download] 044609dc1e22  DOMAIN,mirror.evowise.com
  - [SukkaW Download] 04522c343b97  DOMAIN,mirrors.lug.mtu.edu
  - [SukkaW Download] 0457c5cb84d5  DOMAIN,ftp.funet.fi
  - [SukkaW Download] 046a7a375d5b  DOMAIN,ftp.tu-graz.ac.at
  - [SukkaW Download] 047b0a8c661c  DOMAIN,mirror.mci-1.serverforge.org
  - [SukkaW Download] 04a31464a1a0  DOMAIN,mirror.rise.ph
  - [SukkaW Download] 04dea5ca4b43  DOMAIN,mirror2.keiminem.com
  - [SukkaW Download] 04ef0d8dd48f  DOMAIN,mirror.maeen.sa
  - [SukkaW Download] 051649100392  DOMAIN,get.pixelexperience.org
  - [SukkaW Download] 056747b1f03a  DOMAIN,apache.claz.org
  - [SukkaW Download] 057b753258ad  DOMAIN-SUFFIX,releases.hashicorp.com
  - [SukkaW Download] 05e5898f02fc  DOMAIN,debian.redimadrid.es
  - [SukkaW Download] 05f0d07ed735  DOMAIN,registry.gitlab.com
  - [SukkaW Download] 061361558827  DOMAIN,cdn-fi-1.comaps.app
  - [SukkaW Download] 061b0f04423f  DOMAIN-SUFFIX,1fichier.com
  - [SukkaW Download] 0621fe14c5f8  DOMAIN,mirrors.chroot.ro
  - [SukkaW Download] 065d4ab72f0f  DOMAIN,debian.a1.bg
  - [SukkaW Download] 0685fe3ae83a  DOMAIN,archive.raspberrypi.com
  - [SukkaW Download] 06aaf0413bb6  DOMAIN,debian.inf.tu-dresden.de
  - [SukkaW Download] 06be21e7b0a1  DOMAIN,mirror.verinomi.com
  - [SukkaW Download] 0714aa5b2ec1  DOMAIN,mirrors.ic.unicamp.br
  - [SukkaW Download] 0734c757c0a3  DOMAIN,repo.xtom.com
  - [SukkaW Download] 075294fcdee3  DOMAIN,linuxsoft.cern.ch
  - [SukkaW Download] 0771f85240ff  DOMAIN,linorg.usp.br
  - [SukkaW Download] 07aaf1a077cc  DOMAIN,mirror.debian.ikoula.com
  - [SukkaW Download] 07fd7f8be59c  DOMAIN,ucmirror.canterbury.ac.nz
  - [SukkaW Download] 0833735ffb6d  DOMAIN,download.mlcc.google.com
  - [SukkaW Download] 086719be71fe  DOMAIN,mirrors.nxthost.com
  - [SukkaW Download] 08a75bb1f2c9  DOMAIN,mirror.djvg.sg
  - [SukkaW Download] 08b676061e51  DOMAIN-SUFFIX,copr.fedorainfracloud.org
  - [SukkaW Download] 08c13ecbaf9f  DOMAIN,ftpmirror1.infania.net
  - [SukkaW Download] 08df2e55c3ff  DOMAIN,ucho.ignum.cz
  - [SukkaW Download] 08e5eb21da52  DOMAIN,skimdb.npmjs.com
  - [SukkaW Download] 0908c094110a  DOMAIN,debian.anexia.at
  - [SukkaW Download] 090bf4c4a9eb  DOMAIN,mirrors.glesys.net
  - [SukkaW Download] 092cf394410d  DOMAIN,ftp.nc.debian.org
  - [SukkaW Download] 09487ccaad97  DOMAIN,www.gtlib.gatech.edu
  - [SukkaW Download] 094c77ba9f75  DOMAIN,cdn.opensuse.org
  - [SukkaW Download] 095201aafd5d  DOMAIN,downloads.marketplace.jetbrains.com
  - [SukkaW Download] 0979876cbbf7  DOMAIN,builds.paranoidandroid.co
  - [SukkaW Download] 098c7cf49d4e  DOMAIN,kali.cs.nycu.edu.tw
  - [SukkaW Download] 09d7437f4f3d  DOMAIN,down.filen-4.net
  - [SukkaW Download] 09e937bab7e8  DOMAIN,repo.maven.apache.org
  - [SukkaW Download] 09fc97afc10d  DOMAIN,gimp.ip-connect.vn.ua
  - [SukkaW Download] 0a2f9457b6d4  DOMAIN,builds.parsec.app
  - [SukkaW Download] 0a518c4a7dcf  DOMAIN,mirrors.usinternet.com
  - [SukkaW Download] 0a551c9c82c4  DOMAIN,download.cypress.io
  - [SukkaW Download] 0a66b448c5a0  DOMAIN,download.fydeos.io
  - [SukkaW Download] 0b07483a1178  DOMAIN-SUFFIX,download.nvidia.com
  - [SukkaW Download] 0b50b4e50bdf  DOMAIN,mirror2.evolution-host.com
  - [SukkaW Download] 0b58b00de4c5  DOMAIN,cursor.blob.core.windows.net
  - [SukkaW Download] 0b676ab4667a  DOMAIN,su.virtualbuddy.app
  - [SukkaW Download] 0b8da7469ef0  DOMAIN,ftp.unicamp.br
  - [SukkaW Download] 0b8e61095c81  DOMAIN,mirror.ekiphost.com
  - [SukkaW Download] 0b99e36b1db4  DOMAIN,ctan.crest.fr
  - [SukkaW Download] 0ba8b4b4b311  DOMAIN,ftp.stu.edu.tw
  - [SukkaW Download] 0bd4846c6721  DOMAIN,mirror.united-gameserver.de
  - [SukkaW Download] 0c28f94f3f71  DOMAIN,cpan.pair.com
  - [SukkaW Download] 0c3f8e112ed9  DOMAIN,mirror.kakao.com
  - [SukkaW Download] 0c4164958752  DOMAIN,ftp.ntua.gr
  - [SukkaW Download] 0c6c42ad439b  DOMAIN-SUFFIX,pixeldrain.com
  - [SukkaW Download] 0c847d4ccd6b  DOMAIN,mirror.init7.net
  - [SukkaW Download] 0c9226c42969  DOMAIN,ftp.linux.cz
  - [SukkaW Download] 0cbd341b9531  DOMAIN,ftp.rz.tu-bs.de
  - [SukkaW Download] 0cd657976f5e  DOMAIN,ubuntu.linux-bg.org
  - [SukkaW Download] 0ce720fc70fa  DOMAIN,lib.ugent.be
  - [SukkaW Download] 0d2336c0dd49  DOMAIN,mirror.metrocast.net
  - [SukkaW Download] 0d66cce15b39  DOMAIN,ghp.ci
  - [SukkaW Download] 0d7fd0017e47  DOMAIN,crysys.hit.bme.hu
  - [SukkaW Download] 0d8d3a95f052  DOMAIN,mirrors.tino.org
  - [SukkaW Download] 0d9c1e6cee1a  DOMAIN,releases.warp.dev
  - [SukkaW Download] 0dc2d4cd74e4  DOMAIN,mirrors.layeronline.com
  - [SukkaW Download] 0dc5c6a5cc34  DOMAIN,mirrors.xmissions.com
  - [SukkaW Download] 0dd8cc0574e3  DOMAIN,mirror.renu.ac.ug
  - [SukkaW Download] 0e29d1b375de  DOMAIN,mirror.sabay.com.kh
  - [SukkaW Download] 0e3d6f799144  DOMAIN,ctan.math.ca
  - [SukkaW Download] 0e4a45e0953a  DOMAIN,mirror.xtom.jp
  - [SukkaW Download] 0ea3bf301d36  DOMAIN,mirror.physik-pool.tu-berlin.de
  - [SukkaW Download] 0f09acf6e609  DOMAIN,mirror-gw.elastis.id
  - [SukkaW Download] 0f0b06b26743  DOMAIN,ftp.gtlib.gatech.edu
  - [SukkaW Download] 0f1f6bb68683  DOMAIN,mirror-hk.koddos.net
  - [SukkaW Download] 0f2caf160b64  DOMAIN-SUFFIX,mirrors.spacedump.net
  - [SukkaW Download] 0f64d948ebf9  DOMAIN,pkg.adfinis-on-exoscale.ch
  - [SukkaW Download] 0fab028298e0  DOMAIN,dl.cleverfiles.com
  - [SukkaW Download] 0fb765121607  DOMAIN-SUFFIX,mirror.flokinet.net
  ... and 1434 more
```

**Source changed: 12**
```
  ~ 86b2e762a708: [SukkaW Download → Manual Rules]
  ~ 14914b3af992: [SukkaW Download → Manual Rules]
  ~ 76eafedbaefe: [SukkaW Download → Manual Rules]
  ~ 8397de31bcb8: [SukkaW Download → Manual Rules]
  ~ c65a212f3ef6: [SukkaW Download → Manual Rules]
  ~ a055e8095b0b: [SukkaW Download → Manual Rules]
  ~ 894813143070: [SukkaW Download → Manual Rules]
  ~ 1b7be16edbfc: [SukkaW Download → Manual Rules]
  ~ 6e07f4faa91e: [SukkaW Download → Manual Rules]
  ~ ef55245530dc: [SukkaW Download → Manual Rules]
  ~ d796dcb4620f: [SukkaW Download → Manual Rules]
  ~ 423632f775f9: [SukkaW Download → Manual Rules]
```

## Global.list

**Added: 1338** (showing first 100)
```
  + [blackmatrix7 Global] 0062ecbe624e  DOMAIN-SUFFIX,imoviestage.com
  + [blackmatrix7 Global] 008e79bbfdd2  DOMAIN-SUFFIX,beatsoutlet.net
  + [blackmatrix7 Global] 021bd0d801f6  DOMAIN-SUFFIX,beatsheadphonesonline.com
  + [blackmatrix7 Global] 0250074265ae  DOMAIN-SUFFIX,discountbeatsbydre-us.com
  + [blackmatrix7 Global] 02667ff9e998  DOMAIN-SUFFIX,itunesstore.co
  + [blackmatrix7 Global] 0269b28e97b5  DOMAIN-SUFFIX,applestore.cc
  + [blackmatrix7 Global] 02734a63d94b  DOMAIN-SUFFIX,iphone5casescovers.com
  + [blackmatrix7 Global] 02883a078462  DOMAIN-SUFFIX,quicktime.eu
  + [blackmatrix7 Global] 02b39c01a343  DOMAIN-SUFFIX,cheapbeatsbydremonster.com
  + [blackmatrix7 Global] 02db85da65bd  DOMAIN-SUFFIX,monsterbeatsnegozi.net
  + [blackmatrix7 Global] 02f8433b4115  DOMAIN-SUFFIX,headphones-outlet-online.com
  + [blackmatrix7 Global] 03053cfbc08f  DOMAIN-SUFFIX,beatsstudiosite.com
  + [blackmatrix7 Global] 03b480238896  DOMAIN-SUFFIX,macreach.com
  + [blackmatrix7 Global] 03d06dd36e14  DOMAIN-SUFFIX,mach-os.net
  + [blackmatrix7 Global] 03ff0570500d  DOMAIN-SUFFIX,itunes.co
  + [blackmatrix7 Global] 044f52c4b9e2  DOMAIN-SUFFIX,applemusic.co
  + [blackmatrix7 Global] 0488b8e3d5d3  DOMAIN-SUFFIX,imovie.eu
  + [blackmatrix7 Global] 048f449049d8  DOMAIN-SUFFIX,darwinsource.org
  + [blackmatrix7 Global] 04ac1a0affba  DOMAIN-SUFFIX,icloud.se
  + [blackmatrix7 Global] 04c68df85ebe  DOMAIN-SUFFIX,ipod.no
  + [blackmatrix7 Global] 04c749baedfe  DOMAIN-SUFFIX,monsterbeatssydneyaustralia.com
  + [blackmatrix7 Global] 04c813d7ccda  DOMAIN-SUFFIX,beats4outlets.com
  + [blackmatrix7 Global] 04cc26b4e8f7  DOMAIN-SUFFIX,iphone-vip2.com
  + [blackmatrix7 Global] 04e320edc4f4  DOMAIN-SUFFIX,airtunes.com
  + [blackmatrix7 Global] 04f67294552e  DOMAIN-SUFFIX,apple-expo.com
  + [blackmatrix7 Global] 04fbebc9b456  DOMAIN-SUFFIX,appleone.website
  + [blackmatrix7 Global] 050e9cf026f8  DOMAIN-SUFFIX,beatsdrdrekaufenschweiz.net
  + [blackmatrix7 Global] 05270821c6d3  DOMAIN-SUFFIX,cheapbeatsbydresale.com
  + [blackmatrix7 Global] 055979fb3b7b  DOMAIN-SUFFIX,beatbydrekopen.com
  + [blackmatrix7 Global] 05a57881e0a9  DOMAIN-SUFFIX,beatsbydreirelandsonline.com
  + [blackmatrix7 Global] 05ad4a78e450  DOMAIN-SUFFIX,monsterbeatsbydre-usa.com
  + [blackmatrix7 Global] 05dd80f2ea73  DOMAIN-SUFFIX,beatsdremonster-uk.com
  + [blackmatrix7 Global] 05de3dc06ce6  DOMAIN-SUFFIX,monsterbeatsbydrebilligde.com
  + [blackmatrix7 Global] 06559bbf663a  DOMAIN-SUFFIX,applepay.info
  + [blackmatrix7 Global] 0683f0e03faa  DOMAIN-SUFFIX,cups.org
  + [blackmatrix7 Global] 068d79bdad43  DOMAIN-SUFFIX,casque-fr.com
  + [blackmatrix7 Global] 06909880ca05  DOMAIN-SUFFIX,drdrebeatsale.com
  + [blackmatrix7 Global] 06b3a428d2ee  DOMAIN-SUFFIX,yourmonsterbeats.com
  + [blackmatrix7 Global] 06f2bbaa11ed  DOMAIN-SUFFIX,2013cheapestbeats.com
  + [blackmatrix7 Global] 06f6fecfadf2  DOMAIN-SUFFIX,applestore.de
  + [blackmatrix7 Global] 07786ec964ba  DOMAIN-SUFFIX,monsterbeatsstore.com
  + [blackmatrix7 Global] 07ee63f25564  DOMAIN-SUFFIX,myicloud.net
  + [blackmatrix7 Global] 07f11dbdfe4f  DOMAIN-SUFFIX,negoziomonsterbeats.com
  + [blackmatrix7 Global] 084562a66309  DOMAIN-SUFFIX,monstershopcheapbeats.net
  + [blackmatrix7 Global] 086ace642080  DOMAIN-SUFFIX,beatsbysdrdres.com
  + [blackmatrix7 Global] 08cd5e3a7d18  DOMAIN-SUFFIX,beatsforcheap-usa.com
  + [blackmatrix7 Global] 08fd79894e10  DOMAIN-SUFFIX,applecomputer.com.tw
  + [blackmatrix7 Global] 092f6cd33b7e  DOMAIN-SUFFIX,applecentre.info
  + [blackmatrix7 Global] 093536f6699f  DOMAIN-SUFFIX,applestore.co.uk
  + [blackmatrix7 Global] 096646dcb285  DOMAIN-SUFFIX,monsterdrebeats-canada.net
  + [blackmatrix7 Global] 09962c9b7739  DOMAIN-SUFFIX,iphonecollcase.com
  + [blackmatrix7 Global] 09bf7619042e  DOMAIN-SUFFIX,discussionsapple.com
  + [blackmatrix7 Global] 0a5ac8276263  DOMAIN-SUFFIX,cheapheadphonessale.com
  + [blackmatrix7 Global] 0a7322301a14  DOMAIN-SUFFIX,mybeatsbydreuk.com
  + [blackmatrix7 Global] 0ae34f0992d2  DOMAIN-SUFFIX,emac.co.in
  + [blackmatrix7 Global] 0ae81ca33c25  DOMAIN-SUFFIX,myappleid.com
  + [blackmatrix7 Global] 0b35e94ecf26  DOMAIN-SUFFIX,apple.ie
  + [blackmatrix7 Global] 0bff56caa8db  DOMAIN-SUFFIX,straightouttasomewhere.com
  + [blackmatrix7 Global] 0c11b17fe9e6  DOMAIN-SUFFIX,beatsbydreaustraliaonlines.com
  + [blackmatrix7 Global] 0c647da35cea  DOMAIN-SUFFIX,cheapbeatsla.com
  + [blackmatrix7 Global] 0c6c42ad439b  DOMAIN-SUFFIX,pixeldrain.com
  + [blackmatrix7 Global] 0c70d3934a8d  DOMAIN-SUFFIX,drbeatsukmart.com
  + [blackmatrix7 Global] 0c79baa884c1  DOMAIN-SUFFIX,ipod.ca
  + [blackmatrix7 Global] 0c9404950973  DOMAIN-SUFFIX,kobbeatssbydredk.com
  + [blackmatrix7 Global] 0c9f8cbb71e6  DOMAIN-SUFFIX,monsterbeatscommunity.com
  + [blackmatrix7 Global] 0d1fb4a298db  DOMAIN-SUFFIX,macbooksale.com
  + [blackmatrix7 Global] 0d5ac690360c  DOMAIN-SUFFIX,quicktime.net
  + [blackmatrix7 Global] 0d5c041a3aac  DOMAIN-SUFFIX,macintosh.eu
  + [blackmatrix7 Global] 0d66916b13d5  DOMAIN-SUFFIX,apple.com.lk
  + [blackmatrix7 Global] 0e9ac842de71  DOMAIN-SUFFIX,2013beatsbydreshop.com
  + [blackmatrix7 Global] 0ef4532761b5  DOMAIN-SUFFIX,xn--gtvz22d.xn--hxt814e
  + [blackmatrix7 Global] 0f1701c544a6  DOMAIN-SUFFIX,applestore.com.ph
  + [blackmatrix7 Global] 0f372ccc4dc3  DOMAIN-SUFFIX,macruby.com
  + [blackmatrix7 Global] 0f3f8b61d1f6  DOMAIN-SUFFIX,macbookair.co.uk
  + [blackmatrix7 Global] 0fd15405ae8b  DOMAIN-SUFFIX,apple.ch
  + [blackmatrix7 Global] 101ef0c07d18  DOMAIN-SUFFIX,ipod.pk
  + [blackmatrix7 Global] 104e76bb8d5f  DOMAIN-SUFFIX,headphonesretailer.com
  + [blackmatrix7 Global] 10525cd824a7  DOMAIN-SUFFIX,drebeats-singaporecheap.com
  + [blackmatrix7 Global] 10ddfac0f713  DOMAIN-SUFFIX,apple-hk.com
  + [blackmatrix7 Global] 10f96cd6ac83  DOMAIN-SUFFIX,cheapdrdrebeats8.com
  + [blackmatrix7 Global] 110320aac1a5  DOMAIN-SUFFIX,buyaapl.com
  + [blackmatrix7 Global] 113446e9b805  DOMAIN-SUFFIX,apple.com.mg
  + [blackmatrix7 Global] 114bf8e06740  DOMAIN-SUFFIX,hotbeatsonsale.com
  + [blackmatrix7 Global] 118abb80eb87  DOMAIN-SUFFIX,applestore.com.gr
  + [blackmatrix7 Global] 11aa203ce242  DOMAIN-SUFFIX,beats-bydreoutletsale.net
  + [blackmatrix7 Global] 125db41b4b5f  DOMAIN-SUFFIX,beatsbydrdreus.com
  + [blackmatrix7 Global] 126c593feaff  DOMAIN-SUFFIX,beatssingaporeshop.com
  + [blackmatrix7 Global] 12803877e208  DOMAIN-SUFFIX,cozydrdrebeats.com
  + [blackmatrix7 Global] 12c1ffda2403  DOMAIN-SUFFIX,hellokittybeats.com
  + [blackmatrix7 Global] 12e1ede542ca  DOMAIN-SUFFIX,drebeatssite.com
  + [blackmatrix7 Global] 12e3031d3f57  DOMAIN-SUFFIX,foundationdb.org
  + [blackmatrix7 Global] 13b0d688e05d  DOMAIN-SUFFIX,qwapi.com
  + [blackmatrix7 Global] 13d3e65e64e6  DOMAIN-SUFFIX,macbook.co
  + [blackmatrix7 Global] 14027494b642  DOMAIN-SUFFIX,apple.com.jm
  + [blackmatrix7 Global] 1403112355ed  DOMAIN-SUFFIX,mac.rs
  + [blackmatrix7 Global] 1409784425e2  DOMAIN-SUFFIX,ipadpro.buzz
  + [blackmatrix7 Global] 1435997361cf  DOMAIN-SUFFIX,monsterbeatsbydrdre-usa.com
  + [blackmatrix7 Global] 148505774763  DOMAIN-SUFFIX,beatsbysdrbre.com
  + [blackmatrix7 Global] 14b3ee20ece6  DOMAIN-SUFFIX,beats-headphones.us
  + [blackmatrix7 Global] 14b61842560f  DOMAIN-SUFFIX,beatsbydrdrestore.com
  ... and 1238 more
```

## GlobalMedia.list

**Removed: 882** (showing first 100)
```
  - [blackmatrix7 GlobalMedia] 0067e3b9e8f8  IP-CIDR,81.45.152.124/32,no-resolve
  - [blackmatrix7 GlobalMedia] 009d6694256d  IP-CIDR,216.68.248.182/32,no-resolve
  - [blackmatrix7 GlobalMedia] 00d82565722e  IP-CIDR,184.150.14.137/32,no-resolve
  - [blackmatrix7 GlobalMedia] 01079a371d52  IP-CIDR,184.150.14.97/32,no-resolve
  - [blackmatrix7 GlobalMedia] 01d34b8e1718  IP-CIDR,50.125.68.250/32,no-resolve
  - [blackmatrix7 GlobalMedia] 01e53e8b728a  IP-CIDR,192.148.237.18/32,no-resolve
  - [blackmatrix7 GlobalMedia] 01f7fe78bc38  IP-CIDR,213.140.51.111/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0223cca2cfaf  IP-CIDR,81.45.152.76/32,no-resolve
  - [blackmatrix7 GlobalMedia] 023780ac357d  IP-CIDR,71.33.48.91/32,no-resolve
  - [blackmatrix7 GlobalMedia] 02426fba4bcc  IP-CIDR,184.150.14.7/32,no-resolve
  - [blackmatrix7 GlobalMedia] 02841435e5d5  IP-CIDR,103.87.204.0/22,no-resolve
  - [blackmatrix7 GlobalMedia] 02a183b247c7  IP-CIDR,173.219.132.226/32,no-resolve
  - [blackmatrix7 GlobalMedia] 02c27defa1fd  IP-CIDR,184.150.14.195/32,no-resolve
  - [blackmatrix7 GlobalMedia] 030cf53d5496  IP-CIDR,209.166.100.22/32,no-resolve
  - [blackmatrix7 GlobalMedia] 03ed8364ea93  IP-CIDR,24.101.91.13/32,no-resolve
  - [blackmatrix7 GlobalMedia] 03f2c4016d6a  IP-CIDR,190.98.134.144/32,no-resolve
  - [blackmatrix7 GlobalMedia] 046fe9c02340  IP-CIDR,50.27.152.107/32,no-resolve
  - [blackmatrix7 GlobalMedia] 04e627546b04  IP-CIDR,62.75.21.33/32,no-resolve
  - [blackmatrix7 GlobalMedia] 052be1486547  IP-CIDR,24.200.239.70/32,no-resolve
  - [blackmatrix7 GlobalMedia] 056008036af2  IP-CIDR,67.218.93.89/32,no-resolve
  - [blackmatrix7 GlobalMedia] 056667104123  IP-CIDR,89.27.244.121/32,no-resolve
  - [blackmatrix7 GlobalMedia] 05728ad32259  IP-CIDR,71.33.49.29/32,no-resolve
  - [blackmatrix7 GlobalMedia] 05beb6417484  IP-CIDR,68.65.44.190/32,no-resolve
  - [blackmatrix7 GlobalMedia] 06494703be60  IP-CIDR,145.253.34.151/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0689564b363a  IP-CIDR,71.33.50.131/32,no-resolve
  - [blackmatrix7 GlobalMedia] 069869864759  IP-CIDR,184.150.14.151/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0704ef361f45  IP-CIDR,62.127.102.34/32,no-resolve
  - [blackmatrix7 GlobalMedia] 070a18060b6c  IP-CIDR,71.33.48.67/32,no-resolve
  - [blackmatrix7 GlobalMedia] 07560a80cd62  IP-CIDR,89.27.244.125/32,no-resolve
  - [blackmatrix7 GlobalMedia] 07abe5e3dd06  IP-CIDR,184.150.14.81/32,no-resolve
  - [blackmatrix7 GlobalMedia] 08043d342a27  IP-CIDR,62.4.253.177/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0829fd58b594  IP-CIDR,207.172.195.182/32,no-resolve
  - [blackmatrix7 GlobalMedia] 08c31148b9e1  IP-CIDR,66.90.138.12/32,no-resolve
  - [blackmatrix7 GlobalMedia] 08ec3eec824f  IP-CIDR,96.23.20.74/32,no-resolve
  - [blackmatrix7 GlobalMedia] 094d8fc48608  IP-CIDR,145.253.34.141/32,no-resolve
  - [blackmatrix7 GlobalMedia] 099db072e3ba  IP-CIDR,167.142.208.146/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0a20d86ab54c  IP-CIDR,66.90.138.10/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0a2b78115557  IP-CIDR,62.4.253.155/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0a484a58bdf5  IP-CIDR,173.219.222.237/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0a6e68ab0252  IP-CIDR,64.50.224.130/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0ab9ad9b9da0  IP-CIDR,71.33.48.7/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0abab3c44fe5  IP-CIDR,62.4.253.143/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0ac70eb6614c  IP-CIDR,24.101.91.15/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0af1db14a9e5  IP-CIDR,208.180.59.229/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0b50a1faac2f  IP-CIDR,139.45.192.1/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0bbcaf6c1fba  IP-CIDR,71.33.48.37/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0c2637d717fa  IP-CIDR,195.121.126.197/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0c4d91aee00d  IP-CIDR,208.54.16.65/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0c6d446e420d  IP-CIDR,172.110.32.0/21,no-resolve
  - [blackmatrix7 GlobalMedia] 0ca25439a8a7  IP-CIDR,96.20.0.78/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0d4eaa709199  IP-CIDR,208.54.2.3/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0d79985e714a  IP-CIDR,62.254.47.2/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0d862b74e683  IP-CIDR,24.220.183.156/31,no-resolve
  - [blackmatrix7 GlobalMedia] 0dc626782f6c  IP-CIDR,40.133.138.57/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0e038ebe5264  IP-CIDR,184.150.14.13/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0e562b755d26  IP-CIDR,200.114.34.130/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0eb8fce48c07  IP-CIDR,208.54.67.30/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0f1aab12ee61  IP-CIDR,216.68.10.54/32,no-resolve
  - [blackmatrix7 GlobalMedia] 0fb38bb169fb  IP-CIDR,90.255.254.70/32,no-resolve
  - [blackmatrix7 GlobalMedia] 1010ae27604b  IP-CIDR,81.45.152.74/32,no-resolve
  - [blackmatrix7 GlobalMedia] 10723c2ec20e  IP-CIDR,184.150.14.83/32,no-resolve
  - [blackmatrix7 GlobalMedia] 10963f3cd83e  IP-CIDR,71.33.50.87/32,no-resolve
  - [blackmatrix7 GlobalMedia] 10fc8bd3fe5b  IP-CIDR,184.150.14.129/32,no-resolve
  - [blackmatrix7 GlobalMedia] 116403343cbb  IP-CIDR6,2a03:5640::/32,no-resolve
  - [blackmatrix7 GlobalMedia] 116c845d2fbb  IP-CIDR,184.150.14.139/32,no-resolve
  - [blackmatrix7 GlobalMedia] 119ab1d70ccb  IP-CIDR,186.179.71.154/32,no-resolve
  - [blackmatrix7 GlobalMedia] 11ba41796b1e  IP-CIDR,62.4.253.153/32,no-resolve
  - [blackmatrix7 GlobalMedia] 125aae5e66c7  IP-CIDR,81.45.152.10/32,no-resolve
  - [blackmatrix7 GlobalMedia] 137925b7660b  IP-CIDR,192.148.237.130/32,no-resolve
  - [blackmatrix7 GlobalMedia] 137fff6ef8c4  IP-CIDR,89.27.129.94/32,no-resolve
  - [blackmatrix7 GlobalMedia] 138440fec219  IP-CIDR,184.150.14.73/32,no-resolve
  - [blackmatrix7 GlobalMedia] 13f6bbfe5acf  IP-CIDR,184.150.14.29/32,no-resolve
  - [blackmatrix7 GlobalMedia] 14f330e7d0bc  IP-CIDR,71.33.48.109/32,no-resolve
  - [blackmatrix7 GlobalMedia] 14fafe180cf7  IP-CIDR,62.4.253.159/32,no-resolve
  - [blackmatrix7 GlobalMedia] 1500d48aec9f  IP-CIDR,208.54.37.30/32,no-resolve
  - [blackmatrix7 GlobalMedia] 15555f540bb2  IP-CIDR,81.45.152.4/32,no-resolve
  - [blackmatrix7 GlobalMedia] 15626c790d2d  IP-CIDR,206.196.177.135/32,no-resolve
  - [blackmatrix7 GlobalMedia] 15efae9cc3cc  IP-CIDR,66.76.32.19/32,no-resolve
  - [blackmatrix7 GlobalMedia] 16be97e35c93  IP-CIDR,206.192.244.33/32,no-resolve
  - [blackmatrix7 GlobalMedia] 16d9089a4a3b  IP-CIDR,81.45.152.60/32,no-resolve
  - [blackmatrix7 GlobalMedia] 17080bcf9c52  IP-CIDR,184.150.14.219/32,no-resolve
  - [blackmatrix7 GlobalMedia] 17580cc01f30  IP-CIDR,64.4.89.227/32,no-resolve
  - [blackmatrix7 GlobalMedia] 176b89e1f8bf  IP-CIDR,207.44.123.46/32,no-resolve
  - [blackmatrix7 GlobalMedia] 177b53546dc9  IP-CIDR,212.230.122.34/32,no-resolve
  - [blackmatrix7 GlobalMedia] 178f6d0cf76e  IP-CIDR,62.253.139.131/32,no-resolve
  - [blackmatrix7 GlobalMedia] 17be07ad6d43  IP-CIDR6,2a00:86c0::/32,no-resolve
  - [blackmatrix7 GlobalMedia] 17c492725e6e  IP-CIDR,96.23.20.78/32,no-resolve
  - [blackmatrix7 GlobalMedia] 182702144a65  IP-CIDR,182.79.164.136/32,no-resolve
  - [blackmatrix7 GlobalMedia] 19171c85340a  IP-CIDR,81.45.152.72/32,no-resolve
  - [blackmatrix7 GlobalMedia] 1959d8b2a818  IP-CIDR,66.232.66.154/32,no-resolve
  - [blackmatrix7 GlobalMedia] 1a01496c3c80  IP-CIDR,200.114.32.66/32,no-resolve
  - [blackmatrix7 GlobalMedia] 1a0837b07ed7  IP-CIDR,62.252.213.88/32,no-resolve
  - [blackmatrix7 GlobalMedia] 1a2f9f771dd9  IP-CIDR,151.5.17.43/32,no-resolve
  - [blackmatrix7 GlobalMedia] 1a4658454740  IP-CIDR,193.212.179.146/32,no-resolve
  - [blackmatrix7 GlobalMedia] 1a807a46f4d7  IP-CIDR,184.150.15.23/32,no-resolve
  - [blackmatrix7 GlobalMedia] 1a86e858c975  IP-CIDR,145.253.34.153/32,no-resolve
  - [blackmatrix7 GlobalMedia] 1aa35e998c49  IP-CIDR,208.180.184.241/32,no-resolve
  - [blackmatrix7 GlobalMedia] 1afd6f059c3a  IP-CIDR,104.109.129.153/32,no-resolve
  - [blackmatrix7 GlobalMedia] 1b0216c883e2  IP-CIDR,181.36.10.210/32,no-resolve
  - [blackmatrix7 GlobalMedia] 1b0ee6655a99  IP-CIDR,71.33.48.69/32,no-resolve
  ... and 782 more
```

## Speedtest.list

**Removed: 1594** (showing first 100)
```
  - [SukkaW Speedtest Servers International] 0007d76fe8a6  DOMAIN,sptdad.taiwanmobile.com
  - [SukkaW Speedtest Servers International] 001b57654ec1  DOMAIN,mct-speed.twmbroadband.com
  - [SukkaW Speedtest Servers International] 002dc64955a8  DOMAIN,speedtest.myrepublic.com.sg
  - [SukkaW Speedtest Servers International] 0076a9da8a36  DOMAIN,speedtest01.ams6.solcon.nl
  - [SukkaW Speedtest Servers International] 00a13d975d14  DOMAIN,speedtest9.digimobil.es
  - [SukkaW Speedtest Servers International] 00c2c0d63eac  DOMAIN,speedtest001.dnainfotel.com
  - [SukkaW Speedtest Servers International] 00f2d0dd6105  DOMAIN,stmilton.rogers.com
  - [SukkaW Speedtest Servers International] 00fb6540fbda  DOMAIN,speedtest.wifitelekom.com
  - [SukkaW Speedtest Servers International] 010770237191  DOMAIN,stscarborough.rogers.com
  - [SukkaW Speedtest Servers International] 011b4214a4d1  DOMAIN,testvelocidad.ibersontel.com
  - [SukkaW Speedtest Servers International] 015f763ac8d9  DOMAIN,ookla-speedtest.hgconair.hgc.com.hk
  - [SukkaW Speedtest Servers International] 0180b6d15d2d  DOMAIN,speedtest-coda.noc.gatech.edu
  - [SukkaW Speedtest Servers International] 0183ff03958a  DOMAIN,speedtest-cbr.cdn.on.net
  - [SukkaW Speedtest Servers International] 01c24bc5fc00  DOMAIN,speedapi.race.com
  - [SukkaW Speedtest Servers International] 01d06b461e5c  DOMAIN,speedtest.readingsd.org
  - [SukkaW Speedtest Servers International] 01eab8f39292  DOMAIN,speedtest.twerion.net
  - [SukkaW Speedtest Servers International] 01ed99982f56  DOMAIN,speedtest.war.fdcservers.net
  - [SukkaW Speedtest Servers International] 02b76802bc33  DOMAIN,hkt.hkspeedtest.com
  - [SukkaW Speedtest Servers International] 02d48045e4e3  DOMAIN,speed12.gonetspeed.com
  - [SukkaW Speedtest Servers International] 030afc0d216e  DOMAIN,sthamiltonwireless.rogers.com
  - [SukkaW Speedtest Servers International] 0314368e6495  DOMAIN,speedtest.goingnet.at
  - [SukkaW Speedtest Servers International] 0346be29ace4  DOMAIN,speedtest.bri01.launtel.net.au
  - [SukkaW Speedtest Servers International] 03a4f5fa1d5d  DOMAIN,speedmad.sarenet.es
  - [SukkaW Speedtest Servers International] 03c0341fdec0  DOMAIN,speedtest.asimonetworks.com
  - [SukkaW Speedtest Servers International] 03cda3145e17  DOMAIN,t4y-toronto-ca-osts1.ser.tek4you.ca
  - [SukkaW Speedtest Servers International] 03cfd3a44c56  DOMAIN,speedtest.fastwebnetworks.in
  - [SukkaW Speedtest Servers International] 03d3d7f67067  DOMAIN,speedtest.schlueter-server.de
  - [SukkaW Speedtest Servers International] 03efef610367  DOMAIN,speedtest.skynet.net.pl
  - [SukkaW Speedtest Servers International] 0422030de2b8  DOMAIN,speedtest.us-at.kamatera.com
  - [SukkaW Speedtest Servers International] 047413379689  DOMAIN,speedtest.kraftcom.at
  - [SukkaW Speedtest Servers International] 04845669a3be  DOMAIN,wipl-speedtest.wipl.online
  - [SukkaW Speedtest Servers International] 0484b1b0dae8  DOMAIN,erz1speedtest.turktelekom.com.tr
  - [SukkaW Speedtest Servers International] 04a73d45dd03  DOMAIN,speedtest.ip-works.de
  - [SukkaW Speedtest Servers International] 04d8d24c3714  DOMAIN,speedtest-lil.one-elephant.org
  - [SukkaW Speedtest Servers International] 04ea0c2c07a5  DOMAIN,melndm1speed1.wireline.com.au
  - [SukkaW Speedtest Servers International] 053f4a198e7a  DOMAIN,speedtest.global-layer.com
  - [SukkaW Speedtest Servers International] 054411ea92ca  DOMAIN,speedtest-schio.wifiweb.it
  - [SukkaW Speedtest Servers International] 0556791063c8  DOMAIN,speedtest.agw2.as49436.net
  - [SukkaW Speedtest Servers International] 0578ed72ddf9  DOMAIN,speedtest-1.keyubu.com
  - [SukkaW Speedtest Servers International] 05bf0d7776f4  DOMAIN,spdtst.xenyth.net
  - [SukkaW Speedtest Servers International] 05f675abd2e1  DOMAIN,speedtest01.ber.server.camp
  - [SukkaW Speedtest Servers International] 063c632d0d2a  DOMAIN,st-konya-1.turksatkablo.com.tr
  - [SukkaW Speedtest Servers International] 065b60c386e6  DOMAIN,ookla.paulonet.srv.br
  - [SukkaW Speedtest Servers International] 073e4753f87e  DOMAIN,ookla.snt.utwente.nl
  - [SukkaW Speedtest Servers International] 07db6e7c0721  DOMAIN,h1-speedtest-ba.htelecom.es
  - [SukkaW Speedtest Servers International] 07dbf250f8b6  DOMAIN,speedtest.way2netbroadband.com
  - [SukkaW Speedtest Servers International] 0811cb3546c0  DOMAIN,stwellandpelhamwireless.rogers.com
  - [SukkaW Speedtest Servers International] 08387dc66f48  DOMAIN,st1.tzulo.com
  - [SukkaW Speedtest Servers International] 08c66fe724f2  DOMAIN,speedtest.ind1.gigabitnow.com
  - [SukkaW Speedtest Servers International] 08d5f1d0416a  DOMAIN,speedtest-server-lax.starry.com
  - [SukkaW Speedtest Servers International] 0977e2572112  DOMAIN,custom.tbcnet.net.tw
  - [SukkaW Speedtest Servers International] 09a5ea67a888  DOMAIN,speedtest.stnet.in
  - [SukkaW Speedtest Servers International] 09a7a31e8861  DOMAIN,spt1.seed.net.tw
  - [SukkaW Speedtest Servers International] 09bc504efacb  DOMAIN,speedtestmia.gethotwired.com
  - [SukkaW Speedtest Servers International] 09ea1f14ec9f  DOMAIN,ooklatins.redeconexaonet.com
  - [SukkaW Speedtest Servers International] 09fc74e64d5f  DOMAIN,testdevelocidadbil.jazztel.com
  - [SukkaW Speedtest Servers International] 0a1ed9cd71bb  DOMAIN,speedtest.cadence.net.uk
  - [SukkaW Speedtest Servers International] 0a44aee90caa  DOMAIN,speedtest.imais.com.br
  - [SukkaW Speedtest Servers International] 0a53afdc5142  DOMAIN,speedtest.antisatelecom.es
  - [SukkaW Speedtest Servers International] 0a599229d139  DOMAIN,speedtest.capti.com.au
  - [SukkaW Speedtest Servers International] 0a742e13d9a9  DOMAIN,speedtest.hochschule-trier.de
  - [SukkaW Speedtest Servers International] 0a820be2b345  DOMAIN,speedtest.del.excitel.in
  - [SukkaW Speedtest Servers International] 0ac543b03149  DOMAIN,speedtest.frankfurt-am-main.valtrix.org
  - [SukkaW Speedtest Servers International] 0ac7e28f33e6  DOMAIN,kami.smartone.com
  - [SukkaW Speedtest Servers International] 0b19a7cc3e58  DOMAIN,speedtest-engine.primus.ca
  - [SukkaW Speedtest Servers International] 0b5cb8d626e2  DOMAIN,speedtest.fibernetwork.com.br
  - [SukkaW Speedtest Servers International] 0b9990425486  DOMAIN,speedtest-sjdm.newworld.ph
  - [SukkaW Speedtest Servers International] 0b9b05379399  DOMAIN,speedtest-server-nyc.starry.com
  - [SukkaW Speedtest Servers International] 0bb6da7f0722  DOMAIN,speedtest.ahm.vodafone.nl
  - [SukkaW Speedtest Servers International] 0bf54972fae7  DOMAIN,speedtest-vr.wifiweb.it
  - [SukkaW Speedtest Servers International] 0c10837728b7  DOMAIN,speedtest-tls.one-elephant.org
  - [SukkaW Speedtest Servers International] 0c5bac317f29  DOMAIN,speedtest.serversistemleri.com
  - [SukkaW Speedtest Servers International] 0c8011b54f64  DOMAIN,ivry.testdebit.info
  - [SukkaW Speedtest Servers International] 0c9f4eae206e  DOMAIN,speedtest.newsxs.nl
  - [SukkaW Speedtest Servers International] 0ca7fdd621d2  DOMAIN,speedtest.7stardigitalnetwork.com
  - [SukkaW Speedtest Servers International] 0cbe4114bbf2  DOMAIN,ookla-mil.seeweb.it
  - [SukkaW Speedtest Servers International] 0cc435ecaed2  DOMAIN,teste.freedomnetwork.net.br
  - [SukkaW Speedtest Servers International] 0d042562df31  DOMAIN,sp1.burstfire.net
  - [SukkaW Speedtest Servers International] 0d0703caa8ae  DOMAIN,mia-eqx1-ookla-1.99.network
  - [SukkaW Speedtest Servers International] 0d4a151a1c35  DOMAIN,ooklaspeedtest.as198053.net
  - [SukkaW Speedtest Servers International] 0d59b329464a  DOMAIN,speedtestshriganganagar.777network.net
  - [SukkaW Speedtest Servers International] 0d80d951d16d  DOMAIN,testvelocidadsev.orange.es
  - [SukkaW Speedtest Servers International] 0d92c25480e9  DOMAIN,speedtestlon.orbital.net
  - [SukkaW Speedtest Servers International] 0d973191ae62  DOMAIN,speedtestla.gethotwired.com
  - [SukkaW Speedtest Servers International] 0d9b9f55b7a6  DOMAIN,lifitelecom.brsserver.com.br
  - [SukkaW Speedtest Servers International] 0daa1e24418a  DOMAIN,speedtest-de.webdade.com
  - [SukkaW Speedtest Servers International] 0df919f8f00e  DOMAIN,speedtest.nrflvaaa.metronetinc.com
  - [SukkaW Speedtest Servers International] 0e792152524f  DOMAIN,speedtest-syr.northland.net
  - [SukkaW Speedtest Servers International] 0e7caefed7d5  DOMAIN,izm1speedtest.turktelekom.com.tr
  - [SukkaW Speedtest Servers International] 0e95b17dfd4c  DOMAIN,sptty1.taiwanmobile.com
  - [SukkaW Speedtest Servers International] 0ea5a2edb4fa  DOMAIN,speed08.gonetspeed.com
  - [SukkaW Speedtest Servers International] 0eaf2927ef0b  DOMAIN,speedtest.dfw1.sonic.net
  - [SukkaW Speedtest Servers International] 0edf466de81a  DOMAIN,de.riospeed.com
  - [SukkaW Speedtest Servers International] 0edf83b85a3d  DOMAIN,speedtest4.vodafone.com.tr
  - [SukkaW Speedtest Servers International] 0ef16a17f7b4  DOMAIN,stbowmanville.rogers.com
  - [SukkaW Speedtest Servers International] 0ef9863137a5  DOMAIN,speedtest-hkg.retn.net
  - [SukkaW Speedtest Servers International] 0f3d8f6ff739  DOMAIN,speedtest.archtopfiber.com
  - [SukkaW Speedtest Servers International] 0f56643c702c  DOMAIN,stosat-crls-01.sys.comcast.net
  - [SukkaW Speedtest Servers International] 0f7513ed92f9  DOMAIN,speedtest.as215296.net
  - [SukkaW Speedtest Servers International] 0faf5afa3fdc  DOMAIN,st-balikesir-1.turksatkablo.com.tr
  ... and 1494 more
```
