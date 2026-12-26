# ZTE MyOS Telemetry Remove

[![License: MITNC-1.1](https://img.shields.io/badge/License-MITNC--1.1-red.svg)](LICENSE)
[![Magisk](https://img.shields.io/badge/Magisk-24%2B-green.svg)](https://github.com/topjohnwu/Magisk)
[![Platform](https://img.shields.io/badge/platform-Android%2013-blue.svg)](https://www.android.com)

**中兴（ZTE）MyOS / 展锐（Unisoc）平台 — 厂商与运营商遥测组件 systemless 清理模块**

本 Magisk 模块通过「空目录替换（`.replace`）」隐藏预装的自注册、统计上报、推送、云同步等组件，**不修改只读系统分区（EROFS）**，停用模块重启即可完整回退。

> 作者：**helloworldpxy**  
> 许可证：[MITNC-1.1](LICENSE)（MIT + No Capture，源码可得，非 OSI 开源）

---

## 适用范围

| 项 | 值 |
|---|---|
| 实测机型 | 中兴畅行60 **ZTE 7552N**（代号 P720S20） |
| 芯片 | 展锐 **UMS9620** |
| 实测系统 | MyOS **13.0.18**（Android 13） |
| 前置条件 | **已解锁 Bootloader**，并安装 **Magisk 24+**（实测 31.1） |
| 分区布局 | A/B，system / system_ext / vendor 为 **EROFS 只读** |

**其他机型 / 固件版本未测试。** 包名在不同 MyOS / 展锐版本上可能有差异，请自行核对后再用。

---

## 清理目标（systemless 隐藏）

模块**不打包任何厂商 APK**，只挂载空目录盖住下列预装路径：

### 自注册 / 设备管理
- `com.sprd.dm.mbselfreg`（SelfRegister，DM 自注册 / DmService）
- `com.zte.zdmdaemon`、`com.zte.zdmdaemon.install`
- `com.zte.zdm`（若存在）

### 统计与上报
- `com.zte.analytics`（Analytics_ZTE）
- `com.zte.device.state`（DeviceStateReporter）
- `com.android.aftersaleservice`（SaleInfoCollectSystem）
- `cn.zte.aftersale`（ZTEAfterSale）
- `com.zte.nps`、`com.zte.quickrt`
- `com.zte.retrieve`（RetrieveClient）

### 推送 / 云 / 运营商配置
- `com.zte.neopush`、`com.zte.dbneopush`
- `com.zte.cloud`、`com.zte.zteconfigupdate`、`com.zte.aliveupdate`
- `com.sprd.omacp`（OMA CP）、`com.ztercs.service`（RCS）

### 日志 / 调试 / 其他 phone-home
- `com.sprd.logmanager`、`com.android.vendorlogpermission`、`com.android.traceur`
- `com.yulore.framework`、`com.zte.halo.app`、`com.tencent.android.location`
- `com.zte.windowreply`、`com.zte.zbackup.platservice`
- `com.sprd.srmi`、`com.sprd.uasetting`
- `com.zte.appsimcardfilter`、`com.zte.flagreset`、`com.zte.burntest.camera`
- `com.zte.heartyservice`、`com.zte.handservice`
- `org.zx.AuthComp`（ZTE 账号组件）

完整列表见 [`module/customize.sh`](module/customize.sh)。

**不会动：** 电话 / 基带 / IMS / SystemUI / 桌面 / 相机等系统关键组件，以及内核线程与 `vendor.sprd.hardware.*` HAL。

---

## 安装

1. 手机已解锁 BL，并刷入/安装 Magisk。
2. 在 Magisk App 中：**模块 → 从本地安装**，选择 Release 中的  
   `zte-telemetry-remove-v1.0.zip`
3. 安装完成后 **重启**。
4. 验证（可选，adb）：

```bash
adb shell pm list packages | grep -E "mbselfreg|analytics|yulore|neopush|zteconfigupdate"
# 预期：无输出

adb shell su -c "mount | grep magisk | grep -E 'system|vendor' | wc -l"
# 预期：若干空目录 tmpfs 挂载（本机 v1.0 约 34+）
```

也可先执行（可选，从当前用户卸载，进一步加固）：

```bash
adb shell su -c "pm uninstall --user 0 com.sprd.dm.mbselfreg"
# …对其他包名同理
```

模块本身 **不依赖** 上述 uninstall，单靠 replace 即可阻止加载。

---

## 回退 / 卸载

Magisk App → 模块 → **停用或删除** `ZTE MyOS Telemetry Remove` → 重启。  
EROFS 分区从未被改写，回退无残留。

---

## 从源码打包

```bash
python3 tools/build_module.py
# 输出 release/zte-telemetry-remove-v1.0.zip
```

依赖：Python 3.8+（仅标准库 `zipfile`）。

---

## 注意事项与风险

- 仅在 **ZTE 7552N / MyOS 13.0.18** 实测；其他版本请自担风险。
- 可能影响：ZTE 账号登录、云服务、厂商推送、在线升级（OTA）、NPS 调研、售后远程诊断等。
- 刷写 / 修改系统存在变砖风险，请自行备份数据与 `boot` 等分区。
- 本项目**不含**任何中兴 / 展锐专有 APK、内核或固件镜像。

---

## 免责声明

本软件按 **MITNC-1.1** 提供，**不附带任何明示或默示担保**。因使用本软件导致的任何损失（包括但不限于数据丢失、设备损坏、失去保修），作者 **helloworldpxy** 不承担任何责任。使用即表示你已理解并自行承担风险。

---

## 致谢

- [Magisk](https://github.com/topjohnwu/Magisk) — topjohnwu  
- [MITNC-1.1](https://github.com/the-shop/mitnc) — the-shop / lotar_vk  
- 实机验证：中兴畅行60 ZTE7552N（MyOS 13.0.18）

---

## License

本项目采用 **MITNC-1.1**（MIT + No Capture）开源，详见 [LICENSE](LICENSE)。

简要说明：对绝大多数人等同 MIT（可商用、可闭源、可再分发）；对以公开作品训练通用 AI 且随后限制公众研究或搞邀请制门槛的机构（Excluded Party），不授予许可。详见许可证正文。

```
SPDX-License-Identifier: LicenseRef-MITNC-1.1
```
