# Compatibility and platform matrix

[← Back to README](README.md) · [Platform-first client directory](CLIENTS.md)

This document is a **high-level discovery index**, not an automated interoperability test. A client that bundles Xray or sing-box may support only a **subset** of the core's current protocols, transports and options. Subscription import support is **not** equivalent to raw JSON configuration support.

**Legend:** `Xray` / `sing-box` / `mihomo` / `V2Ray` = core family reported by the project. `Various` = multi-engine or VPN stack. `Unverified` = consult upstream. `Partial-source` = project publishes releases/issues but public source availability is not established. A dash does not assert lack of support.

## User-facing clients

| Client | Platforms | Engine / technology | Distribution / code | Important caveats |
| --- | --- | --- | --- | --- |
| [Qeli](https://github.com/litvinovtd/qeli) | Windows, macOS, Android (upstream claims) | **Qeli custom VPN protocol** | AGPL-3.0 core, MPL-2.0 client dirs | **Beta/pre-1.0, security not independently established**; does not import standard Xray subscriptions |
| [KEQDIS](https://github.com/Lemonochka/keqdroid) | Windows x64, Linux, Android | Xray and mihomo (separate cores) | GPL-3.0; official GitHub APK/ZIP/Linux packages | Do not infer stock sing-box support, iOS builds, or every modern XHTTP option |
| [SVOI](https://github.com/1atex/svoi) | Windows 10/11 x64 | Xray, sing-box, mihomo | [MIT client](https://github.com/1atex/svoi/blob/main/LICENSE) · [GitHub RC builds](https://github.com/1atex/svoi/releases/tag/v0.7.1-rc.5) | [Subscription variants](https://github.com/1atex/svoi/blob/main/README.md) depend on the provider. A working profile for one core does not establish support for the others. |
| [TiredVPN](https://github.com/tiredvpn/tiredvpn) | Linux client/server, Android companion | Dedicated adaptive-tunnel implementation | AGPL-3.0 source and binaries | **Experimental security properties**, dedicated client; not a generic VLESS/Xray import client |
| [RIPDPI](https://github.com/po4yka/RIPDPI) | Android 8.1+ | Local connection controls and filtering diagnostics | AGPL-3.0 or commercial | Rootless local mode is not a remote exit; verify VPN routing separately |
| [NoDPI4Android](https://github.com/GVCoder09/NoDPI4Android) | Android | Local DPI workaround | GPL-3.0; upstream APK beta | Not a remote exit; generally conflicts with a separate Android VPNService; upstream warns that filtering methods vary |
| [Veil](https://github.com/alibakhtiari/Veil) | Desktop, Android | MASQUE/WireGuard tunnel design | AGPL-3.0 | Experimental; check signed binaries and release readiness |
| [VPN Builder](https://github.com/NikiTea/vpn-builder/blob/main/README.en.md) | Windows, macOS, Linux | sing-box HTTP/SOCKS proxy, optional TUN, subscription export | MIT app, [v1.4.2 builds](https://github.com/NikiTea/vpn-builder/releases/tag/v1.4.2) | Default proxy covers apps that use it. TUN routing depends on rules and exclusions. One local VPN active at a time; Unified VPN can pool profiles |
| [v2whitelist](https://github.com/NullCoreDeveloper/v2whitelist) | Android, Windows, Linux, macOS (upstream) | Xray/V2Ray | GPL-3.0 | Experimental network-filtering scenarios; no guarantee of accessibility |
| [WINGS V DeX](https://github.com/WINGS-N/WINGSV_DeX) | Windows, Linux | Xray, VK TURN | Open source | Project-specific VK TURN integration; check desktop builds and permissions |
| [SkipIt](https://github.com/getskipit/skipit) | Windows (upstream repository description) | Xray, sing-box | Open source | Verify supported builds and current transport implementation |
| [INCY](https://github.com/INCY-DEV/incy-platforms) | Android/TV, iOS/tvOS, Windows/macOS/Linux | Xray | **Closed client** / official binary releases | Desktop **pre-alpha**; GitHub hosts releases/metadata and does not contain complete app source |
| [OneXray](https://github.com/YuanDevTeam/OneXray) | Android, iOS, Windows, macOS, Linux | Xray | GPL-3.0 | Imports share links, JSON, and provider subscriptions; verify each OS's packaged build |
| [Clash Mi](https://github.com/KaringX/clashmi) | Android, iOS, Windows, macOS, Linux | mihomo | GPL-3.0 | Mihomo YAML config, not native arbitrary Xray JSON |
| [FlClashX](https://github.com/pluralplay/FlClashX) | Android/TV, Windows, macOS, Linux (per upstream) | mihomo | GPL-3.0 | Community fork; Remnawave-specific HWID/metadata features |
| [husi](https://github.com/xchacha20-poly1305/husi) | Android, Windows, Linux, macOS Apple Silicon | sing-box family | Source available | No asserted macOS Intel desktop or Windows ARM64 package |
| [V2Box](https://apps.apple.com/us/app/v2box-v2ray-client/id6446814690) | iOS, iPadOS, supported Macs | Xray, multiple tunnel types | Closed, App Store | Store notes mention MasterDNS/DNSTT; protocol features need per-version tests |
| [AnyPortal](https://github.com/AnyPortal/AnyPortal) | Windows, macOS, Linux, Android | Xray, sing-box, mihomo, V2Ray | Source repository | **No working iOS TUN** per upstream; distinct OS feature sets |
| [GenyConnect](https://github.com/genyleap/GenyConnect) | Cross-platform (see releases) | Secure tunnel/routing client | GPL-3.0 | Exact operating modes/permissions require verification per OS |
| [FlClash for HarmonyOS](https://github.com/se-planet/FlClash-HarmonyOS) | HarmonyOS 7 ARM64 | Concord | GPL-3.0 | Independent port. The [v0.9.6.8 HAP](https://github.com/se-planet/FlClash-HarmonyOS/releases/tag/v0.9.6.8) requires [local developer signing](https://github.com/se-planet/FlClash-HarmonyOS/blob/main/INSTALL.md). No servers or subscriptions included. |
| [Hey](https://github.com/popsiclelmlm/Hey) | HarmonyOS NEXT | Tunnel and protocol-debugging client | GPL-3.0 | Native HarmonyOS, not interchangeable with Android VPN apps |
| [v2rayN](https://github.com/2dust/v2rayN) | Windows, Linux, macOS | Xray, sing-box and others | Open source | Profile types vary between cores/releases |
| [V2pn](https://github.com/Piwqust/V2pn) | Windows 10/11, macOS 13.6+ (x64, ARM64) | Xray, sing-box, mihomo (based on v2rayN) | GPL-3.0; [GitHub releases](https://github.com/Piwqust/V2pn/releases) | [Upstream README](https://github.com/Piwqust/V2pn#readme) lists VLESS, VMess, Trojan, Shadowsocks, Hysteria2, TUIC and WireGuard; transports depend on the core and are not verified here. VPN mode needs administrator rights (Windows) or the user's password (macOS); kill switch is off by default. Sends a [hashed device ID](https://github.com/Piwqust/V2pn/blob/v2pn/docs/partners/README.md) to the subscription server for device limits. |
| [L×Box](https://github.com/Leadaxe/LxBox) | Android | sing-box-lx fork (XHTTP, AmneziaWG, MASQUE etc.) | GPL-3.0 | Maintainer-reported features; use matching fork build; one Android VpnService |
| [Rethink DNS + Firewall](https://github.com/celzero/rethink-app) | Android | DNS/firewall/WireGuard proxifier | Apache-2.0 | No implicit compatibility with arbitrary Xray/Clash subscription URLs |
| [Mobile SSH](https://mobile-ssh.github.io/) | Android | SSH VPN, WireGuard, Shadowsocks, OpenVPN; local SOCKS5 over SSH | Closed; [Google Play](https://play.google.com/store/apps/details?id=io.github.mobile_ssh) | [Documented limitations](https://mobile-ssh.github.io/docs/port-forwarding/#vpn-routing-on-android): SSH carries TCP/DNS and blocks other assigned UDP; Shadowsocks excludes AEAD-2022/plugins; OpenVPN excludes external files, TAP and interactive authentication challenges. The local SOCKS5 proxy is separate from system VPN routing. No always-on/lockdown guarantees; user supplies the endpoint/profile. |
| [Nova VPN](https://github.com/saltbox-studio/nova-vpn) | Windows, Android | OpenVPN | GPL-2.0; source and GitHub releases | Connects only to free public VPN Gate and VPNBook servers; no account or telemetry; speed, availability and the country list depend on those third-party servers; Android APK is test-signed |
| [Spoofy](https://github.com/ringolol/Spoofy) | iOS, macOS | Local DPI HTTP/SOCKS proxy | MIT | iOS Wi-Fi/app proxy or sideload; does **not** tunnel all cellular traffic |
| [v2rayNG](https://github.com/2dust/v2rayNG) | Android | Xray, V2Fly | Open source | Android VPN slot; TUN behavior differs from desktop |
| [WINGS V](https://github.com/WINGS-N/WINGSV) | Android | Xray, WireGuard/AmneziaWG, VK TURN | Open source | Some hotspot/transport features need root and specific deployment |
| [v2RayTun](https://github.com/LXST-CODE/v2RayTun) | Android/TV, iOS, macOS, Windows, Linux | Xray, AmneziaWG integration | **Closed** / release-oriented GitHub | Separate OS release tracks; Android/Windows TUN DNS behavior must be checked per release |
| [SFA](https://github.com/SagerNet/sing-box-for-android) | Android | sing-box | Open source | No promise of feature parity with CLI |
| [ByeByeDPI](https://github.com/romanvht/ByeByeDPI) | Android | Local DPI desync through ByeDPI | Open source | Not a remote VPN exit; competes for Android VPN slot |
| [DesyncDroyd](https://github.com/sigmabosshvh/DesyncDroyd) | Android | zapret2 / nfqws2 | Source repository | Shizuku/permissions and device-specific capabilities require checking |
| [NekoBox for Android](https://github.com/MatsuriDayo/NekoBoxForAndroid) | Android | sing-box family | Open source | Confirm recent release, not just Git pushes |
| [Clash Meta for Android](https://github.com/MetaCubeX/ClashMetaForAndroid) | Android | mihomo / Clash Meta | Open source | Clash subscriptions/configs differ from Xray |
| [Mihomet](https://github.com/mihomet/mihomet) | Android 8+ | [Patched mihomo](https://github.com/mihomet/core) | GPL-3.0; [v1.3.9 APKs](https://github.com/mihomet/mihomet/releases/tag/v1.3.9) for ARM64, ARMv7, x86_64 | Selected Xray JSON/JSONC and Happ formats are converted, not executed by native Xray; conversion is not lossless. Upstream reports ARM64 installation/launch and root-service shutdown checks, but incomplete physical VPN roaming/root TProxy coverage and a failing API 35 test. AI-generated code; no independent audit. Optional analytics off by default; HWID sent to subscription server by default (configurable). Prefer non-root testing with a separate subscription; review panel URL migrations before using sensitive custom headers. |
| [Waarp](https://github.com/INNVoices/waarp) | Windows 10/11 x64, Android 10+ | sing-box-lx (Windows), patched libbox (Android) | Apache-2.0 desktop / GPL-3.0-or-later Android application code; [1.0.0 preview releases](https://github.com/INNVoices/waarp/releases/tag/preview-2026-11-22-r2) | Per-app/domain routes; Windows adds process/service rules. Engine support does not establish client compatibility for every transport. Windows EXE unsigned, Android APKs debug-signed and not compatible with r5/production signing identities. No independent Windows firewall kill switch; engine failure may restore direct traffic. Android control-plane subscription/catalog fetches can use physical network. Optional third-party public nodes are untrusted; do not treat as vetted exits. Prefer own profiles. See [reliability](https://github.com/INNVoices/waarp/blob/preview-2026-11-22-r2/docs/RELIABILITY.md) and [release evidence](https://github.com/INNVoices/waarp/blob/preview-2026-11-22-r2/docs/RELEASES.md). |
| [Workbench VPN](https://github.com/DavidVoitenko/proxy-workbench/tree/main/native/android-vpn) | Android 10+, Android TV | mihomo | GPL-3.0; [signed APKs](https://github.com/DavidVoitenko/proxy-workbench/releases/latest) for ARM64, ARMv7, x86_64 | Finds and tests third-party public nodes only after explicit opt-in (disabled by default); in-app risk warnings, consent revocable, operator authorization is not verified. Also accepts personal servers, share links and HTTPS subscriptions. Android 8 and 9 are not supported. |
| [Exclave](https://github.com/ExclaveNetwork/Exclave) | Android | Proxy client | Open source | See upstream for exact core and supported formats |
| [Hiddify](https://github.com/hiddify/hiddify-app) | Windows, macOS, Linux, Android, iOS | sing-box family / multiple protocols | Open source | Mobile store builds and GitHub releases may differ |
| [Karing](https://github.com/KaringX/karing) | Android, iOS, desktop | sing-box-related routing | Open source | Verify current platforms and transport support |
| [Amnezia VPN](https://github.com/amnezia-vpn/amnezia-client) | Desktop, Android, iOS | WireGuard / AmneziaWG / additional integrations | Open source | Primarily a self-hosted VPN suite, not generic Xray GUI |
| [Clash Verge Rev](https://github.com/clash-verge-rev/clash-verge-rev) | Windows, macOS, Linux | mihomo | Open source | Clash/Mihomo configuration family |
| [FlClash](https://github.com/chen08209/FlClash) | Multi-platform | mihomo | Open source | Check builds per operating system |
| [Clash Party](https://github.com/mihomo-party-org/clash-party) | Desktop | mihomo | Open source | GUI features may lag core features |
| [Throne](https://github.com/throneproj/Throne) | Windows, macOS, Linux | sing-box | Open source | Migration from Nekoray is not always 1:1 |
| [GUI.for.SingBox](https://github.com/GUI-for-Cores/GUI.for.SingBox) | Desktop | sing-box | Open source | Native build availability varies |
| [v2rayA](https://github.com/v2rayA/v2rayA) | Linux, Windows, macOS | Xray/V2Ray | Open source | Transparent proxy requires OS/network permissions |
| [Satelite Proxy](https://github.com/zn0wii/satelite-proxy) | Desktop | Xray, sing-box, mihomo | Open source | Relatively new; validate specific imported subscriptions |
| [Zephyr](https://github.com/Juwan-Hwang/Zephyr) | Desktop | mihomo | Open source | Relatively new |
| [Bettbox](https://github.com/appshubcc/Bettbox) | Desktop, Android/TV (per upstream) | Network proxy toolbox | Open source | Exact core/protocol matrix unverified |
| [Happ Desktop](https://github.com/Happ-proxy/happ-desktop) / [Happ iOS](https://github.com/Happ-proxy/happ-ios) | Windows, macOS, Linux, Android, iOS, TV (per vendor) | Xray | Proprietary | Official platform-specific GitHub repositories document distributions; they do not necessarily publish full source |
| [Streisand](https://apps.apple.com/us/app/streisand/id6450534064) | iOS, iPadOS and other Apple platforms per store | Proxy client | Proprietary | Availability varies by storefront |
| [Shadowrocket](https://apps.apple.com/us/app/shadowrocket/id932747118) | Apple platforms per store | Multi-protocol proxy | Proprietary/paid | Exact protocol support depends on version |
| [SwByeDPI](https://github.com/mIwr/SwByeDPI) | iOS | Local ByeDPI wrapper | Open source | Not a remote VPN service |
| [MuseDPI](https://github.com/zondaxxx/MuseDPI) | iOS, Android | Local DPI bypass | Open source | Not an anonymous VPN exit |
| [xrayGOUI](https://github.com/pahaone/xrayGOUI) | Windows, Linux (x64) | Xray; AmneziaWG via amneziawg-go | Apache-2.0; portable ZIP releases | **Local proxy mode; system proxy integration on Windows only; no system-wide TUN**; WireGuard profiles work as AmneziaWG only; TUIC not supported; no QR import |

## Server management

| Project | Backend focus | Primary purpose | Note |
| --- | --- | --- | --- |
| [WINGS V Panel](https://github.com/WINGS-N/wingsv-panel) | WINGS V ecosystem | Client profile and management control | Not an ordinary generic Xray panel |
| [WINGS 3x-ui fork](https://github.com/WINGS-N/3x-ui) | Xray plus VK TURN integration | Forked server panel | Upstream-specific changes; do not assume upstream 3x-ui compatibility |
| [swgPanel](https://github.com/SanityProtocol/swg-panel) | WireGuard / AmneziaWG | Web panel for VPN users and nodes | Not an Xray/VLESS panel |
| [WireGuard Easy](https://github.com/wg-easy/wg-easy) | WireGuard | Web client management | Does not administer arbitrary Xray/sing-box profiles |
| [3x-ui](https://github.com/MHSanaei/3x-ui) | Xray | Single-/multi-server panel, clients and subscriptions | Feature set evolves quickly |
| [x-ui](https://github.com/alireza0/x-ui) | Xray | Inbounds and user management | Different project from 3x-ui |
| [s-ui](https://github.com/alireza0/s-ui) | sing-box | Web management panel | Sing-box configuration family |
| [Remnawave](https://github.com/remnawave/panel) | Xray | Subscription, user and node management | Verify license and deployment requirements |
| [Marzban](https://github.com/Gozargah/Marzban) | Xray | Multiuser/subscription management | Companion node deployment is separate |
| [Hiddify Manager](https://github.com/hiddify/Hiddify-Manager) | Multi-protocol | Anti-censorship panel | Consult version-specific documentation |
| [MetaCubeXD](https://github.com/MetaCubeX/metacubexd) | mihomo | Client/core monitoring dashboard | **Not** equivalent to a VPN service billing panel |
| [Nikki](https://github.com/nikkinikki-org/OpenWrt-nikki) | mihomo | OpenWrt client transparent proxy plugin | Requires firmware/kernel/firewall4 support; not a general desktop client |

## Router and subscription integrations

| Project | Platform / backend | Use case | Important caveats |
| --- | --- | --- | --- |
| [WayHop](https://github.com/awadak3davra/wayhop) | OpenWrt/Entware; sing-box | Browser-based configuration, failover and traffic charts | **Pre-1.0**; may overlap existing firewall/routing policies |
| [routeflux](https://github.com/Alaxay8/routeflux) | OpenWrt; Xray | Subscribe/select nodes and transparent proxy routing | Firmware, firewall and DNS configuration must be verified |
| [Asuswrt-Merlin AmneziaWG](https://github.com/william-aqn/asuswrt-merlin-amneziawg) | ASUS Merlin/Entware; AmneziaWG | Router client and server, selective routes | Firmware/architecture-specific |
| [Caspian-BYOC](https://github.com/Iman/caspian) | Windows, macOS, Linux, Raspberry Pi; Xray and separate engines | Wi-Fi hotspot gateway using user-supplied profiles | Requires administrative rights and hotspot-capable Wi-Fi; only hotspot-connected devices are routed; UDP and real-device testing vary by connection method ([upstream limits](https://github.com/Iman/caspian#limits)) |
| [Remnawave Subscription Middleware](https://github.com/Mrvibecodic/remnawave-subscription-middleware) | Remnawave subscriptions | Mirroring, profile modification and access rules | Sensitive subscription data, reverse-proxy trust and authentication |
| [MCP Remnawave](https://github.com/TrackLine/mcp-remnawave) | Remnawave API | Administrative automation and integrations | Never expose an unrestricted control/API token to untrusted agents |

## Tunneling and camouflage compatibility

| Tool | Endpoints and scope | What it does not do |
| --- | --- | --- |
| [wireproxy](https://github.com/windtf/wireproxy) | WireGuard client to local SOCKS5/HTTP | No general system-wide TUN; SOCKS5 UDP not implemented as described upstream |
| [wireproxy-awg](https://github.com/artem-russkikh/wireproxy-awg) | AmneziaWG-compatible userspace WireGuard-to-SOCKS | Not a generic Xray protocol converter |
| [wg-obfuscator](https://github.com/ClusterM/wg-obfuscator) | UDP wrapping on both client and self-hosted server | Not a VPN client/server; requires deployment at both ends |
| [MTProxy](https://github.com/TelegramMessenger/MTProxy), [Telemt](https://github.com/telemt/telemt), [mtg](https://github.com/9seconds/mtg) | Telegram-only transport | Cannot replace a whole-device VPN |
| [iodine](https://github.com/yarrick/iodine) | Client/server DNS tunnel carrying IPv4 | Not encrypted DNS alone; both endpoints need compatible protocol versions |

<a id="mobile-allowlist-transport-compatibility"></a>

## Allowlist transport compatibility

See the dedicated [Allowlist Bypass](README.md#allowlist-bypass) catalog and [platform downloads](CLIENTS.md). Evidence reviewed 2026-12-27 is documentation/release evidence only, not a field test, security audit or interoperability certification. Applicable globally where a compatible carrier is reachable; Russian call-service implementations are service-specific, not universally portable. A reachable service or resolver is necessary; a complete data outage is not a filtering problem a tunnel can fix.

| Project | Platforms / client mode | Carrier and endpoint | License / limitations |
| --- | --- | --- | --- |
| [OpenFlux](https://github.com/p1neappleXpress/OpenFlux) | Windows/macOS/Linux, Android, iOS TestFlight; CLI and GUI | Document/web-service transport with matching exit; IPv4 TCP/UDP; L3 Linux/root or L4 userspace exit | GPL-3.0 core; app repositories linked in CLIENTS; service sessions, quotas and transport versions vary |
| [Whitelist Bypass](https://github.com/kulikov0/whitelist-bypass) | Desktop TUN/SOCKS5, Android VPN, iOS proxy/VPN IPA, Linux/FreeBSD CLI | WebRTC data or VP8 video with matching creator; VK, Telemost, WB Stream, DION, Bitrix24, Blink | MIT; iOS proxy is not a system VPN; VPN IPA requires appropriate signing; no VK CLI joiner |
| [olcOS](https://github.com/olcOS/olcos) | Android 8+, iOS/iPadOS 17+; APK/IPA | WebRTC calls plus separate direct Xray; Linux server | MIT; free Apple signing proxy-only; direct Xray is not the call transport; root server installation |
| [Ghostlane](https://github.com/ghostlane-project/ghostlane) | Android, iOS, Windows/macOS/Linux, Linux CLI | [olcRTC fork](https://github.com/ghostlane-project/olcrtc), direct proxy protocols | MIT app / Apache-2.0 fork; version-matched server; not guaranteed compatible with historic upstream |
| [olcRTC (original)](https://github.com/openlibrecommunity/olcrtc) | Historical desktop CLI and Android bindings | TCP/SOCKS5 via WebRTC/SFU | Historic WTFPL, archived; [Crossloom](https://github.com/crossloom/crossloom) (Unlicense) is named successor but still early-stage |
| [vk-turn-proxy](https://github.com/cacggghp/vk-turn-proxy) / [Good TURN](https://github.com/FSnikers/vk-turn-proxy-docker) | Multi-platform CLI; fork Docker/scripts and separate client apps | TURN relay, matching client and server; Good TURN documents WireGuard/Hysteria | GPL-3.0; fork differences matter; no blanket interoperability or official APK claim |
| [AntiWhitelist](https://github.com/YakovSava/anti-whitelist-rus) | Android 8+ VpnService, source build | WireGuard via VK or Telemost TURN, Good TURN server | MIT; needs matching VPS/WireGuard; current APK release unverified |
| [PWDTT](https://github.com/luminescq/PWDTT) | Windows/Linux/macOS WireGuard interface | VK TURN with wdtt-server | GPL-3.0; network privileges; not generic TURN interoperability |
| [VK TURN proxy for iOS](https://github.com/anton48/vk-turn-proxy-ios) | iOS Network Extension, TestFlight/IPA | TURN relay, compatible server | GPL-3.0; paid developer signing requirements for VPN IPA |
| [WINGS V](https://github.com/WINGS-N/WINGSV) / [DeX](https://github.com/WINGS-N/WINGSV_DeX) | Android / Windows/Linux | Xray, VK TURN with WireGuard-family transport | GPL-3.0 clients; root-dependent Android features and fork-specific setup |
| [MasterDnsVPN](https://github.com/masterking32/MasterDnsVPN), [StormDNS](https://github.com/nullroute1970/StormDNS), [Slipstream](https://github.com/EndPositive/slipstream), [dnstt](https://www.bamsoftware.com/software/dnstt/), [iodine](https://github.com/yarrick/iodine) | Protocol-specific client/server; app support varies | DNS tunnel, usable DNS path, configured matching endpoint | Different wire formats; not DoH/DoT; resolver policies, packet sizes, latency and bandwidth limit operation |
| [SlipNet](https://github.com/anonvector/SlipNet) / [SlipGate](https://github.com/anonvector/slipgate) | Android 7+, Go CLI / Linux server | DNSTT, NoizDNS, VayDNS, Soar, Slipstream; other independent transports | AGPL-3.0; match transport and backend, review DNS/server privileges |
| [dnstc](https://github.com/net2share/dnstc) / [dnstm](https://github.com/net2share/dnstm) | Desktop CLI/TUI / Linux server | DNSTT and Slipstream; dnstm also VayDNS | MIT; server support does not imply support in dnstc; protocol-specific backends |
| [VayDNS](https://github.com/net2share/vaydns) | Userspace TCP forwarder, client/server | DNS via UDP, DoH or DoT | CC0-1.0; dnstt compatibility mode explicit; no TUN or built-in proxy |
| [Soar](https://github.com/getlantern/soar) | Client/server transport library | Multipath DNS | Apache-2.0; pre-release, wire compatibility may change |
| [WhiteDNS](https://github.com/WhiteDNS/WhiteDNS-Android) | Android VPN/proxy | DNS tunneling | Proprietary source-available; redistribution restrictions; check versions |
| [webdav-tunnel](https://github.com/spkprsnts/webdav-tunnel) | Go CLI, WireTurn Android | WebDAV storage and matching TCP/SOCKS5 endpoint | MIT; polling latency, storage access, optional encryption; not UDP |
| [WireTurn](https://github.com/spkprsnts/WireTurn) | Android 8+ | Multiple WebRTC, WebDAV and service-specific engines | GPL-3.0 app; mixed engine licenses; each requires compatible backend |
| [Turnable](https://github.com/TheAirBlow/Turnable) | Core and matching server | TCP/UDP via TURN | PolyForm Noncommercial; upstream SFU mode planned |
| [Free Turn Proxy](https://github.com/hackdiaz-dev/free-turn-proxy) | Core, separate Android companion | TURN tunnel with compatible VPS | Custom Happy Bunny License; check each client license |
| [qWDTT](https://github.com/SpaceNeuroX/proxy-turn-vk-android) | Android VPN | VK TURN to own VPS | GPL-3.0; independent fork of archived WDTT |
| [CSQTT-Rebirth](https://github.com/Afteroid/csqttr) | Android, server | TURN/RTP | PolyForm Noncommercial; check client/server versions |
| [TgCallTunnel](https://github.com/NekoPitar/TgCallTunnel) | Android 8+, Linux VPS | Telegram call transport; MTProto proxy connectivity | GPL-3.0; account/session security and reachability matter |
| [Anazoa](https://github.com/anazoa/anazoa) | Two compatible peer endpoints | MAX WebRTC IP tunnel | Apache-2.0 research prototype; no independent field test |
| [v2whitelist](https://github.com/NullCoreDeveloper/v2whitelist) | Android and desktop Xray client | Profile selection and failover, compatible upstream proxy | GPL-3.0; ordinary Xray transports are not automatically allowed |
| [Russia-whitelist-bypass](https://github.com/trymyfear/Russia-whitelist-bypass) | Ubuntu relay/exit, existing compatible clients | Xray reverse proxy and VLESS/REALITY | MIT scripts; two reachable nodes; inspect privileged deployment; domestic IP alone does not establish access |

A service-specific transport is not necessarily a device-wide VPN. Local SOCKS/HTTP proxy routing, TUN routing, endpoint trust, DNS and UDP coverage must be checked separately. Do not mix TURN/RTC implementations merely because they use the same service; their framing and authentication can differ.

## Protocol and transport vocabulary

| Term | Type | Do not confuse with |
| --- | --- | --- |
| VLESS, VMess, Trojan, Shadowsocks | Proxy protocols | TLS/REALITY and network transport |
| REALITY | Security/handshake layer in supported Xray-style stacks | Complete VPN protocol |
| TCP, gRPC, WebSocket, XHTTP | Transport mechanisms | Core/protocol labels |
| Hysteria 2, TUIC | QUIC-family proxy protocols | Plain UDP forwarding |
| WireGuard / AmneziaWG | VPN protocol family | SOCKS/HTTP proxy |
| DNS over HTTPS (DoH) | Encrypted DNS resolution | DNS-based VPN tunneling |
| DNS tunneling | Carrying a payload over DNS messages | DoH, DoT or DNSCrypt alone |
| Decentralized VPN (dVPN) | VPN routing through distributed network/nodes | Private mesh network with no public exit |
| Private encrypted mesh / overlay | Connecting devices in a cryptographic virtual network | Public web exit node or anonymity guarantee |
| TUN | Virtual network interface / traffic interception | Anonymous VPN provider |
| DPI-bypass / desync | Local filtering-circumvention technique | Encrypted remote exit |
| Subscription URL | Profile delivery and update mechanism | Transport protocol |

## How to verify an actual combination

1. Record **client name + exact version**, operating system, core version and configuration format.
2. Confirm upstream supports the **protocol**, **security/handshake layer** and **transport** independently.
3. Test subscription import and raw configuration separately; do not assume identical behavior.
4. Test TCP and UDP, DNS, IPv4/IPv6, reconnects and split tunneling on the same network.
5. Inspect actual egress IP/DNS and client logs. Avoid publishing credentials, node hostnames or subscription tokens.
6. Update this matrix only with upstream documentation, a cited release note or reproducible tests.

**Snapshot:** 2026-10-25. The [main catalog](README.md) collects technical discussions and research sources; [client directory](CLIENTS.md) lists platform-specific releases. This matrix is a source-reviewed discovery aid, **not** a claim that every combination was manually tested.
