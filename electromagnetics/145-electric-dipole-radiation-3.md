---
course: 電磁學（三）
episode: 145
lecture: 15-3 電偶極輻射（再續）
date: 2022-01-08
video: https://www.youtube.com/watch?v=gWTkUNXndRU
notes: 145-electric-dipole-radiation-3.md
---

← 上一集：[144（電偶極輻射（續））](144-electric-dipole-radiation-2.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集（待補） →

# 第 145 集：15-3 電偶極輻射（再續）

- **影片**：[中興大學物理系 電磁學(三)15-3電偶極輻射(再續)](https://www.youtube.com/watch?v=gWTkUNXndRU)（片長 `51:44`，上傳日期 `2022-01-08`）
- **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
- **對應教材**：Griffiths, *Introduction to Electrodynamics*, 4th Ed., §11.1.2（pp. 470–472，電偶極輻射電場 $\vec{E}_{\mathrm{rad}}$、輻射磁場 $\vec{B}_{\mathrm{rad}}$ 與坡印亭向量 $\vec{S}_{\mathrm{rad}}$，Eqs. 11.18–11.21）
- **主要內容**：更正第 144 集尾段計算 $\nabla\phi$ 漏寫梯度符號的小筆誤，合併 $-\nabla\phi_{\mathrm{rad}}$ 與 $-\partial_t\vec{A}_{\mathrm{rad}}$（徑向分量相消！）導出電偶極之**輻射電場** $\vec{E}_{\mathrm{rad}}$，並推廣至電偶極方向與位置皆任意的座標無關一般式；以球座標旋度計算**輻射磁場** $\vec{B}_{\mathrm{rad}} = \frac{1}{c}\left(\vec{e}_{\mathscr{R}}\times\vec{E}_{\mathrm{rad}}\right)$ 與徑向**輻射坡印亭向量** $\vec{S}_{\mathrm{rad}} = \frac{1}{\mu_0 c}\left|\vec{E}_{\mathrm{rad}}\right|^2\vec{e}_{\mathscr{R}}$；最後從球面積分徹底闡明為何唯有 $1/\mathscr{R}$ 場貢獻能流至無窮遠的輻射功率，而 $1/\mathscr{R}^2$ 場僅產生「跑不遠的非輻射能量流」。

> [!NOTE]
> **⚠️ 逐字稿缺字／板書靜默說明**：本集有三段抄寫球座標旋度公式與整理黑板總結期間出現 Whisper 靜默幻覺（`13:55–15:55`、`19:21–19:51`、`34:10–39:10` 之「中文字幕提供」「請不吝點讚訂閱」「明鏡需要您的支持」「謝謝觀看」等）。各段核心結果與三處課堂即席自糾／學生指正（`00:00` 補第 144 集梯度符號、`22:47` 自糾 $\vec{B}_{\mathrm{rad}}$ 漏掉連鎖律因子 $\omega/c$、`39:40–41:57` 學生指正一般式前方多寫一個重複的 $p_0$）均經口述確認，與 Griffiths Eqs. 11.18–11.21 完全一致。

---

## 一、輻射電場 $\vec{E}_{\mathrm{rad}}$ 與座標無關一般式

### 1.1 前集勘誤與合併 $-\nabla\phi_{\mathrm{rad}} - \partial_t\vec{A}_{\mathrm{rad}}$

[▶ 00:00](https://youtu.be/gWTkUNXndRU?t=0) 先更正上一集（第 144 集）尾段：計算純量勢梯度時黑板左側漏寫了梯度符號 $\nabla$，補齊為 $\nabla\phi_{\mathrm{rad}}$（其中下標 $\mathrm{rad}$ 表輻射區近似，已隨手捨去所有 $1/r^2$ 項）。

[▶ 01:00](https://youtu.be/gWTkUNXndRU?t=60) 將 $\vec{A}_{\mathrm{rad}} = -\dfrac{\mu_0 p_0\omega}{4\pi r}\sin\left[\omega\left(t - \dfrac{r}{c}\right)\right]\vec{e}_z$ 對時間偏微，並把單位向量 $\vec{e}_z = \cos\theta\,\vec{e}_r - \sin\theta\,\vec{e}_\theta$ 轉入球座標系：

> 以下**不是逐字稿內容**，是依第 144 集推遲勢與講者於 [▶ 01:00](https://youtu.be/gWTkUNXndRU?t=60)–[▶ 04:25](https://youtu.be/gWTkUNXndRU?t=265) 逐項核對正負號與徑向對銷過程還原的板書式：

$$\nabla\phi_{\mathrm{rad}} = +\frac{\mu_0 p_0\omega^2}{4\pi r}\cos\theta\,\cos\left[\omega\left(t - \frac{r}{c}\right)\right]\vec{e}_r$$

$$\frac{\partial\vec{A}_{\mathrm{rad}}}{\partial t} = -\frac{\mu_0 p_0\omega^2}{4\pi r}\cos\left[\omega\left(t - \frac{r}{c}\right)\right]\left(\cos\theta\,\vec{e}_r - \sin\theta\,\vec{e}_\theta\right)$$

[▶ 03:54](https://youtu.be/gWTkUNXndRU?t=234) 兩者相加後取總負號 $\vec{E}_{\mathrm{rad}} = -\nabla\phi_{\mathrm{rad}} - \dfrac{\partial\vec{A}_{\mathrm{rad}}}{\partial t}$：**$\vec{e}_r$ 分量剛好正負相消為零**！僅餘沿 $-\vec{e}_\theta$ 方向的純橫向輻射電場（Griffiths Eq. 11.18）：

$$\vec{E}_{\mathrm{rad}}\left(\vec{r},t\right) = -\frac{\mu_0 p_0\omega^2}{4\pi r}\sin\theta\,\cos\left[\omega\left(t - \frac{r}{c}\right)\right]\vec{e}_\theta$$

### 1.2 推廣至任意方向與任意中心位置的座標無關一般式

[▶ 05:26](https://youtu.be/gWTkUNXndRU?t=326) 上式預設了電偶極中心位於原點且方向沿 $+z$ 軸。設一般振盪電偶極為 $\vec{p}\left(t\right) = \vec{p}_0\cos\left(\omega t\right)$（$\vec{p}_0$ 指向任意方向），中心位於任意位置 $\vec{r}_0$，場點相對位置向量記為 $\vec{\mathscr{R}} = \vec{r} - \vec{r}_0$、距離 $\mathscr{R} = \left|\vec{\mathscr{R}}\right|$、單位方向向量 $\vec{e}_{\mathscr{R}} = \vec{\mathscr{R}}/\mathscr{R}$。

1. **任意方向**：[▶ 06:27](https://youtu.be/gWTkUNXndRU?t=387) 在特殊座標系中檢查雙重外積：$\vec{p}_0\times\vec{e}_r = p_0\sin\theta\,\vec{e}_\varphi$，再與 $\vec{e}_r$ 外積得 $\left(\vec{p}_0\times\vec{e}_r\right)\times\vec{e}_r = p_0\sin\theta\,\vec{e}_\theta$（恰好給出大小 $p_0\sin\theta$ 與方向 $+\vec{e}_\theta$）。
2. **任意位置（空間平移不變性）**：[▶ 08:03](https://youtu.be/gWTkUNXndRU?t=483) 將 $r \to \mathscr{R}$、$\vec{e}_r \to \vec{e}_{\mathscr{R}}$。

由此得**電偶極輻射電場之最一般座標無關公式**（[▶ 39:40](https://youtu.be/gWTkUNXndRU?t=2380)–[▶ 41:57](https://youtu.be/gWTkUNXndRU?t=2517) 學生提醒前面板書把 $p_0$ 吸收進 $\vec{p}_0$ 後係數不可再多寫一個 $p_0$，已更正）：

$$\vec{E}_{\mathrm{rad}}\left(\vec{r},t\right) = -\frac{\mu_0\omega^2}{4\pi\mathscr{R}}\cos\left[\omega\left(t - \frac{\mathscr{R}}{c}\right)\right]\left(\vec{p}_0\times\vec{e}_{\mathscr{R}}\right)\times\vec{e}_{\mathscr{R}}$$

### 1.3 輻射電場的方向與角分布

[▶ 10:07](https://youtu.be/gWTkUNXndRU?t=607) 依 $\sin\theta$ 分布繪出立體場強圖（具繞 $\vec{p}_0$ 軸旋轉對稱性）：
- 沿電偶極軸線正、負方向（$\theta = 0$ 與 $\theta = \pi$）：**輻射電場強度為零**；
- 在通過電偶極中心並與 $\vec{p}_0$ 垂直的**赤道面**（$\theta = \dfrac{\pi}{2}$）各方向上：**輻射電場強度最大**（方向垂直於赤道面、指向 $-\vec{e}_\theta$）。

---

## 二、輻射磁場 $\vec{B}_{\mathrm{rad}}$ 與 $\vec{B}_{\mathrm{rad}} = \frac{1}{c}\left(\vec{e}_{\mathscr{R}}\times\vec{E}_{\mathrm{rad}}\right)$

[▶ 12:45](https://youtu.be/gWTkUNXndRU?t=765) 以三維球座標旋度計算 $\vec{B}_{\mathrm{rad}} = \nabla\times\vec{A}_{\mathrm{rad}}$：
- 因 $A_\varphi \equiv 0$ 且系統具軸對稱（$\partial/\partial\varphi = 0$），球座標旋度的 6 項中有 4 項直接為零，僅剩 $\vec{e}_\varphi$ 分量的 2 項：
  $$\nabla\times\vec{A}_{\mathrm{rad}} = \frac{1}{r}\left[\frac{\partial}{\partial r}\left(r A_\theta\right) - \frac{\partial A_r}{\partial\theta}\right]\vec{e}_\varphi$$
- 代入 $A_r = -\dfrac{\mu_0 p_0\omega}{4\pi r}\cos\theta\sin\left[\omega\left(t - \frac{r}{c}\right)\right]$ 與 $A_\theta = +\dfrac{\mu_0 p_0\omega}{4\pi r}\sin\theta\sin\left[\omega\left(t - \frac{r}{c}\right)\right]$：
  - $-\dfrac{1}{r}\dfrac{\partial A_r}{\partial\theta} \propto \dfrac{1}{r^2}$，不貢獻於輻射場，直接捨去；
  - $\dfrac{1}{r}\dfrac{\partial}{\partial r}\left(r A_\theta\right)$ 對推遲相位作連鎖律偏微，帶出 $-\dfrac{\omega}{c}$（[▶ 22:47](https://youtu.be/gWTkUNXndRU?t=1367) 講者搶在學生發現前自我更正補上遺漏的 $\omega/c$ 因子），得**電偶極輻射磁場**（Griffiths Eq. 11.19）：

$$\vec{B}_{\mathrm{rad}}\left(\vec{r},t\right) = -\frac{\mu_0 p_0\omega^2}{4\pi c r}\sin\theta\,\cos\left[\omega\left(t - \frac{r}{c}\right)\right]\vec{e}_\varphi$$

[▶ 25:51](https://youtu.be/gWTkUNXndRU?t=1551) 比對 $\vec{E}_{\mathrm{rad}}$ 與 $\vec{B}_{\mathrm{rad}}$ 的大小與方向（$\vec{e}_r\times\left(-\vec{e}_\theta\right) = -\vec{e}_\varphi$），即得遠區輻射場的**局部橫波結構關係**（與座標無關一般式）：

$$\vec{B}_{\mathrm{rad}}\left(\vec{r},t\right) = \frac{1}{c}\left(\vec{e}_{\mathscr{R}}\times\vec{E}_{\mathrm{rad}}\left(\vec{r},t\right)\right)$$

---

## 三、輻射坡印亭向量 $\vec{S}_{\mathrm{rad}}$ 與為何唯有 $1/\mathscr{R}$ 場貢獻輻射

### 3.1 輻射坡印亭向量 $\vec{S}_{\mathrm{rad}}$

[▶ 29:29](https://youtu.be/gWTkUNXndRU?t=1769)–[▶ 33:11](https://youtu.be/gWTkUNXndRU?t=1991) 輻射電場沿 $-\vec{e}_\theta$、輻射磁場沿 $-\vec{e}_\varphi$，皆垂直於徑向 $\vec{e}_{\mathscr{R}}$；代入坡印亭向量並利用向量三重積與 $\vec{e}_{\mathscr{R}}\cdot\vec{E}_{\mathrm{rad}} = 0$：

$$\vec{S}_{\mathrm{rad}} = \frac{1}{\mu_0}\left(\vec{E}_{\mathrm{rad}}\times\vec{B}_{\mathrm{rad}}\right) = \frac{1}{\mu_0 c}\vec{E}_{\mathrm{rad}}\times\left(\vec{e}_{\mathscr{R}}\times\vec{E}_{\mathrm{rad}}\right) = \frac{1}{\mu_0 c}\left|\vec{E}_{\mathrm{rad}}\right|^2\vec{e}_{\mathscr{R}}$$

> 以下**不是逐字稿內容**，是依上述 $\vec{E}_{\mathrm{rad}}$ 代入 $\frac{1}{\mu_0 c}\left|\vec{E}_{\mathrm{rad}}\right|^2\vec{e}_r$ 補寫之顯式展開（Griffiths Eq. 11.21）：
> $$\vec{S}_{\mathrm{rad}}\left(\vec{r},t\right) = \frac{\mu_0 p_0^2\omega^4}{16\pi^2 c}\frac{\sin^2\theta}{r^2}\cos^2\left[\omega\left(t - \frac{r}{c}\right)\right]\vec{e}_r$$

- **方向**：純粹沿徑向向外（$+\vec{e}_{\mathscr{R}}$），表示能量向四面八方輻射出去；
- **方向性（輻射圖樣）**：沿電偶極軸線（$\theta = 0, \pi$）為零，在赤道面（$\theta = \pi/2$）最強。

### 3.2 球面積分與「能流至無窮遠」的輻射判準

[▶ 42:57](https://youtu.be/gWTkUNXndRU?t=2577)–[▶ 51:18](https://youtu.be/gWTkUNXndRU?t=3078) 取以電偶極中心為球心、半徑為 $\mathscr{R}$ 的封閉球面（面積元 $d\vec{a} = \mathscr{R}^2\sin\theta\,d\theta\,d\varphi\,\vec{e}_{\mathscr{R}}$），計算穿出球面的輻射功率 $P_{\mathrm{rad}}\left(\mathscr{R}\right) = \oint \vec{S}_{\mathrm{rad}}\cdot d\vec{a}$：
- 因為 $\left|\vec{E}_{\mathrm{rad}}\right| \propto \dfrac{1}{\mathscr{R}}$，所以 $\left|\vec{S}_{\mathrm{rad}}\right| \propto \dfrac{1}{\mathscr{R}^2}$，與球面積分中的 $\mathscr{R}^2$ **恰好約分消去**！故 $P_{\mathrm{rad}}$ **與距離 $\mathscr{R}$ 無關**——此部分能量可一路傳播至無窮遠處，這才是真正的**電磁輻射**！
- **為何推導全程可安心丟棄 $1/\mathscr{R}^2$ 場？** 若保留完整的 $\vec{E}, \vec{B}$（同時含 $1/\mathscr{R}$ 與 $1/\mathscr{R}^2$ 項），其外積 $\vec{S}$ 將出現三類項：
  - $O\left(1/\mathscr{R}^2\right)$ 項：球面積分後為常數 $O\left(\mathscr{R}^0\right)$ $\implies$ **輻射能量流**（流向無窮遠）；
  - $O\left(1/\mathscr{R}^3\right)$ 與 $O\left(1/\mathscr{R}^4\right)$ 項：球面積分後分別按 $1/\mathscr{R}$ 與 $1/\mathscr{R}^2$ 衰減，當 $\mathscr{R} \to \infty$ 時趨近於零 $\implies$ 雖為真實存在之能量流，但屬於**「跑不遠的非輻射能量流」**，不貢獻於遠區輻射功率。

---

## 四、本集重點總整理

| 物理量 | 特殊座標式（$\vec{p}_0 = p_0\vec{e}_z$ 於原點） | 座標無關一般式（任意 $\vec{p}_0$ 於 $\vec{r}_0$） |
| :--- | :--- | :--- |
| 輻射電場 $\vec{E}_{\mathrm{rad}}$ | $-\dfrac{\mu_0 p_0\omega^2}{4\pi r}\sin\theta\cos\left[\omega\left(t-\dfrac{r}{c}\right)\right]\vec{e}_\theta$ | $-\dfrac{\mu_0\omega^2}{4\pi\mathscr{R}}\cos\left[\omega\left(t-\dfrac{\mathscr{R}}{c}\right)\right]\left(\vec{p}_0\times\vec{e}_{\mathscr{R}}\right)\times\vec{e}_{\mathscr{R}}$ |
| 輻射磁場 $\vec{B}_{\mathrm{rad}}$ | $-\dfrac{\mu_0 p_0\omega^2}{4\pi c r}\sin\theta\cos\left[\omega\left(t-\dfrac{r}{c}\right)\right]\vec{e}_\varphi$ | $\dfrac{1}{c}\left(\vec{e}_{\mathscr{R}}\times\vec{E}_{\mathrm{rad}}\right)$ |
| 輻射坡印亭向量 $\vec{S}_{\mathrm{rad}}$ | $\dfrac{\mu_0 p_0^2\omega^4}{16\pi^2 c}\dfrac{\sin^2\theta}{r^2}\cos^2\left[\omega\left(t-\dfrac{r}{c}\right)\right]\vec{e}_r$ | $\dfrac{1}{\mu_0 c}\left|\vec{E}_{\mathrm{rad}}\right|^2\vec{e}_{\mathscr{R}}$ |
| 輻射能量流判準 | $\vec{E}, \vec{B} \propto 1/\mathscr{R} \implies \vec{S} \propto 1/\mathscr{R}^2 \implies P_{\mathrm{rad}} \propto \mathscr{R}^0$（流向無窮遠） | $1/\mathscr{R}^2$ 場僅產生 $1/\mathscr{R}^3, 1/\mathscr{R}^4$ 之非輻射近區能流 |

---

## 五、待確認事項

無（本集開場對第 144 集尾段漏寫梯度符號之更正將於驗收第 144 集時一併核對；待第 144 與 146 集完稿後將補齊前後集導覽列連結）。

---

← 上一集：[144（電偶極輻射（續））](144-electric-dipole-radiation-2.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集（待補） →
