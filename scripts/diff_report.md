# Surge Rule Diff Report
Generated: 2026-12-08T10:45:55.528023

## Summary

| Metric | Count |
|--------|-------|
| Files changed | 4 |
| Rules added | 447 |
| Rules removed | 448 |
| Source attribution changed | 0 |

## Per-File Changes

| File | Prev | Curr | Added | Removed | Source Δ |
|------|------|------|-------|---------|----------|
| AI.list | 876 | 432 | +1 | -445 | ~0 |
| AI_Voice_IP.list | 0 | 442 | +442 | -0 | ~0 |
| China.list | 110588 | 110590 | +3 | -1 | ~0 |
| Microsoft_CDN.list | 82 | 81 | +1 | -2 | ~0 |

## AI.list

**Added: 1** (showing first 1)
```
  + [Manual Rules] 787160d9ad20  DOMAIN-SUFFIX,openaimerge.com
```

**Removed: 445** (showing first 100)
```
  - [OpenAI ChatGPT Voice] 003db6211d33  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.25.136.71/32,no-resolve))
  - [OpenAI ChatGPT Voice] 0067f5836b50  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,4.151.125.58/32,no-resolve))
  - [OpenAI ChatGPT Voice] 010f7a23069e  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.168.16.99/32,no-resolve))
  - [OpenAI ChatGPT Voice] 0227523d3db5  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,57.154.51.173/32,no-resolve))
  - [OpenAI ChatGPT Voice] 039eeff95b08  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.165.158.214/32,no-resolve))
  - [OpenAI ChatGPT Voice] 040160cb39b2  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,172.196.43.61/32,no-resolve))
  - [OpenAI ChatGPT Voice] 04d9b409ff1a  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.118.36.228/32,no-resolve))
  - [OpenAI ChatGPT Voice] 04f499370cdf  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,138.91.23.93/32,no-resolve))
  - [OpenAI ChatGPT Voice] 054017db361c  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,4.201.104.14/32,no-resolve))
  - [OpenAI ChatGPT Voice] 05a3188ea936  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.211.100.168/32,no-resolve))
  - [OpenAI ChatGPT Voice] 05f4ca2527fd  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,4.151.200.38/32,no-resolve))
  - [OpenAI ChatGPT Voice] 066b5dd965a0  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.125.138.65/32,no-resolve))
  - [OpenAI ChatGPT Voice] 071276f09dcb  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,172.204.26.187/32,no-resolve))
  - [OpenAI ChatGPT Voice] 07426844093a  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,191.232.190.216/32,no-resolve))
  - [OpenAI ChatGPT Voice] 07887c6eea1d  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.219.124.186/32,no-resolve))
  - [OpenAI ChatGPT Voice] 08533a4a0e9e  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,74.7.32.33/32,no-resolve))
  - [OpenAI ChatGPT Voice] 0a55b9e9f925  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.203.144.245/32,no-resolve))
  - [OpenAI ChatGPT Voice] 0a5e49d4905c  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,4.197.185.255/32,no-resolve))
  - [OpenAI ChatGPT Voice] 0a760c4238f1  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,52.243.62.231/32,no-resolve))
  - [OpenAI ChatGPT Voice] 0ab19081873e  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.69.27.102/32,no-resolve))
  - [OpenAI ChatGPT Voice] 0b270a477f15  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,134.138.48.99/32,no-resolve))
  - [OpenAI ChatGPT Voice] 0ba4031674f0  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.215.51.56/32,no-resolve))
  - [OpenAI ChatGPT Voice] 0c46b12537cf  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,172.204.26.194/32,no-resolve))
  - [OpenAI ChatGPT Voice] 0cda6d95a685  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,158.158.35.12/32,no-resolve))
  - [OpenAI ChatGPT Voice] 0da01a5bd008  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.98.94.72/32,no-resolve))
  - [OpenAI ChatGPT Voice] 0fad01020a15  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.66.44.126/32,no-resolve))
  - [OpenAI ChatGPT Voice] 0fd0d46604e5  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,172.173.91.17/32,no-resolve))
  - [OpenAI ChatGPT Voice] 0fe17eb7930e  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,52.140.124.30/32,no-resolve))
  - [OpenAI ChatGPT Voice] 10c2d4e04824  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,9.160.163.154/32,no-resolve))
  - [OpenAI ChatGPT Voice] 12df60c4d103  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,4.242.133.59/32,no-resolve))
  - [OpenAI ChatGPT Voice] 131328ae9781  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.127.120.244/32,no-resolve))
  - [OpenAI ChatGPT Voice] 131a82953220  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,172.203.39.49/32,no-resolve))
  - [OpenAI ChatGPT Voice] 1376c1b1eaa1  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,52.237.113.253/32,no-resolve))
  - [OpenAI ChatGPT Voice] 1416b2ceec7b  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.61.69.127/32,no-resolve))
  - [OpenAI ChatGPT Voice] 1444232bd9fd  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.213.73.163/32,no-resolve))
  - [OpenAI ChatGPT Voice] 14c813c11f0e  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.197.177.17/32,no-resolve))
  - [OpenAI ChatGPT Voice] 15388702eeec  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,70.153.147.96/32,no-resolve))
  - [OpenAI ChatGPT Voice] 169173e87152  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.219.109.3/32,no-resolve))
  - [OpenAI ChatGPT Voice] 179ef1a52a12  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.194.216.186/32,no-resolve))
  - [OpenAI ChatGPT Voice] 186dbb59a15f  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,9.160.35.238/32,no-resolve))
  - [OpenAI ChatGPT Voice] 1a5a68c2e18e  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,68.155.152.41/32,no-resolve))
  - [OpenAI ChatGPT Voice] 1ace2eee6ae4  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,51.116.89.102/32,no-resolve))
  - [OpenAI ChatGPT Voice] 1b37b22076ac  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,172.202.23.232/32,no-resolve))
  - [OpenAI ChatGPT Voice] 1b3a480dd93f  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.89.101.223/32,no-resolve))
  - [OpenAI ChatGPT Voice] 1b49988575dd  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,13.71.25.29/32,no-resolve))
  - [OpenAI ChatGPT Voice] 1b6b90d91e6f  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.9.6.44/32,no-resolve))
  - [OpenAI ChatGPT Voice] 1e8c90e51c50  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.196.195.248/32,no-resolve))
  - [OpenAI ChatGPT Voice] 1ebd66a3e569  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,74.248.120.121/32,no-resolve))
  - [OpenAI ChatGPT Voice] 1fbe96922dc8  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,9.205.94.184/32,no-resolve))
  - [OpenAI ChatGPT Voice] 213cba52221d  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,4.155.146.196/32,no-resolve))
  - [OpenAI ChatGPT Voice] 21b781bf6085  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.225.156.200/32,no-resolve))
  - [OpenAI ChatGPT Voice] 21fd845e331a  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,85.211.193.130/32,no-resolve))
  - [OpenAI ChatGPT Voice] 2200419be158  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,9.205.159.128/32,no-resolve))
  - [OpenAI ChatGPT Voice] 22049bf7c02d  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,51.57.68.153/32,no-resolve))
  - [OpenAI ChatGPT Voice] 2212385cfc2a  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,172.184.136.176/32,no-resolve))
  - [OpenAI ChatGPT Voice] 223217497295  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.234.111.90/32,no-resolve))
  - [OpenAI ChatGPT Voice] 223661aedfb6  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,172.204.24.194/32,no-resolve))
  - [OpenAI ChatGPT Voice] 230e52d8afce  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,51.107.168.125/32,no-resolve))
  - [OpenAI ChatGPT Voice] 232efd68fbd9  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,134.138.48.156/32,no-resolve))
  - [OpenAI ChatGPT Voice] 23338e5cc0ba  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.171.138.58/32,no-resolve))
  - [OpenAI ChatGPT Voice] 23e483c741c1  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.113.195.227/32,no-resolve))
  - [OpenAI ChatGPT Voice] 2472e1a80e51  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,52.150.164.49/32,no-resolve))
  - [OpenAI ChatGPT Voice] 248cfea80942  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,130.131.242.81/32,no-resolve))
  - [OpenAI ChatGPT Voice] 25382918f424  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,9.205.159.144/32,no-resolve))
  - [OpenAI ChatGPT Voice] 254319ebd51e  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.205.234.64/32,no-resolve))
  - [OpenAI ChatGPT Voice] 259c26bcdc2b  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,9.205.94.183/32,no-resolve))
  - [OpenAI ChatGPT Voice] 25db7a43739a  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,72.146.20.246/32,no-resolve))
  - [OpenAI ChatGPT Voice] 2683ce40adb9  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,134.138.49.186/32,no-resolve))
  - [OpenAI ChatGPT Voice] 2700baab159d  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,51.105.39.183/32,no-resolve))
  - [OpenAI ChatGPT Voice] 2751c22cd6bb  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,158.158.96.28/32,no-resolve))
  - [OpenAI ChatGPT Voice] 27d89da8f512  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.113.199.182/32,no-resolve))
  - [OpenAI ChatGPT Voice] 29975eeedade  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.211.207.196/32,no-resolve))
  - [OpenAI ChatGPT Voice] 2a2a1867bccd  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,68.221.176.216/32,no-resolve))
  - [OpenAI ChatGPT Voice] 2aea9e03b279  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,85.211.195.125/32,no-resolve))
  - [OpenAI ChatGPT Voice] 2b308370fbb0  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.125.96.144/32,no-resolve))
  - [OpenAI ChatGPT Voice] 2b701e465c2f  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,172.166.108.88/32,no-resolve))
  - [OpenAI ChatGPT Voice] 2c361b78199b  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,9.205.248.42/32,no-resolve))
  - [OpenAI ChatGPT Voice] 2c8ce2407d20  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.236.64.56/32,no-resolve))
  - [OpenAI ChatGPT Voice] 2d5a060dd0a5  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,52.253.109.199/32,no-resolve))
  - [OpenAI ChatGPT Voice] 2dd1623fdcbf  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.215.254.178/32,no-resolve))
  - [OpenAI ChatGPT Voice] 2def2ea1d511  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.89.130.145/32,no-resolve))
  - [OpenAI ChatGPT Voice] 2e03985dd1ff  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.226.89.95/32,no-resolve))
  - [OpenAI ChatGPT Voice] 2e2751df9ced  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.42.209.232/32,no-resolve))
  - [OpenAI ChatGPT Voice] 2e5f8cdbe69a  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,128.24.89.254/32,no-resolve))
  - [OpenAI ChatGPT Voice] 2f90b97043fb  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.207.202.126/32,no-resolve))
  - [OpenAI ChatGPT Voice] 315cf1f0160b  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,85.211.247.9/32,no-resolve))
  - [OpenAI ChatGPT Voice] 3250017c2c52  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.168.48.117/32,no-resolve))
  - [OpenAI ChatGPT Voice] 327fe8306c22  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,4.151.178.112/32,no-resolve))
  - [OpenAI ChatGPT Voice] 33784d8ab23c  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,134.138.48.201/32,no-resolve))
  - [OpenAI ChatGPT Voice] 349367ed5460  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,52.148.5.163/32,no-resolve))
  - [OpenAI ChatGPT Voice] 3645fc27640f  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.214.225.136/32,no-resolve))
  - [OpenAI ChatGPT Voice] 37bcc11a8496  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.207.197.123/32,no-resolve))
  - [OpenAI ChatGPT Voice] 380ca8d2d6c8  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,4.246.114.35/32,no-resolve))
  - [OpenAI ChatGPT Voice] 3897a682082d  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,4.225.200.166/32,no-resolve))
  - [OpenAI ChatGPT Voice] 395686c30728  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,20.219.100.169/32,no-resolve))
  - [OpenAI ChatGPT Voice] 3b1ddeedffbd  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,13.78.198.12/32,no-resolve))
  - [OpenAI ChatGPT Voice] 3c563bb9ea23  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,4.151.204.68/32,no-resolve))
  - [OpenAI ChatGPT Voice] 3c95ddef5563  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,172.200.47.199/32,no-resolve))
  - [OpenAI ChatGPT Voice] 3d97ddfa7429  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,85.211.180.16/32,no-resolve))
  - [OpenAI ChatGPT Voice] 3ef81e052db1  AND,((PROTOCOL,UDP),(DEST-PORT,3478),(IP-CIDR,74.248.35.102/32,no-resolve))
  ... and 345 more
```

## AI_Voice_IP.list

**Added: 442** (showing first 100)
```
  + [OpenAI ChatGPT Voice] 024f123e199b  IP-CIDR,52.188.65.158/32,no-resolve
  + [OpenAI ChatGPT Voice] 02c3a269217d  IP-CIDR,74.152.48.241/32,no-resolve
  + [OpenAI ChatGPT Voice] 0332868c765f  IP-CIDR,191.232.190.216/32,no-resolve
  + [OpenAI ChatGPT Voice] 035aa8ccce7d  IP-CIDR,172.212.177.184/32,no-resolve
  + [OpenAI ChatGPT Voice] 03b4a3f36855  IP-CIDR,74.248.35.12/32,no-resolve
  + [OpenAI ChatGPT Voice] 03eeb9a5a155  IP-CIDR,52.253.104.78/32,no-resolve
  + [OpenAI ChatGPT Voice] 05174624502d  IP-CIDR,74.7.33.140/32,no-resolve
  + [OpenAI ChatGPT Voice] 05277745c712  IP-CIDR,68.155.152.41/32,no-resolve
  + [OpenAI ChatGPT Voice] 05e2fbd24998  IP-CIDR,70.153.151.108/32,no-resolve
  + [OpenAI ChatGPT Voice] 06c5e4a521a8  IP-CIDR,20.211.28.213/32,no-resolve
  + [OpenAI ChatGPT Voice] 07735bfa6957  IP-CIDR,20.114.70.148/32,no-resolve
  + [OpenAI ChatGPT Voice] 082f0115c2d2  IP-CIDR,51.116.3.178/32,no-resolve
  + [OpenAI ChatGPT Voice] 095182ff6dc0  IP-CIDR,23.101.216.138/32,no-resolve
  + [OpenAI ChatGPT Voice] 098bc98ac475  IP-CIDR,85.211.245.237/32,no-resolve
  + [OpenAI ChatGPT Voice] 0a2a8b257e2e  IP-CIDR,48.193.41.165/32,no-resolve
  + [OpenAI ChatGPT Voice] 0cb300168396  IP-CIDR,20.165.148.234/32,no-resolve
  + [OpenAI ChatGPT Voice] 0cc08dad18d6  IP-CIDR,20.219.100.169/32,no-resolve
  + [OpenAI ChatGPT Voice] 0d833dedf781  IP-CIDR,172.184.108.82/32,no-resolve
  + [OpenAI ChatGPT Voice] 0e2c8a5c7b63  IP-CIDR,172.198.75.176/32,no-resolve
  + [OpenAI ChatGPT Voice] 117e95a72d6d  IP-CIDR,20.162.96.163/32,no-resolve
  + [OpenAI ChatGPT Voice] 1272461245f5  IP-CIDR,9.160.162.11/32,no-resolve
  + [OpenAI ChatGPT Voice] 12a52dd73f83  IP-CIDR,20.206.69.234/32,no-resolve
  + [OpenAI ChatGPT Voice] 139c33d7232c  IP-CIDR,9.160.36.206/32,no-resolve
  + [OpenAI ChatGPT Voice] 147ee04b6810  IP-CIDR,52.143.181.161/32,no-resolve
  + [OpenAI ChatGPT Voice] 1491ff9bf237  IP-CIDR,74.248.21.95/32,no-resolve
  + [OpenAI ChatGPT Voice] 14fbf216698b  IP-CIDR,20.207.202.126/32,no-resolve
  + [OpenAI ChatGPT Voice] 15e011a9dcc9  IP-CIDR,104.211.223.134/32,no-resolve
  + [OpenAI ChatGPT Voice] 16a90f096910  IP-CIDR,4.150.48.254/32,no-resolve
  + [OpenAI ChatGPT Voice] 16c720dec187  IP-CIDR,74.248.148.7/32,no-resolve
  + [OpenAI ChatGPT Voice] 16f956e284c9  IP-CIDR,20.215.254.178/32,no-resolve
  + [OpenAI ChatGPT Voice] 176e5163b43b  IP-CIDR,57.154.67.255/32,no-resolve
  + [OpenAI ChatGPT Voice] 178df50da609  IP-CIDR,4.151.200.38/32,no-resolve
  + [OpenAI ChatGPT Voice] 17c5595f274f  IP-CIDR,51.116.82.1/32,no-resolve
  + [OpenAI ChatGPT Voice] 17cbb342c6bf  IP-CIDR,51.116.89.102/32,no-resolve
  + [OpenAI ChatGPT Voice] 184e4116cca4  IP-CIDR,20.101.89.121/32,no-resolve
  + [OpenAI ChatGPT Voice] 18614050ce44  IP-CIDR,172.204.26.194/32,no-resolve
  + [OpenAI ChatGPT Voice] 187572f5fb0e  IP-CIDR,158.158.47.203/32,no-resolve
  + [OpenAI ChatGPT Voice] 19132fafc3b5  IP-CIDR,4.201.155.22/32,no-resolve
  + [OpenAI ChatGPT Voice] 195b89946e28  IP-CIDR,191.233.251.27/32,no-resolve
  + [OpenAI ChatGPT Voice] 19cffa1fc417  IP-CIDR,4.190.204.74/32,no-resolve
  + [OpenAI ChatGPT Voice] 19d5513815c6  IP-CIDR,4.197.185.255/32,no-resolve
  + [OpenAI ChatGPT Voice] 19edc9b0c336  IP-CIDR,20.169.22.39/32,no-resolve
  + [OpenAI ChatGPT Voice] 1a604f8147d4  IP-CIDR,20.89.101.223/32,no-resolve
  + [OpenAI ChatGPT Voice] 1aab95cb7f08  IP-CIDR,57.154.55.99/32,no-resolve
  + [OpenAI ChatGPT Voice] 1b01a6ad7781  IP-CIDR,172.213.16.221/32,no-resolve
  + [OpenAI ChatGPT Voice] 1b9fe862208b  IP-CIDR,9.160.35.238/32,no-resolve
  + [OpenAI ChatGPT Voice] 1bc386fce9d4  IP-CIDR,48.193.41.10/32,no-resolve
  + [OpenAI ChatGPT Voice] 1c3554796e65  IP-CIDR,20.226.52.74/32,no-resolve
  + [OpenAI ChatGPT Voice] 1ca5d617220e  IP-CIDR,72.146.20.246/32,no-resolve
  + [OpenAI ChatGPT Voice] 1cb4e3945b4c  IP-CIDR,20.210.247.237/32,no-resolve
  + [OpenAI ChatGPT Voice] 1cd066311381  IP-CIDR,9.160.160.178/32,no-resolve
  + [OpenAI ChatGPT Voice] 1d53205946d3  IP-CIDR,9.205.91.41/32,no-resolve
  + [OpenAI ChatGPT Voice] 1e41305cdf0c  IP-CIDR,172.202.169.179/32,no-resolve
  + [OpenAI ChatGPT Voice] 1eca39e0509b  IP-CIDR,172.204.24.194/32,no-resolve
  + [OpenAI ChatGPT Voice] 1fc78dfaa229  IP-CIDR,20.100.176.238/32,no-resolve
  + [OpenAI ChatGPT Voice] 20075077eec0  IP-CIDR,9.205.159.128/32,no-resolve
  + [OpenAI ChatGPT Voice] 2080e90793ee  IP-CIDR,64.236.175.115/32,no-resolve
  + [OpenAI ChatGPT Voice] 20ea7d7de3e8  IP-CIDR,85.211.182.61/32,no-resolve
  + [OpenAI ChatGPT Voice] 21063e04a97e  IP-CIDR,172.196.50.223/32,no-resolve
  + [OpenAI ChatGPT Voice] 22f242cf1708  IP-CIDR,13.78.35.240/32,no-resolve
  + [OpenAI ChatGPT Voice] 23022c530ea4  IP-CIDR,68.221.76.47/32,no-resolve
  + [OpenAI ChatGPT Voice] 2306cc6950c7  IP-CIDR,134.138.50.236/32,no-resolve
  + [OpenAI ChatGPT Voice] 2315d8b07c36  IP-CIDR,20.89.216.20/32,no-resolve
  + [OpenAI ChatGPT Voice] 2356e5d844aa  IP-CIDR,52.243.62.231/32,no-resolve
  + [OpenAI ChatGPT Voice] 23d8b97314c0  IP-CIDR,51.116.89.99/32,no-resolve
  + [OpenAI ChatGPT Voice] 2410f1636e3e  IP-CIDR,51.107.175.203/32,no-resolve
  + [OpenAI ChatGPT Voice] 24ef3462c4dc  IP-CIDR,20.29.73.138/32,no-resolve
  + [OpenAI ChatGPT Voice] 2532aa448acc  IP-CIDR,172.198.138.218/32,no-resolve
  + [OpenAI ChatGPT Voice] 25db4f70e7fa  IP-CIDR,52.236.51.132/32,no-resolve
  + [OpenAI ChatGPT Voice] 25e856b80b05  IP-CIDR,134.138.50.190/32,no-resolve
  + [OpenAI ChatGPT Voice] 268c1a48fe28  IP-CIDR,70.153.147.32/32,no-resolve
  + [OpenAI ChatGPT Voice] 271a53fe26b6  IP-CIDR,134.138.48.220/32,no-resolve
  + [OpenAI ChatGPT Voice] 28432807ec43  IP-CIDR,20.118.174.239/32,no-resolve
  + [OpenAI ChatGPT Voice] 285847336f91  IP-CIDR,130.33.52.154/32,no-resolve
  + [OpenAI ChatGPT Voice] 2889791666df  IP-CIDR,20.203.136.26/32,no-resolve
  + [OpenAI ChatGPT Voice] 28963a51e2c9  IP-CIDR,135.225.27.170/32,no-resolve
  + [OpenAI ChatGPT Voice] 29ecde251b8d  IP-CIDR,20.196.195.248/32,no-resolve
  + [OpenAI ChatGPT Voice] 2a92f92f48fd  IP-CIDR,40.118.236.137/32,no-resolve
  + [OpenAI ChatGPT Voice] 2ab29f9d3a58  IP-CIDR,20.199.240.35/32,no-resolve
  + [OpenAI ChatGPT Voice] 2b7c98e978b4  IP-CIDR,20.195.188.94/32,no-resolve
  + [OpenAI ChatGPT Voice] 2c7197030f46  IP-CIDR,20.97.18.7/32,no-resolve
  + [OpenAI ChatGPT Voice] 2c791c8cb39e  IP-CIDR,20.203.145.145/32,no-resolve
  + [OpenAI ChatGPT Voice] 2d4f2649c9b7  IP-CIDR,20.213.235.219/32,no-resolve
  + [OpenAI ChatGPT Voice] 2e2df0779658  IP-CIDR,104.215.182.146/32,no-resolve
  + [OpenAI ChatGPT Voice] 2e35336aa182  IP-CIDR,172.173.91.17/32,no-resolve
  + [OpenAI ChatGPT Voice] 2edc44cfd1fb  IP-CIDR,4.151.178.112/32,no-resolve
  + [OpenAI ChatGPT Voice] 2f7039d75c19  IP-CIDR,137.116.45.81/32,no-resolve
  + [OpenAI ChatGPT Voice] 2fab924e92f0  IP-CIDR,20.212.83.76/32,no-resolve
  + [OpenAI ChatGPT Voice] 2ff54e15ee43  IP-CIDR,172.204.25.108/32,no-resolve
  + [OpenAI ChatGPT Voice] 30da55df6f34  IP-CIDR,74.249.249.6/32,no-resolve
  + [OpenAI ChatGPT Voice] 313b57b6f5fc  IP-CIDR,20.226.42.137/32,no-resolve
  + [OpenAI ChatGPT Voice] 316852deeeaf  IP-CIDR,40.115.143.140/32,no-resolve
  + [OpenAI ChatGPT Voice] 32df80292a38  IP-CIDR,20.74.221.21/32,no-resolve
  + [OpenAI ChatGPT Voice] 3310b7b1838e  IP-CIDR,74.152.49.125/32,no-resolve
  + [OpenAI ChatGPT Voice] 3334267b5ce6  IP-CIDR,20.193.73.108/32,no-resolve
  + [OpenAI ChatGPT Voice] 3384776dcc81  IP-CIDR,172.214.254.250/32,no-resolve
  + [OpenAI ChatGPT Voice] 33fe8ee77d48  IP-CIDR,134.138.50.120/31,no-resolve
  + [OpenAI ChatGPT Voice] 3574381ca8e9  IP-CIDR,134.138.49.233/32,no-resolve
  + [OpenAI ChatGPT Voice] 35d8abe51365  IP-CIDR,20.208.217.90/32,no-resolve
  + [OpenAI ChatGPT Voice] 35f2737a667a  IP-CIDR,4.154.76.98/32,no-resolve
  ... and 342 more
```

## China.list

**Added: 3** (showing first 3)
```
  + [SukkaW Domestic] 2e0ee4432fc0  DOMAIN-SUFFIX,qhimgs8.com
  + [SukkaW Domestic] 3eb3e58ae697  DOMAIN-SUFFIX,qhimgs9.com
  + [SukkaW Domestic] a9a496af04da  DOMAIN-SUFFIX,qhimgs7.com
```

**Removed: 1** (showing first 1)
```
  - [SukkaW Domestic] f6ac42ebd3c6  DOMAIN-WILDCARD,qhimgs?.com
```

## Microsoft_CDN.list

**Added: 1** (showing first 1)
```
  + [SukkaW Microsoft CDN] daf8ffc7fcd3  URL-REGEX,^http://www\.microsoft\.com/pki(?:ops)?/
```

**Removed: 2** (showing first 2)
```
  - [SukkaW Microsoft CDN] 1af5407591cc  URL-REGEX,^http://www\.microsoft\.com/pki/
  - [SukkaW Microsoft CDN] c9dcdb8951de  URL-REGEX,^http://www\.microsoft\.com/pkiops/
```
