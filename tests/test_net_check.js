// node tests/test_net_check.js — synthetic data only; never makes network requests.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const source = fs.readFileSync(path.join(__dirname, '../Module/net-check.js'), 'utf8');

async function execute(input = {}, responder = () => ({ status: 500, body: '' })) {
  const calls = [], logs = [], notices = [], storage = { ...(input.storage || {}) };
  let completed = 0, complete;
  const done = new Promise(resolve => { complete = resolve; });
  const request = (opts, cb) => {
    calls.push(opts);
    const res = responder(opts, calls.length);
    if (!res) return;
    if (res.error) cb(res.error);
    else cb(null, { status: res.status ?? 200, headers: res.headers || {} }, typeof res.body === 'string' ? res.body : JSON.stringify(res.body || {}));
  };
  const context = {
    console: { log: (...args) => logs.push(args.join(' ')) },
    setTimeout: (fn, ms) => setTimeout(fn, Math.min(ms, 5)),
    clearTimeout,
    $persistentStore: { read: k => (Object.prototype.hasOwnProperty.call(storage, k) ? storage[k] : null), write: (v, k) => { storage[k] = v; return true; } },
    $notification: { post: (...args) => notices.push(args) },
    $httpAPI: input.$httpAPI || ((method, url, body, cb) => cb({ requests: [] })),
    $utils: { ipaso: input.ipaso || (() => 'Example ISP') },
    $network: input.$network,
    $argument: input.$argument || '',
    $httpClient: { get: request, post: request },
    $done: value => { completed++; complete(value); },
  };
  vm.runInNewContext(source, context, { timeout: 1000 });
  let watchdog;
  const output = await Promise.race([
    done,
    new Promise((_, reject) => { watchdog = setTimeout(() => reject(new Error('net-check.js did not finish')), 1000); }),
  ]).finally(() => clearTimeout(watchdog));
  await new Promise(resolve => setImmediate(resolve));
  assert.equal(completed, 1, 'net-check.js must call $done once');
  return { output, calls, logs, notices, storage };
}

async function testHelpers() {
  const helpers = source.slice(0, source.lastIndexOf('(async () => {'));
  vm.runInNewContext(helpers + `
    const cfg = readArgs('Mode=unlock&Proxy=A&B=C&StreamingProxy=StreamGrp&AIProxy=同Proxy&MaskIP=false&ShowLAN=true&Notify=on');
    assert.equal(cfg.mode, 'unlock');
    assert.equal(cfg.policy, 'A&B=C');
    assert.equal(cfg.streamingPolicy, 'StreamGrp');
    assert.equal(cfg.aiPolicy, 'A&B=C');
    assert.equal(cfg.maskIP, false);
    assert.equal(cfg.showLAN, true);
    assert.equal(cfg.notify, true);

    assert.equal(readArgs('Proxy=跟随规则&MaskIP={{{MaskIP}}}').policy, '');
    assert.equal(readArgs('MaskIP={{{MaskIP}}}').maskIP, true);

    assert.equal(hostOf('https://my.ippure.com:443/v1/info?x=1'), 'my.ippure.com:443');
    assert.equal(entranceHost('203.0.113.9:443'), '203.0.113.9');
    assert.equal(entranceHost('[2001:db8::1]:443'), '2001:db8::1');
    assert.equal(maskIP('198.51.100.7'), '198.51.••.7');
    assert.equal(maskIP('2001:db8:1234::5'), '2001:db8:••:5');

    assert.equal(resolveURL('/app', 'https://gemini.google.com/'), 'https://gemini.google.com/app');
    assert.equal(resolveURL('//example.com/a', 'https://base.test/p'), 'https://example.com/a');
    assert.equal(countryOf('Tokyo, Japan'), 'JP');
    assert.equal(countryOf('Hong Kong'), 'HK');
    assert.equal(countryOf('Taipei, Taiwan'), 'TW');
    assert.equal(countryOf('São Paulo, Brazil'), 'BR');
    assert.equal(traceRegion('fl=1\\nloc=TW\\nh=x'), 'TW');
    assert.equal(verdict({ score: 15 }).name, undefined);
    assert.equal(verdict({ score: 15 }).text, '15% 极度纯净');
    assert.equal(verdict({ score: 80 }).text, '80% 极度风险');
    assert.equal(errorLabel('Request timed out'), '超时');
    assert.equal(errorLabel('SSL handshake failed'), 'TLS 错误');
  `, { assert });
}

async function testNetMode() {
  const r = await execute({
    $argument: 'Mode=net&MaskIP=true&ShowLAN=true&Proxy=Main&Proxy',
    $network: { v4: { primaryAddress: '192.168.1.20' }, wifi: { ssid: 'HomeWiFi' } },
    $httpAPI: (m, u, b, cb) => cb({
      requests: [
        { URL: 'https://evil.example/?next=https://my.ippure.com/v1/info', policyName: 'WrongPolicy', remoteAddress: '198.51.100.99 (Proxy)' },
        { URL: 'https://my.ippure.com.evil.example/v1/info', policyName: 'WrongPolicy2', remoteAddress: '198.51.100.99 (Proxy)' },
        { URL: 'https://my.ippure.com/v1/info', policyName: 'HK-Relay', remoteAddress: '203.0.113.9:443 (Proxy)' },
      ],
    }),
  }, opts => {
    if (opts.url === 'https://rmb.pingan.com.cn/itam/mas/linden/ip/request') {
      return { body: { data: { ip: '192.0.2.3', countryIsoCode: 'CN', country: '中国', region: '江苏省', city: '南京市', isp: '中国电信' } } };
    }
    if (opts.url === 'https://rmb.pingan.com.cn/itam/mas/linden/ip/request?ip=203.0.113.9') {
      return { body: { data: { ip: '203.0.113.9', countryIsoCode: 'CN', country: '中国', region: '广东省', city: '深圳市', isp: 'BGP' } } };
    }
    if (opts.url === 'https://my.ippure.com/v1/info') {
      return { body: { ip: '198.51.100.7', countryCode: 'JP', country: 'Japan', city: 'Tokyo', asn: 12345, asOrganization: 'Tokyo Net', fraudScore: 12, isResidential: true, isBroadcast: false } };
    }
    return { status: 404 };
  });
  assert.match(r.output.title, /^网络信息 · 12% 极度纯净$/);
  assert.match(r.output.content, /192\.0\.••\.3.*南京 电信/);
  assert.match(r.output.content, /入口.*203\.0\.••\.9.*深圳 BGP/);
  assert.match(r.output.content, /198\.51\.••\.7.*🇯🇵 日本 Tokyo/);
  assert.match(r.output.content, /住宅宽带 · 原生 IP/);
  assert.match(r.output.content, /AS12345 Example ISP/);
  assert.match(r.output.content, /策略.*HK-Relay/);
  assert.match(r.output.content, /192\.168\.1\.20 · HomeWiFi/);
  assert.ok(!r.output.content.includes('WrongPolicy'));

  // Host matching must reject query/lookalike URLs, and IPv6 entrance strips brackets & port
  const v6 = await execute({
    $argument: 'Mode=net&MaskIP=true',
    $httpAPI: (m, u, b, cb) => cb({
      requests: [
        { URL: 'https://evil.example/?u=https://my.ippure.com/v1/info', policyName: 'Leaked', remoteAddress: '198.51.100.2 (Proxy)' },
        { URL: 'https://ipwho.is/', policyName: 'DIRECT', remoteAddress: '[2001:db8:1::9]:443 (Proxy)' },
      ],
    }),
  }, opts => {
    const { hostname } = new URL(opts.url);
    if (hostname === 'rmb.pingan.com.cn') return { error: 'timeout' };
    if (hostname === 'api.bilibili.com') return { status: 503 };
    if (hostname === 'myip.ipip.net') return { body: { data: { ip: '192.0.2.8', location: ['中国', '上海', '上海', '', '联通'] } } };
    if (hostname === 'my.ippure.com') return { status: 502 };
    if (hostname === 'ipwho.is') return { body: { ip: '2001:db8:1::9', country_code: 'TW', country: 'Taiwan', city: 'Taipei', connection: { asn: 64500, org: 'TW ISP' } } };
    return { status: 404 };
  });
  assert.equal(v6.output.title, '网络信息');
  assert.match(v6.output.content, /192\.0\.••\.8/);
  assert.ok(!v6.output.content.includes('Leaked'));
  // Normalized IPv6 entrance equals landing.ip, so entrance row is suppressed
  assert.ok(!v6.output.content.includes('入口'));
  assert.match(v6.output.content, /🌏 台湾 Taipei/);
  assert.match(v6.output.content, /策略.*直连/);

  const totalFail = await execute({ $argument: 'Mode=net' }, () => ({ error: 'Request timed out' }));
  assert.match(totalFail.output.content, /本地和落地都没查到（超时）/);
}

async function testUnlockMode() {
  const seenPolicies = {};
  const r = await execute({
    $argument: 'Mode=unlock&Proxy=MainGrp&StreamingProxy=StreamGrp&AIProxy=同Proxy',
  }, opts => {
    const { hostname, pathname } = new URL(opts.url);
    seenPolicies[`https://${hostname}${pathname}`] = opts.policy;
    if (hostname === 'www.youtube.com' && pathname === '/premium') return { body: '{"countryCode":"TW"} purchaseButtonOverride' };
    if (hostname === 'www.netflix.com' && pathname === '/title/81280792') return { status: 200, body: '<meta property="og:video"> "requestCountry":{"id":"TW"}' };
    if (hostname === 'www.netflix.com' && pathname === '/title/70143836') return { status: 404, body: '' };
    if (hostname === 'disney.api.edge.bamgrid.com' && pathname === '/devices') return { body: { assertion: 'tok1' } };
    if (hostname === 'disney.api.edge.bamgrid.com' && pathname === '/token') return { body: { refresh_token: 'ref1' } };
    if (hostname === 'disney.api.edge.bamgrid.com' && pathname === '/graph/v1/device/graphql') return { body: '{"countryCode":"TW","inSupportedLocation":true}' };
    if (hostname === 'www.disneyplus.com') return { status: 200, body: '' };
    if (hostname === 'api.openai.com' && pathname === '/compliance/cookie_requirements') return { body: '{}' };
    if (hostname === 'ios.chat.openai.com') return { body: '{}' };
    if (hostname === 'chatgpt.com' && pathname === '/cdn-cgi/trace') return { body: 'loc=US\n' };
    if (hostname === 'claude.ai' && pathname === '/cdn-cgi/trace') return { body: 'loc=JP\n' };
    if (hostname === 'claude.ai' && pathname === '/') return { status: 403, body: 'Just a moment...' };
    if (hostname === 'gemini.google.com' && pathname === '/app') return { body: '45631641,null,true' };
    if (hostname === 'gemini.google.com' && pathname === '/_/BardChatUi/data/batchexecute') return { body: ')]}\'\n[[["wrb.fr","K4WWud","[[\\\"Tokyo, Japan\\\",\\\"S1\\\"]]"]]]' };
    return { status: 404 };
  });
  assert.equal(r.output.title, '解锁检测 6/6');
  assert.equal(r.output['icon-color'], '#34C759');
  assert.match(r.output.content, /🌏 YouTube（台湾）/);
  assert.equal(seenPolicies['https://www.youtube.com/premium'], 'StreamGrp');
  assert.equal(seenPolicies['https://chatgpt.com/cdn-cgi/trace'], 'MainGrp');

  const mixed = await execute({ $argument: 'Mode=unlock' }, opts => {
    const { hostname, pathname } = new URL(opts.url);
    if (hostname === 'www.youtube.com' && pathname === '/premium') return { body: 'Premium is not available in your country' };
    if (hostname === 'www.netflix.com' && pathname.startsWith('/title/')) return { status: 404, body: '"countryCode":"SG"' };
    if (hostname === 'disney.api.edge.bamgrid.com' && pathname === '/devices') return { body: { assertion: 'tok1' } };
    if (hostname === 'disney.api.edge.bamgrid.com' && pathname === '/token') return { status: 403, body: 'forbidden-location' };
    if (hostname === 'www.disneyplus.com') return { status: 200, body: '' };
    if (hostname === 'api.openai.com' && pathname === '/compliance/cookie_requirements') return { body: '{}' };
    if (hostname === 'ios.chat.openai.com') return { body: '{"cf_details":"Blocked (1)"}' };
    if (hostname === 'chatgpt.com' && pathname === '/cdn-cgi/trace') return { body: 'loc=SG\n' };
    if (hostname === 'claude.ai' && pathname === '/cdn-cgi/trace') return { body: 'loc=HK\n' };
    if (hostname === 'claude.ai' && pathname === '/') return { status: 200, body: '' };
    if (hostname === 'gemini.google.com' && pathname === '/app') return { body: 'Gemini isn’t currently supported in your country' };
    if (hostname === 'gemini.google.com' && pathname === '/_/BardChatUi/data/batchexecute') return { body: '[[["wrb.fr","K4WWud","[[\\\"Hong Kong\\\",\\\"S1\\\"]]"]]]' };
    return { status: 404 };
  });
  assert.equal(mixed.output.title, '解锁检测 0/6');
  assert.equal(mixed.output['icon-color'], '#FF3B30');
  assert.match(mixed.output.content, /Netflix 仅自制剧/);
  assert.match(mixed.output.content, /Disney\+ 锁定/);
  assert.match(mixed.output.content, /ChatGPT 仅网页/);
  assert.match(mixed.output.content, /Claude 锁定/);
  assert.match(mixed.output.content, /Gemini 锁定/);
}

async function testEventMode() {
  const silent = await execute({ $argument: 'Mode=event&Notify=false' });
  assert.equal(silent.calls.length, 0);
  assert.equal(silent.notices.length, 0);

  const responder = ip => opts => {
    const { hostname } = new URL(opts.url);
    if (hostname === 'rmb.pingan.com.cn') return { body: { data: { ip: '192.0.2.3', countryIsoCode: 'CN', region: '江苏省', city: '南京市', isp: '电信' } } };
    if (hostname === 'my.ippure.com') return { body: { ip, countryCode: 'JP', country: 'Japan', city: 'Tokyo', fraudScore: 10 } };
    return { status: 404 };
  };
  const first = await execute({ $argument: 'Mode=event&Notify=true&MaskIP=true' }, responder('198.51.100.7'));
  assert.equal(first.notices.length, 1);
  assert.match(first.notices[0][1], /192\.0\.••\.3/);
  assert.match(first.notices[0][2], /198\.51\.••\.7.*10% 极度纯净/);

  const same = await execute({ $argument: 'Mode=event&Notify=true', storage: first.storage }, responder('198.51.100.7'));
  assert.equal(same.notices.length, 0);

  const changed = await execute({ $argument: 'Mode=event&Notify=true', storage: first.storage }, responder('198.51.100.8'));
  assert.equal(changed.notices.length, 1);
}

(async () => {
  await testHelpers();
  await testNetMode();
  await testUnlockMode();
  await testEventMode();
  process.stdout.write('NetCheck: helpers, net/unlock/event modes, fallbacks and URL matching passed\n');
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
