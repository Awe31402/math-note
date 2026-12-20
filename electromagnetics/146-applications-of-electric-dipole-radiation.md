---
course: 電磁學（三）（中興大學物理系）
episode: 146
lecture: 電磁學（三）16-1 電偶極輻射的應用
date: 2022-01-08（YouTube 上傳日）
video: https://youtu.be/Yvj6yFYQOPM
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §11.1.2（pp. 470–472，Eqs. 11.18–11.22、Example 11.1、Prob. 11.2）（PDF pp. 489–491）
---

# 第 146 集 · 電磁學（三）16-1：電偶極輻射的應用——$\vec{A}$ 積分的簡便做法（更正）、座標無關的一般式、輻射場方向的正確說法與 $\sin\theta$ 圖、Poynting 向量與輻射功率、Rayleigh 藍天定律（藍天、紅夕陽、月全食）、無線電通訊的發射與接收、電偶極輻射的相互性、角動量 [▶ 影片](https://youtu.be/Yvj6yFYQOPM)

← 上一集：[145（電偶極輻射（再續））](145-electric-dipole-radiation-3.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[147（磁偶極輻射）](147-magnetic-dipole-radiation.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 146 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（1:09:33，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §11.1.2（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：**靜音／板書時段的幻覺字幕**——`35:04` 句尾至 `36:30`（「请不吝点赞…」）、`44:14` 句尾至 `46:54`（「加箱／谢谢观看／再多下一點 這邊不是要很清楚／中文字幕志愿者…」）、`52:08` 句尾至 `54:01`、`55:01`–`55:31`（「谢谢观看／手機把整組裝上 直接進行 使用 ρι變色」）。這些時段講者在寫板書（相互性的 EMF 推導），第 7 節依前後文補出並標明。其餘：「電偶極」→ 电偶级／电偶期／电氧机／电路机／电凹器／电污机／电藕及／面有极（「電偶極輻射快講完了」→ 面有极腐射快讲完了）；「選取」→ 选区；「草寫的 $\mathscr{R}$」→ 曹写的R／乔写的／槽写的／曹雪的；「$\vec{e}_\theta$」→ Eθ／1θ／EC法；「$\vec{e}_\varphi$」→ EV／1V／V5；「時變」→ 石变／实变／识变／十遍；「單頻」→ 单凭；「$\theta$」→ 费塔角／酸θ；「Poynting 向量」→ pointing向量；「能流密度向量」→ 能流密度上量；「徑向」→ 镜向／进向；「震盪」→ 正道；「這傢伙」→ 价货；「$\frac{8\pi}{3}$」→ 三分之八拍；「從 $-1$ 積到 $+1$」→ 从负1击到正1；「Rayleigh」→ Rally／Rayley；「稀見」→ 席见（推定「習見」）；「簡諧振盪」→ 间歇震荡／减辐震荡／减携震荡／减斜震荡／减较震荡／剪辑震荡；「紅橙黃綠藍靛紫」→ 红橙黄绿蓝电子；「射下來」→ 设下来；「月全食」→ 月泉石／月全石／月全时；「電磁輻射」→ 电子辐射；「電動勢」→ 电动式；「靜磁學」→ 净磁学；「電磁學三的課」→ 电磁学三个克；「長向量場」→ 掌相（推定「常向量場」）；「角動量」→ 搅动量／较重量；「積輻射區」→ 激辐射区；「$\epsilon_0$」→ Y0。另：`1:00:53` 字幕出現一位學生的名字，依規定不寫入筆記。

> 先更正上週：$\vec{A}$ 的 $z'$ 積分不必拆半，直接做——乘出 $1/r^2$ 的項隨手扔掉，被積函數是 $z'$ 奇函數的項在對稱區間積分為零，剩下常數項積出 $s$。接著把電偶極輻射寫成**座標無關**的一般式（$r \to \mathscr{R}$），並修正上週的兩個說法：輻射場不是「在 $-\vec{e}_\theta$ 方向」，而是沿 $\pm\vec{e}_\theta$（磁場 $\pm\vec{e}_\varphi$）來回振盪；$\sin\theta$ 極座標圖只用來反映強度因子，**不要在上面畫箭頭**。Poynting 向量沿徑向、在 0 與正值間振盪，週期平均 $\langle S\rangle \propto \sin^2\theta/\mathscr{R}^2$；積分得 $\langle P\rangle = \frac{\mu_0p_0^2\omega^4}{12\pi c}$，與距離無關。**應用一**：$\langle P\rangle \propto \omega^4$ 解釋 Rayleigh 藍天——空氣分子被陽光驅動成小電偶極再向四面八方輻射，藍光散射多；所以天空藍、太陽偏紅、夕陽更紅、空氣污染時更紅，還有海水藍、地球藍、泳池底看太陽偏紅、警示燈用紅色、月全食月亮暗紅。**應用二**：無線電通訊——發射器電偶極的垂直平面上訊號最強；接收器可用電偶極（平行放置）或線圈（軸沿 $\vec{e}_\varphi$，法拉第定律）。**相互性**：電偶極 1 的輻射場在電偶極 2 上的 EMF，等於反過來 2 在 1 上的 EMF——怎麼發射就怎麼接收。最後：輻射區中 $\vec{E}\times\vec{B}$ 沿徑向，角動量密度 $\vec{\mathscr{R}}\times\vec{g}$ 幾乎為零，電偶極輻射帶到輻射區的角動量非常少。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 更正：A 的積分直接做](#1-更正a-的積分直接做)
- [2. 座標無關的一般式與方向的正確說法](#2-座標無關的一般式與方向的正確說法)
- [3. Poynting 向量與輻射功率](#3-poynting-向量與輻射功率)
- [4. 應用一：Rayleigh 藍天定律](#4-應用一rayleigh-藍天定律)
- [5. 應用二：無線電通訊](#5-應用二無線電通訊)
- [6. 電偶極輻射的相互性](#6-電偶極輻射的相互性)
- [7. 角動量](#7-角動量)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 更正 $\vec{A}$ 積分 | [▶ 00:00](https://youtu.be/Yvj6yFYQOPM?t=0) | Eq. 11.17（p. 470） |
| 一般式、方向、$\sin\theta$ 圖 | [▶ 03:03](https://youtu.be/Yvj6yFYQOPM?t=183) | Eqs. 11.18–11.19、Fig. 11.4、Prob. 11.2 |
| Poynting、功率 | [▶ 14:26](https://youtu.be/Yvj6yFYQOPM?t=866) | Eqs. 11.20–11.22（p. 471） |
| 藍天 | [▶ 18:35](https://youtu.be/Yvj6yFYQOPM?t=1115) | Example 11.1（p. 471） |
| 通訊 | [▶ 36:30](https://youtu.be/Yvj6yFYQOPM?t=2190) | — |
| 相互性 | [▶ 46:54](https://youtu.be/Yvj6yFYQOPM?t=2814) | — |
| 角動量 | [▶ 1:04:30](https://youtu.be/Yvj6yFYQOPM?t=3870) | — |

---

## 1. 更正：A 的積分直接做

[▶ 00:00](https://youtu.be/Yvj6yFYQOPM?t=0)

講者指出：上週（第 144 集，約 `12:30`–`24:00`）把 $z'$ 積分拆成 $\left[0, s/2\right]$ 與 $\left[-s/2, 0\right]$ 再做變數變換，「不必那麼麻煩，抱歉」。直接做（[▶ 00:31](https://youtu.be/Yvj6yFYQOPM?t=31)–[▶ 03:03](https://youtu.be/Yvj6yFYQOPM?t=183)）：

$$
\frac{1}{r}\left(1 + \frac{z'\cos\theta}{r}\right)\left(\sin\alpha + \frac{\omega z'\cos\theta}{c}\cos\alpha\right),\qquad \alpha = \omega\left(t - \frac{r}{c}\right)
$$

- **Step 1**：分母那個 $\frac{z'\cos\theta}{r}$ 再乘外面的 $\frac{1}{r}$ 就是 $\frac{1}{r^2}$，不會貢獻到輻射場，隨手扔掉。
- **Step 2**：剩兩項。$\frac{1}{r}\cdot\frac{\omega z'\cos\theta}{c}\cos\alpha$ 仍是 $\frac{1}{r}$，但被積函數是 $z'$ 的**奇函數**，在 $\left[-s/2, s/2\right]$ 積分為零。
- **Step 3**：只剩常數項 $\frac{1}{r}\sin\alpha$，積分直接給一個 $s$；$s$ 乘 $q_0$ 變成 $p_0$：

$$
\vec{A} \approx -\frac{\mu_0p_0\omega}{4\pi r}\sin\left[\omega\left(t - \frac{r}{c}\right)\right]\vec{e}_z
$$

---

## 2. 座標無關的一般式與方向的正確說法

[▶ 03:03](https://youtu.be/Yvj6yFYQOPM?t=183)

**一般式**（[▶ 03:03](https://youtu.be/Yvj6yFYQOPM?t=183)–[▶ 04:37](https://youtu.be/Yvj6yFYQOPM?t=277)）：電偶極方向不必在 $z$ 軸上、中心點 $\vec{r}_0$ 不必在原點，畫圖時連座標軸都不畫。$\vec{p} = p_0\cos\omega t\,\hat{p}$。上次式子裡的 $r$ 其實是 $\vec{r}$ 與 $\vec{r}_0$ 相減的形式，應改成草寫的 $\mathscr{R} = \left|\vec{r} - \vec{r}_0\right|$；$\theta$ 是 $\vec{\mathscr{R}}$ 與 $\hat{p}$ 的夾角，繞 $\hat{p}$ 有軸對稱：

$$
\vec{E}_{\mathrm{rad}} = -\frac{\mu_0p_0\omega^2}{4\pi}\frac{\sin\theta}{\mathscr{R}}\cos\left[\omega\left(t - \frac{\mathscr{R}}{c}\right)\right]\vec{e}_\theta,\qquad
\vec{B}_{\mathrm{rad}} = -\frac{\mu_0p_0\omega^2}{4\pi c}\frac{\sin\theta}{\mathscr{R}}\cos\left[\omega\left(t - \frac{\mathscr{R}}{c}\right)\right]\vec{e}_\varphi
$$

**方向的正確說法**（[▶ 04:37](https://youtu.be/Yvj6yFYQOPM?t=277)–[▶ 06:11](https://youtu.be/Yvj6yFYQOPM?t=371)）：上次說「輻射電場在 $-\vec{e}_\theta$ 方向、輻射磁場在 $-\vec{e}_\varphi$ 方向」，表面上沒錯（有負號），但 $\cos$ 時變因子半個週期正、半個週期負；負的那半週負負得正，就在 $+\vec{e}_\theta$。較精準的說法：**$\vec{E}_{\mathrm{rad}}$ 沿 $\pm\vec{e}_\theta$ 來回振盪，$\vec{B}_{\mathrm{rad}}$ 沿 $\pm\vec{e}_\varphi$ 來回振盪**。

**$\sin\theta$ 圖不要畫箭頭**（[▶ 06:11](https://youtu.be/Yvj6yFYQOPM?t=371)–[▶ 12:22](https://youtu.be/Yvj6yFYQOPM?t=742)）：上次的那個圖講得太簡略。它很特別：從中心沿 $\theta$ 方向到曲線的距離**正比於 $\sin\theta$**——$90^\circ$ 最遠，約 $65^\circ$ 稍近，越靠近 $\hat{p}$ 越近。它**只用來反映強度裡的 $\sin\theta$ 因子**。上次還在圖上沿橘色曲線切線畫了電場箭頭，不對：$-\vec{e}_\theta$ 不是那條曲線的切線方向。我們面對的是向量場，在這種圖上畫箭頭很容易誤會，乾脆不畫。

要看方向就回到傳統的向量場畫法：每個空間點畫一個箭頭，方向是向量方向、長度正比於大小；而且要在**固定的 $\mathscr{R}$** 上比較才公平。取某固定 $\mathscr{R}$ 的圓：$\theta = 90^\circ$ 的箭頭最長，往 $\hat{p}$ 方向越來越短，$\theta = 0$ 為零（假設 $\cos$ 因子為正，都指向 $-\vec{e}_\theta$）。

**仍不完整**（[▶ 12:22](https://youtu.be/Yvj6yFYQOPM?t=742)–[▶ 14:26](https://youtu.be/Yvj6yFYQOPM?t=866)）：場隨時間在 $\pm\vec{e}_\theta$ 來回振盪、有時剛好為零，照道理該做動畫——「學生自己在腦袋瓜裡虛擬製作一個動畫」。磁場同理沿 $\pm\vec{e}_\varphi$。整個問題繞 $\hat{p}$ 軸對稱，而且因為 $\sin\theta$，**上下對稱**（上次沒提醒）。

【課本補充】Griffiths Prob. 11.2 要求把電偶極的結果寫成座標無關形式（用 $\hat{p}$ 與 $\hat{r}$）。

> 以下**不是逐字稿內容**，是依 $\vec{e}_z = \cos\theta\,\vec{e}_r - \sin\theta\,\vec{e}_\theta$ 推論的向量形式：$\hat{\mathscr{R}}\times\left(\hat{\mathscr{R}}\times\hat{p}\right) = \hat{\mathscr{R}}\left(\hat{\mathscr{R}}\cdot\hat{p}\right) - \hat{p} = \sin\theta\,\vec{e}_\theta$，所以
> $$\vec{E}_{\mathrm{rad}} = -\frac{\mu_0p_0\omega^2}{4\pi\mathscr{R}}\cos\left[\omega\left(t - \frac{\mathscr{R}}{c}\right)\right]\hat{\mathscr{R}}\times\left(\hat{\mathscr{R}}\times\hat{p}\right),\qquad \vec{B}_{\mathrm{rad}} = \frac{1}{c}\hat{\mathscr{R}}\times\vec{E}_{\mathrm{rad}}$$
> 第 6 節的相互性用得上這個形式。

---

## 3. Poynting 向量與輻射功率

[▶ 14:26](https://youtu.be/Yvj6yFYQOPM?t=866)

**Step 1：Poynting 向量**（[▶ 14:26](https://youtu.be/Yvj6yFYQOPM?t=866)–[▶ 16:01](https://youtu.be/Yvj6yFYQOPM?t=961)）：

$$
\vec{S}_{\mathrm{rad}} = \frac{1}{\mu_0}\vec{E}_{\mathrm{rad}}\times\vec{B}_{\mathrm{rad}} = \frac{\mu_0}{c}\left[\frac{p_0\omega^2}{4\pi}\frac{\sin\theta}{\mathscr{R}}\cos\left[\omega\left(t - \frac{\mathscr{R}}{c}\right)\right]\right]^2\hat{\mathscr{R}}
$$

沿徑向指向外，與相對距離平方成反比，很合理。$\cos^2$ 在 0 與 1 之間振盪——**千萬不要誤會**它沿 $\pm\hat{\mathscr{R}}$ 來回振盪；除了某些瞬間剛好為零，總是指向外。

**Step 2：週期平均**（[▶ 16:01](https://youtu.be/Yvj6yFYQOPM?t=961)）：我們真正有興趣的是一個週期的時間平均，$\langle\cos^2\rangle = \frac{1}{2}$，$\frac{1}{2}\cdot\frac{1}{16} = \frac{1}{32}$：

$$
\langle\vec{S}_{\mathrm{rad}}\rangle = \frac{\mu_0p_0^2\omega^4}{32\pi^2c}\frac{\sin^2\theta}{\mathscr{R}^2}\hat{\mathscr{R}}
$$

**Step 3：球面積分**（[▶ 16:31](https://youtu.be/Yvj6yFYQOPM?t=991)–[▶ 18:35](https://youtu.be/Yvj6yFYQOPM?t=1115)）：在固定 $\mathscr{R}$ 的球面上，$\hat{\mathscr{R}}\cdot\hat{\mathscr{R}} = 1$；$\varphi$ 積分給 $2\pi$；$\theta$ 積分換成 $\cos\theta$：

$$
\int_0^\pi\sin^3\theta\,d\theta = \int_{-1}^{1}\left(1 - \cos^2\theta\right)d\left(\cos\theta\right) = 2 - \frac{2}{3} = \frac{4}{3}
$$

兩個積分貢獻 $\frac{8\pi}{3}$；$\mathscr{R}^2$ 消掉：

$$
\langle P_{\mathrm{rad}}\rangle = \frac{\mu_0p_0^2\omega^4}{32\pi^2c}\cdot\frac{8\pi}{3} = \frac{\mu_0p_0^2\omega^4}{12\pi c}
$$

**與距離無關**，很合理：表示這些能量能往無窮遠跑，這才是輻射場攜帶的輻射能量。

---

## 4. 應用一：Rayleigh 藍天定律

[▶ 18:35](https://youtu.be/Yvj6yFYQOPM?t=1115)

**關鍵**（[▶ 18:35](https://youtu.be/Yvj6yFYQOPM?t=1115)–[▶ 19:36](https://youtu.be/Yvj6yFYQOPM?t=1176)）：不管 $\langle\vec{S}\rangle$ 還是 $\langle P\rangle$，都 $\propto \omega^4$。這解釋日常生活中的現象：大晴天抬頭看，天空為什麼是藍色？

**假設沒有大氣層**（[▶ 19:36](https://youtu.be/Yvj6yFYQOPM?t=1176)–[▶ 21:08](https://youtu.be/Yvj6yFYQOPM?t=1268)）：（「人類早就死翹翹了，假設了」）可見光直線前進，往沒有太陽的方向看，沒有光從那裡射下來，所以天空是黑的，只有太陽亮亮的。

**有大氣層**（[▶ 21:08](https://youtu.be/Yvj6yFYQOPM?t=1268)–[▶ 23:13](https://youtu.be/Yvj6yFYQOPM?t=1393)）：空氣分子散射陽光，被散射的光碰到旁邊的分子又被散射，一直散射；結果陽光從各個方向射向地面，往哪看都亮亮的。

**散射的機制**（[▶ 23:13](https://youtu.be/Yvj6yFYQOPM?t=1393)–[▶ 26:51](https://youtu.be/Yvj6yFYQOPM?t=1611)）：
- **Step 1**：陽光的電場、磁場以可見光的角頻率簡諧振盪，作用在空氣分子上，使正負電荷中心分離，並相對共同中心（很可能是質心）以同一角頻率振盪。
- **Step 2**：空氣分子變成一個以入射光角頻率振盪的小小時變電偶極，向四面八方發出電磁輻射。
- **Step 3**：能量守恆、不儲存在分子裡：陽光的能量短暫變成分子振動的動能，很快輻射出去；陽光源源不斷入射，分子就一直振盪、一直向四面八方散出能量。

**為什麼是藍的**（[▶ 26:51](https://youtu.be/Yvj6yFYQOPM?t=1611)–[▶ 29:25](https://youtu.be/Yvj6yFYQOPM?t=1765)）：散到四面八方的能量 $\propto \omega^4$。紅橙黃綠藍靛紫中，藍光頻率高、紅光頻率低，所以藍光相對容易被散射，紅光相對容易穿透大氣層（「這個是相對的」）。從天空各處射來的都是被散射一次、兩次、三次的光，藍光居多，所以天空偏藍。

**太陽與夕陽**（[▶ 29:25](https://youtu.be/Yvj6yFYQOPM?t=1765)–[▶ 31:25](https://youtu.be/Yvj6yFYQOPM?t=1885)）：直射下來的陽光藍光被散掉較多，所以從大氣層底部看太陽，比真正顏色稍微偏紅。傍晚陽光穿過的大氣層較厚，藍光被散掉更多，夕陽更紅。空氣污染時多了一大堆塵埃粒子，物理上也是原子分子、一樣散射陽光，太陽更紅。

【口頭】「藝術家、攝影家看到很紅的夕陽，讚嘆好美麗的夕陽；物理學家則說：好嚴重的空氣污染。」

**同樣道理的四件事**（[▶ 31:25](https://youtu.be/Yvj6yFYQOPM?t=1885)–[▶ 35:04](https://youtu.be/Yvj6yFYQOPM?t=2104)）：
1. 花蓮台東東海岸，大晴天的太平洋海水是藍的；太空人從太空船拍地球，是藍色星球。
2. 潛到游泳池底部抬頭看太陽，也偏紅。
3. 濃霧時警示燈用紅色：紅光容易穿透。
4. 月全食時仍看得到月亮，但呈暗紅色：暗是因為打到月球的光很少；偏紅是因為月球在地球本影裡，本來沒有陽光能直射到，但地球大氣層把少量陽光散射進去，藍光被散到四面八方，到達月球的光紅光居多，再反射回我們眼睛。

【課本補充】Griffiths Example 11.1（p. 471）同樣用 Eq. 11.22 的 $\omega^4$ 解釋天空的藍色；課本並提到，因電磁波是橫波，散射光是**偏振**的（可用偏光太陽眼鏡觀察）。

---

## 5. 應用二：無線電通訊

[▶ 36:30](https://youtu.be/Yvj6yFYQOPM?t=2190)

**發射器**（[▶ 36:30](https://youtu.be/Yvj6yFYQOPM?t=2190)–[▶ 39:05](https://youtu.be/Yvj6yFYQOPM?t=2345)）：原理不止一種，最常用的是電偶極輻射——一個小小的簡諧振盪電偶極，其實就是小小的天線。$\sin\frac{\pi}{2} = 1$，所以在與電偶極垂直的平面上訊號最強；沿電偶極方向（$\theta = 0, \pi$）沒有訊號。接收器當然擺在 $\theta = \frac{\pi}{2}$ 的平面上。若對方故意搞神秘不說發射器方向，就用探測器在各個 $\theta$ 測，訊號最強的方向就與他的電偶極垂直。「通常跟你通信的是朋友，不會搞神秘。」

**接收器的兩個原理**（[▶ 39:05](https://youtu.be/Yvj6yFYQOPM?t=2345)–[▶ 42:07](https://youtu.be/Yvj6yFYQOPM?t=2527)）：
1. **電偶極原理**：小小電偶極接收器的中心擺在那個平面上、方向與發射器**平行**。輻射電場在那裡沿 $\pm\vec{e}_\theta$ 來回振盪，引起接收器裡的導電電子跟著振盪，訊號就到了接收器身上。
2. **法拉第定律**：輻射磁場沿 $\pm\vec{e}_\varphi$ 單頻振盪；擺一個小小的線圈，軸線沿 $\vec{e}_\varphi$，讓輻射磁場穿過，磁通量以同一角頻率變化，產生感應電動勢。

**例子**（[▶ 42:07](https://youtu.be/Yvj6yFYQOPM?t=2527)–[▶ 44:14](https://youtu.be/Yvj6yFYQOPM?t=2654)）：
- 機場塔台要引導飛機何時、在哪條跑道降落，搞錯會鬧出人命。塔台的電偶極發射器要擺成讓飛機所在方向落在它的垂直平面上，飛機接收到的訊號才相對最強。
- 反過來，飛行員快飛到地面朋友家的上空，要通知「那架飛機是我開的，你不要把我打下來」。朋友事先說好接收器電偶極擺在水平方向，飛行員的發射器電偶極就要和它平行。

---

## 6. 電偶極輻射的相互性

[▶ 46:54](https://youtu.be/Yvj6yFYQOPM?t=2814)

**觀念**（[▶ 46:54](https://youtu.be/Yvj6yFYQOPM?t=2814)–[▶ 48:29](https://youtu.be/Yvj6yFYQOPM?t=2909)）：接收器也可以是小小的電偶極，所以利用電偶極輻射通訊時，發射與接收其實是同一個道理：**怎麼發射就怎麼接收**，叫做電偶極輻射的**相互性**（reciprocity）。電磁學（一）講過靜電學的相互性（平等性），電磁學（二）講過靜磁學的相互性；現在時變電磁場、電磁輻射也一樣。

**設定**（[▶ 48:29](https://youtu.be/Yvj6yFYQOPM?t=2909)–[▶ 50:34](https://youtu.be/Yvj6yFYQOPM?t=3034)）：兩個以同一角頻率簡諧振盪的小電偶極，方向任意、中心在 $\vec{r}_1$、$\vec{r}_2$：

$$
\vec{p}_1 = q_0s_1\cos\omega t\,\hat{p}_1,\qquad \vec{p}_2 = q_0s_2\cos\omega t\,\hat{p}_2
$$

（講者先寫成 $q_0\omega s$，後在 [▶ 1:01:23](https://youtu.be/Yvj6yFYQOPM?t=3683) 更正：「直接是 $q_0$ 乘 $s_1$，沒有 $\omega$，對不起，我多寫一個 $\omega$」。）把 $\vec{p}_1$ 看成發射器，求它的輻射電場在 $\vec{p}_2$ 位置的值，代 $\vec{\mathscr{R}} = \vec{r}_2 - \vec{r}_1$。

**EMF**（[▶ 50:34](https://youtu.be/Yvj6yFYQOPM?t=3034)–[▶ 52:08](https://youtu.be/Yvj6yFYQOPM?t=3128)）：依電動勢（electromotive force, EMF）的定義，電偶極 1 加在電偶極 2 上的 EMF 本應沿 $\vec{p}_2$ 積分；但 $s_2$ 很短，近似把電場在電偶極 2 上看成常向量場，不必積分：

$$
\mathcal{E}_{1\to2} = \vec{E}_1\left(\vec{r}_2, t\right)\cdot s_2\hat{p}_2
$$

**對調觀點**（[▶ 56:01](https://youtu.be/Yvj6yFYQOPM?t=3361)–[▶ 1:00:23](https://youtu.be/Yvj6yFYQOPM?t=3623)、重講 [▶ 1:00:53](https://youtu.be/Yvj6yFYQOPM?t=3653)–[▶ 1:04:30](https://youtu.be/Yvj6yFYQOPM?t=3870)）：整理時把外積順序顛倒、消掉負號。從 2 看 1，相對位置向量變成 $\vec{r}_1 - \vec{r}_2 = -\vec{\mathscr{R}}$：絕對值不變；單位向量出一個負號，但式子裡出現兩次，負負得正，不變。再把 $s_2\cdot q_0s_1$ 改看成 $s_1\cdot q_0s_2$，即 $s_1p_2$，就恰好是電偶極 2 的輻射場加在電偶極 1 上的 EMF：

$$
\mathcal{E}_{1\to2} = \mathcal{E}_{2\to1}
$$

以電偶極輻射原理通訊時，**發射器就是接收器、接收器就是發射器，地位完全平等**。

> 以下**不是逐字稿內容**：板書推導字幕沒有念出，依第 2 節的向量形式補出。代入 $\vec{E}_1$：
> $$\mathcal{E}_{1\to2} = -\frac{\mu_0\omega^2q_0s_1s_2}{4\pi\mathscr{R}}\cos\left[\omega\left(t - \frac{\mathscr{R}}{c}\right)\right]\hat{p}_2\cdot\left[\hat{\mathscr{R}}\times\left(\hat{\mathscr{R}}\times\hat{p}_1\right)\right]$$
> 而 $\hat{p}_2\cdot\left[\hat{\mathscr{R}}\times\left(\hat{\mathscr{R}}\times\hat{p}_1\right)\right] = \left(\hat{\mathscr{R}}\cdot\hat{p}_1\right)\left(\hat{\mathscr{R}}\cdot\hat{p}_2\right) - \hat{p}_1\cdot\hat{p}_2$：對 $1 \leftrightarrow 2$ 對稱，$\hat{\mathscr{R}} \to -\hat{\mathscr{R}}$ 時兩個負號抵消；前面的 $s_1s_2$、$\mathscr{R}$ 也對稱。所以 $\mathcal{E}_{1\to2} = \mathcal{E}_{2\to1}$。

---

## 7. 角動量

[▶ 1:04:30](https://youtu.be/Yvj6yFYQOPM?t=3870)

**定義**（[▶ 1:05:03](https://youtu.be/Yvj6yFYQOPM?t=3903)–[▶ 1:06:35](https://youtu.be/Yvj6yFYQOPM?t=3995)）：電磁學（三）一開始介紹過電磁場儲存的能量與動量，其實也有角動量。由動量密度 $\vec{g} = \epsilon_0\vec{E}\times\vec{B}$ 定義角動量密度；基準點選在小電偶極的中心 $\vec{r}_0$：

$$
\vec{\ell} = \vec{\mathscr{R}}\times\vec{g},\qquad \vec{\mathscr{R}} = \vec{r} - \vec{r}_0,\qquad \vec{L} = \int\vec{\ell}\,d\tau
$$

**輻射區幾乎為零**（[▶ 1:06:35](https://youtu.be/Yvj6yFYQOPM?t=3995)–[▶ 1:09:09](https://youtu.be/Yvj6yFYQOPM?t=4149)）：若只關心被輻射場帶到輻射區的角動量，只要積輻射區的體積。輻射區中 $\vec{E}_{\mathrm{rad}}\times\vec{B}_{\mathrm{rad}}$ 沿徑向，與 $\vec{\mathscr{R}}$ 同方向，外積為零。嚴格說不等於零：被扔掉的非輻射高階項還在，但到了輻射區輻射場居主導，它們相對很小。所以**電偶極輻射被電磁場帶到輻射區的角動量非常非常少——和能量大不相同**。

---

## 8. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| $\vec{A}$ 積分 | 只剩常數項，乘 $s$ | $z'$ 奇函數項積分為零 |
| 一般式 | $r \to \mathscr{R} = \left|\vec{r} - \vec{r}_0\right|$，$\theta$ 是 $\vec{\mathscr{R}}$ 與 $\hat{p}$ 夾角 | 不依賴座標選取 |
| $\vec{E}_{\mathrm{rad}}$ | $-\frac{\mu_0p_0\omega^2}{4\pi}\frac{\sin\theta}{\mathscr{R}}\cos\left[\cdots\right]\vec{e}_\theta$ | 沿 $\pm\vec{e}_\theta$ 振盪 |
| $\vec{B}_{\mathrm{rad}}$ | $\vec{E}_{\mathrm{rad}}$ 的 $\frac{1}{c}$，方向 $\vec{e}_\varphi$ | 沿 $\pm\vec{e}_\varphi$ 振盪 |
| $\langle\vec{S}\rangle$ | $\frac{\mu_0p_0^2\omega^4}{32\pi^2c}\frac{\sin^2\theta}{\mathscr{R}^2}\hat{\mathscr{R}}$ | $\langle\cos^2\rangle = \frac{1}{2}$ |
| $\langle P\rangle$ | $\frac{\mu_0p_0^2\omega^4}{12\pi c}$ | $\int\sin^3\theta\,d\theta = \frac{4}{3}$ |
| 藍天 | 散射功率 $\propto \omega^4$ | 分子被驅動成小電偶極 |
| 通訊 | 垂直平面訊號最強 | $\sin\frac{\pi}{2} = 1$ |
| 相互性 | $\mathcal{E}_{1\to2} = \mathcal{E}_{2\to1}$ | $\vec{\mathscr{R}} \to -\vec{\mathscr{R}}$ 兩個負號抵消 |
| 角動量 | 輻射區 $\vec{\mathscr{R}}\times\vec{g} \approx 0$ | $\vec{E}\times\vec{B} \parallel \hat{\mathscr{R}}$ |

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 電偶極輻射的結果 | 第 147 集：磁偶極輻射（對照、比較功率） |
| 小電偶極作天線、通訊 | 第 154 集：天線與天線陣列 |
| $\omega^4$、輻射功率與距離無關 | 第 148、153 集：點電荷的電磁輻射（Larmor 公式） |

---

## 附：本集一句話總結

> **電偶極輻射的週期平均功率 $\langle P\rangle = \frac{\mu_0p_0^2\omega^4}{12\pi c}$ 與距離無關、正比於 $\omega^4$——這解釋了 Rayleigh 藍天（藍光被空氣分子散射得多）；電偶極當天線時，垂直平面訊號最強，接收可用平行的電偶極或軸沿 $\vec{e}_\varphi$ 的線圈，而且發射與接收地位完全平等（相互性）；輻射區中 $\vec{E}\times\vec{B}$ 沿徑向，帶走的角動量幾乎為零。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」16-1 錄影逐字稿（whisper large-v3-turbo，1:09:33）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §11.1.2 整理。*
