---
course: 電磁學（三）
episode: 133
lecture: 11-3 波導管內的能量損耗（續）
date: 2021-12-17
video: https://www.youtube.com/watch?v=m8P1bsePoyw
notes: 133-energy-loss-in-waveguides-2.md
---

← 上一集：[132（波導管內的能量損耗）](132-energy-loss-in-waveguides.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[134（關於 TEM 型的行波）](134-tem-waves.md) →

# 第 133 集：11-3 波導管內的能量損耗（續）

- **影片**：[中興大學物理系 電磁學(三)11-3波導館內的能量損耗(續)](https://www.youtube.com/watch?v=m8P1bsePoyw)（片長 `43:38`，上傳日期 `2021-12-17`）
- **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
- **對應教材**：Griffiths, *Introduction to Electrodynamics*, 4th Ed., §9.5（良導體管壁波導管之微擾能量損耗估算；延伸自 Jackson *Classical Electrodynamics* §8.5 之表面阻抗法）
- **主要內容**：更正第 132 集尾段 TM 模公式漏寫的平方符號並以趨膚深度 $\delta$ 改寫係數，導出任意形狀良導體管壁中空波導管之 **TM 模**與 **TE 模**單位長度單週期平均功率損耗 $\overline{P_{\mathrm{loss}}}$ 通用公式；最後以**矩形截面 TM 模**示範沿管壁四邊的環路積分，並刻意埋下「誤將純量弧長元 $dl$ 寫成逆向定積分導致四邊兩兩相消為零」的經典教學陷阱。

> [!NOTE]
> **⚠️ 逐字稿缺字／板書靜默說明**：本集有多段板書書寫期間 Whisper 產生常見靜默幻覺（如 `11:01`、`13:26`、`16:17` 前、`18:43–22:13`、`28:54–31:24` 之「中文字幕提供」「請不吝點讚訂閱」「謝謝觀看」等）。各公式均經講者口頭覆核（含 `02:04–03:06` 補齊平方、`03:36` 以 $\delta^2$ 改寫因子、`04:42` 區分波導管內部 $\mu$ 與良導體 $\mu_2$、`16:17–17:22` 當場更正 $k_T^2 \to k_T^4$ 與化簡 $\frac{\omega^2 - \omega_c^2}{\omega_c^4\varepsilon\mu}$，以及 `33:51–41:45` 矩形四邊逐項展開）。另依隱私慣例，省略逐字稿中點名提問之學生姓名。

---

## 一、前集勘誤回補與良導體微擾法整理（TM 模）

### 1.1 微擾估算邏輯重申與第 132 集板書平方漏寫勘誤

[▶ 00:00](https://youtu.be/m8P1bsePoyw?t=0) 本節接續第 132 集，先重申以「良導體（good conductor）管壁」估算波導管能量損耗的近似（講者戲稱「賴皮／投機取巧」）邏輯：
1. 任何滿足歐姆定律（Ohm's law）且電導率 $\sigma_c$ 有限的良導體，其表面**不存在傳導面電流密度**（$\vec{K}_f = \vec{0}$），因此輔助磁場平行於管壁的分量 $\vec{H}_\parallel$ 在界面兩側**嚴格連續**：
   $$\left.\vec{H}_{\parallel,\text{管壁（良導體）}}\right|_{\text{介面}} = \left.\vec{H}_{\parallel,\text{波導管內部}}\right|_{\text{介面}}$$
2. 雖然我們沒有求解嚴格的良導體管壁邊值問題，但在良導體極限下管壁上的 $\vec{H}_\parallel$ 與理想導體管壁的解析解極為接近，且不像 $\vec{E}_\parallel$ 在理想導體邊界恆為零，故可以**理想導體邊界條件解得的管內場 $\vec{H}_\parallel$** 代入良導體側的能流公式來估算非零損耗：
   $$\left.\vec{H}_{\parallel,\text{良導體}}\right|_{\text{介面}} = \left.\vec{H}_{\parallel,\text{管內（良導體壁）}}\right|_{\text{介面}} \approx \left.\vec{H}_{\parallel,\text{管內（理想導體壁）}}\right|_{\text{介面}}$$

[▶ 02:04](https://youtu.be/m8P1bsePoyw?t=124) **跨集板書勘誤**：講者指出第 132 集下課前忙中有錯，在將 $\left|\vec{H}_\parallel\right|^2 = \left|\hat{n}\times\vec{H}\right|^2$ 展開成 TM 模 $\vec{H}_T$ 表達式時，中間連續幾處**漏寫了平方**（已被學生當場抓出更正）。此處完整補齊平方。

### 1.2 以趨膚深度 $\delta$ 改寫前方係數

[▶ 03:06](https://youtu.be/m8P1bsePoyw?t=186) 承第 132 集，緊靠界面的良導體管壁內，沿外法線方向 $\hat{n}$（垂直管壁、指向導體內部）流入管壁的單週期平均坡印亭向量分量為：

$$\left.\overline{\vec{S}}\cdot\hat{n}\right|_{\text{介面}} = \frac{\omega\mu_2}{4\alpha}\left|\vec{H}_\parallel\right|^2_{\text{介面}} = \frac{\omega\mu_2}{4\alpha}\left|\hat{n}\times\vec{H}\right|^2_{\text{介面}}$$

其中 $\mu_2$、$\sigma_c$ 分別為良導體管壁之磁導率與電導率，$\alpha \approx \beta = \dfrac{1}{\delta} = \sqrt{\dfrac{\omega\mu_2\sigma_c}{2}}$。

> 以下**不是逐字稿內容**，是依良導體趨膚深度（skin depth）$\delta = \dfrac{1}{\beta} \approx \dfrac{1}{\alpha}$ 與 $\delta^2 = \dfrac{2}{\omega\mu_2\sigma_c}$ 及講者於 [▶ 03:36](https://youtu.be/m8P1bsePoyw?t=216) 口述改寫過程推論的：

利用 $\dfrac{1}{\alpha} \approx \delta$ 與 $\omega\mu_2 = \dfrac{2}{\sigma_c\delta^2}$，前方係數可等價改寫為表面電阻形式：

$$\frac{\omega\mu_2}{4\alpha} \approx \frac{\omega\mu_2\delta}{4} = \frac{1}{2\sigma_c\delta}$$

### 1.3 TM 模的單位長度平均功率損耗 $\overline{P_{\mathrm{loss}}}^{(\mathrm{TM})}$

[▶ 02:35](https://youtu.be/m8P1bsePoyw?t=155)–[▶ 04:42](https://youtu.be/m8P1bsePoyw?t=282) 對於 TM 模（$H_z = 0$），波導管內僅有橫向磁場 $\vec{H} = \vec{H}_T = \dfrac{i\omega\varepsilon}{k_T^2}\left(\vec{e}_z\times\nabla_T E_z\right)$。利用 $\hat{n}\perp\vec{e}_z$ 得 $\hat{n}\times\left(\vec{e}_z\times\nabla_T E_z\right) = \left(\hat{n}\cdot\nabla_T E_z\right)\vec{e}_z = \dfrac{\partial E_z}{\partial n}\vec{e}_z$，再代入 $k_T^4 = \omega_c^4\varepsilon^2\mu^2$（消去波導管內部的 $\varepsilon^2$，**保留波導管內部介質的 $\mu^2$，切勿與良導體管壁的 $\mu_2$ 混淆**）：

$$\left.\overline{\vec{S}}\cdot\hat{n}\right|_{\text{介面}}^{(\mathrm{TM})} = \frac{1}{2\sigma_c\delta}\frac{\omega^2\varepsilon^2}{k_T^4}\left|\frac{\partial E_z}{\partial n}\right|^2_{\text{介面}} = \frac{1}{2\sigma_c\delta}\frac{\omega^2}{\omega_c^4\mu^2}\left|\frac{\partial E_z}{\partial n}\right|^2_{\text{介面}} \qquad \left(\text{等價於 }\frac{\omega^3\mu_2\delta}{4\omega_c^4\mu^2}\left|\frac{\partial E_z}{\partial n}\right|^2_{\text{介面}}\right)$$

[▶ 05:15](https://youtu.be/m8P1bsePoyw?t=315)–[▶ 08:20](https://youtu.be/m8P1bsePoyw?t=500) 欲求沿軸線 $z$ 方向**每單位長度**（$\Delta z = 1$）流失至管壁的單週期平均功率損耗 $\overline{P_{\mathrm{loss}}}$，需將 $\left.\overline{\vec{S}}\cdot\hat{n}\right|_{\text{介面}}$ 對包覆此單位長度區段的管壁側面積作面積分。由於 $\left.\overline{\vec{S}}\cdot\hat{n}\right|_{\text{介面}}$ 與 $z$ 無關，沿 $z$ 方向積分僅給出因子 $1$，剩餘沿橫截面封閉邊界線 $L$ 的**純量弧長線積分**（$dl$ 純粹為線段長度，**沒有方向性**，不作內積）：

$$\overline{P_{\mathrm{loss}}}^{(\mathrm{TM})} = 1\cdot\oint_L \left.\overline{\vec{S}}\cdot\hat{n}\right|_{\text{介面}}^{(\mathrm{TM})}\,dl = \frac{1}{2\sigma_c\delta}\frac{\omega^2}{\omega_c^4\mu^2}\oint_L \left|\frac{\partial E_z}{\partial n}\right|^2_{\text{介面}}\,dl$$

---

## 二、TE 模的單位長度平均功率損耗 $\overline{P_{\mathrm{loss}}}^{(\mathrm{TE})}$

[▶ 08:51](https://youtu.be/m8P1bsePoyw?t=531) 對 TE 模而言，$E_z = 0$ 而 $H_z \ne 0$，因此管內總磁場同時包含橫向與縱向兩部分：$\vec{H} = \vec{H}_T + H_z\vec{e}_z$，其中 $\vec{H}_T = \dfrac{i k_z}{k_T^2}\nabla_T H_z$。

### 2.1 橫向項與縱向項的正交性

[▶ 09:22](https://youtu.be/m8P1bsePoyw?t=562) 計算平行於管壁之磁場向量 $\hat{n}\times\vec{H}$：

$$\hat{n}\times\vec{H} = \underbrace{\hat{n}\times\vec{H}_T}_{\text{沿縱向 }\pm\vec{e}_z} + \underbrace{H_z\left(\hat{n}\times\vec{e}_z\right)}_{\text{落於橫向平面 }T}$$

- 因為 $\hat{n}$ 與 $\vec{H}_T$ 皆位於橫向平面 $T$ 內，其外積 $\hat{n}\times\vec{H}_T$ 必沿縱向 $\vec{e}_z$；
- 因為 $\hat{n}\times\vec{e}_z$ 垂直於 $\vec{e}_z$，故 $H_z\left(\hat{n}\times\vec{e}_z\right)$ 必位於橫向平面 $T$ 內；
- 兩項**互相垂直**，故取模平方時兩項交叉項內積恆為零！又因 $\hat{n}\perp\vec{e}_z$，$\left|\hat{n}\times\vec{e}_z\right| = 1$：

$$\left|\hat{n}\times\vec{H}\right|^2 = \left|\hat{n}\times\vec{H}_T\right|^2 + \left|H_z\right|^2 = \frac{k_z^2}{k_T^4}\left|\hat{n}\times\nabla_T H_z\right|^2 + \left|H_z\right|^2$$

### 2.2 TE 模通用損耗公式與當場勘誤

[▶ 12:01](https://youtu.be/m8P1bsePoyw?t=721)–[▶ 17:52](https://youtu.be/m8P1bsePoyw?t=1072) 將上式代入良導體能流公式並沿管壁邊界 $L$ 積分（[▶ 16:17](https://youtu.be/m8P1bsePoyw?t=977) 講者當場發現第二行誤把分母 $k_T^4$ 寫成 $k_T^2$，立即更正）。接著代入 $k_z^2 = \left(\omega^2 - \omega_c^2\right)\varepsilon\mu$ 與 $k_T^4 = \omega_c^4\varepsilon^2\mu^2$，分子分母約去一次方 $\varepsilon\mu$：

$$\frac{k_z^2}{k_T^4} = \frac{\left(\omega^2 - \omega_c^2\right)\varepsilon\mu}{\omega_c^4\varepsilon^2\mu^2} = \frac{\omega^2 - \omega_c^2}{\omega_c^4\varepsilon\mu}$$

由此得 **TE 模單位長度平均功率損耗通用公式**（兩項無法再進一步合併，形式較 TM 模複雜）：

$$\overline{P_{\mathrm{loss}}}^{(\mathrm{TE})} = \frac{1}{2\sigma_c\delta}\oint_L \left[\frac{\omega^2 - \omega_c^2}{\omega_c^4\varepsilon\mu}\left|\hat{n}\times\nabla_T H_z\right|^2 + \left|H_z\right|^2\right]_{\text{介面}}\,dl$$

> 以下**不是逐字稿內容**，是依 TE 模理想導體邊界條件 $\left.\frac{\partial H_z}{\partial n}\right|_L = 0$ 補充的幾何檢驗：在邊界 $L$ 上 $\nabla_T H_z$ 僅剩切向分量，故 $\left|\hat{n}\times\nabla_T H_z\right|^2_{\text{介面}} = \left|\frac{\partial H_z}{\partial l}\right|^2_{\text{介面}}$（沿管壁邊界切線之導數平方）。

---

## 三、公式總覽與純量弧長元 $dl$ 的取法

[▶ 22:43](https://youtu.be/m8P1bsePoyw?t=1363) 講者重新繪圖總結良導體中空波導管之單位長度功率損耗公式，並再次強調環路積分 $\oint_L \left(\cdots\right)\,dl$ 中的 $dl$ 是**無方向性的純量弧長元**：
- **矩形截面**（$x\in\left[0,a\right],\; y\in\left[0,b\right]$）：沿水平邊（上下兩側）$dl$ 對應 $dx$ 的長度；沿鉛直邊（左右兩側）$dl$ 對應 $dy$ 的長度。
- **正圓形截面**（半徑為 $b$，極角為 $\varphi$）：沿圓周積分時，$dl = b\,d\varphi$（$\varphi$ 從 $0$ 積到 $2\pi$）。

---

## 四、例題示範：矩形波導管 TM 模損耗與「結果為零」的陷阱

[▶ 28:01](https://youtu.be/m8P1bsePoyw?t=1681) 以寬 $a$（沿 $x$）、高 $b$（沿 $y$）的**矩形中空波導管**示範 $\mathrm{TM}_{mn}$ 模的 $\overline{P_{\mathrm{loss}}}^{(\mathrm{TM})}$ 計算。代入理想導體管壁的 $\mathrm{TM}_{mn}$ 解（見第 126 集）：

$$E_z\left(x,y\right) = A_3\sin\left(\frac{m\pi}{a}x\right)\sin\left(\frac{n\pi}{b}y\right)$$

### 4.1 四條管壁邊界的法向導數平方

[▶ 31:54](https://youtu.be/m8P1bsePoyw?t=1914)–[▶ 39:07](https://youtu.be/m8P1bsePoyw?t=2347) 逐一檢視四個邊界的外法線 $\hat{n}$、法向導數 $\frac{\partial}{\partial n}$ 與邊界取值（因取模平方，所有負號與 $\cos\left(m\pi\right) = (-1)^m$、$\cos\left(n\pi\right) = (-1)^n$ 皆變為 $+1$）：

| 邊界位置 | 外法線 $\hat{n}$ | $\dfrac{\partial}{\partial n}$ | 邊界取值 | $\left.\left|\dfrac{\partial E_z}{\partial n}\right|^2\right|_{\text{介面}}$ |
| :--- | :---: | :---: | :---: | :--- |
| 左側（$x = 0$） | $-\vec{e}_x$ | $-\dfrac{\partial}{\partial x}$ | $\cos\left(0\right) = 1$ | $\left|A_3\right|^2\left(\dfrac{m\pi}{a}\right)^2\sin^2\left(\dfrac{n\pi}{b}y\right)$ |
| 下側（$y = 0$） | $-\vec{e}_y$ | $-\dfrac{\partial}{\partial y}$ | $\cos\left(0\right) = 1$ | $\left|A_3\right|^2\left(\dfrac{n\pi}{b}\right)^2\sin^2\left(\dfrac{m\pi}{a}x\right)$ |
| 右側（$x = a$） | $+\vec{e}_x$ | $+\dfrac{\partial}{\partial x}$ | $\cos^2\left(m\pi\right) = 1$ | $\left|A_3\right|^2\left(\dfrac{m\pi}{a}\right)^2\sin^2\left(\dfrac{n\pi}{b}y\right)$ |
| 上側（$y = b$） | $+\vec{e}_y$ | $+\dfrac{\partial}{\partial y}$ | $\cos^2\left(n\pi\right) = 1$ | $\left|A_3\right|^2\left(\dfrac{n\pi}{b}\right)^2\sin^2\left(\dfrac{m\pi}{a}x\right)$ |

### 4.2 課堂刻意埋下的錯誤示範與思考題

[▶ 39:07](https://youtu.be/m8P1bsePoyw?t=2347)–[▶ 43:20](https://youtu.be/m8P1bsePoyw?t=2600) 講者故意沿著逆時針方向繞矩形一圈，將四段積分上下限寫成：
- 左側：$\int_b^0 \sin^2\left(\frac{n\pi}{b}y\right)\,dy$；
- 下側：$\int_0^a \sin^2\left(\frac{m\pi}{a}x\right)\,dx$；
- 右側：$\int_0^b \sin^2\left(\frac{n\pi}{b}y\right)\,dy$；
- 上側：$\int_a^0 \sin^2\left(\frac{m\pi}{a}x\right)\,dx$。

結果左側與右側剛好異號對銷、下側與上側亦異號對銷，總和竟得出 **$\overline{P_{\mathrm{loss}}}^{(\mathrm{TM})} = 0$**！講者當場指出這必為錯誤（良導體管壁本應產生正的能量損耗，零損耗是理想導體才有的結果），並將**「究竟錯在哪裡？」**以及**矩形 TE 模、圓形 TM／TE 模的損耗計算**留作本週課後思考與練習。

> 以下**不是逐字稿內容**，是依純量弧長積分定義推論的解答提示（亦呼應講者於 [▶ 07:50](https://youtu.be/m8P1bsePoyw?t=470) 與 [▶ 26:22](https://youtu.be/m8P1bsePoyw?t=1582) 的兩度提醒）：
>
> 錯誤出在將**恆正的純量弧長元 $dl > 0$** 在遞減路段誤寫成了帶負號的座標微分 $dy$ 或 $dx$！
> - 左側從 $y = b$ 走到 $y = 0$ 時 $dy < 0$，因此 $dl = \left|dy\right| = -dy$，積分實為 $\int_b^0 \left(\cdots\right)\left(-dy\right) = \int_0^b \left(\cdots\right)\,dy > 0$；
> - 上側從 $x = a$ 走到 $x = 0$ 時 $dx < 0$，因此 $dl = \left|dx\right| = -dx$，積分實為 $\int_a^0 \left(\cdots\right)\left(-dx\right) = \int_0^a \left(\cdots\right)\,dx > 0$。
>
> 更正後左右兩邊相加（各得 $\frac{b}{2}$，合為 $b$）、上下兩邊相加（各得 $\frac{a}{2}$，合為 $a$），總環路積分為嚴格正值：
> $$\oint_L \left|\frac{\partial E_z}{\partial n}\right|^2_{\text{介面}}\,dl = \left|A_3\right|^2\pi^2\left(\frac{m^2 b}{a^2} + \frac{n^2 a}{b^2}\right) > 0$$
> 代回公式即得矩形良導體波導管 $\mathrm{TM}_{mn}$ 模之單位長度平均功率損耗：
> $$\overline{P_{\mathrm{loss}}}^{(\mathrm{TM})} = \frac{\left|A_3\right|^2\pi^2}{2\sigma_c\delta}\frac{\omega^2}{\omega_c^4\mu^2}\left(\frac{m^2 b}{a^2} + \frac{n^2 a}{b^2}\right)$$

---

## 五、本集重點總整理

| 模式 | 界面處 $\left|\hat{n}\times\vec{H}\right|^2_{\text{介面}}$ | 單位長度平均功率損耗 $\overline{P_{\mathrm{loss}}}$（$\dfrac{\omega\mu_2}{4\alpha} \approx \dfrac{1}{2\sigma_c\delta}$） |
| :--- | :--- | :--- |
| **TM 模**（$H_z = 0$） | $\dfrac{\omega^2\varepsilon^2}{k_T^4}\left|\dfrac{\partial E_z}{\partial n}\right|^2_{\text{介面}}$ | $\dfrac{1}{2\sigma_c\delta}\dfrac{\omega^2}{\omega_c^4\mu^2}\displaystyle\oint_L \left|\dfrac{\partial E_z}{\partial n}\right|^2_{\text{介面}}\,dl$ |
| **TE 模**（$E_z = 0$） | $\dfrac{k_z^2}{k_T^4}\left|\hat{n}\times\nabla_T H_z\right|^2_{\text{介面}} + \left|H_z\right|^2_{\text{介面}}$ | $\dfrac{1}{2\sigma_c\delta}\displaystyle\oint_L \left[\dfrac{\omega^2 - \omega_c^2}{\omega_c^4\varepsilon\mu}\left|\hat{n}\times\nabla_T H_z\right|^2 + \left|H_z\right|^2\right]_{\text{介面}}\,dl$ |

- **注意事項 1**：公式中分母的 $\varepsilon, \mu$ 為**波導管內部填充介質**之常數，而 $\sigma_c, \delta$（或 $\mu_2, \alpha$）為**管壁良導體**之常數，切勿混淆。
- **注意事項 2**：$dl > 0$ 為無方向性的純量弧長元，分段計算時不可將座標遞減路段誤寫為負值定積分。

---

## 六、待確認事項

無（本集涵蓋對第 132 集尾段 TM 模漏寫平方之更正，將於第 132 集完稿驗收時一併檢核是否需補記跨集勘誤提示；待第 132 與 134 集完稿後將補齊前後集導覽列連結）。

---

← 上一集：[132（波導管內的能量損耗）](132-energy-loss-in-waveguides.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[134（關於 TEM 型的行波）](134-tem-waves.md) →
