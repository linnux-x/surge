# Surge Rule Diff Report
Generated: 2026-12-12T05:00:08.487451

## Summary

| Metric | Count |
|--------|-------|
| Files changed | 3 |
| Rules added | 46 |
| Rules removed | 43 |
| Source attribution changed | 0 |

## Per-File Changes

| File | Prev | Curr | Added | Removed | Source Δ |
|------|------|------|-------|---------|----------|
| AI_Voice_IP.list | 865 | 853 | +0 | -12 | ~0 |
| China.list | 112728 | 112721 | +2 | -9 | ~0 |
| China_IP.list | 5402 | 5424 | +44 | -22 | ~0 |

## AI_Voice_IP.list

**Removed: 12** (showing first 12)
```
  - [OpenAI ChatGPT Voice] 2dca7f459ef6  IP-CIDR,191.237.250.152/32,no-resolve
  - [OpenAI ChatGPT Voice] 3ff2fc44d6ff  IP-CIDR,20.197.176.39/32,no-resolve
  - [OpenAI ChatGPT Voice] 653fe45e95a3  IP-CIDR,20.226.51.38/32,no-resolve
  - [OpenAI ChatGPT Voice] 726877d14013  IP-CIDR,4.201.104.14/32,no-resolve
  - [OpenAI ChatGPT Voice] 9f7147e4ecce  IP-CIDR,20.226.40.52/32,no-resolve
  - [OpenAI ChatGPT Voice] ab09b9d1aa52  IP-CIDR,20.226.25.167/32,no-resolve
  - [OpenAI ChatGPT Voice] b66f5f149e1c  IP-CIDR,20.206.90.96/32,no-resolve
  - [OpenAI ChatGPT Voice] c3586c940f53  IP-CIDR,20.226.102.146/32,no-resolve
  - [OpenAI ChatGPT Voice] d50f5df11903  IP-CIDR,20.197.236.148/32,no-resolve
  - [OpenAI ChatGPT Voice] d5636c3dc326  IP-CIDR,191.239.244.121/32,no-resolve
  - [OpenAI ChatGPT Voice] d9e327ca36c2  IP-CIDR,20.226.41.247/32,no-resolve
  - [OpenAI ChatGPT Voice] f3b096c269c0  IP-CIDR,20.226.104.46/32,no-resolve
```

## China.list

**Added: 2** (showing first 2)
```
  + [Rabbit-Spec China] 8c37365eab56  DOMAIN-SUFFIX,lakecn.com
  + [Rabbit-Spec China] db8addd94ab2  DOMAIN-SUFFIX,dishang.com
```

**Removed: 9** (showing first 9)
```
  - [Rabbit-Spec China] 23fb37ce5cd3  DOMAIN-SUFFIX,taomike.com
  - [Rabbit-Spec China] 48ace1d189f1  DOMAIN-SUFFIX,xianzhice.com
  - [Rabbit-Spec China] 50fc00379895  DOMAIN-SUFFIX,shiabank.com
  - [Rabbit-Spec China] 541bfe150591  DOMAIN-SUFFIX,gxb.icu
  - [Rabbit-Spec China] 5b4776bb5cd9  DOMAIN-SUFFIX,xmfxgjzx.com
  - [Rabbit-Spec China] 635a680ec2d4  DOMAIN-SUFFIX,ftsup.com
  - [Rabbit-Spec China] 7b499178a6ad  DOMAIN-SUFFIX,tb4gv2cp5z.com
  - [Rabbit-Spec China] bef5cb43390f  DOMAIN-SUFFIX,lnme1q1qa.com
  - [Rabbit-Spec China] c4c97b74f53c  DOMAIN-SUFFIX,rsmods.me
```

## China_IP.list

**Added: 44** (showing first 44)
```
  + [Loyalsoldier China CIDR] 07b6a797806b  IP-CIDR6,2408:840d:2940::/43
  + [Loyalsoldier China CIDR] 1172714f4bad  IP-CIDR,110.42.0.0/20
  + [Loyalsoldier China CIDR] 1544120caa9c  IP-CIDR,117.134.239.0/24
  + [Loyalsoldier China CIDR] 1a772fa79a11  IP-CIDR6,2408:840d:9140::/43
  + [Loyalsoldier China CIDR] 1c430fff1bd7  IP-CIDR6,2408:840d:ab40::/43
  + [Loyalsoldier China CIDR] 2035823f6aee  IP-CIDR,144.36.146.0/23
  + [Loyalsoldier China CIDR] 224d597f05e1  IP-CIDR6,2408:840d:3640::/43
  + [Loyalsoldier China CIDR] 2646e5233b22  IP-CIDR6,2404:4540::/48
  + [Loyalsoldier China CIDR] 292934061a62  IP-CIDR,110.42.24.0/21
  + [Loyalsoldier China CIDR] 3e2ce6b6e8fe  IP-CIDR,103.233.136.0/24
  + [Loyalsoldier China CIDR] 3e901f7cf3b8  IP-CIDR,163.223.72.0/23
  + [Loyalsoldier China CIDR] 44fc8d79d70d  IP-CIDR6,2408:840d:8440::/43
  + [Loyalsoldier China CIDR] 4e21b553bd27  IP-CIDR6,2408:840d:5040::/43
  + [Loyalsoldier China CIDR] 51a779edcca1  IP-CIDR6,2408:840d:b840::/43
  + [Loyalsoldier China CIDR] 51de6407dd2a  IP-CIDR,193.119.24.0/23
  + [Loyalsoldier China CIDR] 54a9e159089c  IP-CIDR,43.231.99.0/24
  + [Loyalsoldier China CIDR] 568c5f55b1ff  IP-CIDR,203.195.118.0/24
  + [Loyalsoldier China CIDR] 57c7b5ea910d  IP-CIDR,103.251.204.0/23
  + [Loyalsoldier China CIDR] 5921d1d3eb20  IP-CIDR,124.14.56.0/24
  + [Loyalsoldier China CIDR] 5af2787b3f70  IP-CIDR,43.231.96.0/24
  + [Loyalsoldier China CIDR] 5d624eec72f1  IP-CIDR,138.252.118.0/24
  + [Loyalsoldier China CIDR] 62abcb89e589  IP-CIDR6,2408:840d:240::/43
  + [Loyalsoldier China CIDR] 67db2f8cfb1d  IP-CIDR6,2408:840d:de40::/43
  + [Loyalsoldier China CIDR] 6d3400dfba6c  IP-CIDR6,2400:5a60:2::/48
  + [Loyalsoldier China CIDR] 72a4c5303025  IP-CIDR6,2408:840d:5d40::/43
  + [Loyalsoldier China CIDR] 739ba0ce93a9  IP-CIDR,123.49.232.0/24
  + [Loyalsoldier China CIDR] 798aa1849dc1  IP-CIDR6,2408:840d:7740::/43
  + [Loyalsoldier China CIDR] 7ae98d8d2fae  IP-CIDR6,2408:840d:1c40::/43
  + [Loyalsoldier China CIDR] 8379639719e9  IP-CIDR,110.42.32.0/19
  + [Loyalsoldier China CIDR] 9471d9e0d43f  IP-CIDR,110.42.64.0/18
  + [Loyalsoldier China CIDR] 9917b2b55b99  IP-CIDR,110.42.20.0/22
  + [Loyalsoldier China CIDR] 9a9bc703f2f1  IP-CIDR,117.134.236.0/23
  + [Loyalsoldier China CIDR] a1b486bcc4eb  IP-CIDR,110.42.18.0/23
  + [Loyalsoldier China CIDR] a41fe5db8026  IP-CIDR,117.134.232.0/22
  + [Loyalsoldier China CIDR] a4e3fea19b4f  IP-CIDR,103.142.82.0/24
  + [Loyalsoldier China CIDR] b77d8bf33106  IP-CIDR6,2408:840d:d240::/43
  + [Loyalsoldier China CIDR] bddd2dcd855d  IP-CIDR,220.154.84.0/23
  + [Loyalsoldier China CIDR] c7cf7680afaa  IP-CIDR,110.43.0.0/16
  + [Loyalsoldier China CIDR] d264b637b637  IP-CIDR,218.241.112.0/22
  + [Loyalsoldier China CIDR] d5b20dbed552  IP-CIDR,110.42.128.0/17
  + [Loyalsoldier China CIDR] e17975cb8ce5  IP-CIDR6,2408:840d:c540::/43
  + [Loyalsoldier China CIDR] e6740042e5a0  IP-CIDR6,2408:840d:f40::/43
  + [Loyalsoldier China CIDR] e7725ac6ca1a  IP-CIDR6,2408:840d:9e40::/43
  + [Loyalsoldier China CIDR] ed0924e5ee36  IP-CIDR6,2408:840d:6a40::/43
```

**Removed: 22** (showing first 22)
```
  - [Loyalsoldier China CIDR] 06f861a37b61  IP-CIDR,160.19.210.0/24
  - [Loyalsoldier China CIDR] 0c78b0d76e72  IP-CIDR,193.119.25.0/24
  - [Loyalsoldier China CIDR] 1bca1c2a01e3  IP-CIDR,110.42.0.0/15
  - [Loyalsoldier China CIDR] 2455797d1d59  IP-CIDR,103.228.160.0/22
  - [Loyalsoldier China CIDR] 26d6df41552b  IP-CIDR,218.241.113.0/24
  - [Loyalsoldier China CIDR] 36e0afc144a8  IP-CIDR,95.82.8.0/23
  - [Loyalsoldier China CIDR] 44447fe3c889  IP-CIDR,43.231.96.0/22
  - [Loyalsoldier China CIDR] 4ee16b772a5b  IP-CIDR,203.195.118.0/23
  - [Loyalsoldier China CIDR] 5d70a5c3542b  IP-CIDR,157.20.246.0/23
  - [Loyalsoldier China CIDR] 6019fdfc4b6a  IP-CIDR,203.25.52.0/24
  - [Loyalsoldier China CIDR] 65786abca7f7  IP-CIDR,43.255.212.0/22
  - [Loyalsoldier China CIDR] 6cdb3cc33a31  IP-CIDR6,2a06:9801:20::/48
  - [Loyalsoldier China CIDR] 7f485c463941  IP-CIDR,103.251.204.0/24
  - [Loyalsoldier China CIDR] 7fce37043064  IP-CIDR,218.241.114.0/23
  - [Loyalsoldier China CIDR] 8372704c1c61  IP-CIDR,178.236.38.0/23
  - [Loyalsoldier China CIDR] bfc1cb95b29b  IP-CIDR,160.19.208.0/23
  - [Loyalsoldier China CIDR] bfd50f5c76e6  IP-CIDR,160.19.76.0/23
  - [Loyalsoldier China CIDR] e40a96d32272  IP-CIDR,157.15.104.0/23
  - [Loyalsoldier China CIDR] eaeb636a33eb  IP-CIDR,117.134.232.0/21
  - [Loyalsoldier China CIDR] ef686a86dbfe  IP-CIDR,144.36.147.0/24
  - [Loyalsoldier China CIDR] f61f3ffd9815  IP-CIDR,157.66.164.0/23
  - [Loyalsoldier China CIDR] f889562fc9ce  IP-CIDR,139.5.60.0/22
```
