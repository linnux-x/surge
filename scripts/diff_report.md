# Surge Rule Diff Report
Generated: 2026-12-19T21:14:40.388785

## Summary

| Metric | Count |
|--------|-------|
| Files changed | 2 |
| Rules added | 1 |
| Rules removed | 48 |
| Source attribution changed | 0 |

## Per-File Changes

| File | Prev | Curr | Added | Removed | Source Δ |
|------|------|------|-------|---------|----------|
| Global.list | 26543 | 26527 | +0 | -16 | ~0 |
| Microsoft_CDN.list | 79 | 48 | +1 | -32 | ~0 |

## Global.list

**Removed: 16** (showing first 16)
```
  - [blackmatrix7 Global] 156c4ff8ea9f  DOMAIN-SUFFIX,manhuaren.com
  - [blackmatrix7 Global] 196cd306d9e1  DOMAIN-SUFFIX,galaxyappstore.com
  - [blackmatrix7 Global] 2298354ee2b9  IP-CIDR,34.224.0.0/12,no-resolve
  - [blackmatrix7 Global] 31f39a6ab580  DOMAIN-SUFFIX,cnabc.com
  - [blackmatrix7 Global] 49035db2b813  DOMAIN-SUFFIX,eprintsw.com
  - [blackmatrix7 Global] 61b52941e2a9  IP-CIDR,54.156.0.0/14,no-resolve
  - [blackmatrix7 Global] 9e487e67e145  IP-CIDR,18.232.0.0/14,no-resolve
  - [blackmatrix7 Global] 9f8569c7fe6c  DOMAIN-KEYWORD,porn
  - [blackmatrix7 Global] a17ad2e2b995  DOMAIN-SUFFIX,iddddg.com
  - [blackmatrix7 Global] a8fb24171136  DOMAIN-SUFFIX,globalsign.com
  - [blackmatrix7 Global] c167d4572ab4  DOMAIN-SUFFIX,istarshine.com
  - [blackmatrix7 Global] d645ef099257  DOMAIN-SUFFIX,globalsign.net
  - [blackmatrix7 Global] d8c189437634  IP-CIDR,52.200.0.0/13,no-resolve
  - [blackmatrix7 Global] e69be1647a67  DOMAIN-SUFFIX,hiwifi.com
  - [blackmatrix7 Global] e74465348121  IP-CIDR,18.208.0.0/13,no-resolve
  - [blackmatrix7 Global] fc26bb9d6b32  DOMAIN-SUFFIX,bianlei.com
```

## Microsoft_CDN.list

**Added: 1** (showing first 1)
```
  + [Manual Rules] 223ed4b976d8  DOMAIN-SUFFIX,download.prss.microsoft.com
```

**Removed: 32** (showing first 32)
```
  - [SukkaW Microsoft CDN] 00c1ab456af7  DOMAIN-SUFFIX,officemkt.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] 0272597a8f62  DOMAIN-SUFFIX,cbdstest.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] 0551f41851e8  DOMAIN-SUFFIX,storecorefulfillment.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] 0fb1ce450757  DOMAIN-SUFFIX,osrelease.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] 103f132d3694  DOMAIN-SUFFIX,mpnbenefits.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] 14508239ab0e  DOMAIN-SUFFIX,dreamsparkuat.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] 229c1d0bd057  DOMAIN-SUFFIX,mpnbenefitsrtl.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] 2f4dafdde94f  DOMAIN-SUFFIX,azuremigrate.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] 33f8bda833dd  DOMAIN-SUFFIX,oemsoc.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] 34efe806e272  DOMAIN-SUFFIX,azurestackhub.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] 3c113b569bc6  DOMAIN-SUFFIX,mbs.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] 3ccc50754f02  DOMAIN-SUFFIX,rsm.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] 42528b7a1186  DOMAIN-SUFFIX,oemsocuat.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] 5a8ffc222bcf  DOMAIN-SUFFIX,vlportal.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] 61005408742f  DOMAIN-SUFFIX,itacademy.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] 719f2aa38bf8  DOMAIN-SUFFIX,windbg.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] 73d4ec331eb7  DOMAIN-SUFFIX,msproduct.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] 780b4641b338  DOMAIN-SUFFIX,lexuat.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] 7a5e63a7da3e  DOMAIN-SUFFIX,itacademyuat.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] 849cebec3436  DOMAIN-SUFFIX,myvs.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] 9d6fe1b29a99  DOMAIN-SUFFIX,officemktuat.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] a91d65813a22  DOMAIN-SUFFIX,collaborate.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] abdcb7054746  DOMAIN-SUFFIX,azuremigratetest.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] ae731d78ef55  DOMAIN-SUFFIX,volic.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] b63ed8afa1e7  DOMAIN-SUFFIX,lex.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] bfcb62641bc4  DOMAIN-SUFFIX,vscode.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] c08d08ec247e  DOMAIN-SUFFIX,vz.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] c159db0d6431  DOMAIN-SUFFIX,azurestackhubuat.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] c85d4d738ee6  DOMAIN-SUFFIX,dreamspark.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] d3ac67dcbcb6  DOMAIN-SUFFIX,mpnbenefitsrtluat.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] dfac5e190f84  DOMAIN-SUFFIX,msdprod-ad.download.prss.microsoft.com
  - [SukkaW Microsoft CDN] e47260ac66d3  DOMAIN-SUFFIX,software.download.prss.microsoft.com
```
