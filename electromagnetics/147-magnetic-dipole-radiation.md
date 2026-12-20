---
course: 電磁學（三）
episode: 147
lecture: 16-2 磁偶極輻射
date: 2022-01-08
video: https://www.youtube.com/watch?v=JVk_6yCtvSw
notes: 147-magnetic-dipole-radiation.md
---

← 上一集（待補） ｜ [總目錄](PROGRESS.md) ｜ 下一集（待補） →

# 第 147 集：16-2 磁偶極輻射

- **影片**：[中興大學物理系 電磁學(三)16-2磁偶極輻射](https://www.youtube.com/watch?v=JVk_6yCtvSw)（片長 `57:30`，上傳日期 `2022-01-08`）
- **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
- **對應教材**：Griffiths, *Introduction to Electrodynamics*, 4th Ed., §11.1.3（pp. 472–475，振盪磁偶極之推遲向量勢 $\vec{A}_{\mathrm{rad}}$、輻射電場 $\vec{E}_{\mathrm{rad}}$ 與輻射磁場 $\vec{B}_{\mathrm{rad}}$，Eqs. 11.27–11.39）
- **主要內容**：設定平躺於 $xy$ 平面、半徑 $a$ 之電中性圓形迴路線圈通以振盪電流 $I\left(t\right) = I_0\cos\left(\omega t\right)$（磁偶極矩 $m_0 = I_0\pi a^2$，因處處電中性故 $\phi \equiv 0$）；將球座標變單位向量 $\vec{e}_{\varphi'}$ 轉成常向量 $-\sin\varphi'\,\vec{e}_x + \cos\varphi'\,\vec{e}_y$ 以便積分，於遠區 $a \ll c/\omega \ll r$ 展開推遲相位並完成繞圈積分得 $\vec{A}_{\mathrm{rad}}$；隨即求得磁偶極輻射電場 $\vec{E}_{\mathrm{rad}}$（沿 $+\vec{e}_\varphi$）與輻射磁場 $\vec{B}_{\mathrm{rad}}$（沿 $-\vec{e}_\theta$，恰與電偶極電、磁場方向對調！），並導出座標無關一般式及 $\vec{E}_{\mathrm{rad}} = -c\left(\vec{e}_{\mathscr{R}}\times\vec{B}_{\mathrm{rad}}\right)$。

> [!NOTE]
> **⚠️ 逐字稿缺字／板書靜默說明**：本集有多段書寫繁複三角展開與環路積分期間出現 Whisper 靜默幻覺（如 `24:56`、`31:07–33:36`、`44:01–45:01`、`47:54–48:24`、`54:39` 之「中文字幕提供」「請不吝點讚訂閱」「謝謝觀看」「炒飯」等）。講者於各段均逐項覆核關鍵步驟，並包含三處課堂即席量綱／記號自糾（`13:15` 量綱分析抓出 $\vec{J}$ 漏除 $a$、`19:11` 補齊源點角度 $\varphi'$ 一撇、`27:30` 量綱分析補齊 $\omega$ 因子），所有最終公式與 Griffiths Eqs. 11.36–11.39 完全一致。

---

## 一、振盪磁偶極設定與精確推遲向量勢 $\vec{A}$

### 1.1 電中性圓形迴路線圈與 $\phi \equiv 0$

[▶ 00:00](https://youtu.be/JVk_6yCtvSw?t=0) 考慮一個平躺於 $xy$ 平面、圓心位於原點、半徑極小為 $a$ 的正圓形迴路線圈（軸線沿 $+z$），通有單頻餘弦振盪電流（可由交流電源驅動，或由外加時變磁場經法拉第定律感應產生）：

$$I\left(t\right) = I_0\cos\left(\omega t\right)$$

對應的振盪磁偶極矩為 $\vec{m}\left(t\right) = m_0\cos\left(\omega t\right)\vec{e}_z$，其中強度 $m_0 = I_0\pi a^2$。三個特徵長度同樣滿足遠區／輻射區條件：$a \ll \dfrac{c}{\omega} \ll r$。

[▶ 04:39](https://youtu.be/JVk_6yCtvSw?t=279) **與電偶極的一大簡化差異**：整個迴路線圈時時刻刻處處保持**電中性**（$\rho\left(\vec{r},t\right) \equiv 0$），因此在羅倫茲規範下純量勢恆為零：

$$\phi\left(\vec{r},t\right) \equiv 0 \implies \vec{E} = -\frac{\partial\vec{A}}{\partial t}$$

只需專心計算推遲向量勢 $\vec{A}\left(\vec{r},t\right)$！

### 1.2 球座標電流密度 $\vec{J}$ 與改寫為常向量積分

[▶ 06:14](https://youtu.be/JVk_6yCtvSw?t=374)–[▶ 14:17](https://youtu.be/JVk_6yCtvSw?t=857) 在球座標系中表示集中於圓環 $r' = a,\; \theta' = \frac{\pi}{2}$（即 $\cos\theta' = 0$）之體電流密度（`13:15` 講者以量綱分析即時修正：$\left[\vec{J}\right] = \text{A}/\text{m}^2$，而 $\left[\delta\left(r'-a\right)\right] = \text{m}^{-1}$、$\left[\delta\left(\cos\theta'\right)\right] = 1$，故須除以 $a$）：

$$\vec{J}\left(\vec{r}',t\right) = I_0\cos\left(\omega t\right)\frac{\delta\left(r' - a\right)\delta\left(\cos\theta'\right)}{a}\,\vec{e}_{\varphi'}$$

[▶ 08:02](https://youtu.be/JVk_6yCtvSw?t=482) **積分陷阱提醒**：$\vec{e}_{\varphi'}$ 在繞圓環積分過程中方向不斷改變，**不是常向量**，絕不能直接提到積分號外！必須展開為直角座標常單位向量的線性組合：

$$\vec{e}_{\varphi'} = -\sin\varphi'\,\vec{e}_x + \cos\varphi'\,\vec{e}_y$$

[▶ 10:39](https://youtu.be/JVk_6yCtvSw?t=639)–[▶ 17:07](https://youtu.be/JVk_6yCtvSw?t=1027) 代入推遲向量勢公式與球座標體積元 $d^3r' = r'^2 dr'\,d\left(\cos\theta'\right)d\varphi'$（取負號方向與積分順序得正面積元），兩個 $\delta$ 函數立刻完成 $r'$ 與 $\cos\theta'$ 積分（使 $r' = a,\; \sin\theta' = 1$，化為沿圓環的線積分 $a\,d\varphi'$）：

$$\vec{A}\left(\vec{r},t\right) = \frac{\mu_0 I_0 a}{4\pi}\int_0^{2\pi}\frac{\cos\left[\omega\left(t - \dfrac{\left|\vec{r} - \vec{r}'\right|}{c}\right)\right]}{\left|\vec{r} - \vec{r}'\right|}\left(-\sin\varphi'\,\vec{e}_x + \cos\varphi'\,\vec{e}_y\right)\,d\varphi'$$

其中源點位置向量為 $\vec{r}' = a\left(\cos\varphi'\,\vec{e}_x + \sin\varphi'\,\vec{e}_y\right)$（`19:11` 講者提醒務必保留源點角 $\varphi'$ 的一撇，以免與場點方位角 $\varphi$ 混淆）。

---

## 二、遠區近似展開與輻射向量勢 $\vec{A}_{\mathrm{rad}}$

[▶ 17:39](https://youtu.be/JVk_6yCtvSw?t=1059) 展開 $\left|\vec{r} - \vec{r}'\right| = \sqrt{r^2 + a^2 - 2\vec{r}\cdot\vec{r}'}$。先算場點 $\vec{r} = r\left(\sin\theta\cos\varphi\,\vec{e}_x + \sin\theta\sin\varphi\,\vec{e}_y + \cos\theta\,\vec{e}_z\right)$ 與源點 $\vec{r}'$ 的內積：

$$\vec{r}\cdot\vec{r}' = r a\sin\theta\left(\cos\varphi\cos\varphi' + \sin\varphi\sin\varphi'\right) = r a\sin\theta\cos\left(\varphi - \varphi'\right)$$

1. **分母展開**（[▶ 20:45](https://youtu.be/JVk_6yCtvSw?t=1245)，並於 [▶ 37:17](https://youtu.be/JVk_6yCtvSw?t=2237) 捨去 $1/r^2$ 項）：
   $$\frac{1}{\left|\vec{r} - \vec{r}'\right|} = \frac{1}{r}\left[1 + \frac{a}{r}\sin\theta\cos\left(\varphi - \varphi'\right) + \cdots\right] \approx \frac{1}{r}$$
2. **分子推遲餘弦展開**（[▶ 25:26](https://youtu.be/JVk_6yCtvSw?t=1526)–[▶ 30:09](https://youtu.be/JVk_6yCtvSw?t=1809)）：
   由 $\left|\vec{r} - \vec{r}'\right| \approx r - a\sin\theta\cos\left(\varphi - \varphi'\right)$ 得推遲相位 $\omega\left(t - \frac{r}{c}\right) + \frac{a\omega}{c}\sin\theta\cos\left(\varphi - \varphi'\right)$。以和角公式展開並利用小參數 $\frac{a\omega}{c} \ll 1$（$\cos y \approx 1,\; \sin y \approx y$，記 $u = \omega\left(t - \frac{r}{c}\right)$）：
   $$\cos\left[\omega\left(t - \frac{\left|\vec{r} - \vec{r}'\right|}{c}\right)\right] \approx \cos u - \frac{a\omega}{c}\sin\theta\cos\left(\varphi - \varphi'\right)\sin u$$
3. **繞圓環對 $\varphi'$ 積分**（[▶ 38:40](https://youtu.be/JVk_6yCtvSw?t=2320)–[▶ 46:35](https://youtu.be/JVk_6yCtvSw?t=2795)）：
   - 第一項 $\cos u$ 與 $\varphi'$ 無關，乘以 $\left(-\sin\varphi'\,\vec{e}_x + \cos\varphi'\,\vec{e}_y\right)$ 繞 $0\to 2\pi$ 積分**恆為零**；
   - 第二項展開 $\cos\left(\varphi - \varphi'\right) = \cos\varphi\cos\varphi' + \sin\varphi\sin\varphi'$，利用正交性 $\int_0^{2\pi}\sin\varphi'\cos\varphi'\,d\varphi' = 0$ 與 $\int_0^{2\pi}\sin^2\varphi'\,d\varphi' = \int_0^{2\pi}\cos^2\varphi'\,d\varphi' = \pi$：
     $$\int_0^{2\pi}\left(-\sin\varphi'\,\vec{e}_x + \cos\varphi'\,\vec{e}_y\right)\cos\left(\varphi - \varphi'\right)\,d\varphi' = \pi\left(-\sin\varphi\,\vec{e}_x + \cos\varphi\,\vec{e}_y\right) = \pi\vec{e}_\varphi$$
   - 合併 $m_0 = I_0\pi a^2$，即得**磁偶極輻射向量勢**（Griffiths Eq. 11.36）：

$$\vec{A}_{\mathrm{rad}}\left(\vec{r},t\right) = -\frac{\mu_0 m_0\omega}{4\pi c r}\sin\theta\,\sin\left[\omega\left(t - \frac{r}{c}\right)\right]\vec{e}_\varphi$$

---

## 三、磁偶極輻射電場 $\vec{E}_{\mathrm{rad}}$、輻射磁場 $\vec{B}_{\mathrm{rad}}$ 與一般式

### 3.1 特殊座標系下的 $\vec{E}_{\mathrm{rad}}$ 與 $\vec{B}_{\mathrm{rad}}$

[▶ 48:54](https://youtu.be/JVk_6yCtvSw?t=2934) 因 $\phi \equiv 0$，輻射電場僅由 $-\dfrac{\partial\vec{A}_{\mathrm{rad}}}{\partial t}$ 給出（Griffiths Eq. 11.38）：

$$\vec{E}_{\mathrm{rad}}\left(\vec{r},t\right) = -\frac{\partial\vec{A}_{\mathrm{rad}}}{\partial t} = +\frac{\mu_0 m_0\omega^2}{4\pi c r}\sin\theta\,\cos\left[\omega\left(t - \frac{r}{c}\right)\right]\vec{e}_\varphi$$

[▶ 50:21](https://youtu.be/JVk_6yCtvSw?t=3021)–[▶ 53:30](https://youtu.be/JVk_6yCtvSw?t=3210) 輻射磁場由球座標旋度 $\vec{B}_{\mathrm{rad}} = \nabla\times\vec{A}_{\mathrm{rad}}$ 計算：$\vec{A}_{\mathrm{rad}}$ 僅有 $\varphi$ 分量且與 $\varphi$ 無關，$\vec{e}_r$ 分量為 $O\left(1/r^2\right)$ 捨去，僅存 $\vec{e}_\theta$ 分量 $-\dfrac{1}{r}\dfrac{\partial}{\partial r}\left(r A_\varphi\right)$（對推遲相位偏微帶出 $-\omega/c$，對應 Griffiths Eq. 11.39）：

$$\vec{B}_{\mathrm{rad}}\left(\vec{r},t\right) = -\frac{1}{r}\frac{\partial}{\partial r}\left(r A_{\mathrm{rad},\varphi}\right)\vec{e}_\theta = -\frac{\mu_0 m_0\omega^2}{4\pi c^2 r}\sin\theta\,\cos\left[\omega\left(t - \frac{r}{c}\right)\right]\vec{e}_\theta$$

- **對偶比較**：與電偶極輻射相比，磁偶極輻射的電場與磁場方向**恰好對調**（電偶極：$\vec{E}_{\mathrm{rad}} \parallel -\vec{e}_\theta,\; \vec{B}_{\mathrm{rad}} \parallel -\vec{e}_\varphi$；磁偶極：$\vec{E}_{\mathrm{rad}} \parallel +\vec{e}_\varphi,\; \vec{B}_{\mathrm{rad}} \parallel -\vec{e}_\theta$），但兩者依然嚴格滿足相同的遠區橫波關係 $\vec{B}_{\mathrm{rad}} = \dfrac{1}{c}\left(\vec{e}_r\times\vec{E}_{\mathrm{rad}}\right)$，且坡印亭向量 $\vec{S}_{\mathrm{rad}} = \frac{1}{\mu_0}\vec{E}_{\mathrm{rad}}\times\vec{B}_{\mathrm{rad}}$ 仍指向徑向向外 $+\vec{e}_r$！

### 3.2 座標無關一般式與 $\vec{E}_{\mathrm{rad}} = -c\left(\vec{e}_{\mathscr{R}}\times\vec{B}_{\mathrm{rad}}\right)$

[▶ 53:30](https://youtu.be/JVk_6yCtvSw?t=3210)–[▶ 57:13](https://youtu.be/JVk_6yCtvSw?t=3433) 設磁偶極矩 $\vec{m}\left(t\right) = \vec{m}_0\cos\left(\omega t\right)$ 指向任意方向、中心位於任意位置 $\vec{r}_0$（$\vec{\mathscr{R}} = \vec{r} - \vec{r}_0$）。先比照第 145 集改寫沿 $-\vec{e}_\theta$ 的輻射磁場：

$$\vec{B}_{\mathrm{rad}}\left(\vec{r},t\right) = -\frac{\mu_0\omega^2}{4\pi c^2\mathscr{R}}\cos\left[\omega\left(t - \frac{\mathscr{R}}{c}\right)\right]\left(\vec{m}_0\times\vec{e}_{\mathscr{R}}\right)\times\vec{e}_{\mathscr{R}}$$

再對 $\vec{B}_{\mathrm{rad}} = \dfrac{1}{c}\left(\vec{e}_{\mathscr{R}}\times\vec{E}_{\mathrm{rad}}\right)$ 等式兩側從左同作 $\vec{e}_{\mathscr{R}}\times\left(\cdot\right)$，利用 $\vec{e}_{\mathscr{R}}\cdot\vec{E}_{\mathrm{rad}} = 0$ 得：

$$\vec{e}_{\mathscr{R}}\times\vec{B}_{\mathrm{rad}} = \frac{1}{c}\vec{e}_{\mathscr{R}}\times\left(\vec{e}_{\mathscr{R}}\times\vec{E}_{\mathrm{rad}}\right) = -\frac{1}{c}\vec{E}_{\mathrm{rad}} \implies \vec{E}_{\mathrm{rad}}\left(\vec{r},t\right) = -c\left(\vec{e}_{\mathscr{R}}\times\vec{B}_{\mathrm{rad}}\left(\vec{r},t\right)\right)$$

（磁偶極輻射功率與電偶極輻射功率量級比較等收尾內容留待下一集第 148 集開場。）

---

## 四、本集重點總整理

| 物理量 | 特殊座標式（$\vec{m}_0 = m_0\vec{e}_z$ 於原點） | 座標無關一般式 |
| :--- | :--- | :--- |
| 推遲純量勢 $\phi$ | $0$（線圈處處電中性） | $0$ |
| 輻射向量勢 $\vec{A}_{\mathrm{rad}}$ | $-\dfrac{\mu_0 m_0\omega}{4\pi c r}\sin\theta\,\sin\left[\omega\left(t-\dfrac{r}{c}\right)\right]\vec{e}_\varphi$ | — |
| 輻射磁場 $\vec{B}_{\mathrm{rad}}$ | $-\dfrac{\mu_0 m_0\omega^2}{4\pi c^2 r}\sin\theta\,\cos\left[\omega\left(t-\dfrac{r}{c}\right)\right]\vec{e}_\theta$ | $-\dfrac{\mu_0\omega^2}{4\pi c^2\mathscr{R}}\cos\left[\omega\left(t-\dfrac{\mathscr{R}}{c}\right)\right]\left(\vec{m}_0\times\vec{e}_{\mathscr{R}}\right)\times\vec{e}_{\mathscr{R}}$ |
| 輻射電場 $\vec{E}_{\mathrm{rad}}$ | $+\dfrac{\mu_0 m_0\omega^2}{4\pi c r}\sin\theta\,\cos\left[\omega\left(t-\dfrac{r}{c}\right)\right]\vec{e}_\varphi$ | $-c\left(\vec{e}_{\mathscr{R}}\times\vec{B}_{\mathrm{rad}}\right)$ |

---

## 五、待確認事項

無（本集所有積分、量綱修正與對偶正負號均與逐字稿及 Griffiths §11.1.3 Eqs. 11.36–11.39 完全一致；待第 146 與 148 集完稿後將補齊前後集導覽列連結）。

---

← 上一集（待補） ｜ [總目錄](PROGRESS.md) ｜ 下一集（待補） →
