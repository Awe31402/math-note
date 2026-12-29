---
course: 理論力學（一）（中興大學物理系，林立）
episode: 22
lecture: 7-3（共振的應用）
date: —
video: https://youtu.be/RTO45nKtfsA
notes: 課本 `Thornton & Marion` Ch. 3 §§3.6–3.7 (pp. 121–126)，習題 3-18、3-19 (p. 140)
---

# 第 22 集 · 7-3：共振的應用 [▶ 影片](https://youtu.be/RTO45nKtfsA)

← 上一集：[21](21-resonance-quality-factor.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[23](23-step-and-impulse-forcing-response.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 22 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（39:34，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§3.6–3.7, pp. 121–126, 140
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「共振」聽成「共正／共整／共證」、「小阻尼極限」聽成「小組尼極限／小組凝極限／小母乳極限／小組名極限」、「量綱」聽成「量剛／量鋼」、「半寬度」聽成「段穿度／半判路」、「峰值」聽成「封詞」、「耗散」聽成「每號散」、「勢能」聽成「適能」、「阻尼」聽成「阻谜／主名」、「振幅」聽成「政府」、「平均」聽成「頻率」、「負號」聽成「負耗」、「半角公式」聽成「半導公式」、「齊次／非齊次」聽成「其次／非其次」、「外源」聽成「阶外源」、「漸近線」聽成「漸進線」、「陡」聽成「抖」、「習題 3-19／3-18」聽成「習題3G19／3G18」。35:13 的「半寬度越大」與上下文相反，應為「半寬度越小」（$\beta$ 越小，曲線越瘦）。11:25–16:18、30:36–33:08 是寫黑板或休息的空檔，字幕為雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 這一集先從**能量**來看品質因子：$Q$ 越大，每個週期虧掉的能量比例越小。接著講兩個應用：飛機和基地台通信，是固定接收器、**調外力的 $\omega$**；聽廣播、看電視，是固定電台、**調接收器的 $\omega_0$**。最後補充兩張圖：振幅曲線和相位差曲線。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 複習：小阻尼極限下的品質因子](#1-複習小阻尼極限下的品質因子)
- [2. 習題 3-18：從能量看品質因子](#2-習題-3-18從能量看品質因子)
- [3. RCL 電路就是簡諧振子](#3-rcl-電路就是簡諧振子)
- [4. 應用一：飛機和基地台通信](#4-應用一飛機和基地台通信)
- [5. 應用二：聽廣播、看電視](#5-應用二聽廣播看電視)
- [6. 補充：兩張圖](#6-補充兩張圖)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 複習品質因子 | [▶ 00:00](https://youtu.be/RTO45nKtfsA?t=0) | Eqs. (3.64)–(3.65) (p. 121) |
| 從能量看品質因子 | [▶ 05:11](https://youtu.be/RTO45nKtfsA?t=311) | 習題 3-18 (p. 140) |
| RCL 電路 | [▶ 17:55](https://youtu.be/RTO45nKtfsA?t=1075) | Table 3-1、Example 3.5 (p. 125) |
| 應用一：飛機通信 | [▶ 19:29](https://youtu.be/RTO45nKtfsA?t=1169) | 【口頭】 |
| 應用二：廣播與電視 | [▶ 23:08](https://youtu.be/RTO45nKtfsA?t=1388) | 【口頭】 |
| 補充兩張圖 | [▶ 33:08](https://youtu.be/RTO45nKtfsA?t=1988) | Fig. 3-16 (p. 121) |

老師指定的習題：3-4、3-5、3-13、3-18、3-19。

---

## 1. 複習：小阻尼極限下的品質因子

[▶ 00:00](https://youtu.be/RTO45nKtfsA?t=0)

**品質因子（quality factor）**的定義：

$$
Q \equiv \frac{\omega_R}{2\beta}, \qquad \omega_R = \sqrt{\omega_0^2 - 2\beta^2}
$$

- $\beta$ 在分母：阻尼越大，$Q$ 越小，品質越差。
- $\omega_R$ 和 $\beta$ 的量綱都是 $\frac{1}{\text{時間}}$，相除後 $Q$ 沒有量綱，數值和時間單位的選取無關。

**小阻尼極限**：只留到 $\beta$ 的一次方，$\beta^2$ 以上都忽略。把 $\omega_R$ 展開：

$$
\omega_R = \omega_0\left(1 - \frac{2\beta^2}{\omega_0^2}\right)^{1/2} = \omega_0 - \frac{\beta^2}{\omega_0} + \cdots
$$

沒有 $\beta$ 的一次項，所以在這個極限下 $\omega_R \approx \omega_0$。

上一集算出共振曲線左右兩邊的半寬度，在這個極限下都是 $\Delta\omega \approx \beta$，曲線變成左右對稱。所以（習題 3-19）：

$$
Q \approx \frac{\omega_0}{2\Delta\omega} \approx \frac{\omega_R}{2\Delta\omega}
$$

寬度在分母，所以**曲線越瘦，品質越好**。

> 【課本補充】課本 Eq. (3.65) 寫 $Q \cong \frac{\omega_0}{\Delta\omega}$，少了一個 $2$，但和課堂**沒有矛盾**。課本的 $\Delta\omega$ 是振幅為最大值 $\frac{1}{\sqrt{2}}$ 的兩點之間的**全寬度**，課堂的 $\Delta\omega$ 是單邊的**半寬度**。

---

## 2. 習題 3-18：從能量看品質因子

[▶ 05:11](https://youtu.be/RTO45nKtfsA?t=311)

**題目**：證明在小阻尼極限下

$$
Q \approx 2\pi\left.\frac{\text{KE} + U}{\text{一個週期內耗散的能量}}\right|_{\omega=\omega_R}
$$

【口頭】老師說：能量就是錢，沒有人喜歡虧本，所以分母越小越好。

**第一步：穩定解和速度**

$$
x\left(t\right) = D\left(\omega\right)\cos\left(\omega t - \phi\right), \qquad \dot{x}\left(t\right) = -\omega D\left(\omega\right)\sin\left(\omega t - \phi\right)
$$

**第二步：分母，一個週期內耗散的能量**

阻尼力大小是 $2m\beta\left|\dot{x}\right|$，乘上速度大小就是耗散功率。積分一個週期 $\frac{2\pi}{\omega}$：

$$
\int_{\text{一週期}} 2m\beta\dot{x}^2\,dt = 2m\beta\omega^2D^2\underbrace{\int_{\text{一週期}}\sin^2\left(\omega t - \phi\right)dt}_{\frac{1}{2}\cdot\frac{2\pi}{\omega}} = 2\pi m\beta\omega D^2\left(\omega\right)
$$

老師留了小習題：檢查這個結果的量綱是不是能量。

> 以下**不是逐字稿內容**，是依量綱直接檢查的：$m\beta\omega D^2$ 的量綱是 $\text{質量}\cdot\frac{1}{\text{時間}}\cdot\frac{1}{\text{時間}}\cdot\text{長度}^2 = \text{質量}\cdot\left(\frac{\text{長度}}{\text{時間}}\right)^2$，確實是能量。

**第三步：分子，總能量**

$$
\text{KE} + U = \frac{1}{2}m\omega^2D^2\sin^2\left(\omega t - \phi\right) + \frac{1}{2}m\omega_0^2D^2\cos^2\left(\omega t - \phi\right)
$$

一般而言 $\omega \ne \omega_0$，所以**不能**直接用 $\sin^2 + \cos^2 = 1$。代入 $\omega = \omega_R$，再取小阻尼極限 $\omega_R \approx \omega_0$，兩個係數才會相同。記 $D_R \equiv D\left(\omega_R\right)$：

$$
\left.\left(\text{KE} + U\right)\right|_{\omega=\omega_R} \approx \frac{1}{2}m\omega_0^2D_R^2
$$

**第四步：相除**

$$
2\pi\cdot\frac{\frac{1}{2}m\omega_0^2D_R^2}{2\pi m\beta\omega_RD_R^2} = \frac{\omega_0^2}{2\beta\omega_R} \approx \frac{\omega_0}{2\beta} \approx \frac{\omega_R}{2\beta} = Q
$$

得證。

---

## 3. RCL 電路就是簡諧振子

[▶ 17:55](https://youtu.be/RTO45nKtfsA?t=1075)

電感 $L$、電阻 $R$、電容 $C$ 串聯，電荷 $Q$ 的方程和簡諧振子的形式一模一樣（這裡的 $Q$ 是**電荷**，不是品質因子）：

$$
L\frac{d^2Q}{dt^2} + R\frac{dQ}{dt} + \frac{1}{C}Q = \begin{cases} 0 & \text{沒有外接電源} \\ V\left(t\right) & \text{有外接電源} \end{cases}
$$

$$
m\frac{d^2x}{dt^2} + 2m\beta\frac{dx}{dt} + m\omega_0^2x = \begin{cases} 0 \\ F\left(t\right) \end{cases}
$$

| 力學 | 電路 |
|---|---|
| 位移 $x$ | 電荷 $Q$ |
| 質量 $m$ | 電感 $L$ |
| 阻尼 $2m\beta$ | 電阻 $R$ |
| $m\omega_0^2$ | $\frac{1}{C}$ |
| 外力 $F\left(t\right)$ | 電源 $V\left(t\right)$ |

- 電阻就是阻尼，因為它消耗能量。
- 自然振盪角頻率是 $\omega_0^2 = \frac{1}{LC}$。

> 以下**不是逐字稿內容**，是由上表推得的：$\beta = \frac{R}{2L}$。課本 p. 126 也寫 $\beta = \frac{R}{2L}$、$\omega_0 = \frac{1}{\sqrt{LC}}$。

---

## 4. 應用一：飛機和基地台通信

[▶ 19:29](https://youtu.be/RTO45nKtfsA?t=1169)

飛機要和地面基地台的朋友通信。接收器的電路再複雜，基本原理就是第 3 節的方程。

- **固定的**：接收器的 $\omega_0$ 和 $\beta$。
- **可以調的**：飛機發射器的 $\omega$，也就是外力的角頻率。

朋友先把 $\omega_0$ 和 $\beta$ 告訴駕駛員，駕駛員把發射器調到

$$
\omega = \omega_R = \sqrt{\omega_0^2 - 2\beta^2}
$$

這就是第 20 集講的勢能共振，振幅最大，才聽得清楚。

【口頭】如果朋友忘了說 $\beta$ 是多少，就假設接收器品質不錯、$\beta$ 很小，直接用 $\omega \approx \omega_0$。

---

## 5. 應用二：聽廣播、看電視

[▶ 23:08](https://youtu.be/RTO45nKtfsA?t=1388)

這次**反過來**：電台的頻率由政府分配，誰都不能隨便改。能調的是接收器自己的 $\omega_0$。

每一家電台都在驅迫同一個接收器：

$$
\ddot{x} + 2\beta\dot{x} + \omega_0^2x = A_1\cos\omega_1t + A_2\cos\omega_2t + A_3\cos\omega_3t + \cdots
$$

（這裡的 $\omega_1$ 是第一家電台的角頻率，不是次阻尼的 $\sqrt{\omega_0^2 - \beta^2}$。）

方程是線性的，所以穩定解是各電台的解**相加**：

$$
x_{\text{穩}}\left(t\right) = D_1\cos\left(\omega_1t - \phi_1\right) + D_2\cos\left(\omega_2t - \phi_2\right) + D_3\cos\left(\omega_3t - \phi_3\right) + \cdots
$$

$$
D_1 = \frac{A_1}{\sqrt{\left(\omega_0^2 - \omega_1^2\right)^2 + 4\omega_1^2\beta^2}}
$$

想聽第一家，就調整 $\omega_0$，讓 $D_1$ 最大。這時 $4\omega_1^2\beta^2$ 是**常數**，所以比第一種情況簡單：

$$
\boxed{\omega_0 = \omega_1}
$$

其實所有電台的訊號**都收到了**。但只有第一家在共振，振幅很大，其他的振幅相對很小，所以只聽到第一家。各電台的頻率也要分得夠開，才不會混在一起。

| | 應用一：飛機通信 | 應用二：廣播、電視 |
|---|---|---|
| 固定 | 接收器的 $\omega_0$、$\beta$ | 電台的 $\omega_1, \omega_2, \ldots$ |
| 調整 | 外力的 $\omega$ | 接收器的 $\omega_0$ |
| 共振條件 | $\omega = \sqrt{\omega_0^2 - 2\beta^2}$ | $\omega_0 = \omega_1$ |

> 以下**不是逐字稿內容**，是代入 $\omega_0 = \omega_1$ 算出的：這時 $D_1 = \frac{A_1}{2\omega_1\beta}$。$\beta$ 趨近於零時會發散，所以老師才說要「感謝阻尼」。

---

## 6. 補充：兩張圖

[▶ 33:08](https://youtu.be/RTO45nKtfsA?t=1988)

兩張圖都固定 $\omega_0$，比較不同的 $\beta$。老師建議先動手畫，不要一開始就用電腦。

**圖一：振幅 $D\left(\omega\right)$ 對 $\omega$**

單峰，左右不完全對稱；$\omega \to \infty$ 時趨近於零。$\beta$ 不同，曲線有三個差別：

| | $\beta$ 小（$Q$ 大） | $\beta$ 大（$Q$ 小） |
|---|---|---|
| 峰值 | 高 | 低 |
| 寬度 | 瘦 | 胖 |
| 峰的位置 $\omega_R$ | 靠右，接近 $\omega_0$ | 靠左 |

第三個差別容易忘記，老師特別提醒要小心。

**圖二：相位差 $\phi$ 對 $\omega$**（[▶ 36:46](https://youtu.be/RTO45nKtfsA?t=2206)）

$$
\phi = \tan^{-1}\left(\frac{2\omega\beta}{\omega_0^2 - \omega^2}\right)
$$

從 $0$ 上升，最後趨近 $\pi$。通過 $\frac{\pi}{2}$ 時：
- $\beta$ 小（$Q$ 大）：上升得**陡**。
- $\beta$ 大（$Q$ 小）：上升得**緩**。

> 以下**不是逐字稿內容**，是依上式推論的更正：黑板把 $\phi = \frac{\pi}{2}$ 的位置標成 $\omega_R$，這在小阻尼時是很好的近似。嚴格來說，分母為零是在 $\omega = \omega_0$，所以不論 $\beta$ 是多少，曲線都在 $\omega_0$ 通過 $\frac{\pi}{2}$。課本 Fig. 3-16(b) 也是這樣畫的。

---

## 7. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 品質因子 | $Q \equiv \frac{\omega_R}{2\beta}$ | 沒有量綱；越大品質越好 |
| 小阻尼極限 | $\omega_R \approx \omega_0$、$\Delta\omega \approx \beta$ | 展開後沒有 $\beta$ 的一次項 |
| 用寬度表示 | $Q \approx \frac{\omega_0}{2\Delta\omega}$ | $\Delta\omega$ 是半寬度；課本用全寬度 |
| 一週期耗散的能量 | $2\pi m\beta\omega D^2$ | $\sin^2$ 積分一週期得 $\frac{\pi}{\omega}$ |
| 用能量表示 | $Q \approx 2\pi\frac{\text{KE} + U}{\text{一週期耗散}}$ | 取 $\omega = \omega_R$ 和小阻尼極限 |
| RCL 電路 | $\omega_0^2 = \frac{1}{LC}$、$R \leftrightarrow 2m\beta$ | 方程的形式相同 |
| 調外力 $\omega$ | $\omega = \sqrt{\omega_0^2 - 2\beta^2}$ | 飛機通信 |
| 調接收器 $\omega_0$ | $\omega_0 = \omega_1$ | 廣播、電視；阻尼項是常數 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 多個外力的解可以相加 | 第 23–24 集（8-1、8-2）：台階型、脈衝型和任意的外力 |

---

## 附：本集一句話總結

> **品質因子越大，每個週期虧掉的能量比例越小；通信時調發射器的 $\omega$ 去配合接收器，聽廣播時調接收器的 $\omega_0$ 去配合電台，兩者都是用共振放大想要的訊號。**

---

*筆記依據林立教授「理論力學（一）」7-3 錄影逐字稿（whisper large-v3-turbo，39:34）、黑板影格與 `Thornton & Marion`（5th ed.）§§3.6–3.7 整理。*
