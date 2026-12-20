---
course: 電磁學（三）
episode: 131
lecture: 11-1 波導管內的能量傳輸
date: 2021-12-16
video: https://www.youtube.com/watch?v=7MZUn6KVm6c
notes: 131-energy-transport-in-waveguides.md
---

← 上一集：[130（截止頻率與相速率群速率）](130-cutoff-frequency-phase-group-velocity.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[132（波導管內的能量損耗）](132-energy-loss-in-waveguides.md) →

# 第 131 集：11-1 波導管內的能量傳輸

- **影片**：[中興大學物理系 電磁學(三)11-1波導管內的能量傳輸](https://www.youtube.com/watch?v=7MZUn6KVm6c)（片長 `1:10:58`，上傳日期 `2021-12-16`）
- **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
- **對應教材**：Griffiths, *Introduction to Electrodynamics*, 4th Ed., §9.5（波導管內之能量傳輸功率與能量密度；將 Prob. 9.30 由矩形波導管 $\mathrm{TE}_{mn}$ 推廣至任意形狀單連通中空波導管之一般 TM 與 TE 模）
- **主要內容**：改以輔助磁場 $\vec{H} = \vec{B}/\mu$ 與 $W = E_z$（TM）/$H_z$（TE）統一 TM/TE 橫向場與坡印亭向量公式；利用**二維平面散度定理**與理想導體主邊界條件消去橫向梯度積分，求得任意形狀中空柱形波導管沿軸線之單週期平均傳輸功率 $\overline{P}$ 與單位長度平均儲存電磁能 $\overline{U_{\mathrm{EM}}}$，並嚴格證明 $\overline{P} = v_g\,\overline{U_{\mathrm{EM}}}$——能量傳遞速率確實為不大於光速的**群速率** $v_g$，而非超光速的相速率 $v_p$。

> [!NOTE]
> **⚠️ 逐字稿缺字／板書靜默說明**：本集為純板書演算課，多段安靜抄寫算式期間 Whisper 產生常見靜默幻覺字幕（如 `04:48–05:48`、`08:15–09:15`、`25:39`、`27:38–28:08`、`34:51–38:21`、`45:05`、`47:02–48:32`、`50:59–53:29`、`55:45–57:45`、`1:00:36–1:02:06`、`1:04:50`、`1:06:49–1:08:49` 之「謝謝觀看」「中文字幕」「以上で終わります」「請不吝點讚訂閱」等）。各段寫完後講者皆逐項口頭複誦與檢驗（包括 $\overline{\vec{S}}\cdot\vec{e}_z$ 之上下並列因子、二維散度定理與 $k_T^2 = \omega_c^2\varepsilon\mu$ 改寫、$k_z^2 + k_T^2 = k^2$ 與 $\frac{2}{4}=\frac{1}{2}$ 約分及 $v_g$ 乘回證明），完整推導過程皆清楚對齊，凡依前後文與一般波導管公式補齊之板書細節皆已明確標示。

---

## 一、問題設定與改用輔助磁場 $\vec{H}$ 的統一記號

[▶ 00:00](https://youtu.be/7MZUn6KVm6c?t=0) 本節為電磁學（三）第十一週第一堂課，探討**任意橫截面形狀**之理想導體中空柱形波導管（hollow cylindrical waveguide）內，單頻電磁行波沿軸線方向（$+z$ 方向）傳播時的**能量傳輸功率**（energy transmission power）與**儲存能量密度**。

### 1.1 沿軸線的單週期平均傳輸功率 $\overline{P}$

[▶ 00:34](https://youtu.be/7MZUn6KVm6c?t=34) 坡印亭向量（Poynting vector）$\vec{S}$ 的量綱為「能量／（時間 $\times$ 面積）」，對波導管之**橫截面**（transverse cross-section）$S$（面積元 $d\vec{a}_T = \vec{e}_z\,da_T$，法線沿軸線 $+z$）積分即得沿軸線傳播的單週期平均功率 $\overline{P}$：

$$\overline{P} = \int_S \overline{\vec{S}}\cdot\vec{e}_z\,da_T$$

[▶ 01:42](https://youtu.be/7MZUn6KVm6c?t=102) 採複數場表示法（場量含共同相位因子 $e^{i\left(k_z z - \omega t\right)}$，取共軛相乘後消去為 $1$），並特意將磁場 $\vec{B}$ 改以**輔助磁場**（auxiliary field）$\vec{H} = \frac{1}{\mu}\vec{B}$ 表示，以簡化後續 TM 與 TE 的統一書寫：

$$\overline{\vec{S}}\cdot\vec{e}_z = \frac{1}{2}\mathrm{Re}\left[\vec{E}\times\vec{H}^*\right]\cdot\vec{e}_z = \frac{1}{2}\mathrm{Re}\left[\vec{E}_T\times\vec{H}_T^*\right]\cdot\vec{e}_z$$

[▶ 02:42](https://youtu.be/7MZUn6KVm6c?t=162) **為何只剩橫向場 $\vec{E}_T, \vec{H}_T$ 有效？** 因為最後需與 $\vec{e}_z$ 取內積，僅 $\vec{E}\times\vec{H}^*$ 中沿 $z$ 方向的分量有貢獻，而唯有橫向分量彼此作外積 $\vec{E}_T\times\vec{H}_T^*$ 才會產生沿 $\vec{e}_z$ 的向量。

### 1.2 以 $W$ 與 $\vec{H}_T$ 統一改寫 TM／TE 三部曲

[▶ 03:46](https://youtu.be/7MZUn6KVm6c?t=226) 承第 125 集之三部曲，本節將 TE 模的縱向純量函數由 $B_z$ 改定為 $H_z = B_z/\mu$，統一記為 $W\left(x,y\right)$：
- **TM 模**（$H_z = 0$）：$W = E_z$；
- **TE 模**（$E_z = 0$）：$W = H_z$。

> 以下**不是逐字稿內容**，是依第 124–125 集板書公式與講者於 [▶ 05:48](https://youtu.be/7MZUn6KVm6c?t=348) 提示「$\vec{B}_T$ 換成 $\vec{H}_T = \vec{B}_T/\mu$、TE 改用 $W = H_z$」推論的：

1. **第一步（二維亥姆霍茲方程）**：$W\left(x,y\right)$ 滿足
   $$\nabla_T^2 W + k_T^2 W = 0, \qquad k_T^2 = k^2 - k_z^2 = \omega^2\varepsilon\mu - k_z^2$$
2. **第二步（由 $W$ 求橫向場 $\vec{E}_T, \vec{H}_T$）**：
   - **TM 模**（$W = E_z$）：
     $$\vec{E}_T = \frac{i k_z}{k_T^2}\nabla_T W, \qquad \vec{H}_T = \frac{i\omega\varepsilon}{k_T^2}\left(\vec{e}_z\times\nabla_T W\right)$$
   - **TE 模**（$W = H_z$）：
     $$\vec{E}_T = -\frac{i\omega\mu}{k_T^2}\left(\vec{e}_z\times\nabla_T W\right), \qquad \vec{H}_T = \frac{i k_z}{k_T^2}\nabla_T W$$
3. **第三步（理想導體管壁之主邊界條件，邊界封閉曲線記為 $L = \partial S$）**：
   - **TM 模**：$\left.W\right|_L = 0$；
   - **TE 模**：$\left.\dfrac{\partial W}{\partial n}\right|_L = \left.\hat{n}\cdot\nabla_T W\right|_L = 0$（$\hat{n}$ 為垂直管壁的法線單位向量）。

---

## 二、軸向坡印亭向量 $\overline{\vec{S}}\cdot\vec{e}_z$ 的 TM／TE 統一公式

[▶ 09:15](https://youtu.be/7MZUn6KVm6c?t=555) 將上述 $\vec{E}_T$ 與 $\vec{H}_T$ 代入 $\overline{\vec{S}}\cdot\vec{e}_z = \frac{1}{2}\mathrm{Re}\left[\left(\vec{E}_T\times\vec{H}_T^*\right)\cdot\vec{e}_z\right]$，講者指出改用 $\vec{H}_T$ 的「後見之明」就在於：TM 與 TE 兩組公式合併後，**僅差最前方乘上的介質常數因子**（上欄 $\varepsilon$ 對應 TM，下欄 $\mu$ 對應 TE）。

> 以下**不是逐字稿內容**，是依上述 $\vec{E}_T, \vec{H}_T$ 與講者於 [▶ 10:19](https://youtu.be/7MZUn6KVm6c?t=619)–[▶ 12:57](https://youtu.be/7MZUn6KVm6c?t=777) 口述雙重外積與取實部消去過程推論的：

- **TM 模驗算**：
  $$\vec{E}_T\times\vec{H}_T^* = \left(\frac{i k_z}{k_T^2}\nabla_T W\right)\times\left(\frac{-i\omega\varepsilon}{k_T^2}\vec{e}_z\times\nabla_T W^*\right) = \frac{k_z\omega\varepsilon}{k_T^4}\left[\nabla_T W\times\left(\vec{e}_z\times\nabla_T W^*\right)\right]$$
- **TE 模驗算**：
  $$\vec{E}_T\times\vec{H}_T^* = \left(-\frac{i\omega\mu}{k_T^2}\vec{e}_z\times\nabla_T W\right)\times\left(\frac{-i k_z}{k_T^2}\nabla_T W^*\right) = -\frac{k_z\omega\mu}{k_T^4}\left[\left(\vec{e}_z\times\nabla_T W\right)\times\nabla_T W^*\right] = \frac{k_z\omega\mu}{k_T^4}\left[\nabla_T W^*\times\left(\vec{e}_z\times\nabla_T W\right)\right]$$

利用向量三重積公式 $\vec{A}\times\left(\vec{B}\times\vec{C}\right) = \left(\vec{A}\cdot\vec{C}\right)\vec{B} - \left(\vec{A}\cdot\vec{B}\right)\vec{C}$，因橫向梯度 $\nabla_T W$ 與 $\vec{e}_z$ 正交（$\nabla_T W\cdot\vec{e}_z = 0$），第二項直接為零，僅第一項沿 $\vec{e}_z$ 存活，再與 $\vec{e}_z$ 取內積（$\vec{e}_z\cdot\vec{e}_z = 1$）：

$$\left[\nabla_T W\times\left(\vec{e}_z\times\nabla_T W^*\right)\right]\cdot\vec{e}_z = \left(\nabla_T W\cdot\nabla_T W^*\right) = \left|\nabla_T W\right|^2$$

[▶ 12:27](https://youtu.be/7MZUn6KVm6c?t=747) 由於 $\left|\nabla_T W\right|^2 \ge 0$ 本身必為實數（且傳播波區間 $k_z, \omega, k_T, \varepsilon, \mu$ 皆為實數），取實部符號 $\mathrm{Re}[\,\cdot\,]$ 為多餘，講者直接將其擦去，得到 **TM 與 TE 通用的軸向坡印亭向量公式**：

$$\overline{\vec{S}}\cdot\vec{e}_z = \frac{k_z\omega}{2 k_T^4}\begin{pmatrix}\varepsilon \\ \mu\end{pmatrix}\left|\nabla_T W\right|^2 \qquad \begin{cases}\text{上（TM）：取 }\varepsilon,\; W = E_z \\ \text{下（TE）：取 }\mu,\; W = H_z\end{cases}$$

---

## 三、利用二維散度定理化簡平均傳輸功率 $\overline{P}$

[▶ 15:23](https://youtu.be/7MZUn6KVm6c?t=923) 將 $\overline{\vec{S}}\cdot\vec{e}_z$ 對任意形狀橫截面 $S$ 積分，把與橫向座標無關的常數提到積分號外：

$$\overline{P} = \frac{\omega k_z}{2 k_T^4}\begin{pmatrix}\varepsilon \\ \mu\end{pmatrix}\int_S \left|\nabla_T W\right|^2\,da_T$$

### 3.1 向量恆等式與二維平面散度定理

[▶ 17:00](https://youtu.be/7MZUn6KVm6c?t=1020) 為了將被積函數 $\left|\nabla_T W\right|^2 = \left(\nabla_T W^*\right)\cdot\left(\nabla_T W\right)$ 化簡為不含梯度的 $\left|W\right|^2$ 積分，利用二維乘積散度恆等式（可由右式反向展開驗證）：

$$\left|\nabla_T W\right|^2 = \nabla_T\cdot\left(W^*\nabla_T W\right) - W^*\nabla_T^2 W$$

[▶ 18:36](https://youtu.be/7MZUn6KVm6c?t=1116) 分別處理兩項：
1. **第二項**：代入二維亥姆霍茲方程 $\nabla_T^2 W = -k_T^2 W$，負負得正：
   $$-W^*\nabla_T^2 W = +k_T^2 W^* W = k_T^2\left|W\right|^2$$
2. **第一項（二維空間的散度定理）**：[▶ 19:08](https://youtu.be/7MZUn6KVm6c?t=1148)–[▶ 26:40](https://youtu.be/7MZUn6KVm6c?t=1600) 講者特意在黑板另畫一塊任意形狀之二維橫截面 $S$，闡明「**在二維平面空間裡，面積分就是體積分，包圍 $S$ 的封閉邊界曲線 $L$ 上的外法線線積分就是封閉曲面積分**」。對任意二維向量場 $\vec{V}$：
   $$\int_S \left(\nabla_T\cdot\vec{V}\right)\,da_T = \oint_L \vec{V}\cdot d\vec{l}_\perp = \oint_L \left(\vec{V}\cdot\hat{n}\right)\,dl$$
   其中 $d\vec{l}_\perp = \hat{n}\,dl$ 的長度為邊界弧長元 $dl$、方向沿橫截面邊界 $L$ 之**外法線方向** $\hat{n}$（垂直於波導管管壁）。

令 $\vec{V} = W^*\nabla_T W$ 代入，得：

$$\overline{P} = \frac{\omega k_z}{2 k_T^4}\begin{pmatrix}\varepsilon \\ \mu\end{pmatrix}\left[\oint_L W^*\left(\nabla_T W\cdot d\vec{l}_\perp\right) + k_T^2\int_S \left|W\right|^2\,da_T\right]$$

### 3.2 邊界積分對 TM 與 TE 皆恆為零

[▶ 29:10](https://youtu.be/7MZUn6KVm6c?t=1750) 檢查第一項沿理想導體管壁 $L$ 之封閉線積分 $\oint_L W^*\left(\hat{n}\cdot\nabla_T W\right)\,dl = \oint_L W^*\frac{\partial W}{\partial n}\,dl$：
- **TM 模**：管壁主邊界條件為 $\left.W\right|_L = 0 \implies \left.W^*\right|_L = 0$，整個邊界積分為 $0$。
- **TE 模**：管壁主邊界條件為 $\left.\dfrac{\partial W}{\partial n}\right|_L = \left.\hat{n}\cdot\nabla_T W\right|_L = 0$，整個邊界積分亦為 $0$。

[▶ 31:48](https://youtu.be/7MZUn6KVm6c?t=1908) 因此無論 TM 或 TE，邊界項通通消失，第二項提出 $k_T^2$ 與分母 $k_T^4$ 約分後，得**任意形狀理想導體中空波導管之單週期平均傳輸功率通用公式**：

$$\overline{P} = \frac{\omega k_z}{2 k_T^2}\begin{pmatrix}\varepsilon \\ \mu\end{pmatrix}\int_S \left|W\right|^2\,da_T \qquad \begin{cases}\text{上（TM）：取 }\varepsilon,\; W = E_z \\ \text{下（TE）：取 }\mu,\; W = H_z\end{cases}$$

### 3.3 物理詮釋：與截面積及角頻率 $\omega$ 的關係

1. **與截面積成正比**：[▶ 33:34](https://youtu.be/7MZUn6KVm6c?t=2014)–[▶ 38:52](https://youtu.be/7MZUn6KVm6c?t=2332) 在未指定截面形狀與模式前雖無法顯式算出 $\int_S \left|W\right|^2\,da_T$，但由此面積分大體可見 $\overline{P} \propto A_T$（橫截面面積一次方），直覺上截面積越大、單位時間平均流過的能量越多。
2. **以截止角頻率 $\omega_c$ 改寫（傳播波條件 $\omega > \omega_c$）**：[▶ 38:52](https://youtu.be/7MZUn6KVm6c?t=2332)–[▶ 41:58](https://youtu.be/7MZUn6KVm6c?t=2518) 代入 $k_T^2 = \omega_c^2\varepsilon\mu$ 與 $k_z = \sqrt{k^2 - k_T^2} = \sqrt{\varepsilon\mu}\sqrt{\omega^2 - \omega_c^2}$：
   $$\overline{P} = \frac{\omega\sqrt{\varepsilon\mu}\sqrt{\omega^2 - \omega_c^2}}{2\omega_c^2\varepsilon\mu}\begin{pmatrix}\varepsilon \\ \mu\end{pmatrix}\int_S \left|W\right|^2\,da_T = \frac{1}{2\sqrt{\varepsilon\mu}}\left(\frac{\omega}{\omega_c}\right)^2\sqrt{1 - \left(\frac{\omega_c}{\omega}\right)^2}\begin{pmatrix}\varepsilon \\ \mu\end{pmatrix}\int_S \left|W\right|^2\,da_T$$
   - 當 $\omega = \omega_c$ 時，根號因子為零，故 $\overline{P} = 0$（恰達截止頻率時無能量沿軸向傳播）。
   - [▶ 42:29](https://youtu.be/7MZUn6KVm6c?t=2549) 當 $\omega > \omega_c$ 且不斷升高時，$\left(\omega/\omega_c\right)^2$ 與 $\sqrt{1 - \left(\omega_c/\omega\right)^2}$ 兩項皆嚴格遞增，因此**操作頻率越高，波導管的平均能量傳輸功率越高**。講者也藉此呼應上一集（第 130 集）討論相速率與群速率隨 $\omega$ 變化的物理意義。

---

## 四、單位長度平均儲存電磁能 $\overline{U_{\mathrm{EM}}}$ 與 $\overline{P} = v_g\,\overline{U_{\mathrm{EM}}}$ 的嚴格證明

[▶ 45:35](https://youtu.be/7MZUn6KVm6c?t=2735) 接著計算波導管內每單位長度所儲存的單週期平均電磁能量 $\overline{U_{\mathrm{EM}}}$。從量綱可知「傳輸功率 $=$ 單位長度能量 $\times$ 速率」，本節目標即嚴格證明此速率必為**群速率 $v_g$**（而非超光速的相速率 $v_p$），從而徹底解除相速率超光速是否違背相對論的疑慮。

### 4.1 單週期平均電磁場能量密度 $\overline{u_{\mathrm{EM}}}$

[▶ 48:32](https://youtu.be/7MZUn6KVm6c?t=2912) 複數場表示下，儲存在電磁場中之單週期平均能量密度為（已將 $\vec{B} = \mu\vec{H}$ 代換，並分離為橫向場與縱向場）：

$$\overline{u_{\mathrm{EM}}} = \frac{1}{4}\left(\varepsilon\left|\vec{E}\right|^2 + \frac{1}{\mu}\left|\vec{B}\right|^2\right) = \frac{1}{4}\left(\varepsilon\left|\vec{E}_T\right|^2 + \mu\left|\vec{H}_T\right|^2 + \begin{pmatrix}\varepsilon \\ \mu\end{pmatrix}\left|W\right|^2\right)$$

其中 TM 模（$H_z = 0, W = E_z$）縱向項為 $\varepsilon\left|W\right|^2$；TE 模（$E_z = 0, W = H_z$）縱向項為 $\mu\left|W\right|^2$。

[▶ 53:29](https://youtu.be/7MZUn6KVm6c?t=3209) 將 TM 與 TE 的橫向場 $\vec{E}_T, \vec{H}_T$ 各自代入並整理，兩者再度收斂為同一共用式：

> 以下**不是逐字稿內容**，是依上述 $\vec{E}_T, \vec{H}_T$ 關係式與講者於 [▶ 54:00](https://youtu.be/7MZUn6KVm6c?t=3240) 與 [▶ 1:03:06](https://youtu.be/7MZUn6KVm6c?t=3786) 提示之合併係數推論的：

利用 $\left|\vec{e}_z\times\nabla_T W\right|^2 = \left|\nabla_T W\right|^2$ 與 $k^2 = \omega^2\varepsilon\mu$：
- **TM 模**：$\varepsilon\left|\vec{E}_T\right|^2 + \mu\left|\vec{H}_T\right|^2 = \left(\varepsilon\dfrac{k_z^2}{k_T^4} + \mu\dfrac{\omega^2\varepsilon^2}{k_T^4}\right)\left|\nabla_T W\right|^2 = \varepsilon\dfrac{k_z^2 + k^2}{k_T^4}\left|\nabla_T W\right|^2$；
- **TE 模**：$\varepsilon\left|\vec{E}_T\right|^2 + \mu\left|\vec{H}_T\right|^2 = \left(\varepsilon\dfrac{\omega^2\mu^2}{k_T^4} + \mu\dfrac{k_z^2}{k_T^4}\right)\left|\nabla_T W\right|^2 = \mu\dfrac{k^2 + k_z^2}{k_T^4}\left|\nabla_T W\right|^2$。

合併橫向項與縱向項，得到 **TM／TE 通用的平均能量密度**：

$$\overline{u_{\mathrm{EM}}} = \frac{1}{4}\begin{pmatrix}\varepsilon \\ \mu\end{pmatrix}\left(\frac{k_z^2 + k^2}{k_T^4}\left|\nabla_T W\right|^2 + \left|W\right|^2\right)$$

### 4.2 單位長度平均儲存總能量 $\overline{U_{\mathrm{EM}}}$

[▶ 57:45](https://youtu.be/7MZUn6KVm6c?t=3465) 沿波導管軸線取**單位長度**（$\Delta z = 1$）的一段體積求總平均電磁能 $\overline{U_{\mathrm{EM}}}$。關鍵觀察在於：**$\overline{u_{\mathrm{EM}}}$ 與 $z$ 完全無關**（傳播相位因子 $e^{i\left(k_z z - \omega t\right)}$ 在取模平方時已消去），因此沿 $z$ 方向的積分只需直接乘上長度 $1$，簡化為橫截面 $S$ 上的面積分：

$$\overline{U_{\mathrm{EM}}} = 1\cdot\int_S \overline{u_{\mathrm{EM}}}\,da_T = \frac{1}{4}\begin{pmatrix}\varepsilon \\ \mu\end{pmatrix}\left(\frac{k_z^2 + k^2}{k_T^4}\int_S \left|\nabla_T W\right|^2\,da_T + \int_S \left|W\right|^2\,da_T\right)$$

[▶ 59:50](https://youtu.be/7MZUn6KVm6c?t=3590)–[▶ 1:04:08](https://youtu.be/7MZUn6KVm6c?t=3848) 對第一項重複第三節完全相同的二維散度定理與邊界條件步驟，將 $\int_S \left|\nabla_T W\right|^2\,da_T$ 置換為 $k_T^2\int_S \left|W\right|^2\,da_T$，與分母 $k_T^4$ 約分後合併兩項，再利用 $k_T^2 + k_z^2 = k^2$（分子 $k_z^2 + k^2 + k_T^2 = 2k^2$，係數 $\frac{2}{4} = \frac{1}{2}$）：

$$\overline{U_{\mathrm{EM}}} = \frac{1}{4}\begin{pmatrix}\varepsilon \\ \mu\end{pmatrix}\left(\frac{k_z^2 + k^2}{k_T^2} + 1\right)\int_S \left|W\right|^2\,da_T = \frac{k^2}{2 k_T^2}\begin{pmatrix}\varepsilon \\ \mu\end{pmatrix}\int_S \left|W\right|^2\,da_T$$

將 $k^2 = \omega^2\varepsilon\mu$ 與 $k_T^2 = \omega_c^2\varepsilon\mu$ 代入，亦可寫為凸顯截止頻率的形式：

$$\overline{U_{\mathrm{EM}}} = \frac{1}{2}\left(\frac{\omega}{\omega_c}\right)^2\begin{pmatrix}\varepsilon \\ \mu\end{pmatrix}\int_S \left|W\right|^2\,da_T$$

### 4.3 證明能量傳輸速率即為群速率 $v_g$

[▶ 1:05:51](https://youtu.be/7MZUn6KVm6c?t=3951)–[▶ 1:10:20](https://youtu.be/7MZUn6KVm6c?t=4220) 回顧上一集（第 130 集）推得的相速率 $v_p = \dfrac{\omega}{k_z}$ 與群速率 $v_g$ 之關係（其中介質內光速 $v = \dfrac{1}{\sqrt{\varepsilon\mu}} = \dfrac{\omega}{k}$）：

$$v_g = \frac{v^2}{v_p} = \frac{1}{\varepsilon\mu}\frac{k_z}{\omega} = \frac{\omega k_z}{k^2}$$

回到第三節所得之 $\overline{P}$，特意在分子與分母同乘以 $k^2$ 重新配對：

$$\overline{P} = \frac{\omega k_z}{2 k_T^2}\begin{pmatrix}\varepsilon \\ \mu\end{pmatrix}\int_S \left|W\right|^2\,da_T = \underbrace{\left(\frac{\omega k_z}{k^2}\right)}_{=\,v_g}\cdot\underbrace{\left[\frac{k^2}{2 k_T^2}\begin{pmatrix}\varepsilon \\ \mu\end{pmatrix}\int_S \left|W\right|^2\,da_T\right]}_{=\,\overline{U_{\mathrm{EM}}}} = v_g\,\overline{U_{\mathrm{EM}}}$$

> **核心結論**：對任意橫截面形狀的理想導體中空柱形波導管與所有傳播中的 TM／TE 模式，**平均能量傳輸功率恰等於群速率乘以單位長度平均儲存電磁能**（$\overline{P} = v_g\,\overline{U_{\mathrm{EM}}}$）。因此能量傳遞的速率確為群速率 $v_g < v \le c$，不會超光速；相速率 $v_p > v$ 僅描述等相位面的幾何移動速度，並不違反相對論。

---

## 五、本集重點總整理

| 物理量 | 統一公式（上：TM, $W = E_z$；下：TE, $W = H_z$） | 截止頻率表示（$\omega > \omega_c$） | 關鍵推導工具 |
| :--- | :--- | :--- | :--- |
| 軸向坡印亭向量 $\overline{\vec{S}}\cdot\vec{e}_z$ | $\dfrac{k_z\omega}{2 k_T^4}\begin{pmatrix}\varepsilon \\ \mu\end{pmatrix}\left|\nabla_T W\right|^2$ | — | 改用 $\vec{H}_T = \vec{B}_T/\mu$、向量三重積 |
| 單週期平均傳輸功率 $\overline{P}$ | $\dfrac{\omega k_z}{2 k_T^2}\begin{pmatrix}\varepsilon \\ \mu\end{pmatrix}\int_S \left|W\right|^2\,da_T$ | $\dfrac{1}{2\sqrt{\varepsilon\mu}}\left(\dfrac{\omega}{\omega_c}\right)^2\sqrt{1 - \left(\dfrac{\omega_c}{\omega}\right)^2}\begin{pmatrix}\varepsilon \\ \mu\end{pmatrix}\int_S \left|W\right|^2\,da_T$ | 二維散度定理 $+$ 理想導體主邊界條件 |
| 單週期平均能量密度 $\overline{u_{\mathrm{EM}}}$ | $\dfrac{1}{4}\begin{pmatrix}\varepsilon \\ \mu\end{pmatrix}\left(\dfrac{k_z^2 + k^2}{k_T^4}\left|\nabla_T W\right|^2 + \left|W\right|^2\right)$ | — | 與 $z$ 無關；拆解橫向場與縱向場 |
| 單位長度平均儲存能量 $\overline{U_{\mathrm{EM}}}$ | $\dfrac{k^2}{2 k_T^2}\begin{pmatrix}\varepsilon \\ \mu\end{pmatrix}\int_S \left|W\right|^2\,da_T$ | $\dfrac{1}{2}\left(\dfrac{\omega}{\omega_c}\right)^2\begin{pmatrix}\varepsilon \\ \mu\end{pmatrix}\int_S \left|W\right|^2\,da_T$ | 二維散度定理 $+$ $k_T^2 + k_z^2 = k^2$ |
| 能量傳遞速率關係 | $\overline{P} = v_g\,\overline{U_{\mathrm{EM}}}$ | $v_g = \dfrac{\omega k_z}{k^2} = \dfrac{1}{\sqrt{\varepsilon\mu}}\sqrt{1 - \left(\dfrac{\omega_c}{\omega}\right)^2}$ | 證實能量以群速率 $v_g$ 傳遞 |

---

## 六、待確認事項

無（本集所有推導步驟、物理詮釋與符號轉換皆已依逐字稿與電磁學理論核對完整；待第 130 與 132 集完稿後將補齊前後集導覽列連結）。

---

← 上一集：[130（截止頻率與相速率群速率）](130-cutoff-frequency-phase-group-velocity.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[132（波導管內的能量損耗）](132-energy-loss-in-waveguides.md) →
