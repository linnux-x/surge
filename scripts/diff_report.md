# Surge Rule Diff Report
Generated: 2026-12-08T16:05:11.967530

## Summary

| Metric | Count |
|--------|-------|
| Files changed | 7 |
| Rules added | 69 |
| Rules removed | 94 |
| Source attribution changed | 0 |

## Per-File Changes

| File | Prev | Curr | Added | Removed | Source Δ |
|------|------|------|-------|---------|----------|
| China.list | 112479 | 112482 | +3 | -0 | ~0 |
| Disney.list | 140 | 137 | +0 | -3 | ~0 |
| Game.list | 549 | 544 | +0 | -5 | ~0 |
| Global.list | 25948 | 26014 | +66 | -0 | ~0 |
| GlobalMedia.list | 1244 | 1227 | +0 | -17 | ~0 |
| Microsoft.list | 474 | 464 | +0 | -10 | ~0 |
| SocialMedia.list | 662 | 603 | +0 | -59 | ~0 |

## China.list

**Added: 3** (showing first 3)
```
  + [Manual Rules] 619c125a1c12  DOMAIN-SUFFIX,playfabcn.com
  + [Manual Rules] 6fe70c19f7fa  DOMAIN-SUFFIX,biying.com
  + [Manual Rules] 7eb077336d72  DOMAIN-SUFFIX,renlifang.com
```

## Disney.list

**Removed: 3** (showing first 3)
```
  - [blackmatrix7 Disney] 34f66e25b2da  DOMAIN-SUFFIX,disneynewseries.com
  - [blackmatrix7 Disney] 3982317dc833  DOMAIN-SUFFIX,disneymusicpromotion.com
  - [blackmatrix7 Disney] f1597ba029aa  DOMAIN-SUFFIX,disneymeetingsandevents.com
```

## Game.list

**Removed: 5** (showing first 5)
```
  - [blackmatrix7 Game] 1902a29381f4  DOMAIN,xz.pphimalayanrt.com
  - [blackmatrix7 Game] 323106dc91ac  DOMAIN-SUFFIX,eastore.com
  - [blackmatrix7 Game] 6fe65df7c5b5  DOMAIN-SUFFIX,dkr.com
  - [blackmatrix7 Game] 9fdc8f643fac  DOMAIN-SUFFIX,blizzardgearstore.com
  - [blackmatrix7 Game] cea80208634d  DOMAIN-SUFFIX,biowarestore.com
```

## Global.list

**Added: 66** (showing first 66)
```
  + [blackmatrix7 Global] 05b46bf2200e  IP-CIDR,169.45.248.118/32,no-resolve
  + [blackmatrix7 Global] 05eef2f7077b  DOMAIN-SUFFIX,atdmt2.com
  + [blackmatrix7 Global] 0a9c69c83baa  DOMAIN-SUFFIX,shopspeedtv.com
  + [blackmatrix7 Global] 0fb6ac36b937  DOMAIN-SUFFIX,friendfeedmedia.com
  + [blackmatrix7 Global] 16003be85f52  DOMAIN-SUFFIX,bigbeans.solutions
  + [blackmatrix7 Global] 1f41509b553a  DOMAIN-SUFFIX,frescolib.org
  + [blackmatrix7 Global] 228e15a7446f  DOMAIN-SUFFIX,watchanimeattheoffice.com
  + [blackmatrix7 Global] 26d7ca25fd14  DOMAIN-SUFFIX,rocksdb.net
  + [blackmatrix7 Global] 323106dc91ac  DOMAIN-SUFFIX,eastore.com
  + [blackmatrix7 Global] 32fc8c940870  DOMAIN-SUFFIX,rocksdb.org
  + [blackmatrix7 Global] 3384551f17d1  DOMAIN-SUFFIX,draftjs.org
  + [blackmatrix7 Global] 34f66e25b2da  DOMAIN-SUFFIX,disneynewseries.com
  + [blackmatrix7 Global] 357fbb012c15  DOMAIN-SUFFIX,afpforum.com
  + [blackmatrix7 Global] 3982317dc833  DOMAIN-SUFFIX,disneymusicpromotion.com
  + [blackmatrix7 Global] 39a4b26a2f59  DOMAIN-SUFFIX,adx.promo
  + [blackmatrix7 Global] 3a2d419baffc  DOMAIN-SUFFIX,expresswifi.com
  + [blackmatrix7 Global] 3cf57caef2d5  DOMAIN-SUFFIX,liverail.com
  + [blackmatrix7 Global] 40254ec20183  DOMAIN-SUFFIX,opengraphprotocol.org
  + [blackmatrix7 Global] 40ee483f0013  DOMAIN-SUFFIX,parse.com
  + [blackmatrix7 Global] 43a0588d7746  DOMAIN-SUFFIX,componentkit.org
  + [blackmatrix7 Global] 4602ecc54527  DOMAIN-SUFFIX,friendfeed-media.com
  + [blackmatrix7 Global] 5260969aaa8b  DOMAIN-SUFFIX,mcrouter.org
  + [blackmatrix7 Global] 5913e92240f7  DOMAIN-SUFFIX,opencreate.org
  + [blackmatrix7 Global] 5d39b577a09e  DOMAIN-SUFFIX,freebasics.com
  + [blackmatrix7 Global] 5e228b628725  DOMAIN-SUFFIX,click-url.com
  + [blackmatrix7 Global] 6034ae19d7e7  DOMAIN-SUFFIX,atscaleconference.com
  + [blackmatrix7 Global] 639ad0dd576a  DOMAIN-SUFFIX,buck.build
  + [blackmatrix7 Global] 65a4eb6e7526  DOMAIN-SUFFIX,ogp.me
  + [blackmatrix7 Global] 6df7347db2d0  DOMAIN-SUFFIX,opengraphprotocol.com
  + [blackmatrix7 Global] 6fe65df7c5b5  DOMAIN-SUFFIX,dkr.com
  + [blackmatrix7 Global] 71344c97846b  DOMAIN-SUFFIX,recoiljs.org
  + [blackmatrix7 Global] 724d537a35c3  DOMAIN-SUFFIX,flow.dev
  + [blackmatrix7 Global] 728c3237fd10  DOMAIN-SUFFIX,freebasics.net
  + [blackmatrix7 Global] 7ab39ede754a  DOMAIN-SUFFIX,buckbuild.com
  + [blackmatrix7 Global] 7bb051f0b483  DOMAIN-SUFFIX,thefind.com
  + [blackmatrix7 Global] 7dc1ffaae097  DOMAIN-SUFFIX,friendfeed-api.com
  + [blackmatrix7 Global] 7e348573d9b9  DOMAIN-SUFFIX,curbed.com
  + [blackmatrix7 Global] 7f3ad5c2ecc8  DOMAIN-SUFFIX,hacklang.org
  + [blackmatrix7 Global] 83057d3aac22  DOMAIN-SUFFIX,hhvm.com
  + [blackmatrix7 Global] 922ebcd6c71d  DOMAIN-SUFFIX,makeitopen.com
  + [blackmatrix7 Global] 92b8a78e1893  DOMAIN-SUFFIX,airhorn.solutions
  + [blackmatrix7 Global] 963dabcb26c1  DOMAIN-SUFFIX,foxsoccershop.com
  + [blackmatrix7 Global] 99a46dce0044  DOMAIN-SUFFIX,here.com
  + [blackmatrix7 Global] 9c1e2a6fd954  DOMAIN-SUFFIX,amazon.jobs
  + [blackmatrix7 Global] 9f20db402510  DOMAIN-SUFFIX,reactjs.com
  + [blackmatrix7 Global] 9fdc8f643fac  DOMAIN-SUFFIX,blizzardgearstore.com
  + [blackmatrix7 Global] a436375f1ed9  DOMAIN-SUFFIX,nextstop.com
  + [blackmatrix7 Global] a5866e031327  DOMAIN-SUFFIX,mcrouter.net
  + [blackmatrix7 Global] ac369eb9d070  DOMAIN-SUFFIX,i.org
  + [blackmatrix7 Global] ae71939f829c  DOMAIN-SUFFIX,eater.com
  + [blackmatrix7 Global] b56371fd0fd4  DOMAIN-SUFFIX,rocksdb.com
  + [blackmatrix7 Global] b72b63722f18  DOMAIN-SUFFIX,flow.org
  + [blackmatrix7 Global] bd96ef113ba1  DOMAIN-SUFFIX,flowtype.org
  + [blackmatrix7 Global] c46731a3344c  DOMAIN-SUFFIX,internet.org
  + [blackmatrix7 Global] c923b34a6ed6  DOMAIN-SUFFIX,terragraph.com
  + [blackmatrix7 Global] cea80208634d  DOMAIN-SUFFIX,biowarestore.com
  + [blackmatrix7 Global] cfc70a7e7510  DOMAIN-SUFFIX,pyrobot.org
  + [blackmatrix7 Global] d7dd65658a4a  DOMAIN-SUFFIX,liverail.tv
  + [blackmatrix7 Global] da20b4e6fbbe  DOMAIN-SUFFIX,groups.com
  + [blackmatrix7 Global] dc686eb00ad8  DOMAIN-SUFFIX,friendfeed.com
  + [blackmatrix7 Global] e0503ee6d72a  DOMAIN-SUFFIX,sportstream.com
  + [blackmatrix7 Global] ec00790da4ff  DOMAIN-SUFFIX,botorch.org
  + [blackmatrix7 Global] f1597ba029aa  DOMAIN-SUFFIX,disneymeetingsandevents.com
  + [blackmatrix7 Global] f1e96940da6c  DOMAIN-SUFFIX,fasttext.cc
  + [blackmatrix7 Global] f4ed0f4bec33  DOMAIN-SUFFIX,newsfeed.com
  + [blackmatrix7 Global] fb3bdf823b2b  DOMAIN-SUFFIX,foxcincy.jobs
```

## GlobalMedia.list

**Removed: 17** (showing first 17)
```
  - [blackmatrix7 GlobalMedia] 0a9c69c83baa  DOMAIN-SUFFIX,shopspeedtv.com
  - [blackmatrix7 GlobalMedia] 34f66e25b2da  DOMAIN-SUFFIX,disneynewseries.com
  - [blackmatrix7 GlobalMedia] 357fbb012c15  DOMAIN-SUFFIX,afpforum.com
  - [blackmatrix7 GlobalMedia] 3982317dc833  DOMAIN-SUFFIX,disneymusicpromotion.com
  - [blackmatrix7 GlobalMedia] 39a4b26a2f59  DOMAIN-SUFFIX,adx.promo
  - [blackmatrix7 GlobalMedia] 3d2a7f62d0c2  DOMAIN-SUFFIX,llnwd.net
  - [blackmatrix7 GlobalMedia] 725abab0e49c  DOMAIN-SUFFIX,cbsstore.com
  - [blackmatrix7 GlobalMedia] 75cc92a52a93  DOMAIN-SUFFIX,amazonuniversity.jobs
  - [blackmatrix7 GlobalMedia] 7e348573d9b9  DOMAIN-SUFFIX,curbed.com
  - [blackmatrix7 GlobalMedia] 8063710871f2  DOMAIN-SUFFIX,bam.nr-data.net
  - [blackmatrix7 GlobalMedia] 8d05d6987b98  DOMAIN,dashasiafox.akamaized.netflix
  - [blackmatrix7 GlobalMedia] 963dabcb26c1  DOMAIN-SUFFIX,foxsoccershop.com
  - [blackmatrix7 GlobalMedia] 9c1e2a6fd954  DOMAIN-SUFFIX,amazon.jobs
  - [blackmatrix7 GlobalMedia] ae71939f829c  DOMAIN-SUFFIX,eater.com
  - [blackmatrix7 GlobalMedia] b9769fbda45f  DOMAIN-SUFFIX,mobile-collector.newrelic.com
  - [blackmatrix7 GlobalMedia] f1597ba029aa  DOMAIN-SUFFIX,disneymeetingsandevents.com
  - [blackmatrix7 GlobalMedia] fb3bdf823b2b  DOMAIN-SUFFIX,foxcincy.jobs
```

## Microsoft.list

**Removed: 10** (showing first 10)
```
  - [blackmatrix7 Microsoft] 2b439e8a5a84  DOMAIN-SUFFIX,here.net
  - [blackmatrix7 Microsoft] 619c125a1c12  DOMAIN-SUFFIX,playfabcn.com
  - [blackmatrix7 Microsoft] 6fe70c19f7fa  DOMAIN-SUFFIX,biying.com
  - [blackmatrix7 Microsoft] 7c59d2c08340  DOMAIN-SUFFIX,heremaps.cn
  - [blackmatrix7 Microsoft] 7cc5c36ae594  DOMAIN-SUFFIX,cegid-cloud.cn
  - [blackmatrix7 Microsoft] 7eb077336d72  DOMAIN-SUFFIX,renlifang.com
  - [blackmatrix7 Microsoft] 99a46dce0044  DOMAIN-SUFFIX,here.com
  - [blackmatrix7 Microsoft] acbf8a38035f  DOMAIN-SUFFIX,ovi.com.cn
  - [blackmatrix7 Microsoft] b67d014206c6  DOMAIN-SUFFIX,unity3dcloud.cn
  - [blackmatrix7 Microsoft] ea0f8e2bbb58  DOMAIN,vsmarketplacebadge.apphb.com
```

## SocialMedia.list

**Removed: 59** (showing first 59)
```
  - [blackmatrix7 Facebook] 05b46bf2200e  IP-CIDR,169.45.248.118/32,no-resolve
  - [blackmatrix7 Facebook] 05eef2f7077b  DOMAIN-SUFFIX,atdmt2.com
  - [blackmatrix7 Facebook] 0fb6ac36b937  DOMAIN-SUFFIX,friendfeedmedia.com
  - [blackmatrix7 Facebook] 111ee841e943  IP-CIDR,108.168.176.192/26,no-resolve
  - [blackmatrix7 Discord] 16003be85f52  DOMAIN-SUFFIX,bigbeans.solutions
  - [blackmatrix7 Facebook] 1f41509b553a  DOMAIN-SUFFIX,frescolib.org
  - [blackmatrix7 Discord] 228e15a7446f  DOMAIN-SUFFIX,watchanimeattheoffice.com
  - [blackmatrix7 Facebook] 26d7ca25fd14  DOMAIN-SUFFIX,rocksdb.net
  - [blackmatrix7 Facebook] 32fc8c940870  DOMAIN-SUFFIX,rocksdb.org
  - [blackmatrix7 Facebook] 3384551f17d1  DOMAIN-SUFFIX,draftjs.org
  - [blackmatrix7 Facebook] 3a2d419baffc  DOMAIN-SUFFIX,expresswifi.com
  - [blackmatrix7 Facebook] 3cf57caef2d5  DOMAIN-SUFFIX,liverail.com
  - [blackmatrix7 Facebook] 3eefb23b1917  IP-CIDR,108.168.254.65/32,no-resolve
  - [blackmatrix7 Facebook] 40254ec20183  DOMAIN-SUFFIX,opengraphprotocol.org
  - [blackmatrix7 Facebook] 40ee483f0013  DOMAIN-SUFFIX,parse.com
  - [blackmatrix7 Facebook] 43a0588d7746  DOMAIN-SUFFIX,componentkit.org
  - [blackmatrix7 Facebook] 4602ecc54527  DOMAIN-SUFFIX,friendfeed-media.com
  - [blackmatrix7 Facebook] 499c87b9a6bd  IP-CIDR,108.168.180.96/27,no-resolve
  - [blackmatrix7 Facebook] 510fed3acbef  IP-CIDR,108.168.255.227/32,no-resolve
  - [blackmatrix7 Facebook] 5260969aaa8b  DOMAIN-SUFFIX,mcrouter.org
  - [blackmatrix7 Facebook] 5284f37881ab  DOMAIN-SUFFIX,ip6.static.sl-reverse.com
  - [blackmatrix7 Facebook] 5913e92240f7  DOMAIN-SUFFIX,opencreate.org
  - [blackmatrix7 Facebook] 5d39b577a09e  DOMAIN-SUFFIX,freebasics.com
  - [blackmatrix7 Facebook] 5e228b628725  DOMAIN-SUFFIX,click-url.com
  - [blackmatrix7 Facebook] 6034ae19d7e7  DOMAIN-SUFFIX,atscaleconference.com
  - [blackmatrix7 Facebook] 639ad0dd576a  DOMAIN-SUFFIX,buck.build
  - [blackmatrix7 Facebook] 65a4eb6e7526  DOMAIN-SUFFIX,ogp.me
  - [blackmatrix7 Facebook] 6df7347db2d0  DOMAIN-SUFFIX,opengraphprotocol.com
  - [blackmatrix7 Facebook] 71344c97846b  DOMAIN-SUFFIX,recoiljs.org
  - [blackmatrix7 Facebook] 724d537a35c3  DOMAIN-SUFFIX,flow.dev
  - [blackmatrix7 Facebook] 728c3237fd10  DOMAIN-SUFFIX,freebasics.net
  - [blackmatrix7 Facebook] 7ab39ede754a  DOMAIN-SUFFIX,buckbuild.com
  - [blackmatrix7 Facebook] 7bb051f0b483  DOMAIN-SUFFIX,thefind.com
  - [blackmatrix7 Facebook] 7dc1ffaae097  DOMAIN-SUFFIX,friendfeed-api.com
  - [blackmatrix7 Facebook] 7f3ad5c2ecc8  DOMAIN-SUFFIX,hacklang.org
  - [blackmatrix7 Facebook] 83057d3aac22  DOMAIN-SUFFIX,hhvm.com
  - [blackmatrix7 Facebook] 922ebcd6c71d  DOMAIN-SUFFIX,makeitopen.com
  - [blackmatrix7 Discord] 92b8a78e1893  DOMAIN-SUFFIX,airhorn.solutions
  - [blackmatrix7 Facebook] 9f20db402510  DOMAIN-SUFFIX,reactjs.com
  - [blackmatrix7 Facebook] a436375f1ed9  DOMAIN-SUFFIX,nextstop.com
  - [blackmatrix7 Facebook] a5866e031327  DOMAIN-SUFFIX,mcrouter.net
  - [blackmatrix7 Facebook] ac369eb9d070  DOMAIN-SUFFIX,i.org
  - [blackmatrix7 Facebook] b56371fd0fd4  DOMAIN-SUFFIX,rocksdb.com
  - [blackmatrix7 Facebook] b72b63722f18  DOMAIN-SUFFIX,flow.org
  - [blackmatrix7 Facebook] bd96ef113ba1  DOMAIN-SUFFIX,flowtype.org
  - [blackmatrix7 Facebook] c46731a3344c  DOMAIN-SUFFIX,internet.org
  - [blackmatrix7 Facebook] c48be9a11f69  IP-CIDR,108.168.255.224/32,no-resolve
  - [blackmatrix7 Facebook] c923b34a6ed6  DOMAIN-SUFFIX,terragraph.com
  - [blackmatrix7 Facebook] cfc70a7e7510  DOMAIN-SUFFIX,pyrobot.org
  - [blackmatrix7 Facebook] d7dd65658a4a  DOMAIN-SUFFIX,liverail.tv
  - [blackmatrix7 Facebook] da20b4e6fbbe  DOMAIN-SUFFIX,groups.com
  - [blackmatrix7 Facebook] dc686eb00ad8  DOMAIN-SUFFIX,friendfeed.com
  - [blackmatrix7 Facebook] e011a546d5e7  IP-CIDR,108.168.177.0/27,no-resolve
  - [blackmatrix7 Facebook] e0503ee6d72a  DOMAIN-SUFFIX,sportstream.com
  - [blackmatrix7 Facebook] ec00790da4ff  DOMAIN-SUFFIX,botorch.org
  - [blackmatrix7 Facebook] f1e96940da6c  DOMAIN-SUFFIX,fasttext.cc
  - [blackmatrix7 Facebook] f38e4c1748f3  DOMAIN-SUFFIX,reactjs.org
  - [blackmatrix7 Twitter] f473b05583b1  IP-CIDR,69.195.160.0/19,no-resolve
  - [blackmatrix7 Facebook] f4ed0f4bec33  DOMAIN-SUFFIX,newsfeed.com
```
