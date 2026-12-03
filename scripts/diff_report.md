# Surge Rule Diff Report
Generated: 2026-12-03T16:57:28.795513

## Summary

| Metric | Count |
|--------|-------|
| Files changed | 2 |
| Rules added | 91 |
| Rules removed | 2 |
| Source attribution changed | 0 |

## Per-File Changes

| File | Prev | Curr | Added | Removed | Source Δ |
|------|------|------|-------|---------|----------|
| AI.list | 784 | 875 | +91 | -0 | ~0 |
| Global.list | 24596 | 24594 | +0 | -2 | ~0 |

## AI.list

**Added: 91** (showing first 91)
```
  + [Manual Rules] 00212822a7e2  DOMAIN-SUFFIX,flowiseai.com
  + [Manual Rules] 018b7a410848  DOMAIN,us-discoveryengine.mtls.googleapis.com
  + [Manual Rules] 03c16ecc2030  DOMAIN,discoveryengine.googleapis.com
  + [Manual Rules] 076250d692a7  DOMAIN,dashscope-us.aliyuncs.com
  + [Manual Rules] 090b41ccea50  DOMAIN,businessaicode.eu.rep.googleapis.com
  + [Manual Rules] 0a2a2a2905a7  DOMAIN-SUFFIX,scite.ai
  + [Manual Rules] 0c338a82ad39  DOMAIN-SUFFIX,ap-northeast-1.maas.aliyuncs.com
  + [Manual Rules] 1070b6b0d420  DOMAIN,dashscope-intl.aliyuncs.com
  + [Manual Rules] 13f39e039b74  DOMAIN-SUFFIX,langflow.org
  + [Manual Rules] 147c90d7da5e  DOMAIN,voice.ap-southeast-1.bytepluses.com
  + [Manual Rules] 16c554274a74  DOMAIN-SUFFIX,aider.chat
  + [Manual Rules] 188329a1a766  DOMAIN-SUFFIX,mem.ai
  + [Manual Rules] 1e92b2105600  DOMAIN-SUFFIX,d-id.com
  + [Manual Rules] 1f55b03d5d2d  DOMAIN,build.nvidia.com
  + [Manual Rules] 2177793551a7  DOMAIN-SUFFIX,openwebui.com
  + [Manual Rules] 22eb84da6757  DOMAIN,api.siliconflow.com
  + [Manual Rules] 2580564d91da  DOMAIN-SUFFIX,researchrabbit.ai
  + [Manual Rules] 2c36d061e5e1  DOMAIN,aiplatform.mtls.googleapis.com
  + [Manual Rules] 2c997e2dea64  DOMAIN,geminicli.com
  + [Manual Rules] 2cbb6827ada5  DOMAIN-SUFFIX,runpod.io
  + [Manual Rules] 2eaec9b16099  DOMAIN-SUFFIX,chatboxai.app
  + [Manual Rules] 31d5f579b489  DOMAIN-SUFFIX,jan.ai
  + [Manual Rules] 320b1ff18846  DOMAIN,eu-discoveryengine.googleapis.com
  + [Manual Rules] 32d2371598b1  DOMAIN-WILDCARD,bedrock-runtime.*.amazonaws.com
  + [Manual Rules] 3579b402cbcf  DOMAIN-SUFFIX,invideo.io
  + [Manual Rules] 37dc8d3d016b  DOMAIN-SUFFIX,abacus.ai
  + [Manual Rules] 38196c4f7e88  DOMAIN-SUFFIX,e2b.dev
  + [Manual Rules] 385bbd50f19e  DOMAIN,api.runpod.ai
  + [Manual Rules] 385da9e3696d  DOMAIN-SUFFIX,granola.ai
  + [Manual Rules] 3ad2c2b83ab3  DOMAIN-SUFFIX,fal.ai
  + [Manual Rules] 4a62ed9de23d  DOMAIN-SUFFIX,speechify.com
  + [Manual Rules] 4f70ab4696c6  DOMAIN-SUFFIX,akool.com
  + [Manual Rules] 5023ef1d7c67  DOMAIN,integrate.api.nvidia.com
  + [Manual Rules] 50885d6b3c15  DOMAIN-SUFFIX,fathom.video
  + [Manual Rules] 531bbe97503d  DOMAIN-SUFFIX,krea.ai
  + [Manual Rules] 55a537ac8d7f  DOMAIN-WILDCARD,bedrock-agent.*.amazonaws.com
  + [Manual Rules] 5e2efe702341  DOMAIN,antigravity-ide-auto-updater-974169037036.us-central1.run.app
  + [Manual Rules] 62e833986b03  DOMAIN-SUFFIX,assemblyai.com
  + [Manual Rules] 6cb67c5d9b42  DOMAIN-SUFFIX,lobehub.com
  + [Manual Rules] 72779c17a581  DOMAIN-SUFFIX,viggle.ai
  + [Manual Rules] 77a1d4515fea  DOMAIN-WILDCARD,bedrock-mantle.*.api.aws
  + [Manual Rules] 7b229346e29e  DOMAIN-SUFFIX,tavily.com
  + [Manual Rules] 8019332051bd  DOMAIN-WILDCARD,bedrock-runtime-fips.*.amazonaws.com
  + [Manual Rules] 80903001401b  DOMAIN,discoveryengine.mtls.googleapis.com
  + [Manual Rules] 8582a7bdbd6b  DOMAIN-SUFFIX,deepgram.com
  + [Manual Rules] 863d53a010d6  DOMAIN-SUFFIX,pixverse.ai
  + [Manual Rules] 893f84a8ec00  DOMAIN-WILDCARD,bedrock-agent-runtime.*.amazonaws.com
  + [Manual Rules] 8abfe0882066  DOMAIN-SUFFIX,scispace.com
  + [Manual Rules] 8b2ad9610b66  DOMAIN,ark.ap-southeast.bytepluses.com
  + [Manual Rules] 8c0de65cac33  DOMAIN,antigravity-hub-auto-updater-974169037036.us-central1.run.app
  + [Manual Rules] 8d8c785c24be  DOMAIN-SUFFIX,greptile.com
  + [Manual Rules] 8ef80ae69f08  DOMAIN-SUFFIX,ap-southeast-1.maas.aliyuncs.com
  + [Manual Rules] 932aa96ca37c  DOMAIN-SUFFIX,base44.com
  + [Manual Rules] 97a28ac4d0c1  DOMAIN-SUFFIX,imagine.art
  + [Manual Rules] 9f32d71a83d0  DOMAIN,businessaicode.us.rep.googleapis.com
  + [Manual Rules] a0d9893ba7c3  DOMAIN-SUFFIX,beautiful.ai
  + [Manual Rules] a16553da4930  DOMAIN-SUFFIX,consensus.app
  + [Manual Rules] a55b33071f90  DOMAIN-SUFFIX,emergent.sh
  + [Manual Rules] a7409732d5ed  DOMAIN,ark.ap-southeast-1.byteplusapi.com
  + [Manual Rules] a79a2aa4cdf2  DOMAIN-SUFFIX,openhands.dev
  + [Manual Rules] a8dac063f4af  DOMAIN-SUFFIX,voyageai.com
  + [Manual Rules] ad2993e2017d  DOMAIN-SUFFIX,us-east-1.maas.aliyuncs.com
  + [Manual Rules] af2146213123  DOMAIN-SUFFIX,fish.audio
  + [Manual Rules] b0dea895cd28  DOMAIN-SUFFIX,wavespeed.ai
  + [Manual Rules] b612e4a24b04  DOMAIN-SUFFIX,exa.ai
  + [Manual Rules] b819e9b7cdb8  DOMAIN-SUFFIX,hailuo.ai
  + [Manual Rules] bde013c1909a  DOMAIN-SUFFIX,tldv.io
  + [Manual Rules] bef972c88a6f  DOMAIN-SUFFIX,sambanova.ai
  + [Manual Rules] c6bfc368ab58  DOMAIN-SUFFIX,dyad.sh
  + [Manual Rules] c6c8f46ea236  DOMAIN-SUFFIX,blackbox.ai
  + [Manual Rules] ca35c3b279e6  DOMAIN-SUFFIX,resemble.ai
  + [Manual Rules] cec10ed1be69  DOMAIN-SUFFIX,helicone.ai
  + [Manual Rules] d08cf68f1538  DOMAIN-SUFFIX,fal.run
  + [Manual Rules] d116c9efe106  DOMAIN,cloudcode-pa.sandbox.googleapis.com
  + [Manual Rules] d3a284b63a57  DOMAIN-SUFFIX,cartesia.ai
  + [Manual Rules] d4dd5cdbdbd4  DOMAIN,us-discoveryengine.googleapis.com
  + [Manual Rules] d613b4ec4956  DOMAIN-SUFFIX,openai.azure.com
  + [Manual Rules] d8379043081e  DOMAIN-SUFFIX,fireflies.ai
  + [Manual Rules] da3ef9ab3b32  DOMAIN-SUFFIX,kindroid.ai
  + [Manual Rules] db23dddc6ab5  DOMAIN,gemini-api-docs-mcp.dev
  + [Manual Rules] dbace25073e8  DOMAIN-SUFFIX,ltx.io
  + [Manual Rules] ddb3ab32d671  DOMAIN-SUFFIX,portkey.ai
  + [Manual Rules] de71832cfe08  DOMAIN,businessaicode.googleapis.com
  + [Manual Rules] e0fe145711c0  DOMAIN-SUFFIX,quillbot.com
  + [Manual Rules] e1db0778a5dc  DOMAIN-SUFFIX,fathom.ai
  + [Manual Rules] e4c5b99d2040  DOMAIN,eu-discoveryengine.mtls.googleapis.com
  + [Manual Rules] e5f0f7f91cb7  DOMAIN-SUFFIX,baseten.co
  + [Manual Rules] f02124a65c1c  DOMAIN-SUFFIX,hailuoai.video
  + [Manual Rules] f40a697c8896  DOMAIN-SUFFIX,librechat.ai
  + [Manual Rules] f76dafc0d78b  DOMAIN,businessaicode.mtls.googleapis.com
  + [Manual Rules] fc14eb371fab  DOMAIN-WILDCARD,bedrock.*.amazonaws.com
```

## Global.list

**Removed: 2** (showing first 2)
```
  - [blackmatrix7 Global] 31d5f579b489  DOMAIN-SUFFIX,jan.ai
  - [blackmatrix7 Global] af2146213123  DOMAIN-SUFFIX,fish.audio
```
