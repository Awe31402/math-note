---
course: 電磁學（二）（中興大學物理系）
episode: 100
lecture: 電磁學（二）15-3（後半）感應互感與自感
date: 2021-06-10（YouTube 上傳日）
video: https://youtu.be/iAWUNe7vCiQ
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §7.2.3 Inductance（pp. 321–327，Eqs. 7.22–7.29）、§7.2.4 Energy in Magnetic Fields（pp. 328–330，Eqs. 7.30–7.35）（PDF pp. 340–349）
---

# 第 100 集 · 電磁學（二）15-3（後半）：感應、互感與自感——Neumann 公式與互感的平等性、純幾何量、多迴路疊加、自感是正實數與「惰性」、RLC 電路與阻尼振子的對照、儲存在磁場中的能量 [▶ 影片](https://youtu.be/iAWUNe7vCiQ)

← 上一集：[099（進入時變場的情況）](099-time-varying-fields-and-faraday-law.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[101（電磁學（三）開場白）](101-em3-introduction-and-maxwell-uniqueness.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 100 集（電磁學（二）最後一集）
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（20:57，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §7.2.3–7.2.4（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：**`00:00–00:30` 只有「法拉第定律」四個字**，開場（大概是兩個封閉迴路 $L_1$、$L_2$ 的設定）沒有字幕，筆記從 `00:30` 起。「$\Phi$（磁通量）」→ F（F21、F2E、F12）；「$\mathcal{E}$（電動勢）」→ Y（Y12、Y13、Y杆＝$\mathcal{E}_{\text{感}}$）；「$\Phi_M$」→ VM／Vm；「時變」→ 十遍／十变／识变；「畢奧—沙伐」→ 比尔沙瓦／BioSava；「互感」→ 护感；「感應係數」→ 感应系数（老師亦稱「感應」）；「$\vec{A}_1$、$I_1$」→ AE、IE；「倒三角算符，右下角寫一個 2」→ 到三角算幅 右小角写一个2；「旋度定理」→ 旋渡定理；「可正可負」→ 可振可负；「靜磁學」→ 进词学；「參考系」→ 参考区；「電動勢」→ 电动式／电动时／电动室；「自感」→ 自改；「法拉第」→ 法拉底；「正實數」→ 正式数；「楞次」→ 冷次；「有阻尼」→ 由阻尼；「簡諧振子」→ 减斜阵子／解节阵子；「合乎虎克定律」→ 和乎虎克定律；「$L$ 如果是零」→ L如果是零正；「儲存在」→ 出生在；「磁荷」→ 此刻；「$\vec{J}$」→ GA（18:12 前）；「靜磁情況」→ 进次情况；「恆等式」→ 横等式；「推導」→ 吹道；「電場」→ 电厂；「守恆」→ 手动。另外 `07:15` 字幕「$\mathcal{E}_{12}$ 加上 $\mathcal{E}_{23}$」依上下文應為 $\mathcal{E}_{12} + \mathcal{E}_{13}$。整集無靜音幻覺字幕。

> 法拉第定律在封閉迴路中的具體呈現。**互感**：迴路 $L_1$ 的電流 $I_1$ 產生 $\vec{B}_1$，穿過 $L_2$ 造成磁通量 $\Phi_{21}$（下標從右往左讀）；畢奧—沙伐定律保證 $\Phi_{21} \propto I_1$，比例常數定義為互感係數 $M_{21}$。代 $\vec{B}_1 = \nabla\times\vec{A}_1$、旋度定理、$\nabla\cdot\vec{A}_1 = 0$ 的 $\vec{A}_1$，得 $M_{21} = \frac{\mu_0}{4\pi}\oint\oint\frac{d\vec{l}_1\cdot d\vec{l}_2}{\left|\vec{r}_2 - \vec{r}_1\right|}$：1 和 2 地位平等，所以 $M_{21} = M_{12}$（靜磁學的平等性又出來了）；它是**純幾何量**，可正可負。時變時，迴路固定，$\mathcal{E}_2 = -M_{21}\frac{dI_1}{dt}$；多個迴路可線性疊加。**自感**：$\Phi = LI$，$L$ 一定是**正實數**（想想看為什麼；方向用右手定則聯繫）；$\mathcal{E} = -L\frac{dI}{dt}$，負號就是楞次定律：線路抗拒改變，是一種「慣性」（說難聽一點是惰性）。所以 RLC 電路中 $L$ 的數學地位相當於阻尼振子的慣性質量，$R$ 相當於阻尼，$1/C$ 相當於彈簧常數 $m\omega_0^2$；接通電源後電流增長到 $\mathcal{E}/R$，$L$ 越大越慢。**磁場能量**：磁力不做工，能量從哪來？是外界抵抗感應電動勢做工。$W = \frac{1}{2}LI^2 = \frac{1}{2}I\Phi = \frac{1}{2}\int\vec{A}\cdot\vec{J}\,d\tau = \frac{1}{2\mu_0}\int_{\text{全空間}}B^2\,d\tau$，依全宇宙能量守恆，這就是儲存在磁場中的能量；過程中用到時變磁場仍無源（自然界尚未找到磁荷）。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 互感係數：Neumann 公式與平等性](#1-互感係數neumann-公式與平等性)
- [2. 互感：時變情況與多迴路疊加](#2-互感時變情況與多迴路疊加)
- [3. 自感：正實數、楞次定律與慣性](#3-自感正實數楞次定律與慣性)
- [4. RLC 電路與阻尼振子的對照](#4-rlc-電路與阻尼振子的對照)
- [5. 儲存在磁場中的能量](#5-儲存在磁場中的能量)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 互感係數、Neumann 公式、$M_{21} = M_{12}$ | [▶ 00:30](https://youtu.be/iAWUNe7vCiQ?t=30) | Eqs. 7.22–7.24（pp. 322–323） |
| 互感、多迴路 | [▶ 05:09](https://youtu.be/iAWUNe7vCiQ?t=309) | Eq. 7.25（p. 324） |
| 自感、楞次定律、慣性 | [▶ 07:45](https://youtu.be/iAWUNe7vCiQ?t=465) | Eqs. 7.26–7.27（p. 324）、p. 325 |
| RLC 與阻尼振子 | [▶ 10:51](https://youtu.be/iAWUNe7vCiQ?t=651) | Eq. 7.29（p. 326） |
| 磁場能量 | [▶ 13:30](https://youtu.be/iAWUNe7vCiQ?t=810) | Eqs. 7.30–7.35（pp. 328–330） |

---

## 1. 互感係數：Neumann 公式與平等性

[▶ 00:30](https://youtu.be/iAWUNe7vCiQ?t=30)

**設定**（[▶ 00:30](https://youtu.be/iAWUNe7vCiQ?t=30)、[▶ 01:00](https://youtu.be/iAWUNe7vCiQ?t=60)）：封閉迴路 $L_1$ 通電流 $I_1$，產生磁場 $\vec{B}_1$（萬一 $I_1$ 不是穩恆電流，這會是時變的，沒關係）。磁力線穿過以 $L_2$ 為邊界的面，造成 $L_2$ 的磁通量 $\Phi_{21}$（右下角表示磁通量的小 $M$ 就不寫了）。

- 下標**從右往左讀**：第一個迴路產生的磁場，通過第二個迴路所造成的磁通量。
- 當然也有 $\Phi_{12}$——互相嘛，所以才叫**互感**（mutual inductance）。

**Step 1：$\Phi_{21} \propto I_1$**（[▶ 01:31](https://youtu.be/iAWUNe7vCiQ?t=91)、[▶ 02:03](https://youtu.be/iAWUNe7vCiQ?t=123)）：

$$
\Phi_{21} \equiv \int_{S_2}\vec{B}_1\left(\vec{r}_2\right)\cdot d\vec{a}_2
$$

$\vec{B}_1$ 要在 $\vec{r}_2$ 取值。根據畢奧—沙伐定律，$\vec{B}_1 \propto I_1$，所以 $\Phi_{21} \propto I_1$。比例常數定義為**互感係數** $M_{21}$（從右往左讀：$L_1$ 去感應 $L_2$；也有 $M_{12}$，懂得 $M_{21}$ 自然就懂得 $M_{12}$）：

$$
\Phi_{21} = M_{21}I_1
$$

**Step 2：「聰明一點」，代 $\vec{B}_1 = \nabla_2\times\vec{A}_1$**（[▶ 02:34](https://youtu.be/iAWUNe7vCiQ?t=154)、[▶ 03:06](https://youtu.be/iAWUNe7vCiQ?t=186)）：$\nabla_2$ 右下角的 2 表示對 $\vec{r}_2$ 的三個分量偏微分。用旋度定理化成沿 $L_2$ 的線積分，再代散度為零的 $\vec{A}_1$ 表達式：

$$
\Phi_{21} = \int_{S_2}\left(\nabla_2\times\vec{A}_1\right)\cdot d\vec{a}_2 = \oint_{L_2}\vec{A}_1\left(\vec{r}_2\right)\cdot d\vec{l}_2,\qquad
\vec{A}_1\left(\vec{r}_2\right) = \frac{\mu_0 I_1}{4\pi}\oint_{L_1}\frac{d\vec{l}_1}{\left|\vec{r}_2 - \vec{r}_1\right|}
$$

**Step 3：$I_1$ 消掉**（[▶ 03:06](https://youtu.be/iAWUNe7vCiQ?t=186)）：

$$
M_{21} = \frac{\mu_0}{4\pi}\oint_{L_1}\oint_{L_2}\frac{d\vec{l}_1\cdot d\vec{l}_2}{\left|\vec{r}_2 - \vec{r}_1\right|}
$$

**平等性**（[▶ 03:36](https://youtu.be/iAWUNe7vCiQ?t=216)）：「看得太清楚了」，1 和 2 完全地位平等，所以一定

$$
M_{21} = M_{12}
$$

所以才叫「互」——相互、互相、地位平等。平等性又在互感這裡出來了（第 097 集預告的內容）。

**純幾何量**（[▶ 03:36](https://youtu.be/iAWUNe7vCiQ?t=216)–[▶ 04:39](https://youtu.be/iAWUNe7vCiQ?t=279)）：$M_{12} = M_{21}$ 的數值可正可負，但它是一個**純幾何量**：

- 兩個線積分各自帶進 $L_1$、$L_2$ 的**形狀**因素；
- 分母帶進兩者**相對距離**的因素；
- 內積 $d\vec{l}_1\cdot d\vec{l}_2$ 帶進兩者**相對方位**的因素。

除了這些幾何因素之外，沒有別的東西進來。「這點很重要。」

**等電流時通量相等**（[▶ 04:39](https://youtu.be/iAWUNe7vCiQ?t=279)）：如果 $L_1$、$L_2$ 都通穩恆電流、強度都是 $I$，因為 $M_{21} = M_{12}$，就有 $\Phi_{21} = \Phi_{12}$——又是靜磁學的平等性。

【課本補充】Griffiths Eq. 7.23 稱為 **Neumann 公式**（p. 322）。課本強調：$M_{21}$ 是純幾何量，只和兩迴路的大小、形狀、相對位置有關；$M_{21} = M_{12}$（Eq. 7.24）是「驚人的結論」——不管形狀、位置如何，電流 $I$ 繞 1 時穿過 2 的通量，等於同樣電流繞 2 時穿過 1 的通量，所以下標可以拿掉，都叫 $M$。

---

## 2. 互感：時變情況與多迴路疊加

[▶ 05:09](https://youtu.be/iAWUNe7vCiQ?t=309)

既然要「感」，一定是時變情況，不會是穩恆電流（[▶ 05:09](https://youtu.be/iAWUNe7vCiQ?t=309)）。讓 $L_1$、$L_2$ 的電流變成時變，看 $L_1$ 感應 $L_2$（反過來一樣）。$\Phi_{21} = M_{21}I_1$ 是時變的，馬上代法拉第定律（[▶ 05:40](https://youtu.be/iAWUNe7vCiQ?t=340)）：

$$
\mathcal{E}_{21} = -\frac{d\Phi_{21}}{dt} = -M_{21}\frac{dI_1}{dt},\qquad
\mathcal{E}_{12} = -M_{12}\frac{dI_2}{dt}
$$

一感應二，感應出這樣的感應電動勢，因此有對應的感應電場；反過來，二感應一。

**為什麼沒微到 $M_{21}$**（[▶ 06:10](https://youtu.be/iAWUNe7vCiQ?t=370)）：因為假設封閉迴路相對實驗室參考系整個固定——位置、方向、形狀通通固定——所以 $\frac{dM_{21}}{dt} = 0$，只剩 $\frac{dI_1}{dt}$ 這一項。

**多個迴路**（[▶ 06:41](https://youtu.be/iAWUNe7vCiQ?t=401)–[▶ 07:45](https://youtu.be/iAWUNe7vCiQ?t=465)）：因為相互性、平等性，兩兩之間的感應亦如此。三個迴路 $L_1$、$L_2$、$L_3$（三個以上「大家自己舉一反 N」）：$L_1$ 會同時被 $L_2$、$L_3$ 感應，分別感應出 $\mathcal{E}_{12}$、$\mathcal{E}_{13}$。整個電磁學理論是線性的，可線性疊加：

$$
\mathcal{E}_1^{\text{總}} = \mathcal{E}_{12} + \mathcal{E}_{13} = -M_{12}\frac{dI_2}{dt} - M_{13}\frac{dI_3}{dt}
$$

（字幕說成「$\mathcal{E}_{12}$ 加上 $\mathcal{E}_{23}$」，依上下文應為 $\mathcal{E}_{13}$。）

---

## 3. 自感：正實數、楞次定律與慣性

[▶ 07:45](https://youtu.be/iAWUNe7vCiQ?t=465)

只有單一個封閉迴路也成立：**自感**（self-inductance），自己感應自己。背後的道理仍然是法拉第定律。

【口頭】再次強調：我沒有推導出法拉第定律，那是大量實驗數據歸納出來的經驗定律，或者說是基本公設（[▶ 07:45](https://youtu.be/iAWUNe7vCiQ?t=465)、[▶ 08:15](https://youtu.be/iAWUNe7vCiQ?t=495)）。

**定義**（[▶ 08:15](https://youtu.be/iAWUNe7vCiQ?t=495)、[▶ 08:46](https://youtu.be/iAWUNe7vCiQ?t=526)）：迴路通電流產生磁場，磁力線通過以它自己為邊界的任何一個面，造成它自己的磁通量；根據畢奧—沙伐定律，這個磁通量和 $I$ 成正比：

$$
\Phi = LI
$$

**$L$ 一定是正實數——想想看為什麼**（[▶ 08:46](https://youtu.be/iAWUNe7vCiQ?t=526)、[▶ 09:18](https://youtu.be/iAWUNe7vCiQ?t=558)）：注意方向——迴路 $L$ 的方向，和計算磁通量時那個面的面元 $d\vec{a}$ 的法線方向，是用**右手定則**聯繫的。從這個方向去想。

> 以下**不是逐字稿內容**，是依本集 §5 與右手定則推論的兩個理由：
> 1. **方向**：依右手定則，電流 $I > 0$ 沿迴路方向流時，它自己產生的磁場在迴路圍住的面上主要沿 $d\vec{a}$ 的法線方向穿過，所以 $\Phi$ 與 $I$ 同號。
> 2. **能量**：§5 推出 $W = \frac{1}{2}LI^2 = \frac{1}{2\mu_0}\int B^2\,d\tau \geq 0$，而且 $I \neq 0$ 時 $\vec{B}$ 不恆為零，所以 $L > 0$。

**自感電動勢**（[▶ 09:18](https://youtu.be/iAWUNe7vCiQ?t=558)、[▶ 09:49](https://youtu.be/iAWUNe7vCiQ?t=589)）：只要是感應一定是時變情況，自感也不例外。$I$ 時變，所以它的磁場、它穿過自己曲面的磁通量都時變，代法拉第定律：

$$
\mathcal{E} = -\frac{d\Phi}{dt} = -L\frac{dI}{dt}
$$

**負號就是楞次定律**（[▶ 09:49](https://youtu.be/iAWUNe7vCiQ?t=589)–[▶ 10:51](https://youtu.be/iAWUNe7vCiQ?t=651)）：因磁通量變化而感應出來的電動勢，方向沿著抵抗磁通量變化的方向。所以線路本身的自感會**抗拒改變**（不喜歡改變）——用俗話說是一種**慣性**；講得難聽一點是**惰性**，「但是我們不要講得那麼難聽」。

【課本補充】Griffiths p. 324–325：電感（和電容一樣）是本質上為正的量；Eq. 7.27 的負號就是楞次定律，電動勢的方向會抵抗電流的任何改變，所以稱為**反電動勢**（back emf）。電感在電路中扮演的角色有點像力學中的質量：$L$ 越大，越難改變電流。

---

## 4. RLC 電路與阻尼振子的對照

[▶ 10:51](https://youtu.be/iAWUNe7vCiQ?t=651)

**終於明白了**（[▶ 10:51](https://youtu.be/iAWUNe7vCiQ?t=651)–[▶ 12:24](https://youtu.be/iAWUNe7vCiQ?t=744)）：大一下普通物理介紹過 RLC 電路方程；大二必修理論力學（一）課本第三章學過有阻尼的一維簡諧振子運動方程。RLC 電路方程裡的自感 $L$，數學地位相當於簡諧振子的**慣性質量**。為什麼？清楚了嗎——慣性質量是慣性，$L$ 也是慣性，理所當然。連帶地：

| RLC 電路 | 有阻尼的一維簡諧振子 |
|---|---|
| 自感 $L$ | 慣性質量 $m$ |
| 電阻 $R$ | 阻尼 |
| $1/C$ | 彈簧常數 $k = m\omega_0^2$（合乎虎克定律） |

> 以下**不是逐字稿內容**，是依克希荷夫電壓定律推論的方程（板書字幕未念出）：電容上的電荷 $q$，$I = \frac{dq}{dt}$，
> $$
> L\frac{d^2q}{dt^2} + R\frac{dq}{dt} + \frac{1}{C}q = \mathcal{E}\left(t\right)
> \qquad\longleftrightarrow\qquad
> m\frac{d^2x}{dt^2} + b\frac{dx}{dt} + kx = F\left(t\right)
> $$

**接通電路時的電流**（[▶ 12:24](https://youtu.be/iAWUNe7vCiQ?t=744)、[▶ 12:59](https://youtu.be/iAWUNe7vCiQ?t=779)）：因為自感代表慣性，帶電動勢 $\mathcal{E}$ 的電路在初始時刻沒有電流，$t = 0$ 接通，若 $L > 0$，電流從 0 增加到 $\mathcal{E}/R$ 是一條漸近的曲線：$L$ 越大，達到飽和所需時間越長；$L$ 越小越短；$L$ 若是零，電流一接通就是 $\mathcal{E}/R$。

> 以下**不是逐字稿內容**，是推論的：會飽和到 $\mathcal{E}/R$ 的是沒有電容的 RL 電路（有電容時穩態電流為零）。解 $L\frac{dI}{dt} + RI = \mathcal{E}$、$I\left(0\right) = 0$ 得 $I\left(t\right) = \frac{\mathcal{E}}{R}\left(1 - e^{-Rt/L}\right)$，時間常數 $\tau = L/R$，和 Griffiths Eq. 7.29（p. 326）一致。

**小結**（[▶ 12:59](https://youtu.be/iAWUNe7vCiQ?t=779)、[▶ 13:30](https://youtu.be/iAWUNe7vCiQ?t=810)）：這個黑板非常簡單地介紹感應——法拉第定律在封閉迴路中的具體呈現：兩個迴路互相感應（互感），或自己感應自己（自感）；自感係數 $L$ 是慣性的意思，而且一定是正實數。

---

## 5. 儲存在磁場中的能量

[▶ 13:30](https://youtu.be/iAWUNe7vCiQ?t=810)

**會不會覺得奇怪？**（[▶ 14:02](https://youtu.be/iAWUNe7vCiQ?t=842)、[▶ 14:32](https://youtu.be/iAWUNe7vCiQ?t=872)）磁力不做工，怎麼會有能量儲存在磁場中？因為外界對系統（電流迴路）做工時，要**抵抗感應電動勢**——不是磁力在做工，不要被迷惑住。

**Step 1：外界做工的功率**（[▶ 14:32](https://youtu.be/iAWUNe7vCiQ?t=872)–[▶ 15:37](https://youtu.be/iAWUNe7vCiQ?t=937)）：因為有自感，有感應出來的電動勢 $\mathcal{E}_{\text{感}}$（不要和電源本身的電動勢搞混）。外界為了繼續做工，需要抵抗 $\mathcal{E}_{\text{感}}$。$\mathcal{E}_{\text{感}}$ 是每單位電荷的能量；依電流的定義，$dt$ 時段內通過線路任一定點的電荷量是 $I\,dt$。所以外界在 $dt$ 內做的功（注意負號）：

$$
dW = -\mathcal{E}_{\text{感}}I\,dt = L\frac{dI}{dt}I\,dt
$$

（代 $\mathcal{E}_{\text{感}} = -L\frac{dI}{dt}$，負負得正。）

**Step 2：積分**（[▶ 15:37](https://youtu.be/iAWUNe7vCiQ?t=937)、[▶ 16:08](https://youtu.be/iAWUNe7vCiQ?t=968)）：假設線路相對實驗室固定、形狀也固定，$L$ 是常數；初始電流為零：

$$
W = \int_0^t LI\frac{dI}{dt'}dt' = \frac{1}{2}LI^2
$$

**Step 3：寫成 $\frac{1}{2}I\Phi$，再化成 $\vec{A}\cdot\vec{J}$**（[▶ 16:08](https://youtu.be/iAWUNe7vCiQ?t=968)–[▶ 17:40](https://youtu.be/iAWUNe7vCiQ?t=1060)）：故意把 $LI^2$ 寫成 $\left(LI\right)I$，$LI = \Phi$（回到自感的定義）。

$$
\Phi = \int_S\vec{B}\cdot d\vec{a} = \int_S\left(\nabla\times\vec{A}\right)\cdot d\vec{a} = \oint_L\vec{A}\cdot d\vec{l}
$$

這裡要注意：我沒有說現在是靜磁學，現在是時變了；但**時變磁場的散度仍然是零（無源）**——為什麼？因為自然界中還沒有找到磁荷。所以即便是時變磁場，一樣有 $\vec{B} = \nabla\times\vec{A}$，可以用旋度定理化為線積分。$I$ 乘進來，$I$ 和 $d\vec{l}$ 方向一致，轉成體電流密度 $\vec{J}$：

$$
W = \frac{1}{2}I\oint_L\vec{A}\cdot d\vec{l} = \frac{1}{2}\oint_L\vec{A}\cdot\left(I\,d\vec{l}\right) = \frac{1}{2}\int_\Omega\vec{A}\cdot\vec{J}\,d\tau = \frac{1}{2}\int_{\text{全空間}}\vec{A}\cdot\vec{J}\,d\tau
$$

「玩一個技巧」：$\vec{J} \neq \vec{0}$ 的地方是 $\Omega$，$\Omega$ 以外 $\vec{J} = \vec{0}$、被積函數為零；把一大堆零加進去沒關係，所以體積分範圍擴充到全空間。

**Step 4：代安培定律**（[▶ 17:40](https://youtu.be/iAWUNe7vCiQ?t=1060)、[▶ 18:12](https://youtu.be/iAWUNe7vCiQ?t=1092)）：外界做工從 $I = 0$ 做到 $I$，系統穩定下來，回到靜磁情況，所以 $\vec{J} = \frac{1}{\mu_0}\nabla\times\vec{B}$：

$$
W = \frac{1}{2\mu_0}\int\vec{A}\cdot\left(\nabla\times\vec{B}\right)d\tau
$$

**Step 5：恆等式＋散度定理**（[▶ 18:12](https://youtu.be/iAWUNe7vCiQ?t=1092)、[▶ 18:43](https://youtu.be/iAWUNe7vCiQ?t=1123)）：上學期講過的恆等式

$$
\nabla\cdot\left(\vec{A}\times\vec{B}\right) = \vec{B}\cdot\left(\nabla\times\vec{A}\right) - \vec{A}\cdot\left(\nabla\times\vec{B}\right)
$$

而 $\nabla\times\vec{A} = \vec{B}$，所以 $\vec{A}\cdot\left(\nabla\times\vec{B}\right) = B^2 - \nabla\cdot\left(\vec{A}\times\vec{B}\right)$：

$$
W = \frac{1}{2\mu_0}\left[\int_{\text{全空間}}B^2\,d\tau - \oint_{\text{全空間的邊界}}\left(\vec{A}\times\vec{B}\right)\cdot d\vec{a}\right]
$$

**Step 6：面積分為零**（[▶ 18:43](https://youtu.be/iAWUNe7vCiQ?t=1123)）：$\vec{A}$ 和距離的一次方成反比，$\vec{B}$ 和距離平方成反比，分母共有距離的三次方；面積元給分子兩次方，消掉後分母還剩距離的一次方。全空間的邊界遠在天邊，距離無限遠，所以這一項是零。終於推導出來：

$$
W = \frac{1}{2\mu_0}\int_{\text{全空間}}B^2\,d\tau
$$

**Step 7：能量守恆的詮釋**（[▶ 19:13](https://youtu.be/iAWUNe7vCiQ?t=1153)–[▶ 20:17](https://youtu.be/iAWUNe7vCiQ?t=1217)）：全宇宙能量守恆，外界對系統做的功反映在系統能量的增加上。一開始 $I = 0$，當然 $\vec{B} = \vec{0}$，初始能量是零，所以 $\Delta U = U_{\text{末}} - 0$，儲存在系統裡的能量就是上式。而這個表達式是 $B^2$ 對全空間積分，所以這能量是**儲存在磁場中**。

**怎麼一回事？**（[▶ 20:17](https://youtu.be/iAWUNe7vCiQ?t=1217)）是外界做工——外界為了抵抗感應電動勢做工，所以跟感應電場有關。電場會做工，磁力不做工。所以應該不會困惑：磁力真的沒有做工，但依全宇宙能量守恆，的確有能量儲存在磁場裡面。

**收尾**（[▶ 20:17](https://youtu.be/iAWUNe7vCiQ?t=1217)、[▶ 20:50](https://youtu.be/iAWUNe7vCiQ?t=1250)）：從法拉第定律講到互感、自感，再講到儲存在磁場中的能量。下課。

【課本補充】Griffiths §7.2.4（pp. 328–330）：（1）讓電路中電流流起來要花能量；這裡說的不是電阻上變成熱、無法回收的能量，而是抵抗反電動勢所做的功，這是固定的量、而且**可回收**（關掉電流時會拿回來）。（2）由 Eq. 7.35 說能量「儲存在磁場中」，每單位體積 $B^2/2\mu_0$；但看 Eq. 7.32 也可以說儲存在電流分布中，每單位體積 $\frac{1}{2}\vec{A}\cdot\vec{J}$。這只是記帳方式不同，重要的是總能量 $W$。（3）同樣解釋了「磁場本身不做功，為什麼建立磁場要花能量」。

---

## 6. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 互感係數 | $\Phi_{21} = M_{21}I_1$ | 畢奧—沙伐 ⇒ $\Phi_{21} \propto I_1$ |
| Neumann 公式 | $M_{21} = \frac{\mu_0}{4\pi}\oint\oint\frac{d\vec{l}_1\cdot d\vec{l}_2}{\left|\vec{r}_2 - \vec{r}_1\right|}$ | $\vec{B} = \nabla\times\vec{A}$、旋度定理 |
| 平等性 | $M_{21} = M_{12}$ | 公式中 1、2 地位平等 |
| 純幾何量 | 形狀、相對距離、相對方位；可正可負 | 只剩線元與距離 |
| 互感電動勢 | $\mathcal{E}_{21} = -M_{21}\frac{dI_1}{dt}$ | 迴路固定 ⇒ $\dot{M} = 0$ |
| 多迴路 | $\mathcal{E}_1 = \sum_{j \neq 1}\left(-M_{1j}\frac{dI_j}{dt}\right)$ | 線性疊加 |
| 自感 | $\Phi = LI$，$L > 0$ | 右手定則聯繫方向 |
| 自感電動勢 | $\mathcal{E} = -L\frac{dI}{dt}$ | 負號＝楞次定律＝慣性 |
| 電路類比 | $L \leftrightarrow m$，$R \leftrightarrow$ 阻尼，$1/C \leftrightarrow m\omega_0^2$ | |
| RL 接通 | $I = \frac{\mathcal{E}}{R}\left(1 - e^{-Rt/L}\right)$（推論） | $L$ 越大越慢 |
| 磁場能量 | $W = \frac{1}{2}LI^2 = \frac{1}{2}\int\vec{A}\cdot\vec{J}\,d\tau = \frac{1}{2\mu_0}\int B^2\,d\tau$ | 恆等式＋面積分 $\sim 1/r \to 0$ |
| 能量從哪來 | 外界抵抗感應電動勢（感應電場）做工 | 磁力不做工 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 法拉第定律、時變場 | 電磁學（三），第 101 集起 |
| 磁場能量 $\frac{1}{2\mu_0}\int B^2\,d\tau$ | 電磁場的能量與能量守恆（電磁學（三）） |

---

## 附：本集一句話總結

> **由 $\vec{B} = \nabla\times\vec{A}$ 得 Neumann 公式，互感 $M_{21} = M_{12}$ 是純幾何量；自感 $L$ 是正實數，$\mathcal{E} = -L\,dI/dt$ 的負號（楞次定律）讓 $L$ 扮演電路的慣性；外界抵抗感應電動勢所做的功 $\frac{1}{2}LI^2$，經恆等式化為 $\frac{1}{2\mu_0}\int B^2\,d\tau$，就是儲存在磁場中的能量——磁力本身不做工。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（二）」15-3（後半）錄影逐字稿（whisper large-v3-turbo，20:57）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §7.2.3–7.2.4 整理。*
