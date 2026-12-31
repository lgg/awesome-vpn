# VPN & Proxy Client Directory (October 2026)

[← Awesome VPN](README.md) · [Compatibility notes](COMPATIBILITY.md) · [Troubleshooting](TROUBLESHOOTING.md) · [Contributing](CONTRIBUTING.md)

> Platform-first catalog of proxy/VPN client applications and router integrations. Entries are cross-indexed here for discoverability, not ranked by speed or promised bypass reliability. **Last curated 2026-10-25.**

**Read this before choosing:** These tools do not automatically provide a VPN server or subscription. An Xray client may not fully implement every protocol/transport exposed by Xray-core; **REALITY, XHTTP, TLS, DNS, IPv6, TUN and subscriptions** require independent per-version verification. `[Closed]` means the application source is not published, even if its underlying networking core is open source. Source code in a repository alone is **not** evidence of a security audit.

**Network allowlists (country-independent):** [Allowlist Bypass](README.md#allowlist-bypass) · [transport compatibility](COMPATIBILITY.md#allowlist-transport-compatibility). These are not verified ISP recommendations.

**Quick navigation:** [Desktop](#windows-macos--linux-desktop) · [Android](#android-and-android-tv) · [Apple](#ios-ipados-macos-apple-tv) · [Routers/root](#routers-headless-linux-and-rooted-android) · [Install, updates, safety](#downloads-updates-and-trust)

## Windows, macOS & Linux (desktop)

| Client | Engine / family | Official project or distribution | Status / limitations |
| --- | --- | --- | --- |
| **OpenFlux Desktop** | Web-service/document transports | [Official desktop source](https://github.com/OpenFluxTeam/OpenFluxDesktop) · [Releases](https://github.com/OpenFluxTeam/OpenFluxDesktop/releases) | Windows/macOS/Linux; matching OpenFlux exit; system tunnel or local proxy |
| **Whitelist Bypass** | WebRTC data/video | [Official releases](https://github.com/kulikov0/whitelist-bypass/releases) | MIT; Windows/macOS/Linux creator and joiner; TUN or SOCKS5; matching endpoints |
| **Ghostlane** | olcRTC fork, direct proxy protocols | [Source](https://github.com/ghostlane-project/ghostlane) · [Releases](https://github.com/ghostlane-project/ghostlane/releases) | MIT app; Windows/macOS/Linux; matching engine/server versions |
| **PWDTT** | WireGuard over VK TURN | [Source and releases](https://github.com/luminescq/PWDTT/releases) | GPL-3.0; Windows/Linux/macOS; compatible server, elevated network permissions |
| **WINGS V DeX** | Xray, VK TURN | [Source and releases](https://github.com/WINGS-N/WINGSV_DeX/releases) | GPL-3.0; Windows/Linux; compatible TURN endpoint |
| **v2whitelist (ПроБел)** | Xray | [Official releases](https://github.com/NullCoreDeveloper/v2whitelist/releases) | GPL-3.0; upstream now documents desktop Windows/Linux/macOS; verify OS build and usable profiles |
| **Qeli desktop (beta)** | Dedicated Qeli protocol | [Upstream](https://github.com/litvinovtd/qeli) | **Experimental/pre-1.0**, Windows/macOS; full VPN, not an Xray GUI; see threat model |
| **Veil desktop (experimental)** | MASQUE/WireGuard | [Upstream](https://github.com/alibakhtiari/Veil) | Early stage desktop GUI; check release signing and tested platforms |
| **VPN Builder** | Personal VPN setup, profile switching, QR import | [Source](https://github.com/NikiTea/vpn-builder) · [Releases](https://github.com/NikiTea/vpn-builder/releases) | MIT app, Windows/macOS/Linux, Russian setup screens, unsigned macOS builds. Requires Cloudflare and Gcore accounts, provider permission and quotas |
| **v2rayN** | Xray, sing-box, V2Fly | [Upstream](https://github.com/2dust/v2rayN) | OSS; multi-platform, signed releases; features vary with selected core |
| **SVOI (Windows x64)** | Xray, sing-box, mihomo | [Source](https://github.com/1atex/svoi) · [Installer and portable ZIP](https://github.com/1atex/svoi/releases/tag/v0.7.1-rc.5) | MIT client, third-party cores separately licensed. Pre-release. Providers may supply different server lists per core. |
| **V2pn** | Xray, sing-box, mihomo | [Upstream](https://github.com/Piwqust/V2pn) · [Releases](https://github.com/Piwqust/V2pn/releases) | GPL-3.0; based on v2rayN; Windows 10/11 and macOS 13.6+, x64 and ARM64; no paid code-signing certificate; macOS build is new and little tested on real machines per upstream |
| **v2RayTun** | Xray, AmneziaWG | [Upstream](https://github.com/LXST-CODE/v2RayTun) | Closed client; public releases/roadmap, separate platform tracks |
| **INCY** | Xray | [Upstream](https://github.com/INCY-DEV/incy-platforms) | Closed client; Windows/macOS/Linux desktop builds **pre-alpha** as of Oct 2026 |
| **OneXray** | Xray | [Upstream](https://github.com/YuanDevTeam/OneXray) | GPL-3.0; direct JSON, profiles and provider subscriptions; native installers vary |
| **GenyConnect** | Multi-protocol networking | [Upstream](https://github.com/genyleap/GenyConnect) | GPL-3.0; client and routing features depend on platform builds |
| **AnyPortal** | Xray, sing-box, mihomo, V2Ray | [Upstream](https://github.com/AnyPortal/AnyPortal) | Windows/macOS/Linux/Android source; upstream **iOS TUN currently blocked** |
| **Clash Verge Rev** | mihomo | [Upstream](https://github.com/clash-verge-rev/clash-verge-rev) | OSS; mature desktop policy routing and profiles |
| **FlClash** | mihomo | [Upstream](https://github.com/chen08209/FlClash) | OSS; desktop, Android and Android TV |
| **FlClashX** | mihomo | [Upstream](https://github.com/pluralplay/FlClashX) | GPL-3.0; community fork with Remnawave-oriented features |
| **Clash Party** | mihomo | [Upstream](https://github.com/mihomo-party-org/clash-party) | OSS; desktop GUI |
| **Throne** | sing-box | [Upstream](https://github.com/throneproj/Throne) | GPL-3.0; successor in Nekoray lineage |
| **husi** | sing-box family | [Upstream](https://github.com/xchacha20-poly1305/husi) | Source available; Windows/Linux/macOS Apple Silicon desktop builds; confirm binaries |
| **GUI.for.SingBox** | sing-box | [Upstream](https://github.com/GUI-for-Cores/GUI.for.SingBox) | GPL-3.0; cross-platform GUI |
| **sing-box-windows** | sing-box | [Upstream](https://github.com/xinggaoya/sing-box-windows) | MIT; Tauri desktop UI |
| **OneBox** | sing-box | [Upstream](https://github.com/OneOhCloud/OneBox) | Apache-2.0; macOS upstream support, other systems community/experimental |
| **Satelite Proxy** | Xray, sing-box, mihomo | [Upstream](https://github.com/zn0wii/satelite-proxy) | Newer desktop client; verify individual core versions |
| **KEQDIS** | Xray, mihomo | [Source and official release builds](https://github.com/Lemonochka/keqdroid/releases) | GPL-3.0; Windows x64/Linux desktops, separate Android APK; verify bundled-core feature set |
| **Netch** | Mixed proxies | [Upstream](https://github.com/netchx/netch) | GPL-3.0; Windows-specific; version-dependent mode support |
| **Waarp (Windows)** | sing-box-lx 1.14.2-lx.11 | [Source](https://github.com/INNVoices/waarp) · [1.0.0 preview](https://github.com/INNVoices/waarp/releases/tag/preview-2026-11-22-r2) | Apache-2.0 application code; Windows 10/11 x64, unsigned portable EXE; elevated tunnel; no independent firewall kill switch. |
| **Clash Nyanpasu** | mihomo | [Upstream](https://github.com/libnyanpasu/clash-nyanpasu) | GPL-3.0; desktop |
| **Sparkle** | mihomo | [Upstream](https://github.com/xishang0128/sparkle) | GPL-3.0; work in progress |
| **ClashX.Meta** | Clash Meta | [Upstream](https://github.com/MetaCubeX/ClashX.Meta) | AGPL-3.0; macOS menu bar |
| **ClashBar** | mihomo | [Upstream](https://github.com/Sitoi/ClashBar) | GPL-3.0; native macOS menu bar |
| **V2rayU** | V2Ray/Xray family | [Upstream](https://github.com/yanue/V2rayU) | macOS; subscriptions/share links |
| **V2RayXS** | Xray | [Upstream](https://github.com/tzmax/V2RayXS) | GPL-3.0; macOS |
| **dnstc** | Slipstream, DNSTT | [Upstream](https://github.com/net2share/dnstc) | MIT; cross-platform CLI/TUI; matching server/backend |
| **SlipNet CLI** | Multiple DNS transports | [Upstream](https://github.com/anonvector/SlipNet) | AGPL-3.0; cross-platform Go CLI; matching server |
| **Happ Desktop** | Xray | [Upstream](https://github.com/Happ-proxy/happ-desktop) | Closed; release repository only |
| **ShadowsocksX-NG** | Shadowsocks | [Upstream](https://github.com/shadowsocks/ShadowsocksX-NG) | GPL-3.0; macOS |
| **Invisible Man XRay** | Xray | [Upstream](https://github.com/InvisibleManVPN/InvisibleMan-XRayClient) | MIT; Windows/WPF, slower release cycle |
| **Shadowsocks Windows** | Shadowsocks | [Upstream](https://github.com/shadowsocks/shadowsocks-windows) | Legacy Windows C# app; historical reference |
| **Nova VPN** | OpenVPN | [Upstream](https://github.com/saltbox-studio/nova-vpn) | GPL-2.0; Windows single-file C# app; connects to free public VPN Gate and VPNBook servers; needs OpenVPN installed |
| **xrayGOUI** | Xray, AmneziaWG | [Upstream](https://github.com/pahaone/xrayGOUI) · [Releases](https://github.com/pahaone/xrayGOUI/releases) | Apache-2.0; Windows/Linux x64 portable ZIP; local web UI; local proxy mode, system proxy integration on Windows only, no system-wide TUN |

## Android and Android TV

| Client | Engine / family | Official project or distribution | Status / limitations |
| --- | --- | --- | --- |
| **OpenFlux Android** | Web-service/document transports | [Official releases](https://github.com/OpenFluxTeam/OpenFluxAndroid/releases) | Android VPN or SOCKS5; matching exit; no Android TV claim |
| **Whitelist Bypass** | WebRTC data/video | [Official APK releases](https://github.com/kulikov0/whitelist-bypass/releases) | MIT; matching creator; VpnService |
| **olcOS** | WebRTC, direct Xray | [Upstream APK instructions](https://github.com/olcOS/olcos) | MIT; Android 8+ (64-bit); self-hosted exit; recheck current distribution |
| **Ghostlane** | olcRTC fork, direct protocols | [Official APK releases](https://github.com/ghostlane-project/ghostlane/releases) | MIT; matching engine/server; not original archived olcRTC |
| **SlipNet** | DNSTT, NoizDNS, VayDNS, Soar, Slipstream; other proxy modes | [Upstream](https://github.com/anonvector/SlipNet/releases) | AGPL-3.0; Android 7+; matching server and transport |
| **WhiteDNS** | DNS tunneling | [Upstream](https://github.com/WhiteDNS/WhiteDNS-Android/releases) | Source-available proprietary; VPN/proxy modes; official APK only |
| **WireTurn** | WebRTC/TURN, WebDAV, OpenFlux and other engines | [Upstream](https://github.com/spkprsnts/WireTurn) | GPL-3.0 app, mixed engine licenses; Android 8+; matching server |
| **qWDTT** | VK TURN | [Upstream](https://github.com/SpaceNeuroX/proxy-turn-vk-android/releases) | GPL-3.0; Android VPN; separate fork of archived WDTT |
| **CSQTT-Rebirth** | TURN/RTP | [Upstream](https://github.com/Afteroid/csqttr) | PolyForm Noncommercial; Android and matching server |
| **TgCallTunnel** | Telegram call transport | [Upstream](https://github.com/NekoPitar/TgCallTunnel/releases) | GPL-3.0; Android 8+ VPN/SOCKS5; Linux VPS and account sessions |
| **RIPDPI** | Local traffic controls and DPI diagnostics | [Upstream](https://github.com/po4yka/RIPDPI/releases) | AGPL-3.0 or commercial; Android 8.1+; local mode is not remote exit |
| **Free Turn Proxy Android** | TURN relay | [Upstream](https://github.com/hackdiaz-dev/turn-proxy-android/releases) | Android 7+ ARM; check client license separately; matching VPS |
| **AntiWhitelist** | WireGuard over VK/Telemost TURN | [Source and build documentation](https://github.com/YakovSava/anti-whitelist-rus) | MIT; Android 8+; Good TURN and WireGuard server; no verified APK release |
| **v2whitelist** | Xray/V2Ray | [Upstream](https://github.com/NullCoreDeveloper/v2whitelist) | GPL-3.0; Android client for experimental mobile-network allowlist scenarios; no guaranteed ISP support |
| **Qeli Android (beta)** | Dedicated Qeli protocol | [Upstream](https://github.com/litvinovtd/qeli) | Experimental; incompatible with VLESS/Reality subscription import |
| **L×Box (LxBox)** | sing-box-lx | [Upstream](https://github.com/Leadaxe/LxBox) | GPL-3.0; Android-only; multi-protocol single VpnService, including XHTTP/AWG/WARP |
| **Rethink DNS + Firewall** | DNS, firewall, WireGuard | [Upstream](https://github.com/celzero/rethink-app) | Apache-2.0; Android firewall/proxifier, not native generic Xray subscriptions |
| **Mobile SSH** | SSH VPN, WireGuard, Shadowsocks, OpenVPN; local SOCKS5 over SSH | [Google Play](https://play.google.com/store/apps/details?id=io.github.mobile_ssh) · [Documentation](https://mobile-ssh.github.io/docs/port-forwarding/#vpn-routing-on-android) | Closed; Android 8+; user-supplied server/profile, not a hosted VPN subscription |
| **v2rayNG** | Xray, V2Fly | [Upstream](https://github.com/2dust/v2rayNG) | GPL-3.0; Android client; official GitHub releases |
| **v2RayTun** | Xray, AmneziaWG | [Upstream](https://github.com/LXST-CODE/v2RayTun) | Closed; Android/Android TV packages; GitHub and Google Play |
| **INCY** | Xray | [Upstream](https://github.com/INCY-DEV/incy-platforms) | Closed; Google Play and signed APK; Android release tags separate |
| **OneXray** | Xray | [Upstream](https://github.com/YuanDevTeam/OneXray) | GPL-3.0; Android 10+ per upstream |
| **sing-box for Android (SFA)** | sing-box | [Upstream](https://github.com/SagerNet/sing-box-for-android) | Official Android GUI; client/core version may differ |
| **NekoBox for Android** | sing-box family | [Upstream](https://github.com/MatsuriDayo/NekoBoxForAndroid) | Upstream slower-moving; check actual latest release |
| **WINGS V** | Xray, WireGuard, AmneziaWG, VK TURN | [Upstream](https://github.com/WINGS-N/WINGSV) | GPL-3.0; many additional features are root-dependent |
| **KEQDIS** | Xray, mihomo | [Official Android APK](https://github.com/Lemonochka/keqdroid/releases) | GPL-3.0; Android 7+ per upstream, QR subscriptions, per-app routing; no iOS release verified |
| **TiredVPN Android** | Dedicated TiredVPN protocol | [Source and APK releases](https://github.com/tiredvpn/tiredvpn-android/releases) | AGPL-3.0; **experimental** dedicated client/server ecosystem; no independent security evaluation verified |
| **NoDPI4Android** | Local DPI workaround | [Source and APK releases](https://github.com/GVCoder09/NoDPI4Android/releases) | GPL-3.0; last observed APK v2.0-beta; **not a generic proxy subscription/VPN exit** |
| **Clash Meta for Android** | mihomo | [Upstream](https://github.com/MetaCubeX/ClashMetaForAndroid) | OSS; Clash config family |
| **Mihomet** | mihomo (patched core) | [Source](https://github.com/mihomet/mihomet) · [APK releases](https://github.com/mihomet/mihomet/releases) | GPL-3.0; Android 8+; GitHub APKs; optional root TProxy; selected Xray/Happ formats converted to mihomo. Entirely AI-generated code per upstream; no independent security audit. |
| **Waarp (Android)** | libbox / sing-box-lx 1.14.4-lx.35-waarp.2 | [Source](https://github.com/INNVoices/waarp) · [1.0.0 preview APKs](https://github.com/INNVoices/waarp/releases/tag/preview-2026-11-22-r2) | GPL-3.0-or-later application code; Android 10+, ARM64/ARM32/x86_64; debug-signed separate package, not an upgrade for r5 or production signing identities. |
| **Workbench VPN** | mihomo | [Source](https://github.com/DavidVoitenko/proxy-workbench/tree/main/native/android-vpn) · [Signed APKs](https://github.com/DavidVoitenko/proxy-workbench/releases/latest) | GPL-3.0; Android 10+, ARM64/ARMv7/x86_64, Android TV; interface in 24 languages; finds public servers itself or uses your own servers, share links and subscriptions; third-party nodes require explicit opt-in, with risk warnings; operator authorization not verified |
| **Clash Mi** | mihomo | [Upstream](https://github.com/KaringX/clashmi) | GPL-3.0; Flutter, Android & iOS among other systems |
| **FlClash** | mihomo | [Upstream](https://github.com/chen08209/FlClash) | OSS; Android/TV distribution |
| **FlClashX** | mihomo | [Upstream](https://github.com/pluralplay/FlClashX) | GPL-3.0; Remnawave-related fork, Android/TV |
| **husi** | sing-box family | [Upstream](https://github.com/xchacha20-poly1305/husi) | Source available; advanced Android client |
| **Karing** | sing-box family | [Upstream](https://github.com/KaringX/karing) | OSS; Android/iOS and other platforms |
| **Hiddify** | sing-box family | [Upstream](https://github.com/hiddify/hiddify-app) | Source available; multi-platform subscriptions |
| **Exclave** | libexclavecore | [Upstream](https://github.com/ExclaveNetwork/Exclave) | Android client, custom core; verify desired protocols |
| **YumeBox** | mihomo | [Upstream](https://github.com/YumeYucca/YumeBox) | AGPL-3.0; niche Android GUI, upstream docs limited |
| **Shadowsocks Android** | shadowsocks-rust | [Upstream](https://github.com/shadowsocks/shadowsocks-android) | OSS; Shadowsocks-specific rather than generic Xray |
| **SimpleXray** | Xray | [Upstream](https://github.com/lhear/SimpleXray) | MPL-2.0; minimal Android GUI |
| **AnyPortal** | Xray, sing-box, mihomo, V2Ray | [Upstream](https://github.com/AnyPortal/AnyPortal) | Android variant uses its own core integration; verify TUN permissions |
| **Xray (SaeedDev94)** | Xray | [Upstream](https://github.com/SaeedDev94/Xray) | MIT; lightweight Android GUI |
| **Outline** | Outline | [Upstream](https://github.com/OutlineFoundation/outline-apps) | OSS; compatible with Outline server, not arbitrary Xray |
| **Amnezia VPN** | AmneziaWG, WireGuard, Xray integrations | [Upstream](https://github.com/amnezia-vpn/amnezia-client) | OSS; self-hosted VPN client/server ecosystem |
| **Nova VPN for Android** | OpenVPN (ics-openvpn base) | [Upstream](https://github.com/saltbox-studio/nova-vpn) | GPL-2.0; free public VPN Gate and VPNBook servers; test-signed APK; needs Android 7.0+ |

## iOS, iPadOS, macOS, Apple TV

| Client | Engine / family | Official project or distribution | Status / limitations |
| --- | --- | --- | --- |
| **OpenFlux iOS** | Web-service/document transports | [Official upstream](https://github.com/p1neappleXpress/OpenFlux) · [TestFlight](https://testflight.apple.com/join/BwnAcdus) | iOS beta, Network Extension; matching exit; no tvOS claim |
| **Whitelist Bypass** | WebRTC data/video | [Official IPA releases](https://github.com/kulikov0/whitelist-bypass/releases) | MIT; unsigned proxy IPA (local SOCKS5) or VPN IPA (paid developer/team entitlements) |
| **olcOS** | WebRTC, direct Xray | [Upstream IPA instructions](https://github.com/olcOS/olcos) | MIT; iOS/iPadOS 17+; free signing proxy-only, paid developer signing for VPN per upstream |
| **Ghostlane** | olcRTC fork, direct protocols | [Source](https://github.com/ghostlane-project/ghostlane) · [TestFlight](https://testflight.apple.com/join/sU7aTHQv) | MIT; version-matched server; no tvOS claim |
| **VK TURN proxy for iOS** | TURN-based tunnel | [Source](https://github.com/anton48/vk-turn-proxy-ios) · [TestFlight](https://testflight.apple.com/join/ANm6cmDv) · [IPA releases](https://github.com/anton48/vk-turn-proxy-ios/releases) | GPL-3.0; self-signed VPN needs paid developer entitlements; free signing unsupported |
| **sing-box for Apple** | sing-box | [Upstream](https://github.com/SagerNet/sing-box-for-apple) | Official Apple client source; iOS/macOS/tvOS |
| **INCY** | Xray | [Upstream](https://apps.apple.com/us/app/incy/id6756943388) | Closed; official App Store; Mac and Apple TV availability can be device/store-specific |
| **v2RayTun** | Xray, AmneziaWG | [Upstream](https://github.com/LXST-CODE/v2RayTun) | Closed; separate iOS/macOS tracks; storefront-region restrictions |
| **OneXray** | Xray | [Upstream](https://apps.apple.com/us/app/onexray/id6745748773) | Open-source client; [source](https://github.com/YuanDevTeam/OneXray) |
| **Clash Mi** | mihomo | [Upstream](https://apps.apple.com/us/app/clash-mi/id6744321968) | Open-source client; [source](https://github.com/KaringX/clashmi) |
| **Karing** | sing-box | [Upstream](https://github.com/KaringX/karing) | OSS; official repo and App Store versions differ |
| **Hiddify** | sing-box | [Upstream](https://github.com/hiddify/hiddify-app) | Source available; iOS store builds/releases may differ |
| **V2Box** | Xray-family + multiple tunnels | [Upstream](https://apps.apple.com/us/app/v2box-v2ray-client/id6446814690) | Closed; store listing includes MasterDNS and DNSTT; not all modes are a remote VPN |
| **Shadowrocket** | Multi-protocol proxy | [Upstream](https://apps.apple.com/us/app/shadowrocket/id932747118) | Paid/closed; proprietary core and format |
| **Streisand** | Xray | [Upstream](https://apps.apple.com/us/app/streisand/id6450534064) | Closed; storefront availability varies |
| **Happ** | Xray | [Upstream](https://github.com/Happ-proxy/happ-ios) | Closed; official iOS repository (distribution information, not full source); [App Store](https://apps.apple.com/us/app/happ-proxy-utility/id6504287215) · [TestFlight](https://testflight.apple.com/join/XMls6Ckd) |
| **Stash** | Rules/proxy engine | [Upstream](https://stash.ws/ios) | Paid/closed; policy rules, scripting |
| **Loon** | Multi-protocol utility | [Upstream](https://apps.apple.com/us/app/loon/id1373567447) | Paid/closed; routing and scripting |
| **Quantumult X** | Multi-protocol utility | [Upstream](https://apps.apple.com/us/app/quantumult-x/id1443988620) | Paid/closed; custom rules and scripting |
| **Surge 5** | Network rule engine | [Upstream](https://apps.apple.com/us/app/surge-5/id1442620678) | Closed; advanced routing/debugging, review purchase options |
| **Egern** | Proxy utility | [Upstream](https://apps.apple.com/us/app/egern/id1616105820) | Closed; check current subscription/protocol support |
| **Spoofy** | Local HTTP/SOCKS5 DPI proxy | [Upstream](https://github.com/ringolol/Spoofy) | MIT; iOS/macOS sideload or local setup, **not a system-wide cellular VPN** |
| **SwByeDPI** | Local DPI bypass | [Upstream](https://github.com/mIwr/SwByeDPI) | Not a remote VPN exit |
| **MuseDPI** | Local DPI bypass | [Upstream](https://github.com/zondaxxx/MuseDPI) | Not a remote VPN exit |

## Routers, headless Linux and rooted Android

| Client | Engine / family | Official project or distribution | Status / limitations |
| --- | --- | --- | --- |
| **Whitelist Bypass CLI** | WebRTC SOCKS5 joiner | [Official releases](https://github.com/kulikov0/whitelist-bypass/releases) | MIT; Linux/FreeBSD; no VK CLI joiner per upstream |
| **Ghostlane CLI** | olcRTC fork, direct protocols | [Official releases](https://github.com/ghostlane-project/ghostlane/releases) | Linux CLI and router packages; verify platform and matching engine |
| **OpenFlux CLI** | Web-service transports | [Core source and releases](https://github.com/p1neappleXpress/OpenFlux/releases) | GPL-3.0 core; compatible exit required; proxy/TUN differs by platform |
| **WayHop** | sing-box policy routing | [Upstream](https://github.com/awadak3davra/wayhop) | MIT; OpenWrt/Entware/Keenetic; pre-1.0, not a desktop VPN client |
| **routeflux** | Xray | [Upstream](https://github.com/Alaxay8/routeflux) | MIT; OpenWrt native, profile selection, DNS and transparent proxy |
| **singA** | sing-box-lx, TProxy | [Source and releases](https://github.com/infinjest/singA) | Source-available, license not confirmed; experimental OpenWrt arm64/Netis NX31-specific testing |
| **NFQWS-MENU** | nfqws2 local DPI management | [Upstream scripts](https://github.com/rndnaame/nfqws-menu) | Keenetic/Entware package manager; community strategies, privileged root install, **no remote VPN exit** |
| **Asuswrt-Merlin AmneziaWG** | AmneziaWG | [Upstream](https://github.com/william-aqn/asuswrt-merlin-amneziawg) | MIT; firmware- and hardware-dependent ASUS router addon |
| **wireproxy** | WireGuard → SOCKS5/HTTP | [Upstream](https://github.com/windtf/wireproxy) | ISC; userspace CLI proxy, not standard mobile TUN |
| **wireproxy-awg** | AmneziaWG → SOCKS5 | [Upstream](https://github.com/artem-russkikh/wireproxy-awg) | ISC; AmneziaWG-compatible userspace fork |
| **OpenClash** | mihomo/Clash | [Upstream](https://github.com/vernesong/OpenClash) | OSS; OpenWrt integration |
| **Nikki** | mihomo | [Upstream](https://github.com/nikkinikki-org/OpenWrt-nikki) | GPL-3.0; OpenWrt 24.10+, kernel 5.13+, firewall4 per upstream |
| **PassWall** | Xray, sing-box + multiple options | [Upstream](https://github.com/Openwrt-Passwall/openwrt-passwall) | GPL-3.0; LuCI OpenWrt |
| **PassWall2** | Proxy cores configurable | [Upstream](https://github.com/Openwrt-Passwall/openwrt-passwall2) | GPL-3.0; different deployment path from PassWall |
| **HomeProxy** | sing-box | [Upstream](https://github.com/immortalwrt/homeproxy) | ImmortalWrt ARM64/AMD64 context per upstream |
| **ShellCrash** | sing-box, mihomo | [Upstream](https://github.com/juewuy/ShellCrash) | Router/headless shell tool |
| **Caspian-BYOC** | Xray, plus separate engines for other protocols | [Source and releases](https://github.com/Iman/caspian) | AGPL-3.0; Windows/macOS/Linux/Raspberry Pi hotspot gateway; needs administrator rights and a Wi-Fi adapter that can host a hotspot; only devices on the hotspot use the proxy; [connection methods](https://github.com/Iman/caspian#connection-methods) |
| **fancyss** | V2Ray/Xray | [Upstream](https://github.com/hq450/fancyss) | ASUS/Merlin firmware-specific |
| **luci-app-xray** | Xray | [Upstream](https://github.com/yichya/luci-app-xray) | MPL-2.0; OpenWrt LuCI integration |
| **clash-for-linux** | mihomo | [Upstream](https://github.com/wnlen/clash-for-linux) | MIT; command-line Linux |
| **clashctl** | mihomo | [Upstream](https://github.com/nelvko/clashctl) | MIT; headless Linux setup |
| **Surfing** | mihomo | [Upstream](https://github.com/GitMetaio/Surfing) | GPL-3.0; root-only Magisk/KernelSU module |
| **box4magisk** | Xray, V2Ray, sing-box, mihomo | [Upstream](https://github.com/CHIZI-0618/box4magisk) | GPL-3.0; root-only Android transparent proxy |
| **ClashBox** | mihomo | [Upstream](https://github.com/xiaobaigroup/ClashBox) | Native HarmonyOS NEXT ArkTS client; not Android APK |
| **[FlClash for HarmonyOS](https://github.com/se-planet/FlClash-HarmonyOS)** | Concord | [GitHub releases](https://github.com/se-planet/FlClash-HarmonyOS/releases) | GPL-3.0; HarmonyOS 7 ARM64, unsigned HAP requires local developer signing |
| **Hey** | Network tunnel / protocol debug | [Upstream](https://github.com/popsiclelmlm/Hey) | GPL-3.0; native HarmonyOS NEXT, separate from Android APKs |

## Downloads, updates and trust

1. **Prefer original upstream**: the linked project GitHub repository, linked official GitHub Releases, developer website, or the developer's verified App Store/Google Play page. Beware of mirror sites using the same product name.
2. **Different clients need different configuration formats.** Xray JSON is not Mihomo YAML; v2ray subscription URI lists are not interchangeable with arbitrary sing-box rule-set JSON. See [COMPATIBILITY.md](COMPATIBILITY.md).
3. **Version numbers belong to distribution tracks.** A client may have independent Android, desktop, macOS and iOS releases. Never compare them as if they were one version timeline.
4. **Closed-source disclosure matters.** INCY, v2RayTun and Happ use public repositories for documentation, downloads, roadmap and issue tracking, but that is not proof of complete client source. App Store availability can differ by Apple ID country.
5. **Android Obtainium** can watch GitHub releases, but verify release-tag and APK filters: for example, [INCY publishes a platform-specific Obtainium configuration](https://github.com/INCY-DEV/incy-platforms/blob/main/README.md#android-updates-with-obtainium). Never install the wrong platform build just because it shares the repository.
6. **Check package signatures** if published by upstream; compare update channel, file hash/size and expected app ID before installing. Do not trust unverified repacks.
7. **Do not assume a proxy equals a privacy VPN.** Local DPI workarounds, SSH tunneling, a remote VPN exit and a private mesh have different security properties.
8. **Never paste private subscription URLs or keys** into public issues, untrusted validation sites, or community screenshots.

## What we intentionally do not assert

- No universal, manually tested checklist of VLESS/REALITY/XHTTP/TUIC/Hysteria2 compatibility across every release.
- No universal Android per-app bypass, VPN hotspot forwarding, DNS leak protection or kill-switch guarantees.
- No claim that store ratings, GitHub stars or a new commit imply security.
- No claim that App Store appearance on macOS/visionOS means a dedicated fully native build.
- No claim that this catalog has installed or reverse-engineered all clients.

Consult the original GitHub issue tracker or release notes for device-specific reports. To report a broken link or newly launched client, see [CONTRIBUTING.md](CONTRIBUTING.md).
