---
course: 理論力學（一）（中興大學物理系，林立）
episode: 21
lecture: 7-2（共振的品質因子）
date: —
video: https://youtu.be/Ik7baW49LT0
notes: 課本 `Thornton & Marion` Ch. 3 §3.6 Eqs. (3.64)–(3.65) (p. 121)；左右半寬度至 $\beta^2$ 階展開與物理比大小的量綱原則為課堂詳細推導
---

# 第 21 集 · 7-2：共振曲線的半寬度、小阻尼展開與品質因子 $Q$ [▶ 影片](https://youtu.be/Ik7baW49LT0)

← 上一集：[20 共振——勢能共振與動能共振](20-resonance.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[22](22-applications-of-resonance.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 21 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（37:14，whisper large-v3-turbo）＋ 黑板與三頁手寫筆記影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§3.6, p. 121
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「勢能共振」聽成「試能共振」、「共振曲線」聽成「共振區線／共陣曲線」、「峰值」聽成「風值／風遲」、「$D_R$（$D$ resonance）」聽成「D-Residence／dr」、「半寬度 $\Delta\omega$」聽成「Delta Omega／Yota Omita」、「$\beta$」聽成「Data／Delta／貝卡」、「小阻尼」聽成「小組迷／小阻力／小祖寧」、「超越函數」聽成「超越函數／tangin」、「泰勒展開式」聽成「態位反彈式／態度展開式」、「量綱」聽成「量剛／量鋼／量缸／無量光」、「埃（$\text{\AA}$）」聽成「Omstrung」、「品質因子」聽成「品質因此」、「$\omega_R$」聽成「Omega-Resin／Omega Resonance」。以下正文皆已依黑板與手寫筆記影格還原，不再逐處標註。另外 `18:50–20:14`、`24:30–25:35` 與 `31:50–33:16` 為擦黑板或停頓空檔，字幕出現雜訊幻覺，略過。

> 這一集接續勢能共振曲線的高矮（峰值 $D_R$），進一步刻畫曲線的**胖瘦（左右半寬度 $\Delta\omega$）**，最後定義定量衡量共振好壞的無量綱指標——**品質因子（quality factor）$Q$**。課堂由 $D\left(\omega_R \pm \Delta\omega\right) = \frac{1}{\sqrt{2}}D_R$ 推導出 $\Delta\omega$ 與 $\beta$ 的精確代數方程，並示範如何在小阻尼極限（$\beta / \omega_0 \ll 1$）下用泰勒展開與二項式公式求出 $\Delta\omega$ 到 $\beta^2$ 階的近似式；同時順勢強調物理學中「量綱檢驗」與「如何正確說一個物理量很小」的核心原則，最後給出 $Q \equiv \frac{\omega_R}{2\beta} \approx \frac{\omega_0}{2\Delta\omega}$。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 共振品質的兩大指標與半寬度定義](#1-共振品質的兩大指標與半寬度定義)
- [2. 左右半寬度方程的建立與小阻尼泰勒展開](#2-左右半寬度方程的建立與小阻尼泰勒展開)
  - [2.1 由 $1/\sqrt{2}$ 峰值條件導出四次代數方程](#21-由-1sqrt2-峰值條件導出四次代數方程)
  - [2.2 小阻尼展開與二項式近似技巧](#22-小阻尼展開與二項式近似技巧)
  - [2.3 課堂最終結果與左右符號勘誤驗算](#23-課堂最終結果與左右符號勘誤驗算)
- [3. 物理核心觀念：量綱檢查與「比大小」的正確說法](#3-物理核心觀念量綱檢查與比大小的正確說法)
- [4. 品質因子 $Q$ 的定義與小阻尼近似](#4-品質因子-q-的定義與小阻尼近似)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 更正上節板書係數筆誤；共振曲線高瘦 vs. 矮胖、左右半寬度定義 | [▶ 00:00](https://youtu.be/Ik7baW49LT0?t=0) | §3.6 (p. 121) |
| $D\left(\omega_R \pm \Delta\omega\right) = \frac{1}{\sqrt{2}}D_R$ 與三頁手寫推導筆記 | [▶ 07:49](https://youtu.be/Ik7baW49LT0?t=469) | 課堂詳細展開（對應 Problem 3-19） |
| 小阻尼極限 $\Delta\omega = c_1\beta + c_2\beta^2 + \cdots$ 與 $\left(1+x\right)^r$ 展開 | [▶ 14:40](https://youtu.be/Ik7baW49LT0?t=880) | 課堂補充 |
| 量綱檢查與物理學中「很大／很小」的正確表達原則 | [▶ 25:36](https://youtu.be/Ik7baW49LT0?t=1536) | 【口頭】重要物理觀念 |
| 品質因子 $Q \equiv \frac{\omega_R}{2\beta}$ 定義與小阻尼近似 $Q \approx \frac{\omega_0}{2\Delta\omega}$ | [▶ 33:17](https://youtu.be/Ik7baW49LT0?t=1997) | §3.6 Eqs. (3.64)–(3.65) (p. 121) |

> 開場更正（[▶ 00:00](https://youtu.be/Ik7baW49LT0?t=0)）：老師先更正上集（7-1）黑板對分母求一次微分時把一處係數 $4$ 誤寫為 $2$ 的筆誤（第 20 集筆記已寫為正確係數 $-4\omega_R\left(\omega_0^2 - \omega_R^2\right) + 8\omega_R\beta^2 = 0$）。

---

## 1. 共振品質的兩大指標與半寬度定義

[▶ 01:02](https://youtu.be/Ik7baW49LT0?t=62)

直觀上，勢能共振曲線 $D\left(\omega\right)$ 長得越**高瘦**，共振與非共振的振幅對比越懸殊，**共振品質越好**；長得越**矮胖**，品質越差。為抓住曲線的大體特徵，我們看兩個核心指標：

1. **高矮（峰值）**：上一集已求得共振峰值
   $$
   D_R \equiv D\left(\omega_R\right) = \frac{A_0}{2\beta\sqrt{\omega_0^2 - \beta^2}}
   $$
   當 $\beta \to 0^+$ 時 $D_R \to +\infty$，阻尼越小峰值越高。
2. **胖瘦（半寬度 $\Delta\omega > 0$）**（[▶ 03:06](https://youtu.be/Ik7baW49LT0?t=186)）：
   - 規定 $\Delta\omega$ 恆為**正實數**；
   - **左半寬度** $\Delta\omega_{\text{左}}$：在尖峰左側，振幅降為峰值的 $\frac{1}{\sqrt{2}}$ 倍（即勢能 $U \propto D^2$ 降為峰值一半）處的角頻率 $\omega_R - \Delta\omega_{\text{左}}$ 與 $\omega_R$ 之距離；
   - **右半寬度** $\Delta\omega_{\text{右}}$：同理在尖峰右側滿足 $D\left(\omega_R + \Delta\omega_{\text{右}}\right) = \frac{1}{\sqrt{2}}D_R$ 之距離。

因為 $\beta \ne 0$ 時共振曲線對尖峰 $\omega_R$ 並非完全左右對稱，因此左右半寬度一般略有差異。

> 符號提醒：`Thornton & Marion` §3.6 Eq. (3.65) (p. 121) 用 $\Delta\omega$ 代表**全寬度**（兩側 $\frac{1}{\sqrt{2}}D_R$ 點之間的總寬度），而林立教授課堂用 $\Delta\omega$ 代表單側的**半寬度**（全寬度為 $2\Delta\omega$），閱讀課本公式時須留意此倍數差別。

---

## 2. 左右半寬度方程的建立與小阻尼泰勒展開

### 2.1 由 $1/\sqrt{2}$ 峰值條件導出四次代數方程

[▶ 07:49](https://youtu.be/Ik7baW49LT0?t=469)

為了計算簡便，將左右半寬度合併同時處理——**「$+$」對應右半寬度、「$-$」對應左半寬度**，一路追蹤正負號：

$$
D\left(\omega_R \pm \Delta\omega\right) = \frac{1}{\sqrt{2}} D_R
$$

代入 $D\left(\omega\right)$ 與 $D_R$ 的公式並消去兩邊共同的 $A_0$：

$$
\frac{1}{\sqrt{\left[\left(\omega_R \pm \Delta\omega\right)^2 - \omega_0^2\right]^2 + 4\left(\omega_R \pm \Delta\omega\right)^2\beta^2}}
= \frac{1}{\sqrt{2}\cdot 2\beta\sqrt{\omega_0^2 - \beta^2}}
$$

（課堂上老師於 [▶ 09:56](https://youtu.be/Ik7baW49LT0?t=596)–[▶ 12:04](https://youtu.be/Ik7baW49LT0?t=724) 將詳細的**三頁手寫筆記**貼上黑板供鏡頭定格拍下。）兩邊平方、分母交叉相乘，並利用 $\omega_R^2 = \omega_0^2 - 2\beta^2$ 展開化簡：

$$
\begin{aligned}
8\beta^2\left(\omega_0^2 - \beta^2\right)
&= \left(\pm 2\omega_R\Delta\omega + \Delta\omega^2 - 2\beta^2\right)^2 + 4\left(\omega_R^2 \pm 2\omega_R\Delta\omega + \Delta\omega^2\right)\beta^2 \\
&= \left(4\omega_R^2\Delta\omega^2 + \Delta\omega^4 + 4\beta^4 \pm 4\omega_R\Delta\omega^3 \mp 8\omega_R\beta^2\Delta\omega - 4\beta^2\Delta\omega^2\right) \\
&\quad + \left(4\omega_R^2\beta^2 \pm 8\omega_R\beta^2\Delta\omega + 4\beta^2\Delta\omega^2\right)
\end{aligned}
$$

交叉項 $\mp 8\omega_R\beta^2\Delta\omega$ 與 $-4\beta^2\Delta\omega^2$ 精準抵消；再將 $4\omega_R^2\beta^2 + 4\beta^4 = 4\beta^2\left(\omega_0^2 - \beta^2\right)$ 移到左邊相減，即得黑板紅圈內的核心精確關係式（[▶ 12:37](https://youtu.be/Ik7baW49LT0?t=757)）：

$$
4\beta^2\left(\omega_0^2 - \beta^2\right) = 4\left(\omega_0^2 - 2\beta^2\right)\Delta\omega^2 \pm 4\sqrt{\omega_0^2 - 2\beta^2}\,\Delta\omega^3 + \Delta\omega^4
$$

### 2.2 小阻尼展開與二項式近似技巧

[▶ 14:40](https://youtu.be/Ik7baW49LT0?t=880)

紅圈方程不含任何超越函數（$\sin, \cos, \tan$ 等），因此由它隱式決定的函數 $\Delta\omega\left(\beta\right)$ 在 $\beta = 0$ 附近是行為良好、可無限次微分的函數，可以做**以 $\beta = 0$ 為中心的泰勒展開**。

1. **常數項為零**：將 $\beta = 0$ 代入紅圈方程，得 $0 = 4\omega_0^2\Delta\omega^2 \pm 4\omega_0\Delta\omega^3 + \Delta\omega^4 = \Delta\omega^2\left(\Delta\omega \pm 2\omega_0\right)^2$，在 $\beta \to 0^+$ 的共振極限下必有 $\Delta\omega\left(0\right) = 0$。
2. **在小阻尼極限下展開至 $\beta^2$ 階**（[▶ 20:15](https://youtu.be/Ik7baW49LT0?t=1215)）：
   $$
   \Delta\omega = c_1\beta + c_2\beta^2 + \cdots
   $$
3. **處理根號 $\sqrt{\omega_0^2 - 2\beta^2}$ 的標準二項式展開技巧**（[▶ 21:17](https://youtu.be/Ik7baW49LT0?t=1277)）：當 $0 < \frac{\beta}{\omega_0} \ll 1$ 時，把 $\omega_0$ 提出並套用 $\left(1 + x\right)^r = 1 + rx + \frac{r\left(r-1\right)}{2!}x^2 + \cdots$（此處 $r = \frac{1}{2}$，$x = -\frac{2\beta^2}{\omega_0^2}$）：
   $$
   \sqrt{\omega_0^2 - 2\beta^2} = \omega_0\left(1 - \frac{2\beta^2}{\omega_0^2}\right)^{1/2} = \omega_0\left[1 - \frac{1}{2}\left(\frac{2\beta^2}{\omega_0^2}\right) + \frac{\frac{1}{2}\left(\frac{1}{2}-1\right)}{2!}\left(-\frac{2\beta^2}{\omega_0^2}\right)^2 + \cdots\right]
   $$
4. 將 $\Delta\omega = c_1\beta + c_2\beta^2 + \cdots$ 與根號展開代回紅圈方程，依 $\beta$ 的冪次由低往高整理並比較兩邊同次項係數，即可聯立解出 $c_1$ 與 $c_2$。

### 2.3 課堂最終結果與左右符號勘誤驗算

[▶ 25:06](https://youtu.be/Ik7baW49LT0?t=1506)

課堂黑板給出的最終近似答案為（老師先前在 [▶ 05:13](https://youtu.be/Ik7baW49LT0?t=313) 依直觀預測右半寬度略大於左半寬度）：

$$
\Delta\omega_{\text{課堂板書}} = \begin{cases}
\beta - \dfrac{1}{2\omega_0}\beta^2 + \cdots & \text{（板書標示：左）} \\[6pt]
\beta + \dfrac{1}{2\omega_0}\beta^2 + \cdots & \text{（板書標示：右）}
\end{cases}
$$

> 以下**不是逐字稿內容**，是依黑板紅圈方程實際比較 $\beta^2, \beta^3$ 係數與數值驗算的勘誤：
>
> 將 $\Delta\omega = c_1\beta + c_2\beta^2 + \cdots$ 代入紅圈方程 $4\beta^2\left(\omega_0^2 - \beta^2\right) = 4\left(\omega_0^2 - 2\beta^2\right)\Delta\omega^2 \pm 4\sqrt{\omega_0^2 - 2\beta^2}\,\Delta\omega^3 + \Delta\omega^4$（其中 **$+$ 為右半寬度、$-$ 為左半寬度**）：
> - **比較 $\beta^2$ 係數**：$4\omega_0^2 = 4\omega_0^2 c_1^2 \implies c_1 = +1$（因 $\Delta\omega > 0, \beta > 0$）；
> - **比較 $\beta^3$ 係數**：$0 = 4\omega_0^2\left(2 c_1 c_2\right) \pm 4\omega_0 c_1^3 = 8\omega_0^2 c_2 \pm 4\omega_0 \implies c_2 = \mp \dfrac{1}{2\omega_0}$！
>
> 也就是說，老師的直觀預測與板書（以及手寫筆記第 3 頁最末行）都將結果寫為右略大於左；但依黑板紅圈方程展開計算，嚴格結果應為**左半寬度略大於右半寬度**：
> $$
> \Delta\omega_{\text{左}} = \beta + \frac{1}{2\omega_0}\beta^2 + O\left(\beta^3\right), \qquad
> \Delta\omega_{\text{右}} = \beta - \frac{1}{2\omega_0}\beta^2 + O\left(\beta^3\right)
> $$
> **數值驗算**（取 $\omega_0 = 1,\; \beta = 0.1$）：$\omega_R = \sqrt{0.98} \approx 0.98995$；由 $D^2 = \frac{1}{2}D_R^2$ 精確解得 $\omega_{\pm}^2 = 0.98 \pm \sqrt{0.0396}$，故 $\omega_+ \approx 1.08582$、$\omega_- \approx 0.88374$，於是 $\Delta\omega_{\text{左}} = \omega_R - \omega_- \approx 0.1062 > \Delta\omega_{\text{右}} = \omega_+ - \omega_R \approx 0.0959$（在 $\omega^2$ 軸上左右嚴格對稱，開根號 $\sqrt{\omega^2}$ 為凹函數，使右側被壓縮、左側被拉寬）。此標籤對調**不影響全寬度 $\Delta\omega_{\text{左}} + \Delta\omega_{\text{右}} \approx 2\beta$ 與後續品質因子 $Q$ 的所有結果**。

---

## 3. 物理核心觀念：量綱檢查與「比大小」的正確說法

[▶ 25:36](https://youtu.be/Ik7baW49LT0?t=1536)

【口頭】老師寫出 $\Delta\omega$ 結果時，發現自己手寫筆記第 3 頁最後一行漏寫了分母的 $\omega_0$（寫成了 $\beta \pm \frac{1}{2}\beta^2$），趁機向同學示範兩項受用終身的物理直覺：

1. **量綱檢查立刻抓錯**：$\beta$ 的量綱是 $\text{T}^{-1}$，$\beta^2$ 的量綱是 $\text{T}^{-2}$，量綱不同的兩項絕不可相加減；補上分母 $\omega_0$（$\text{T}^{-1}$）後，$\frac{\beta^2}{\omega_0} = \left(\frac{\beta}{\omega_0}\right)\beta$ 的量綱回復為 $\text{T}^{-1}$，完全正確。
2. **物理學上怎麼正確說一個量「很大」或「很小」？**（[▶ 27:08](https://youtu.be/Ik7baW49LT0?t=1628)）
   - **錯誤說法**：說「$0.01\text{ cm}$ 很小」或說「小阻尼是 $\beta \ll 1$」在物理上都是錯的！因為只要有量綱，數值就會隨單位改變（例如 $0.01\text{ cm} = 10^6\text{ \AA}$，變成一百萬還算小嗎？）。
   - **唯二正確的說法**：
     1. **與相同量綱的物理量比大小**：例如 $0 < \beta \ll \omega_0$；
     2. **相除形成無量綱的量，再與純數字 $1$ 比大小**：例如 $0 < \frac{\beta}{\omega_0} \ll 1$（無量綱數值不隨單位制改變，固定不變！）。

---

## 4. 品質因子 $Q$ 的定義與小阻尼近似

[▶ 30:42](https://youtu.be/Ik7baW49LT0?t=1842) 與 [▶ 33:17](https://youtu.be/Ik7baW49LT0?t=1997)

為了用單一純數字定量刻畫共振品質的好壞，引入無量綱的**品質因子（quality factor）$Q$**（`Thornton & Marion` §3.6 Eq. (3.64), p. 121）：

$$
\boxed{Q \equiv \frac{\omega_R}{2\beta} = \frac{\sqrt{\omega_0^2 - 2\beta^2}}{2\beta} \qquad \left(\beta < \frac{1}{\sqrt{2}}\omega_0\right)}
$$

- **無量綱性**：分子 $\omega_R$ 與分母 $2\beta$ 量綱皆為 $\text{T}^{-1}$，相除無量綱。
- **定義尚無小阻尼近似**：只要勢能共振存在（$\beta < \frac{1}{\sqrt{2}}\omega_0$），上式精確成立；分母有阻尼 $\beta$，已直觀反映「阻尼越小、$Q$ 越大、共振品質越好」。

**在小阻尼極限（$0 < \frac{\beta}{\omega_0} \ll 1$）下**（[▶ 34:20](https://youtu.be/Ik7baW49LT0?t=2060)）：
- 忽略 $\beta^2$ 修正項，左右半寬度趨於對稱：$\Delta\omega_{\text{左}} \approx \Delta\omega_{\text{右}} \approx \beta$，全寬度為 $2\Delta\omega \approx 2\beta$；
- 同時 $\omega_R = \sqrt{\omega_0^2 - 2\beta^2} \approx \omega_0$；
- 代入 $Q$ 的定義（註：[▶ 35:20](https://youtu.be/Ik7baW49LT0?t=2120) 老師板書一度漏寫分母的 $2$，隨即補上）：

$$
Q \overset{\beta \ll \omega_0}{\approx} \frac{\omega_R}{2\Delta\omega} \approx \frac{\omega_0}{2\Delta\omega}
$$

（對應 `Thornton & Marion` §3.6 Eq. (3.65), p. 121；課本記全寬度為 $\Delta\omega$，故寫作 $Q \approx \frac{\omega_0}{\Delta\omega}$。）
- 物理直觀：在這個形式裡，分子代表尖峰頻率位置（與高度對應）、分母 $2\Delta\omega$ 即共振峰的全寬度（反映胖瘦），因此 $Q$ 越大代表峰越尖銳、共振品質越高。

---

## 5. 一頁速查表

| 概念 / 公式 | 表達式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 半寬度 $\Delta\omega$ 定義 | $D\left(\omega_R \pm \Delta\omega\right) = \frac{1}{\sqrt{2}} D_R$（$\Delta\omega > 0$） | 振幅降為峰值的 $\frac{1}{\sqrt{2}}$（即勢能降為峰值的一半） |
| 半寬度精確方程 | $4\beta^2\left(\omega_0^2-\beta^2\right) = 4\left(\omega_0^2-2\beta^2\right)\Delta\omega^2 \pm 4\sqrt{\omega_0^2-2\beta^2}\,\Delta\omega^3 + \Delta\omega^4$ | 平方交叉相乘並代入 $\omega_R^2 = \omega_0^2 - 2\beta^2$，交叉項精準抵消 |
| 小阻尼展開（至 $\beta^2$ 階） | $\Delta\omega_{\text{左}} = \beta + \frac{\beta^2}{2\omega_0} + \cdots$；$\Delta\omega_{\text{右}} = \beta - \frac{\beta^2}{2\omega_0} + \cdots$ | 課堂說右略大於左；依方程計算是左略大於右，全寬度均為 $2\beta$ |
| 物理比大小原則 | $0 < \beta \ll \omega_0$ 或 $0 < \frac{\beta}{\omega_0} \ll 1$ | 有量綱物理量不可直接與純數字 $1$ 比大小 |
| 品質因子 $Q$（精確定義） | $Q \equiv \frac{\omega_R}{2\beta} = \frac{\sqrt{\omega_0^2 - 2\beta^2}}{2\beta}$（無量綱） | 僅需 $\beta < \frac{1}{\sqrt{2}}\omega_0$，無小阻尼近似 |
| 品質因子 $Q$（小阻尼極限） | $Q \approx \frac{\omega_0}{2\Delta\omega}$（課本全寬度寫 $\frac{\omega_0}{\Delta\omega}$） | 利用 $\omega_R \approx \omega_0$ 與半寬度 $\Delta\omega \approx \beta$ |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 品質因子 $Q$ 與共振峰寬窄（選擇性） | [第 22 集](22-applications-of-resonance.md)（7-3）：從能量看 $Q$（習題 3-18）、RCL 電路類比、飛機通信、聽廣播與看電視 |
| 小參數二項式展開 $\left(1 + x\right)^r \approx 1 + rx + \cdots$ | 貫穿全書微擾近似（例如行星軌道微擾進動、相對論低速展開） |

---

## 附：本集一句話總結

> **在小阻尼極限 $\beta/\omega_0 \ll 1$ 下，勢能共振曲線的左右半寬度領先項皆為 $\Delta\omega \approx \beta$（全寬度約 $2\beta$），而無量綱品質因子 $Q \equiv \frac{\omega_R}{2\beta} \approx \frac{\omega_0}{2\Delta\omega}$ 正以「共振頻率／全寬度」定量衡量共振峰的尖銳程度。**

---

*筆記依據林立教授「理論力學（一）」7-2 錄影逐字稿（whisper large-v3-turbo，37:14）、黑板與手寫筆記影格及 `Thornton & Marion`（5th ed.）§3.6 整理。*
