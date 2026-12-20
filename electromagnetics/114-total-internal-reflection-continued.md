---
course: 電磁學（三）（中興大學物理系）
episode: 114
lecture: 電磁學（三）5-2 全反射（續）
date: 2021-11-01（YouTube 上傳日）
video: https://youtu.be/ZncDrYxL4Vg
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. Prob. 9.39（pp. 433–435，Eqs. 9.200–9.203）、§9.3.3 Eq. 9.109（p. 409）、Prob. 9.17（p. 411）（PDF pp. 452–454）
---

# 第 114 集 · 電磁學（三）5-2：全反射（續）——反射振幅比的相位角、R = 1 與 T = 0、折射波時間平均能流沿界面、暫態與穩定態化解「全反射」矛盾、表面波總結、相速度與平均功率 [▶ 影片](https://youtu.be/ZncDrYxL4Vg)

← 上一集：[113（全反射）](113-total-internal-reflection.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[115（電磁波在導體中的傳播）](115-em-waves-in-conductors-1.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 114 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（51:49，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. Prob. 9.39（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 學生指正、講者回應
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：**靜音／板書時段的幻覺字幕**——`00:00`「共振法」、`24:48`–`27:34`（「中文字幕志愿者 李宗盛／杨栋梁」「谢谢观看」「中文字幕提供」）、`33:14`–`39:44`（「中文字幕提供／粉底／感谢观看／谢谢观看」反覆出現）。這些時段講者停下來等學生提問或寫板書，沒有內容可還原。其餘：「相對相位角」→ 相对上位角／相对向位角／绝对向位找；「密介質／疏介質」→ 密戒指／输戒指／书戒值／书介值／光肤介质；「入射」→ 入设；「偏振」→ 偏证／偏正；「$\vec{E}_{\text{入}}$」→ 依入／一入／1乳；「振幅」→ 阵符／阵幅／政府；「純虛數」→ 存虚数；「比值」→ 笔值；「怪現象」→ 惯现象；「複數」→ 负数（多處）；「實部／虛部」→ 十步／试补／虚步；「全反射」→ 沉反射／纯反射／沉坦上；「Poynting 向量」→ 拖音频向量／破音平向量／波音频效量；「取共軛複數」→ 取功而复苏／取共恶复数／取公二负数；「法拉第定律」同前；「$k''$」→ K两铁／K两品／K两片；「卡帕 $\kappa$」→ 卡帕；「上一個黑板」→ 尚捷克（推定）；「相位角」→ 相位叫；「橫波條件」→ 横波桥间；「實數」→ 时数；「專心聽講」→ 专心评证；「$\sin\theta_1$」→ 三非法外／sign fatal one；「暫態」→ 站态／战态；「稳定态」→ 稳定开；「理論力學」同前；「時間的推移」→ 时间的梯的推移；「時間平移不變」→ 时间平易不变性；「電磁行波」→ 电子行波；「沿平行於界面」→ 沿着平行域界面；「統統」→ 冲冲；「$\varepsilon_2\mu_2$」→ Y2μ2；「衰減的項」→ 衰减的像；「臨界角」→ 零介质；「化簡」→ 化解；「直線」→ 指线（42:47，推定）；「簡諧振盪」→ 减斜震荡；「依樣畫葫蘆」同前；「相速率」→ 像素率；「小抄」→ 小超；「垂直」→ 质值；「加總」→ 扎总；「量綱」→ 量缸／量高。

> 第 113 集分析了全反射的折射波；本集接著看反射波與能量。**反射振幅比**：取 $\vec{E}_{\text{入}} \perp \text{POI}$、$\mu_1 = \mu_2$，全反射時 $\cos\theta_2$ 是純虛數，反射振幅比變成「複數比它的共軛」，絕對值為 1、只剩相對相位角 $e^{-2i\phi}$——以前相位不是 0° 就是 180°，現在「怪現象出來了，可好玩」。所以 **$R = 1$**，再由上週的習題 $R + T = 1$ 得 **$T = 0$**：入射能量全部被反射回來，這就是「全」反射的意思；平行 POI 也一樣（習題）。**矛盾**：折射波的時間平均 Poynting 向量 $\left\langle\vec{S}_{\text{折}}\right\rangle \propto e^{-2\kappa z}\vec{e}_x$，確實有能量沿界面流——那能量從哪來？**化解**：我們算的是**穩定態**；入射波剛打到界面時的**暫態**階段，一部分能量建立起這個沿 $+x$ 傳播的波，之後它一直存在，但到了穩定態，入射能量百分之百反射回來。講者強調對能量守恆「深信不疑，但不迷信，凡事講道理」——它來自時間平移不變性。**總結全反射折射波的性質**：沿界面傳播的表面波、振幅隨深入指數衰減、$T = 0$、和入射波有相位差（習題）、不是橫波、相速率 $\frac{1}{\sqrt{\epsilon_2\mu_2}}\frac{n_2}{n_1\sin\theta_1}$ 比介質 2 中的光速小，並可沿 $z$ 積分求沿界面傳送的平均功率。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 全反射時的反射振幅比：絕對值 1、只剩相位角](#1-全反射時的反射振幅比絕對值-1只剩相位角)
- [2. R = 1、T = 0：為什麼叫「全」反射](#2-r--1t--0為什麼叫全反射)
- [3. 折射波的時間平均 Poynting 向量](#3-折射波的時間平均-poynting-向量)
- [4. 矛盾與化解：暫態與穩定態](#4-矛盾與化解暫態與穩定態)
- [5. 全反射折射波性質總結；相速率與平均功率](#5-全反射折射波性質總結相速率與平均功率)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 反射振幅比的相位角 | [▶ 00:30](https://youtu.be/ZncDrYxL4Vg?t=30) | Prob. 9.39(b)(c)（p. 435） |
| $R = 1$、$T = 0$ | [▶ 05:09](https://youtu.be/ZncDrYxL4Vg?t=309) | Prob. 9.39(b)(c) |
| 折射波 $\left\langle\vec{S}_{\text{折}}\right\rangle$ | [▶ 08:46](https://youtu.be/ZncDrYxL4Vg?t=526) | Prob. 9.39(f)（p. 435） |
| 暫態／穩定態化解矛盾 | [▶ 17:33](https://youtu.be/ZncDrYxL4Vg?t=1053) | Prob. 9.39 正文「transports no energy into medium 2」（p. 434） |
| 性質總結、相速率、功率 | [▶ 40:14](https://youtu.be/ZncDrYxL4Vg?t=2414) | Eqs. 9.201–9.202（p. 434） |

---

## 1. 全反射時的反射振幅比：絕對值 1、只剩相位角

[▶ 00:30](https://youtu.be/ZncDrYxL4Vg?t=30)

**設定**（[▶ 00:30](https://youtu.be/ZncDrYxL4Vg?t=30)、[▶ 01:03](https://youtu.be/ZncDrYxL4Vg?t=63)）：由密介質向疏介質入射（$n_1 > n_2$），只看 $\vec{E}_{\text{入}} \perp \text{POI}$ 這種直線偏振；平行 POI 交給學生練習。兩介質磁性非常接近，代 $\mu_1 = \mu_2$ 的公式（第 110 集），$\mu$ 消掉：

$$
\frac{E_{\text{反}0}}{E_{\text{入}0}} = \frac{n_1\cos\theta_1 - n_2\cos\theta_2}{n_1\cos\theta_1 + n_2\cos\theta_2}
$$

（式子的寫法依第 110 集 $\sqrt{\epsilon/\mu}\cos\theta$ 形式在 $\mu_1 = \mu_2$ 下改寫；板書未念出。）

**Step 1：代入純虛數的 $\cos\theta_2$**（[▶ 01:34](https://youtu.be/ZncDrYxL4Vg?t=94)）：全反射時（第 113 集）

$$
\cos\theta_2 = i\sqrt{\left(\frac{n_1}{n_2}\sin\theta_1\right)^2 - 1}
$$

把 $i$ 拿出來，分子是減號、分母是加號：

$$
\frac{E_{\text{反}0}}{E_{\text{入}0}} = \frac{n_1\cos\theta_1 - i\,n_2\sqrt{\left(\frac{n_1}{n_2}\sin\theta_1\right)^2 - 1}}{n_1\cos\theta_1 + i\,n_2\sqrt{\left(\frac{n_1}{n_2}\sin\theta_1\right)^2 - 1}}
$$

**Step 2：以前與現在**（[▶ 02:05](https://youtu.be/ZncDrYxL4Vg?t=125)、[▶ 02:36](https://youtu.be/ZncDrYxL4Vg?t=156)）：以前沒有怪現象，振幅比雖然用複數表示、理論上可含相對相位角，但相位角不是 0° 就是 180°（180° 只是一個 $-1$ 的因子），沒什麼好玩。現在全反射的怪現象出來了，分子分母都是複數——「現在可好玩」。

**Step 3：指數表示法**（[▶ 03:06](https://youtu.be/ZncDrYxL4Vg?t=186)–[▶ 04:39](https://youtu.be/ZncDrYxL4Vg?t=279)）：對這門課最方便的是指數表示法。分子的減號看成加號乘 $-1$，即乘 $-i$；分母乘 $+i$。分子 $=\sqrt{\left(\text{實部}\right)^2 + \left(\text{虛部}\right)^2}\,e^{-i\phi}$，分母 $=\sqrt{\cdots}\,e^{+i\phi}$，絕對值一模一樣（平方和開根號，負號沒作用），相除得

$$
\frac{E_{\text{反}0}}{E_{\text{入}0}} = e^{-2i\phi},\qquad
\phi = \arctan\left(\frac{n_2\sqrt{\left(\frac{n_1}{n_2}\sin\theta_1\right)^2 - 1}}{n_1\cos\theta_1}\right) = \arctan\left(\frac{\sqrt{\sin^2\theta_1 - \left(\frac{n_2}{n_1}\right)^2}}{\cos\theta_1}\right)
$$

（故意寫成 $e^{-i\phi}$，所以 $\phi$ 不含負號；最後一個等號是把 $\frac{n_2}{n_1}$ 乘進去。）

---

## 2. R = 1、T = 0：為什麼叫「全」反射

[▶ 05:09](https://youtu.be/ZncDrYxL4Vg?t=309)

全反射時反射波和入射波**有相對相位角**；但反射係數取的是**絕對值平方的比**（第 112 集 $R = \left|\frac{E_{\text{反}0}}{E_{\text{入}0}}\right|^2$）。絕對值比已經是 1，平方還是 1（[▶ 05:09](https://youtu.be/ZncDrYxL4Vg?t=309)、[▶ 05:39](https://youtu.be/ZncDrYxL4Vg?t=339)）：

$$
R = 1
$$

上週的習題要驗證 $R + T = 1$（兩種偏振都要），得到一般式後，$R = 1$ 就推出 $T = 0$（[▶ 06:09](https://youtu.be/ZncDrYxL4Vg?t=369)）。**入射能量全部被反射回來，所以叫全反射。** 學生回去練習平行 POI 那種，會發現也是 $R = 1$、$T = 0$（[▶ 06:40](https://youtu.be/ZncDrYxL4Vg?t=400)）。

**但是慢一點，有個地方怪怪的**（[▶ 06:40](https://youtu.be/ZncDrYxL4Vg?t=400)–[▶ 08:13](https://youtu.be/ZncDrYxL4Vg?t=493)）：上節課分析過，入射角大於臨界角時，折射波有能量沿平行界面的方向傳播。那能量守恆似乎應該是「入射能量一部分反射、一部分變成這種折射波」，能量並沒有百分之百反射回來，怎麼叫全反射？下一塊黑板解說。

【課本補充】Griffiths Prob. 9.39(b)(c)（p. 435）：$\alpha$（Eq. 9.108）變成純虛數，用 Eq. 9.109 與 Prob. 9.17 算兩種偏振的反射係數，都得 100% 反射——「比在導體表面反射還好」。

---

## 3. 折射波的時間平均 Poynting 向量

[▶ 08:46](https://youtu.be/ZncDrYxL4Vg?t=526)

兩種直線偏振一起看，講者說推導過程一模一樣（但見本節末的推論提醒）。

**Step 1：不可以先取複數再外積**（[▶ 08:46](https://youtu.be/ZncDrYxL4Vg?t=526)–[▶ 10:17](https://youtu.be/ZncDrYxL4Vg?t=617)）：物理量要先取實部再取外積；直接拿複數外積再取實部「就完蛋，這是錯的」。而且那樣會得到 $\cos^2$ 的振盪，我們只對一個週期的時間平均有興趣：

$$
\left\langle\vec{S}\right\rangle = \frac{1}{2}\mathrm{Re}\left(\vec{E}^*\times\vec{H}\right)
$$

講者一度寫成兩個都取共軛，自己更正：只有一個取共軛（取哪一個都可以），所以多一個 $\frac{1}{2}$。

**Step 2：代入折射波**（[▶ 10:17](https://youtu.be/ZncDrYxL4Vg?t=617)–[▶ 12:48](https://youtu.be/ZncDrYxL4Vg?t=768)）：由法拉第定律的變形 $\vec{B}_{\text{折}} = \frac{1}{\omega}\vec{k}''\times\vec{E}_{\text{折}}$，$\vec{H}_{\text{折}} = \frac{1}{\mu_2}\vec{B}_{\text{折}}$。第 113 集：

$$
\vec{E}_{\text{折}} = \vec{E}_{\text{折}0}\,e^{-\kappa z}e^{i\left(k''_x x - \omega t\right)},\qquad
\vec{k}'' = k''_x\,\vec{e}_x + i\kappa\,\vec{e}_z
$$

- $\vec{E}_{\text{折}0}^*$ 的共軛要保留——裡面可能藏著相位角，仍允許是複數。
- $e^{i\left(k''_x x - \omega t\right)}$ 取共軛變 $e^{-i\left(\cdots\right)}$，和自己相乘成 1。
- $e^{-\kappa z}$ 沒有 $i$，取共軛還是它自己，相乘成實數衰減因子 $e^{-2\kappa z}$。
- 確定是實數的都拿出去：$e^{-2\kappa z}$、$\frac{1}{\mu_2}$、$\frac{1}{\omega}$。小心，$\vec{k}''$ 是複數，不要隨便拿出去。

$$
\left\langle\vec{S}_{\text{折}}\right\rangle = \frac{e^{-2\kappa z}}{2\mu_2\omega}\mathrm{Re}\left[\vec{E}_{\text{折}0}^*\times\left(\vec{k}''\times\vec{E}_{\text{折}0}\right)\right] = \frac{e^{-2\kappa z}}{2\mu_2\omega}\mathrm{Re}\left[\vec{k}''\left|\vec{E}_{\text{折}0}\right|^2 - \vec{E}_{\text{折}0}\left(\vec{E}_{\text{折}0}^*\cdot\vec{k}''\right)\right]
$$

**Step 3：只剩 $x$ 分量**（[▶ 12:48](https://youtu.be/ZncDrYxL4Vg?t=768)–[▶ 15:25](https://youtu.be/ZncDrYxL4Vg?t=925)）：講者說第二項依「橫波條件」為零——「橫波條件純粹是名詞而已」（第 113 集說過這時折射波不是橫波）。$\vec{k}''$ 的 $x$ 分量 $k''\frac{n_1}{n_2}\sin\theta_1$ 比 $k''$ 大但仍是實數（$\theta_2$ 已失去角度的幾何意義，改寫成 $\frac{n_1}{n_2}\sin\theta_1$）；$z$ 分量是純虛數，取實部只剩 $x$ 分量：

$$
\left\langle\vec{S}_{\text{折}}\right\rangle = \frac{k''}{2\mu_2\omega}\,\frac{n_1}{n_2}\sin\theta_1\left|E_{\text{折}0}\right|^2e^{-2\kappa z}\,\vec{e}_x
$$

**Step 4：化簡**（[▶ 29:35](https://youtu.be/ZncDrYxL4Vg?t=1775)–[▶ 31:05](https://youtu.be/ZncDrYxL4Vg?t=1865)）：$k'' = \omega\sqrt{\epsilon_2\mu_2}$ 代入，$\omega$ 消掉，$\sqrt{\epsilon_2}$ 在分子、$\mu_2$ 消掉一個根號在分母：

$$
\boxed{\left\langle\vec{S}_{\text{折}}\right\rangle = \frac{1}{2}\sqrt{\frac{\epsilon_2}{\mu_2}}\,\frac{n_1}{n_2}\sin\theta_1\left|E_{\text{折}0}\right|^2e^{-2\kappa z}\,\vec{e}_x}
\qquad\left(\text{全反射時；}n_2 < n_1\text{、}\sin\theta_1 > \frac{n_2}{n_1}\right)
$$

**結論**：全反射時，不管哪種直線偏振，折射波的時間平均能流**真的沿 $x$ 方向**（平行界面）。

【課堂討論】板書錯誤被學生指正了好幾次：
- [▶ 13:51](https://youtu.be/ZncDrYxL4Vg?t=831)：$x$ 分量講者自己發現寫錯，應是 $\sin\theta_2$（即 $\frac{n_1}{n_2}\sin\theta_1$）——「我亂寫，寫錯了要跟我講」。
- [▶ 18:05](https://youtu.be/ZncDrYxL4Vg?t=1085)、[▶ 28:04](https://youtu.be/ZncDrYxL4Vg?t=1684)：學生指出改寫後應出現 $\sin\theta_1$——「你講的完全正確，很好很好，這就是有專心在聽講」。
- [▶ 30:35](https://youtu.be/ZncDrYxL4Vg?t=1835)：學生指出最右邊的式子少了衰減的項 $e^{-2\kappa z}$——「很好，都有專心聽」。

【口頭】**使用前提要寫清楚**（[▶ 28:34](https://youtu.be/ZncDrYxL4Vg?t=1714)–[▶ 29:35](https://youtu.be/ZncDrYxL4Vg?t=1775)）：這個式子只適用全反射發生時，即光密到光疏（$n_2 < n_1$）且 $\sin\theta_1 > \frac{n_2}{n_1}$。從光密到光疏但入射角沒超過臨界角，一切正常，就不能用這個式子。「前提條件不成立，你代公式就代錯了。」

> 以下**不是逐字稿內容**，是依同一步驟推論的提醒：
> - **垂直 POI**：$\vec{E}_{\text{折}0} \parallel \vec{e}_y$，$\vec{E}_{\text{折}0}^*\cdot\vec{k}'' = 0$ 確實成立，上面的框式正確（與 Griffiths Prob. 9.39(f) 的「$z$ 方向平均無能量傳送」一致）。
> - **平行 POI**：$\vec{E}_{\text{折}0}$ 在 $xz$ 平面，條件是 $\vec{k}''\cdot\vec{E}_{\text{折}0} = 0$（沒有共軛），而 $\vec{E}_{\text{折}0}^*\cdot\vec{k}''$ 一般**不為零**，所以第二項不能直接丟掉。直接用 $\vec{H} \parallel \vec{e}_y$ 計算 $\frac{1}{2}\mathrm{Re}\left(\vec{E}\times\vec{H}^*\right)$：$z$ 分量是純虛數乘積，取實部為 0；$x$ 分量為正。結論「時間平均能流沿 $+x$、$z$ 方向平均為零」不變，但大小要多乘一個因子：
>   $$
>   \left\langle\vec{S}_{\text{折}}\right\rangle_{\parallel} = \frac{1}{2}\sqrt{\frac{\epsilon_2}{\mu_2}}\,\frac{n_1}{n_2}\sin\theta_1\left|E_{\text{折}0}\right|^2e^{-2\kappa z}\cdot\frac{1}{2\left(\frac{n_1}{n_2}\sin\theta_1\right)^2 - 1}\,\vec{e}_x
>   $$
>   （推導：令 $s = \frac{n_1}{n_2}\sin\theta_1$、$\vec{E}_{\text{折}0} = E\left(a\,\vec{e}_x + b\,\vec{e}_z\right)$，由 $k''_x a + i\kappa b = 0$ 得 $\left|\vec{E}_{\text{折}0}\right|^2 = \left|aE\right|^2\frac{k''^2_x + \kappa^2}{\kappa^2}$，而 $\left\langle S_x\right\rangle \propto \left|aE\right|^2\frac{k''_x\left(k''^2_x - \kappa^2\right)}{\kappa^2}$；比值 $\frac{k''^2_x - \kappa^2}{k''^2_x + \kappa^2} = \frac{1}{2s^2 - 1}$。臨界角 $s = 1$ 時因子為 1。）

---

## 4. 矛盾與化解：暫態與穩定態

[▶ 15:25](https://youtu.be/ZncDrYxL4Vg?t=925)

**矛盾**（[▶ 15:25](https://youtu.be/ZncDrYxL4Vg?t=925)–[▶ 17:33](https://youtu.be/ZncDrYxL4Vg?t=1053)）：算出 $R = 1$，所以相信 $T = 0$，憑此說「入射能量統統被反射」；但現在又明明算出全反射時折射波的能流沿 $x$ 方向，振幅隨深入指數衰減。似乎入射能量一部分反射、一部分流去 $+x$，那就不是全反射——兩者矛盾。課本有一段文字敘述（Griffiths p. 434：「transports no energy into medium 2」），很簡單，我們把矛盾解開。

**化解：區分暫態與穩定態**（[▶ 18:36](https://youtu.be/ZncDrYxL4Vg?t=1116)–[▶ 24:48](https://youtu.be/ZncDrYxL4Vg?t=1488)）：

1. 我們現在討論的是**穩定態**（steady state）。暫態（transient）與穩定態的觀念在理論力學（一）就介紹過：先處在暫態，隨著時間推移暫態很快衰減掉，時間夠大後進入穩定態。
2. **一開始**：電磁波從光密介質向光疏介質入射，還沒打到界面，沒有反射波也沒有折射波。
3. **暫態**：在某一時刻（選成 $t = 0$）打到界面。一部分電磁波透射進光疏介質，在短暫期間在那邊建立起電場，製造出沿平行界面（$+x$）方向傳播的電磁行波；同時也有反射波。這時的能量守恆的確是「入射能量一部分跑到折射波、一部分被反射」，暫態時若真的算反射係數，會**小於 1**。
4. **穩定態**：上週推導的振幅比（以及另一種偏振你筆記裡的式子）是穩定態的振幅比。到達穩定態後，不管哪種直線偏振 $R = 1$、$T = 0$，入射能量百分之百反射回來。
5. 暫態階段建立起來、沿 $+x$ 傳播的那個波**還在**，它的能量是當初入射波提供的；但到了穩定態，入射波不再建立新的，能量統統返回來。所以我們算出來 $\left\langle\vec{S}_{\text{折}}\right\rangle$ 的 $x$ 分量，是暫態時就建立起來、後來還存在的那部分——沒有矛盾。

【口頭】「我們對於能量守恆定律深具信心，因為它來自時間平移不變性；從時間平移不變性出發可以證明孤立系統能量守恆。所以我們對能量守恆深信不疑——但不迷信，凡事講道理。」（[▶ 22:16](https://youtu.be/ZncDrYxL4Vg?t=1336)、[▶ 22:46](https://youtu.be/ZncDrYxL4Vg?t=1366)）

講者在 [▶ 31:05](https://youtu.be/ZncDrYxL4Vg?t=1865)–[▶ 32:35](https://youtu.be/ZncDrYxL4Vg?t=1955) 再複述一次這個化解：一個是暫態建立起來的東西，另一方面我們講的是穩定態，所以沒有矛盾。

---

## 5. 全反射折射波性質總結；相速率與平均功率

[▶ 40:14](https://youtu.be/ZncDrYxL4Vg?t=2414)

怪事主要出現在折射波，所以集中看折射波；但因為相信能量守恆，有時「偷偷跑去看反射波的能量」（[▶ 40:14](https://youtu.be/ZncDrYxL4Vg?t=2414)、[▶ 40:44](https://youtu.be/ZncDrYxL4Vg?t=2444)）。講者只推導了一種偏振，另一種是習題。

**性質 1：沿界面傳播的表面波**（[▶ 41:15](https://youtu.be/ZncDrYxL4Vg?t=2475)–[▶ 43:18](https://youtu.be/ZncDrYxL4Vg?t=2598)）：折射波（透入疏介質的那部分）沿平行界面的 $x$ 方向傳播。座標：$x$ 沿界面、$z$ 垂直界面、$y$ 垂直黑板（POI）指進去。嚴格說它並沒有限制只出現在表面，透進去仍有沿 $+x$ 傳播的波；但振幅衰減得很快，稍微深一點就近乎零，可近似看成只在表面附近薄薄一層——所以叫**表面波**（surface wave）。沿 $x$ 方向是普通的簡諧振盪形式，和單頻均勻平面行波一模一樣。

**性質 2：振幅指數衰減**（[▶ 43:18](https://youtu.be/ZncDrYxL4Vg?t=2598)–[▶ 44:21](https://youtu.be/ZncDrYxL4Vg?t=2661)）：振幅隨透入疏介質的深度（$z$ 值，表面 $z = 0$）增加而指數衰減 $e^{-\kappa z}$。

**性質 3：$T = 0$**（[▶ 44:21](https://youtu.be/ZncDrYxL4Vg?t=2661)、[▶ 44:51](https://youtu.be/ZncDrYxL4Vg?t=2691)）：$T$ 的分子是 $\left\langle\vec{S}_{\text{折}}\cdot\vec{e}_z\right\rangle$，而 $\left\langle\vec{S}_{\text{折}}\right\rangle \parallel \vec{e}_x$，$\vec{e}_x\cdot\vec{e}_z = 0$，所以 $T = 0$。

**性質 4：和入射波有相位差（習題）**（[▶ 44:51](https://youtu.be/ZncDrYxL4Vg?t=2691)–[▶ 46:21](https://youtu.be/ZncDrYxL4Vg?t=2781)）：前面只推導了反射對入射的振幅比（絕對值 1 與相對相位角）。請依樣畫葫蘆，用上週 $\mu_1 = \mu_2$ 的結果，分析折射對入射的相對相位角；先做垂直 POI、再做平行 POI，兩種的相對相位角可能不一樣。

> 以下**不是逐字稿內容**，是垂直 POI 的推論答案：$\frac{E_{\text{折}0}}{E_{\text{入}0}} = \frac{2n_1\cos\theta_1}{n_1\cos\theta_1 + i\,n_2\sqrt{\left(\frac{n_1}{n_2}\sin\theta_1\right)^2 - 1}}$。分母的絕對值平方 $= n_1^2\cos^2\theta_1 + n_1^2\sin^2\theta_1 - n_2^2 = n_1^2 - n_2^2$，所以
> $$
> \frac{E_{\text{折}0}}{E_{\text{入}0}} = \frac{2n_1\cos\theta_1}{\sqrt{n_1^2 - n_2^2}}\,e^{-i\phi}
> $$
> 相位角正好是反射的一半（$\phi$ 同第 1 節）。

**性質 5：不是橫波**（[▶ 46:21](https://youtu.be/ZncDrYxL4Vg?t=2781)）：第 113 集講過。

**性質 6：相速率**（[▶ 46:21](https://youtu.be/ZncDrYxL4Vg?t=2781)–[▶ 47:22](https://youtu.be/ZncDrYxL4Vg?t=2842)、[▶ 49:57](https://youtu.be/ZncDrYxL4Vg?t=2997)、[▶ 50:27](https://youtu.be/ZncDrYxL4Vg?t=3027)）：沿 $+x$ 傳播，相速率（phase velocity）$v = \frac{\omega}{k''_x}$，代 $k''_x = \omega\sqrt{\epsilon_2\mu_2}\,\frac{n_1}{n_2}\sin\theta_1$（講者又寫錯一次、沒有學生更正，自己發現），$\omega$ 消掉：

$$
v = \frac{1}{\sqrt{\epsilon_2\mu_2}}\cdot\frac{1}{\frac{n_1}{n_2}\sin\theta_1}
$$

分母的因子大於 1，所以 $v$ 比 $\frac{1}{\sqrt{\epsilon_2\mu_2}}$ 小——而 $\frac{1}{\sqrt{\epsilon_2\mu_2}}$ 就是第二個介質（疏介質）中的光速。

**性質 7：沿界面傳送的平均功率（可自行計算）**（[▶ 47:22](https://youtu.be/ZncDrYxL4Vg?t=2842)–[▶ 49:24](https://youtu.be/ZncDrYxL4Vg?t=2964)）：這是暫態階段建立起來、沿 $x$ 傳送能量的波。Poynting 向量的量綱是能量／時間／面積，要算功率得乘上和 $x$ 方向垂直的面積：$z$ 方向把所有長度加起來（積分），$y$ 方向取任意長度 $L_y$。計算一點都不難，只牽涉對指數衰減因子沿 $z$ 積分。

> 以下**不是逐字稿內容**，是依上式推論的結果（垂直 POI）：
> $$
> \bar{P} = L_y\int_0^\infty\left\langle S_{\text{折},x}\right\rangle dz = L_y\cdot\frac{1}{2}\sqrt{\frac{\epsilon_2}{\mu_2}}\,\frac{n_1}{n_2}\sin\theta_1\left|E_{\text{折}0}\right|^2\cdot\frac{1}{2\kappa}
> $$

**結語**（[▶ 51:01](https://youtu.be/ZncDrYxL4Vg?t=3061)、[▶ 51:32](https://youtu.be/ZncDrYxL4Vg?t=3092)）：【口頭】「我講課速度太慢，所以花了兩節課才把全反射大體交代。」平行 POI 等較詳細的計算因時間關係都當習題；垂直 POI 的計算算是示範，「我不可能所有的計算都算了，太花時間」。

【課本補充】Griffiths Prob. 9.39（pp. 433–435）：$\tilde{\vec{E}}_T = \tilde{\vec{E}}_{0T}e^{-\kappa z}e^{i\left(kx - \omega t\right)}$，$\kappa = \frac{\omega}{c}\sqrt{\left(n_1\sin\theta_I\right)^2 - n_2^2}$、$k = \frac{\omega n_1}{c}\sin\theta_I$（Eqs. 9.201–9.202）；(d) 給出垂直入射面時的實數消逝場（Eq. 9.203），(e) 驗證 Maxwell 方程，(f) 證明 $z$ 方向平均無能量傳送。註腳 26：在附近再放一個界面，消逝波能「穿過」間隙在另一邊重組——和量子穿隧很像。

---

## 6. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 反射振幅比（⊥，$\mu_1 = \mu_2$） | $\frac{E_{\text{反}0}}{E_{\text{入}0}} = e^{-2i\phi}$ | 分子分母互為共軛 |
| 相位角 | $\phi = \arctan\frac{\sqrt{\sin^2\theta_1 - \left(n_2/n_1\right)^2}}{\cos\theta_1}$ | $\cos\theta_2$ 純虛數 |
| 反射、透射係數 | $R = 1$，$T = 0$ | $R = \left|r\right|^2$；$R + T = 1$ |
| 時間平均 | $\left\langle\vec{S}\right\rangle = \frac{1}{2}\mathrm{Re}\left(\vec{E}^*\times\vec{H}\right)$ | 只一個取共軛 |
| 折射波能流（⊥） | $\frac{1}{2}\sqrt{\frac{\epsilon_2}{\mu_2}}\frac{n_1}{n_2}\sin\theta_1\left|E_{\text{折}0}\right|^2e^{-2\kappa z}\vec{e}_x$ | $\mathrm{Re}\,\vec{k}'' = k''_x\vec{e}_x$ |
| 折射波能流（∥，推論） | 上式 $\times\frac{1}{2s^2 - 1}$，$s = \frac{n_1}{n_2}\sin\theta_1$ | $\vec{E}^*\cdot\vec{k}'' \ne 0$ |
| 矛盾化解 | 暫態建立表面波；穩定態 $R = 1$ | 能量守恆來自時間平移不變 |
| 相速率 | $v = \frac{1}{\sqrt{\epsilon_2\mu_2}}\frac{n_2}{n_1\sin\theta_1} < \frac{1}{\sqrt{\epsilon_2\mu_2}}$ | $v = \omega/k''_x$ |
| 平均功率（推論） | $\bar{P} = L_y\frac{1}{4\kappa}\sqrt{\frac{\epsilon_2}{\mu_2}}\frac{n_1}{n_2}\sin\theta_1\left|E_{\text{折}0}\right|^2$ | $\int_0^\infty e^{-2\kappa z}dz = \frac{1}{2\kappa}$ |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 複數波向量、指數衰減 | 第 115 集起：電磁波在導體中的傳播（複數波數、趨膚深度） |
| $\frac{1}{2}\mathrm{Re}\left(\vec{E}^*\times\vec{H}\right)$ | 導體中的能流、導體表面的反射 |
| 「全反射比導體反射還好」 | 導體交界面的反射係數 |

---

## 附：本集一句話總結

> **全反射時 $\cos\theta_2$ 是純虛數，反射振幅比只剩相位角 $e^{-2i\phi}$，所以 $R = 1$、$T = 0$；折射波仍有沿界面、隨深度指數衰減的時間平均能流，那是入射波在暫態階段建立的表面波，到了穩定態入射能量全部反射，兩者並不矛盾。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」5-2 錄影逐字稿（whisper large-v3-turbo，51:49）與課本 Griffiths Introduction to Electrodynamics 4th Ed. Prob. 9.39 整理。*
