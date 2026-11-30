# Surge Rule Diff Report
Generated: 2026-11-30T15:35:12.099932

## Summary

| Metric | Count |
|--------|-------|
| Files changed | 4 |
| Rules added | 63 |
| Rules removed | 42 |
| Source attribution changed | 2 |

## Per-File Changes

| File | Prev | Curr | Added | Removed | Source Δ |
|------|------|------|-------|---------|----------|
| AI.list | 751 | 784 | +33 | -0 | ~2 |
| Download.list | 1609 | 1613 | +4 | -0 | ~0 |
| Global.list | 24621 | 24596 | +0 | -25 | ~0 |
| Speedtest.list | 1711 | 1720 | +26 | -17 | ~0 |

## AI.list

**Added: 33** (showing first 33)
```
  + [Rabbit-Spec AIGC] 052010aaf89d  DOMAIN-SUFFIX,plannotator.ai
  + [Rabbit-Spec AIGC] 0b1f2ebe8564  DOMAIN-SUFFIX,comfyci.org
  + [Rabbit-Spec AIGC] 0d32e0b5d06f  DOMAIN-SUFFIX,dreamgen.com
  + [Rabbit-Spec AIGC] 12c889124300  DOMAIN-SUFFIX,deepwiki.com
  + [Rabbit-Spec AIGC] 2ed68a35cca2  DOMAIN-SUFFIX,anythingllm.com
  + [Rabbit-Spec AIGC] 3856a6116df0  DOMAIN,openai.qualtrics.com
  + [Rabbit-Spec AIGC] 3ff484234224  DOMAIN-SUFFIX,coderabbit.gallery.vsassets.io
  + [Rabbit-Spec AIGC] 40dca01ce6de  DOMAIN-SUFFIX,novelai.net
  + [Rabbit-Spec AIGC] 4ada3d2df618  DOMAIN-SUFFIX,syntx.ai
  + [Rabbit-Spec AIGC] 4c3e55b75c63  DOMAIN-SUFFIX,openspec.dev
  + [Rabbit-Spec AIGC] 56762a488d29  DOMAIN-SUFFIX,moonshot.ai
  + [Rabbit-Spec AIGC] 5c219a815f3f  DOMAIN-SUFFIX,kimi.ai
  + [Rabbit-Spec AIGC] 659ed0a9cd85  DOMAIN-SUFFIX,minimax.io
  + [Rabbit-Spec AIGC] 6c6c51bf6675  DOMAIN-SUFFIX,arena.ai
  + [Rabbit-Spec AIGC] 834282953bca  DOMAIN-SUFFIX,context7.com
  + [Rabbit-Spec AIGC] 8a0861326d2b  DOMAIN-SUFFIX,deepwiki.org
  + [Rabbit-Spec AIGC] 8da9c4751c98  DOMAIN-SUFFIX,spicywriter.com
  + [Rabbit-Spec AIGC] 95aef813a956  DOMAIN-SUFFIX,oystermercury.top
  + [Rabbit-Spec AIGC] 9c1e83ead256  DOMAIN-SUFFIX,typesafe.ai
  + [Rabbit-Spec AIGC] a7c70c72cec9  DOMAIN-SUFFIX,mozilla.ai
  + [Rabbit-Spec AIGC] ab15b437afe8  DOMAIN-SUFFIX,notegpt.io
  + [Rabbit-Spec AIGC] ad35ea1d73e6  DOMAIN-SUFFIX,clawhub.ai
  + [Rabbit-Spec AIGC] b605844078b6  DOMAIN-SUFFIX,copilot.com
  + [Rabbit-Spec AIGC] bba344715e37  DOMAIN-SUFFIX,dola.com
  + [Rabbit-Spec AIGC] c26f76dd23bc  DOMAIN-SUFFIX,ai.azure.com
  + [Rabbit-Spec AIGC] c7dd4aa0f8c5  DOMAIN-SUFFIX,tapnow.ai
  + [Rabbit-Spec AIGC] d18d979d2495  DOMAIN-SUFFIX,copilot-stg.com
  + [Rabbit-Spec AIGC] df13fc3c43f1  DOMAIN,copilot-telemetry-service.githubusercontent.com
  + [Rabbit-Spec AIGC] e4c8a401853f  DOMAIN-SUFFIX,tripo3d.ai
  + [Rabbit-Spec AIGC] e6b18e67eefa  DOMAIN-SUFFIX,magnific.com
  + [Rabbit-Spec AIGC] edc06f620cd6  DOMAIN-SUFFIX,agentclientprotocol.com
  + [Rabbit-Spec AIGC] ef42f831fef0  DOMAIN-SUFFIX,sider.ai
  + [Rabbit-Spec AIGC] f3b2c7c16e0b  DOMAIN-SUFFIX,talkai.info
```

**Source changed: 2**
```
  ~ 2ee8b7b89090: [Rabbit-Spec AIGC → SukkaW AI]
  ~ fe0aaee956fd: [ConnersHua AI → Rabbit-Spec AIGC]
```

## Download.list

**Added: 4** (showing first 4)
```
  + [SukkaW Download] 88eb7a187114  DOMAIN,beta.armbian.com
  + [SukkaW Download] 9324dc429685  DOMAIN-SUFFIX,sbcmirror.org
  + [SukkaW Download] 9867549ff55a  DOMAIN,apt.armbian.com
  + [SukkaW Download] ed369e12da97  DOMAIN,github.armbian.com
```

## Global.list

**Removed: 25** (showing first 25)
```
  - [blackmatrix7 Global] 052010aaf89d  DOMAIN-SUFFIX,plannotator.ai
  - [blackmatrix7 Global] 0b1f2ebe8564  DOMAIN-SUFFIX,comfyci.org
  - [blackmatrix7 Global] 0d32e0b5d06f  DOMAIN-SUFFIX,dreamgen.com
  - [blackmatrix7 Global] 12c889124300  DOMAIN-SUFFIX,deepwiki.com
  - [blackmatrix7 Global] 2ed68a35cca2  DOMAIN-SUFFIX,anythingllm.com
  - [blackmatrix7 Global] 40dca01ce6de  DOMAIN-SUFFIX,novelai.net
  - [blackmatrix7 Global] 4ada3d2df618  DOMAIN-SUFFIX,syntx.ai
  - [blackmatrix7 Global] 4c3e55b75c63  DOMAIN-SUFFIX,openspec.dev
  - [blackmatrix7 Global] 6c6c51bf6675  DOMAIN-SUFFIX,arena.ai
  - [blackmatrix7 Global] 8a0861326d2b  DOMAIN-SUFFIX,deepwiki.org
  - [blackmatrix7 Global] 8da9c4751c98  DOMAIN-SUFFIX,spicywriter.com
  - [blackmatrix7 Global] 95aef813a956  DOMAIN-SUFFIX,oystermercury.top
  - [blackmatrix7 Global] 9c1e83ead256  DOMAIN-SUFFIX,typesafe.ai
  - [blackmatrix7 Global] a7c70c72cec9  DOMAIN-SUFFIX,mozilla.ai
  - [blackmatrix7 Global] ab15b437afe8  DOMAIN-SUFFIX,notegpt.io
  - [blackmatrix7 Global] ad35ea1d73e6  DOMAIN-SUFFIX,clawhub.ai
  - [blackmatrix7 Global] b605844078b6  DOMAIN-SUFFIX,copilot.com
  - [blackmatrix7 Global] bba344715e37  DOMAIN-SUFFIX,dola.com
  - [blackmatrix7 Global] c7dd4aa0f8c5  DOMAIN-SUFFIX,tapnow.ai
  - [blackmatrix7 Global] d18d979d2495  DOMAIN-SUFFIX,copilot-stg.com
  - [blackmatrix7 Global] e4c8a401853f  DOMAIN-SUFFIX,tripo3d.ai
  - [blackmatrix7 Global] e6b18e67eefa  DOMAIN-SUFFIX,magnific.com
  - [blackmatrix7 Global] edc06f620cd6  DOMAIN-SUFFIX,agentclientprotocol.com
  - [blackmatrix7 Global] ef42f831fef0  DOMAIN-SUFFIX,sider.ai
  - [blackmatrix7 Global] f3b2c7c16e0b  DOMAIN-SUFFIX,talkai.info
```

## Speedtest.list

**Added: 26** (showing first 26)
```
  + [SukkaW Speedtest Servers International] 0cc435ecaed2  DOMAIN,teste.freedomnetwork.net.br
  + [SukkaW Speedtest Servers International] 1b2d33f3bf55  DOMAIN,speedtest4.ekowebtech.net
  + [SukkaW Speedtest Servers International] 2785a4313085  DOMAIN,teste.suprainternet.com.br
  + [SukkaW Speedtest Servers International] 281c33e17703  DOMAIN,speedtest.ecmnet.com.br
  + [SukkaW Speedtest Servers International] 2c1a5f959732  DOMAIN,speedtest-pd.wifiweb.it
  + [SukkaW Speedtest Servers International] 2eb8f5fe1b78  DOMAIN,ookla.speedtest.freethought-internet.co.uk
  + [SukkaW Speedtest Servers International] 2f5b21ad1814  DOMAIN,speedtest-adl.sa.au.hostuniversal.com.au
  + [SukkaW Speedtest Servers International] 3307fbfaba51  DOMAIN,st3.surajnetwork.com
  + [SukkaW Speedtest Servers International] 435df8f008e0  DOMAIN,speedtest.respawnhost.com
  + [SukkaW Speedtest Servers International] 4d517e99e743  DOMAIN,mns.i-systems.com
  + [SukkaW Speedtest Servers International] 52138baf5666  DOMAIN,speedtest-mum.froze.in
  + [SukkaW Speedtest Servers International] 56e9dda42623  DOMAIN,speedteste.netfast.com.br
  + [SukkaW Speedtest Servers International] 5b59c5167680  DOMAIN,sqaookla.ddns.net
  + [SukkaW Speedtest Servers International] 5dc175d6c501  DOMAIN,teste.tstelecomltda.com.br
  + [SukkaW Speedtest Servers International] 6bd15d569f45  DOMAIN,velocidade.csrnetwork.com.br
  + [SukkaW Speedtest Servers International] 6db06cea3422  DOMAIN,speedtest.internetarribes.es
  + [SukkaW Speedtest Servers International] 76c205f9d894  DOMAIN,speedtest.linknetbv.com
  + [SukkaW Speedtest Servers International] 86b839ab050c  DOMAIN,velocidade.4wnet.com.br
  + [SukkaW Speedtest Servers International] 99d636115e4d  DOMAIN,speedtest.kdatacenter.com
  + [SukkaW Speedtest Servers International] 9a9d86f925e8  DOMAIN,speedtest.mumbai.charotarbroadband.in
  + [SukkaW Speedtest Servers International] a8bb5b056ce9  DOMAIN,ookla.speedking.in
  + [SukkaW Speedtest Servers International] b53342228c43  DOMAIN,speedtest.10gtelecomindia.com
  + [SukkaW Speedtest Servers International] c7b8753ec5cd  DOMAIN,speedtest.wiprabroadband.in
  + [SukkaW Speedtest Servers International] dcca764529f0  DOMAIN,ams.speedtest.rustbanned.net
  + [SukkaW Speedtest Servers International] ed7d4d98e7e6  DOMAIN,speedtest.reticule.in
  + [SukkaW Speedtest Servers International] f0ad1384348c  DOMAIN,speedtest.g5nortetelecom.com.br
```

**Removed: 17** (showing first 17)
```
  - [SukkaW Speedtest Servers International] 0b29229a46f7  DOMAIN,velocidade.idnetttelecom.com.br
  - [SukkaW Speedtest Servers International] 42a36a3fbaf2  DOMAIN,speed.megasyy.com
  - [SukkaW Speedtest Servers International] 4571f1abe520  DOMAIN,speedtestmacapa.webflash.net.br
  - [SukkaW Speedtest Servers International] 6fba4db4689f  DOMAIN,ihgtelecom.brsserver.com.br
  - [SukkaW Speedtest Servers International] 6fbf06a1c59f  DOMAIN,speedtest.hynetwifi.it
  - [SukkaW Speedtest Servers International] 73ae62b70286  DOMAIN,seednet-tc1.seed.net.tw
  - [SukkaW Speedtest Servers International] 8b40d9ed9e30  DOMAIN,speedtestvlc.zafirotelecom.com
  - [SukkaW Speedtest Servers International] 8fb9855a4808  DOMAIN,reikonteste.reikoninternet.com.br
  - [SukkaW Speedtest Servers International] 91dd7903cffa  DOMAIN,speedtest.conectaamazonia.com.br
  - [SukkaW Speedtest Servers International] 9ef50333ec52  DOMAIN,speedtestmoh1.airtelbroadband.in
  - [SukkaW Speedtest Servers International] a933b6c67760  DOMAIN,speedtest.wsp.net.br
  - [SukkaW Speedtest Servers International] b39848e99989  DOMAIN,speedtest01.mel1.spintel.net.au
  - [SukkaW Speedtest Servers International] b459f06c8705  DOMAIN,sp1.gleamnet.in
  - [SukkaW Speedtest Servers International] d980d4d61909  DOMAIN,imrteixeira.brsserver.com.br
  - [SukkaW Speedtest Servers International] deb96404f7b3  DOMAIN,speedtest.amazontelecom.com.br
  - [SukkaW Speedtest Servers International] e4aaf5d1188d  DOMAIN,speedtest.redevisualnet.com.br
  - [SukkaW Speedtest Servers International] f49392ed724e  DOMAIN,test.accesso.net.br
```
