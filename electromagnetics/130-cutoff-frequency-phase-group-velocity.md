---
course: 電磁學（三）（中興大學物理系）
episode: 130
lecture: 電磁學（三）10-3 截止頻率與相速率群速率
date: 2021-12-08（YouTube 上傳日）
video: https://youtu.be/RhmIRSrQIkw
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.5.2（pp. 429–430，Eqs. 9.187–9.192）、Prob. 9.29–9.31（p. 431）（PDF pp. 448–450）
---

# 第 130 集 · 電磁學（三）10-3：截止頻率與相速率、群速率——$k_T$ 的兩個物理意義（模式、截止角頻率）、$k_z$–$\omega$ 曲線、最低模與簡併、給定 $\omega$ 能傳幾個模、相速率超光速而有色散（邊界條件搞的鬼）、色散的齊步走比喻、$v_gv_p = \left(c/n\right)^2$、圓形橫截面比照辦理 [▶ 影片](https://youtu.be/RhmIRSrQIkw)

← 上一集：[129（中空圓柱形波導管（續））](129-hollow-circular-waveguide-2.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[131（波導管內的能量傳輸）](131-energy-transport-in-waveguides.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 130 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（48:57，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.5.2（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：**靜音／板書時段的幻覺字幕**——`19:20` 句尾至 `21:33`（「我走在家裡 請安熟／奇葡／优优独播剧场…／中文字幕 李宗盛」）、`32:50`–`34:20`（「兩回合／谢谢观看／中文字幕志愿者」）、`40:08`–`42:36`（「感谢观看／印象转发／以上で終わります」）、`48:49` 句尾「上課」（應為「下課」）。這些時段講者在寫板書或等學生提問，沒有內容可還原。其餘：「相速率」→ 向速率（標題）／像素率／像素度／上速率／上速度；「群速率」→ 迅速率（47:16）；「角頻率」→ 较频率／脚频率；「$\epsilon\mu$」→ Yμ；「複習一下」→ 复形下；「不失一般性」→ 不需一般性／不是一般性；「橫截面」→ 横结面／横接面／横肩面／横界面；「TE」→ T1；「TE₁₀／TE₀₁／TE₁₁」→ T110／T101／T111；「數值」→ 直立；「縱軸」→ 中轴；「倒數」→ 导数；「第一象限」→ 第一上线；「最低模」→ 最低膜；「簡併」→ 减病／减并；「取值」→ 曲值；「到 1 的話」→ 到了E的话（推定）；「$\omega/k_z$」→ Omega值1除以KzA（推定）；「$k_z$」→ KC（17:45）；「照算了」→ 照照了（推定）；「問」→ 无问；「$\omega_c$」→ Omega-Kotov；「正負」→ 正幅；「大於 $c$」→ 大于4；「色散」→ 射散；「造反」→ 照反了；「搗蛋」→ 导弹／导麻烦；「搞的鬼」→ 搞得鬼；「指」→ 值；「行進」→ 行径；「方陣」→ 方针；「齊步走」→ 骑步走；「變窄」→ 变占；「而意思」→ 二意思；「波包」→ 播包；「推導」→ 推道；「阿彌陀佛」→ 奥弥陀佛；「愛因斯坦」→ 安逸产；「電磁學（三）」→ 电磁波这门课（推定）；「衰減」→ 衰竭；「波導管」→ 波道管／波刀管；「電磁行波」→ 电磁性波／电磁形波。

> 長方形與正圓形兩種典型橫截面都解完了，現在是引入**截止頻率**的恰當時間點。觀點轉換：先選定模式（$k_T$ 給定），再想像變動灌進去的單頻電磁行波的角頻率 $\omega$。$k_z = \sqrt{\omega^2\epsilon\mu - k_T^2}$，$\omega$ 太低則 $k_z$ 為純虛數，只衰減、沒有能量沿軸傳過去；最低可傳播的角頻率就是截止角頻率 $\omega_c = k_T/\sqrt{\epsilon\mu}$。所以 **$k_T$ 有兩個物理意義**：代表模式（含波導管的幾何因子），也正比於截止角頻率——兩者本來就密切相關。$k_z$–$\omega$ 曲線只在 $\omega > \omega_c$、第一象限有意義，大 $\omega$ 漸近斜線 $k_z \approx \sqrt{\epsilon\mu}\,\omega$；$\omega_c$ 越小的曲線越靠左，**最低模**（長方形 $a > b$ 為 TE₁₀）、次低模……的意思終於清楚了；TE₁₁ 與 TM₁₁ 同一條曲線，叫**簡併**。曲線兩種用法：選定模式看 $\omega$ 的下限並讀出 $k_z$、相速率；選定 $\omega$ 數能傳幾個模。**相速率** $v_p = \frac{c/n}{\sqrt{1 - \omega_c^2/\omega^2}}$ 超光速（無妨，傳遞能量/信息的速率不超光速就行），而且和 $\omega$ 有關——**即使管內是真空也有色散**，這是邊界條件搞的鬼。色散用 12 個學生齊步走比喻。**群速率** $v_g = \frac{d\omega}{dk_z}$，$v_gv_p = \frac{1}{\epsilon\mu} = \left(c/n\right)^2$，所以 $v_g$ 次光速，「阿彌陀佛」——古典電磁學自動合乎特殊相對論。圓形橫截面一切比照辦理，$\omega_c = \frac{x_{n\ell}}{b\sqrt{\epsilon\mu}}$（TM）或 $\frac{x'_{n\ell}}{b\sqrt{\epsilon\mu}}$（TE）。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 截止頻率的觀念](#1-截止頻率的觀念)
- [2. 長方形橫截面：kT 的兩個物理意義](#2-長方形橫截面kt-的兩個物理意義)
- [3. kz–ω 曲線、最低模與簡併](#3-kzω-曲線最低模與簡併)
- [4. 曲線的兩種用法](#4-曲線的兩種用法)
- [5. 相速率與色散](#5-相速率與色散)
- [6. 群速率：vg vp = (c/n)²](#6-群速率vg-vp--cn²)
- [7. 圓形橫截面比照辦理](#7-圓形橫截面比照辦理)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 習題提醒、引入截止頻率 | [▶ 00:00](https://youtu.be/RhmIRSrQIkw?t=0) | Eq. 9.188（p. 429） |
| 長方形：$k_T$、$\omega_{c,mn}$ | [▶ 04:10](https://youtu.be/RhmIRSrQIkw?t=250) | Eqs. 9.187–9.190（p. 429） |
| 曲線、最低模、簡併 | [▶ 09:18](https://youtu.be/RhmIRSrQIkw?t=558) | Eq. 9.189、Prob. 9.29 |
| 相速率、色散 | [▶ 22:03](https://youtu.be/RhmIRSrQIkw?t=1323) | Eq. 9.191 |
| 群速率 | [▶ 34:50](https://youtu.be/RhmIRSrQIkw?t=2090) | Eq. 9.192、Prob. 9.30 |
| 圓形橫截面 | [▶ 43:06](https://youtu.be/RhmIRSrQIkw?t=2586) | —（課本未處理） |

---

## 1. 截止頻率的觀念

[▶ 00:00](https://youtu.be/RhmIRSrQIkw?t=0)

**習題提醒**（[▶ 00:00](https://youtu.be/RhmIRSrQIkw?t=0)、[▶ 00:32](https://youtu.be/RhmIRSrQIkw?t=32)）：上節課（第 129 集）整理在黑板上的圓柱形 TM、TE 模解，請回去檢驗是否滿足四個 Maxwell 方程，尤其是前兩個橫波條件 $\nabla\cdot\vec{E} = 0$、$\nabla\cdot\vec{B} = 0$。

**觀點轉換**（[▶ 01:04](https://youtu.be/RhmIRSrQIkw?t=64)–[▶ 02:39](https://youtu.be/RhmIRSrQIkw?t=159)）：不論長方形或正圓形（半徑 $b$），都得到

$$
k_z^2 = k^2 - k_T^2 = \omega^2\epsilon\mu - k_T^2,\qquad k_z = \sqrt{\omega^2\epsilon\mu - k_T^2}\ \left(\text{不失一般性取正根}\right)
$$

現在觀點稍微轉換：**$k_T$ 事先給定**——$k_T$ 關係到究竟是哪一個模式，先把模式選定；然後想像可以變動單頻電磁行波的角頻率 $\omega$，$k_z$ 就跟著變。

**Step 1：$\omega$ 太低**（[▶ 02:39](https://youtu.be/RhmIRSrQIkw?t=159)–[▶ 03:40](https://youtu.be/RhmIRSrQIkw?t=220)）：$\omega^2\epsilon\mu < k_T^2$ 時 $k_z$ 是純虛數，沿 $z$ 方向沒有振盪型的解、沒有平面波形式的電磁行波，只是衰減——能量都衰減掉了，傳不過去。

**Step 2：截止角頻率**（[▶ 03:40](https://youtu.be/RhmIRSrQIkw?t=220)）：所以針對任何一個特定模式（$k_T$ 給定），有一個最低可能、可以沿軸線方向傳播能量的角頻率，叫**截止頻率**（cutoff frequency）。前面提過，現在正式引入。

---

## 2. 長方形橫截面：kT 的兩個物理意義

[▶ 04:10](https://youtu.be/RhmIRSrQIkw?t=250)

**$k_T$ 代表模式**（[▶ 04:10](https://youtu.be/RhmIRSrQIkw?t=250)–[▶ 06:14](https://youtu.be/RhmIRSrQIkw?t=374)）：不失一般性設 $a \ge b$。

$$
k_T^2 = \left(\frac{m\pi}{a}\right)^2 + \left(\frac{n\pi}{b}\right)^2
$$

TM 的 $\left(m, n\right)$ 從 $\left(1, 1\right)$ 開始；TE 從 $\left(1, 0\right)$、$\left(0, 1\right)$ 開始（TE₀₀ 不允許），所以 $k_T > 0$。講者先說「模式給定後 $k_T$ 就決定」，隨即更正用詞：長、寬給定不叫模式給定，而是**波導管的幾何給定**；幾何給定、行波的模式（$m, n$）給定，$k_T^2$ 的值才有了。

**Step 1：截止角頻率**（[▶ 06:14](https://youtu.be/RhmIRSrQIkw?t=374)–[▶ 07:14](https://youtu.be/RhmIRSrQIkw?t=434)）：要有行波，$\omega$ 不可以太低，必須 $\omega^2\epsilon\mu \ge k_T^2$。給定 $m, n$ 時最低角頻率是

$$
\boxed{\omega_{c,mn} = \frac{1}{\sqrt{\epsilon\mu}}\sqrt{\left(\frac{m\pi}{a}\right)^2 + \left(\frac{n\pi}{b}\right)^2}}
$$

（講者板書時說「這個 $b$ 少一個平方」，當場補上。）下標 $c$ 是英文 **cutoff** 的第一個字母：截斷、截止，也就是最低了。不同模式的 $\omega_c$ 當然不一樣。

**Step 2：$k_T$ 的第二個物理意義**（[▶ 07:44](https://youtu.be/RhmIRSrQIkw?t=464)–[▶ 08:47](https://youtu.be/RhmIRSrQIkw?t=527)）：

$$
k_T^2 = \epsilon\mu\,\omega_{c,mn}^2
$$

所以 $k_T$ 有兩個物理意義：一是**模式**，二是**正比於截止角頻率**。仔細想一下，截止角頻率不就是由模式來決定的嗎？兩個意義本來就密切關聯。「前面一直解的時候它只是一個參數，頂多是 $k_x^2 + k_y^2$，現在終於知道它的物理意義了。」

**Step 3：$k_z$ 改寫**（[▶ 08:47](https://youtu.be/RhmIRSrQIkw?t=527)）：

$$
k_z = \sqrt{\epsilon\mu}\sqrt{\omega^2 - \omega_{c,mn}^2}
$$

【課本補充】Griffiths Eqs. 9.187–9.190（p. 429）在真空中寫成 $\omega_{mn} = c\pi\sqrt{\left(m/a\right)^2 + \left(n/b\right)^2}$、$k = \frac{1}{c}\sqrt{\omega^2 - \omega_{mn}^2}$；並指出最低截止頻率屬於 TE₁₀：$\omega_{10} = c\pi/a$，低於它的頻率完全不能傳播。

---

## 3. kz–ω 曲線、最低模與簡併

[▶ 09:18](https://youtu.be/RhmIRSrQIkw?t=558)

**畫圖**（[▶ 09:18](https://youtu.be/RhmIRSrQIkw?t=558)–[▶ 10:55](https://youtu.be/RhmIRSrQIkw?t=655)）：對任意給定的 $\left(m, n\right)$，縱軸畫 $k_z$、橫軸畫 $\omega$（取 $\omega > 0$，只有正 $\omega$ 軸有物理意義）。$\omega > \omega_c$ 時曲線從 $\left(\omega_c, 0\right)$ 出發往上彎；$\omega$ 越來越大，$\omega_c^2$ 相對可忽略：

$$
k_z \approx \sqrt{\epsilon\mu}\,\omega\qquad\left(\omega \gg \omega_c\right)
$$

是一條斜線，斜率 $\sqrt{\epsilon\mu}$ 是介質中光速的倒數。

**只畫第一象限**（[▶ 11:25](https://youtu.be/RhmIRSrQIkw?t=685)、[▶ 11:55](https://youtu.be/RhmIRSrQIkw?t=715)）：$\omega$ 小到 $\omega_c$ 時 $k_z = 0$；再小下去 $k_z$ 變純虛數，這張圖容納不下純虛數的 $k_z$，畫不出來。所以「這個圖你不可以這樣子畫」（不可以把曲線往 $\omega < \omega_c$ 或 $k_z < 0$ 延伸）——只對 $\omega \ge \omega_c$、第一象限有意義。

**最低模**（[▶ 12:41](https://youtu.be/RhmIRSrQIkw?t=761)–[▶ 13:11](https://youtu.be/RhmIRSrQIkw?t=791)）：不同 $\left(m, n\right)$ 有不同 $\omega_c$，畫出不同曲線；$\omega_c$ 越小的曲線整體越靠左。$k_z = 0$ 處的 $\omega$ 就是那條曲線的 $\omega_c$。$\omega_c$ 最小的叫**最低模**，次小的叫**次低模**，第三小的叫第三低模——上週引入「最低模」時大家可能覺得莫名其妙，現在搞清楚了。

**排列與簡併**（[▶ 13:41](https://youtu.be/RhmIRSrQIkw?t=821)–[▶ 14:41](https://youtu.be/RhmIRSrQIkw?t=881)）：$a > b$ 時從左往右：
1. TE₁₀；
2. TE₀₁；
3. TE₁₁ 與 TM₁₁——同一條曲線，叫**簡併**（degenerate）。長方形的 $k_z$–$\omega$ 關係和 TM、TE 無關，唯一差別是 $m, n$ 最小從哪裡開始；可是 $m, n$ 一旦都到 1，兩者都有，就是同一條曲線。

請大家想想看第四條、第五條曲線會是怎樣。

> 以下**不是逐字稿內容**，是依 $\omega_{c,mn} \propto \sqrt{\left(m/a\right)^2 + \left(n/b\right)^2}$ 推論的：TE₀₁ 排第二要求 $\frac{1}{b} < \frac{2}{a}$，即 $a < 2b$；若 $a > 2b$，TE₂₀ 會排在 TE₀₁ 前面。講者的圖顯然取 $b < a < 2b$。

---

## 4. 曲線的兩種用法

[▶ 14:41](https://youtu.be/RhmIRSrQIkw?t=881)

**用法一：先選定模式**（[▶ 14:41](https://youtu.be/RhmIRSrQIkw?t=881)–[▶ 16:14](https://youtu.be/RhmIRSrQIkw?t=974)）：例如打定主意用 TM₁₁ 模，就看那條曲線：
- 灌進去的 $\omega$ 比它的 $\omega_c$ 低，沒辦法透過 TM₁₁ 傳播；
- $\omega$ 比 $\omega_c$ 高時，選定的 $\omega$ 馬上從曲線讀出 $k_z$，$\omega/k_z$ 一除，相速率、相速度就有了。

**用法二：先選定角頻率**（[▶ 16:14](https://youtu.be/RhmIRSrQIkw?t=974)–[▶ 18:48](https://youtu.be/RhmIRSrQIkw?t=1128)）：不選模式，只選定灌進去的單頻電磁行波的 $\omega$，問它有幾種可沿 $z$ 方向傳播的模式：
- $\omega$ 低於最低截止頻率：一個都沒有；
- $\omega$ 稍高（介於第一、第二條曲線之間）：只有一種，TE₁₀，$k_z$ 照算、一除得相速率；
- $\omega$ 更高（超過第三條曲線）：TE₁₀、TE₀₁、TE₁₁、TM₁₁ 四個模式都可以；四個模式的 $k_z$ 不一樣（TE₁₁ 和 TM₁₁ 一樣），相速率大小也不一樣。

---

## 5. 相速率與色散

[▶ 22:03](https://youtu.be/RhmIRSrQIkw?t=1323)

**Step 1：相速率**（[▶ 22:03](https://youtu.be/RhmIRSrQIkw?t=1323)–[▶ 22:33](https://youtu.be/RhmIRSrQIkw?t=1353)）：沿 $z$ 方向振盪是 $e^{i\left(k_zz - \omega t\right)}$，$k_z > 0$；討論相速率當然是有行波的情況，$\omega > \omega_c$：

$$
v_p = \frac{\omega}{k_z} = \frac{\omega}{\sqrt{\epsilon\mu}\sqrt{\omega^2 - \omega_c^2}} = \frac{c/n}{\sqrt{1 - \omega_c^2/\omega^2}}
$$

$\frac{1}{\sqrt{\epsilon\mu}} = \frac{c}{n}$ 是波導管內介質中的光速；管內真空時 $n = 1$、$\epsilon = \epsilon_0$、$\mu = \mu_0$，就是光速 $c$。

**Step 2：超光速沒關係**（[▶ 23:04](https://youtu.be/RhmIRSrQIkw?t=1384)–[▶ 24:08](https://youtu.be/RhmIRSrQIkw?t=1448)）：相速度 $> 0$，方向正 $z$；只看大小，相速率超光速，比介質中光速還快（真空則大於 $c$）。說過好幾次：沒關係，傳遞信息的速率不超光速就行。只要能傳遞能量就能傳遞信息——人類信息技術是想辦法把信息負載在能量上，用能量的不同形式儲存信息——所以傳遞能量的速率不超光速就行。

**Step 3：有色散**（[▶ 24:39](https://youtu.be/RhmIRSrQIkw?t=1479)–[▶ 26:17](https://youtu.be/RhmIRSrQIkw?t=1577)）：重點不在超光速，而是 **$v_p$ 和 $\omega$ 有關，所以有色散**。即使中空波導管內部是真空，照樣有色散——「天哪，造反了！」一開始在無限大三維真空中求解的電磁行波沒有色散，相速率就是光速。追根究柢：現在是波導管內沿 $z$ 軸的傳播，$xy$ 方向是全有界的空間，**這個怪現象是邊界條件搗蛋搞出來的**；在很大的三維空間範圍內傳播根本碰不到邊界，沒有邊界條件找麻煩，不可能有色散。

**什麼是色散**（[▶ 26:50](https://youtu.be/RhmIRSrQIkw?t=1610)–[▶ 28:39](https://youtu.be/RhmIRSrQIkw?t=1719)）：顧名思義——**色**：不同顏色（就是不同角頻率）的電磁波相速率不同，導致電磁波波包在傳播過程中會變形，通常是**散**開；偶爾波包會越變越窄。也就是 $v_p$ 是 $\omega$ 的函數。

【口頭】**12 個學生齊步走**（[▶ 28:39](https://youtu.be/RhmIRSrQIkw?t=1719)–[▶ 31:45](https://youtu.be/RhmIRSrQIkw?t=1905)），純粹做個比方：
- 12 個學生排成 $3\times 4$ 方陣，每人代表一種顏色（角頻率）的單頻電磁波，合起來是一個複合電磁波——波包。沿 $z$ 方向齊步走。
- 每人速率一模一樣 → 隊形永遠不變（無色散）。
- 速率不一樣 → 沒走幾步隊形就亂了（色散）。
- **什麼情況會變窄？** 前面的走得慢、後面的走得快 → 不久擠在一起（變窄）；但接著快的走到前面、慢的落到後面，於是又越變越寬。所以有色散時波包可能先變窄，但多半看到的是越變越寬。

---

## 6. 群速率：vg vp = (c/n)²

[▶ 34:50](https://youtu.be/RhmIRSrQIkw?t=2090)

**群速度**（[▶ 34:50](https://youtu.be/RhmIRSrQIkw?t=2090)–[▶ 35:23](https://youtu.be/RhmIRSrQIkw?t=2123)）：一維情況只要注意正負號，現在考慮正 $z$ 方向，群速度與群速率一起看：

$$
v_g = \frac{d\omega}{dk_z}
$$

【口頭】這門課沒時間詳細講波包；群速度公式的推導請看講者 2018 年暑假錄製的量子力學（三）系列教學影片中名為〈波包〉的那一部。（字幕作「民國 100，應該是 2018 年」；民國 107 年才是 2018 年，應為口誤。）

**Step 1：微分**（[▶ 35:23](https://youtu.be/RhmIRSrQIkw?t=2123)–[▶ 35:54](https://youtu.be/RhmIRSrQIkw?t=2154)）：把 $\omega$ 寫成 $k_z$ 的函數 $\omega = \sqrt{\frac{k_z^2}{\epsilon\mu} + \omega_c^2}$，對 $k_z$ 微分：

$$
v_g = \frac{k_z/\left(\epsilon\mu\right)}{\omega} = \frac{1}{\epsilon\mu}\frac{k_z}{\omega} = \frac{1}{\epsilon\mu}\frac{1}{v_p}
$$

**Step 2：乘積**（[▶ 35:54](https://youtu.be/RhmIRSrQIkw?t=2154)–[▶ 37:00](https://youtu.be/RhmIRSrQIkw?t=2220)）：$v_p$、$v_g$ 方向都是正 $z$，只比大小：

$$
\boxed{v_gv_p = \frac{1}{\epsilon\mu} = \left(\frac{c}{n}\right)^2},\qquad v_g = \frac{c}{n}\sqrt{1 - \frac{\omega_c^2}{\omega^2}}
$$

管內真空時 $n = 1$，乘積直接就是 $c^2$。

**Step 3：次光速**（[▶ 37:00](https://youtu.be/RhmIRSrQIkw?t=2220)–[▶ 37:31](https://youtu.be/RhmIRSrQIkw?t=2251)）：群速度是電磁波波包的行進速度，也是能量附在波包上後的能量傳遞速度，可以傳遞信息，不可以超光速——超光速就有鬼了。$v_p$ 超光速、兩者相乘等於光速平方，所以 $v_g$ 是次光速，「阿彌陀佛，還好沒有超光速」。

【口頭】**古典電磁學自動合乎特殊相對論**（[▶ 37:31](https://youtu.be/RhmIRSrQIkw?t=2251)–[▶ 39:02](https://youtu.be/RhmIRSrQIkw?t=2342)）：這門課講的是古典電磁學，不是最正確的理論——最正確的是把電磁場量子化後的**量子電動力學**。但到目前為止都沒發現違反相對論的情況：電磁學（一）講過，「古典」純粹只是「非量子」，它自動合乎愛因斯坦的特殊相對論。這要在特殊相對論的課大約第 12、13 週才能證明，所以講者很有信心 $v_g$ 不會超光速。

【課本補充】Griffiths Eqs. 9.191–9.192（p. 429）：$v = \frac{\omega}{k} = \frac{c}{\sqrt{1 - \left(\omega_{mn}/\omega\right)^2}} > c$、$v_g = \frac{1}{dk/d\omega} = c\sqrt{1 - \left(\omega_{mn}/\omega\right)^2} < c$；Prob. 9.30 要求確認 TE$_{mn}$ 模的能量以群速度傳遞。課本接著用「平面波在四壁間多次反射、與 $z$ 軸夾角 $\theta$」來詮釋這些結果（Fig. 9.25，p. 430）。

---

## 7. 圓形橫截面比照辦理

[▶ 43:06](https://youtu.be/RhmIRSrQIkw?t=2586)

截止頻率的概念已經有了，正圓形一切比照辦理，只剩技術上的差異（[▶ 39:32](https://youtu.be/RhmIRSrQIkw?t=2372)、[▶ 43:06](https://youtu.be/RhmIRSrQIkw?t=2586)）。

**Step 1：$k_T$**（[▶ 43:06](https://youtu.be/RhmIRSrQIkw?t=2586)–[▶ 44:41](https://youtu.be/RhmIRSrQIkw?t=2681)）：$k_T$ 的物理意義仍是模式（第 128、129 集）：

$$
\text{TM：}\ k_T = \frac{x_{n\ell}}{b}\ \left(J_n\left(x_{n\ell}\right) = 0\right);\qquad
\text{TE：}\ k_T = \frac{x'_{n\ell}}{b}\ \left(J_n'\left(x'_{n\ell}\right) = 0\right)
$$

$\omega^2\epsilon\mu$ 低於 $k_T^2$ 時 $k_z$ 變純虛數，不能傳播、只會衰減，所以仍有截止頻率。注意半徑 $b$ 進來了——$k_T$ 的內容不僅是模式，還包含波導管的幾何因子。

**Step 2：量綱抓錯**（[▶ 44:41](https://youtu.be/RhmIRSrQIkw?t=2681)–[▶ 45:43](https://youtu.be/RhmIRSrQIkw?t=2743)）：講者先寫成 $k_T = \omega_c/\sqrt{\epsilon\mu}$，發現量綱不對，更正為

$$
k_T = \omega_c\sqrt{\epsilon\mu},\qquad \omega_c = \frac{k_T}{\sqrt{\epsilon\mu}}
$$

$\omega_c$ 與 $k_T$ 成正比。$k_T$ 的兩個物理意義：模式加上幾何因素、截止頻率——截止頻率本來就由幾何因素加上模式決定。

**Step 3：曲線**（[▶ 46:15](https://youtu.be/RhmIRSrQIkw?t=2775)–[▶ 48:19](https://youtu.be/RhmIRSrQIkw?t=2899)）：TM、TE 都畫成類似的 $k_z$–$\omega$ 曲線；$\omega_c$ 最低的叫這個圓柱形波導管內的最低模，然後次低模、第三低模。選定模式 → $\omega$ 不可低於 $\omega_c$，讀出 $k_z$ 得相速率；群速率是那一點的斜率 $\frac{d\omega}{dk_z}$。或者只選定 $\omega$：太低一個模式都沒有，夠高（講者的圖）應有三個模式可傳播。

**習題**（[▶ 48:19](https://youtu.be/RhmIRSrQIkw?t=2899)）：回去推導圓形情況的相速率與群速率——看起來相速率還是會超光速，沒關係。

> 以下**不是逐字稿內容**，是依 Bessel 函數零點數值推論的：$x'_{11} \approx 1.841 < x_{01} \approx 2.405 < x'_{21} \approx 3.054 < x'_{01} = x_{11} \approx 3.832$，所以圓形波導管的最低模是 **TE₁₁**，次低模 TM₀₁，再來 TE₂₁；TE₀₁ 與 TM₁₁ 簡併（因 $J_0' = -J_1$）。

---

## 8. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 色散關係 | $k_z = \sqrt{\omega^2\epsilon\mu - k_T^2}$ | 先給定模式、再變 $\omega$ |
| 截止角頻率 | $\omega_c = k_T/\sqrt{\epsilon\mu}$ | $\omega < \omega_c$ ⇒ $k_z$ 純虛 ⇒ 衰減 |
| 長方形 | $\omega_{c,mn} = \frac{1}{\sqrt{\epsilon\mu}}\sqrt{\left(\frac{m\pi}{a}\right)^2 + \left(\frac{n\pi}{b}\right)^2}$ | 最低模 TE₁₀（$a > b$） |
| 圓形 | $\omega_c = \frac{x_{n\ell}}{b\sqrt{\epsilon\mu}}$（TM）、$\frac{x'_{n\ell}}{b\sqrt{\epsilon\mu}}$（TE） | 半徑 $b$ 是幾何因子 |
| $k_T$ 的兩個意義 | 模式（含幾何）；$k_T = \omega_c\sqrt{\epsilon\mu}$ | 兩者密切相關 |
| 改寫 | $k_z = \sqrt{\epsilon\mu}\sqrt{\omega^2 - \omega_c^2}$ | 大 $\omega$ 漸近 $\sqrt{\epsilon\mu}\,\omega$ |
| 簡併 | 長方形 TE₁₁ = TM₁₁ | $k_z$–$\omega$ 與 TM/TE 無關 |
| 相速率 | $v_p = \frac{c/n}{\sqrt{1 - \omega_c^2/\omega^2}} > \frac{c}{n}$ | 和 $\omega$ 有關 ⇒ 色散（邊界條件） |
| 群速率 | $v_g = \frac{d\omega}{dk_z} = \frac{c}{n}\sqrt{1 - \omega_c^2/\omega^2}$ | $\omega$ 寫成 $k_z$ 的函數再微分 |
| 乘積 | $v_gv_p = \left(c/n\right)^2$ | $v_p$ 超光速 ⇒ $v_g$ 次光速 |

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 能量以群速度傳遞（Griffiths Prob. 9.30） | 第 131 集（波導管內的能量傳輸） |
| 非理想導體管壁的損耗 | 第 132–133 集（波導管內的能量損耗） |
| 古典電磁學合乎特殊相對論 | 特殊相對論的課 |

---

## 附：本集一句話總結

> **先選定模式（$k_T$ 給定）再變動 $\omega$，$k_z = \sqrt{\epsilon\mu}\sqrt{\omega^2 - \omega_c^2}$ 在 $\omega < \omega_c = k_T/\sqrt{\epsilon\mu}$ 時變純虛數而只衰減，所以 $k_T$ 既代表模式也正比於截止角頻率；$\omega_c$ 最小者為最低模（長方形 TE₁₀，TE₁₁ 與 TM₁₁ 簡併）；相速率超光速且依賴 $\omega$——即使管內真空也因邊界條件而有色散——群速率 $v_g = d\omega/dk_z$ 則滿足 $v_gv_p = \left(c/n\right)^2$ 而為次光速。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」10-3 錄影逐字稿（whisper large-v3-turbo，48:57）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §9.5.2 整理。*
