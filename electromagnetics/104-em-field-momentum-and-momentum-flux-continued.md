---
course: 電磁學（三）（中興大學物理系）
episode: 104
lecture: 電磁學（三）2-1 電磁場的動量和動量流（續）
date: 2021-10-01（YouTube 上傳日）
video: https://youtu.be/_rFzJ95Qtok
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §8.2.1 Newton's Third Law in Electrodynamics（pp. 360–362）、§8.2.2–8.2.3 Maxwell's Stress Tensor / Conservation of Momentum（pp. 362–369，Eqs. 8.18–8.30）、§9.2.3 Eq. 9.64（p. 400）（PDF pp. 379–388, 419）
---

# 第 104 集 · 電磁學（三）2-1：電磁場的動量和動量流（續）——更正向量與二階張量內積的項數、動量密度 g 與 S = c²g、動量密度流張量 Tᵢⱼ 的物理意義與量綱、光壓、牛頓第三定律不成立沒什麼了不起 [▶ 影片](https://youtu.be/_rFzJ95Qtok)

← 上一集：[103（電磁場的動量和動量流）](103-em-field-momentum-and-momentum-flux.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[105（無源區中的電磁波方程）](105-wave-equation-in-source-free-region.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 104 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（26:20，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §8.2（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「向量」→ 向来（00:00）；「二階張量」→ 二届张量；「公設」→ 公社；「量綱」→ 量刚／量缸；「並向量（dyad）」→ 并向量；「物理意義」→ 物理一／物理E1；「$T_{ij}$」→ TIG；「$\epsilon_0$」→ y0；「Poynting 向量」→ 波音停向量；「靜質量」→ 净质质量；「成正比」→ 乘正比；「三三得九」→ 33得9；「$\vec{f}_L$ 剛好是零」→ 小FL的内向刚好是0（推定）；「守恆律」→ 守恒率；「積分是向量」→ 积分式向量；「舉一反二」→ 取一反二；「時變率」→ 识变率／十变率；「乘開來」→ 传开来；「面積元」→ 面积源；「法線方向」→ 发现方向；「$\vec{e}_1$」→ 1（DA111＝$da_1\vec{e}_1$）；「$x_2$ 軸」→ F2轴；「$T_{2(\,)}$ 括號」→ 从里T2挂号；「加諸」→ 加珠；「小子題」→ 小子题；「基本公設」→ 基本公式（20:50）；「牛三律」→ 牛酸氯／牛酸律／牛三绿；「$\partial\Omega$」→ Pasho Omega；「空間平移不變」→ 空间平易不变；「動量」→ 重量（23:59）；「慣性系」→ 惯性性；「對 $t$ 一微分」→ 对T 我一分；「不假思索」→ 不讲思索；「$\vec{p}_{EM}$」→ P1M（25:00）。整集無靜音幻覺字幕。

> 第二週第一堂，接續上週第三堂（第 103 集）沒講完的電磁場動量與動量流。先更正第 103 集約 `28:00–29:00`：向量與二階張量取內積，乘開共 $3\times 9 = 27$ 項，其中 $3\times 6 = 18$ 項為零、9 項不為零（不是「9 項中 3 項不為零」）。回顧：從孤立系統動量守恆（⇐ 空間平移不變性）推得電磁場的**動量密度** $\vec{g} = \epsilon_0\vec{E}\times\vec{B}$ 與**動量密度流二階張量場** $\overleftrightarrow{T}$；二階張量場的散度仍滿足散度定理。$\overleftrightarrow{T}$ 是**對稱**的，量綱和能量密度 $u_{EM}$ 一樣。**$\vec{S} = c^2\vec{g}$**：用光量子觀點，光子 $E = pc$，所以 $u = gc$；又 $S = uc$。**$T_{ij}$ 的意義**：看動量守恆式的第 1 分量，左邊只牽涉動量的第 1 分量，右邊 $da_1T_{11} + da_2T_{21} + da_3T_{31}$——右下標是被帶進／帶出的**動量分量**，左下標是**流動方向**。**光壓**：入射、反射前後垂直表面的動量變化 $\Delta p$ 除以 $\Delta t$ 得力，除以面積得光壓；完全反射比完全吸收大。**牛頓第三定律**：講者在理論力學（一）就不講它，因為地位不尊貴；尊貴的是孤立系統動量守恆。兩點電荷＋電磁場的孤立系統中 $\vec{F}_1 + \vec{F}_2 = -\frac{d\vec{p}_{EM}}{dt}$，不必為零，「牛三律不成立沒什麼了不起」。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 更正：向量與二階張量內積的項數](#1-更正向量與二階張量內積的項數)
- [2. 回顧：動量守恆、動量密度與動量密度流](#2-回顧動量守恆動量密度與動量密度流)
- [3. 為什麼 S = c²g：光量子觀點](#3-為什麼-s--c²g光量子觀點)
- [4. Tᵢⱼ 的物理意義與量綱](#4-tᵢⱼ-的物理意義與量綱)
- [5. 光壓](#5-光壓)
- [6. 牛頓第三定律不成立沒什麼了不起](#6-牛頓第三定律不成立沒什麼了不起)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 更正第 103 集 | [▶ 00:00](https://youtu.be/_rFzJ95Qtok?t=0) | Eq. 8.18（p. 363） |
| 回顧 $\vec{g}$、$\overleftrightarrow{T}$ | [▶ 01:02](https://youtu.be/_rFzJ95Qtok?t=62) | Eqs. 8.27–8.30（p. 367） |
| $\vec{S} = c^2\vec{g}$ | [▶ 06:55](https://youtu.be/_rFzJ95Qtok?t=415) | Eq. 8.29（p. 367） |
| $T_{ij}$ 的意義、量綱 | [▶ 09:31](https://youtu.be/_rFzJ95Qtok?t=571) | Eq. 8.30 後的說明（p. 367） |
| 光壓 | [▶ 17:17](https://youtu.be/_rFzJ95Qtok?t=1037) | Eq. 9.64（p. 400） |
| 牛頓第三定律 | [▶ 19:50](https://youtu.be/_rFzJ95Qtok?t=1190) | §8.2.1（pp. 360–362） |

---

## 1. 更正：向量與二階張量內積的項數

[▶ 00:00](https://youtu.be/_rFzJ95Qtok?t=0)

上週第三堂（電磁學（三）1-3，第 103 集）約第 28–29 分鐘介紹二階張量的運算規則，講到一個向量和一個二階張量取內積時說「乘開來有九項，其中只有三項不為零」——學生夠仔細的話當場應該會發現不對（[▶ 00:00](https://youtu.be/_rFzJ95Qtok?t=0)、[▶ 00:32](https://youtu.be/_rFzJ95Qtok?t=32)）。更正：

$$
\vec{a}\cdot\overleftrightarrow{T} = \left(\sum_{k}a_k\vec{e}_k\right)\cdot\left(\sum_{i,j}T_{ij}\vec{e}_i\vec{e}_j\right) = \sum_{k,i,j}a_kT_{ij}\left(\vec{e}_k\cdot\vec{e}_i\right)\vec{e}_j
$$

共有 $3\times 9 = 27$ 項；$\vec{e}_k\cdot\vec{e}_i = 0$（$k \neq i$）的有 $3\times 6 = 18$ 項，所以**不為零的是 9 項**，結果 $\sum_{i,j}a_iT_{ij}\vec{e}_j$（[▶ 00:32](https://youtu.be/_rFzJ95Qtok?t=32)、[▶ 01:02](https://youtu.be/_rFzJ95Qtok?t=62)）。

【課本補充】Griffiths Eq. 8.18（p. 363）：$\left(\vec{a}\cdot\overleftrightarrow{T}\right)_j = \sum_i a_iT_{ij}$，$\left(\overleftrightarrow{T}\cdot\vec{a}\right)_j = \sum_i T_{ji}a_i$。

---

## 2. 回顧：動量守恆、動量密度與動量密度流

[▶ 01:02](https://youtu.be/_rFzJ95Qtok?t=62)

**上週的出發點**（[▶ 01:02](https://youtu.be/_rFzJ95Qtok?t=62)、[▶ 01:35](https://youtu.be/_rFzJ95Qtok?t=95)）：從孤立系統動量守恆定律出發，推導出電磁場中儲存的動量密度表達式，以及動量流——一個複雜的二階張量表達式。孤立系統動量守恆來自**空間平移不變性**；它雖然是公設，經檢討沒有問題，所以深信不疑。

**散度定理對二階張量場也成立**（[▶ 01:35](https://youtu.be/_rFzJ95Qtok?t=95)、[▶ 02:07](https://youtu.be/_rFzJ95Qtok?t=127)）：被取散度的是二階張量場，但它的散度依然滿足散度定理（上週留的簡單習題），所以體積分可化為面積分。

**動量密度**（[▶ 02:07](https://youtu.be/_rFzJ95Qtok?t=127)–[▶ 02:38](https://youtu.be/_rFzJ95Qtok?t=158)）：小寫 $\vec{g}$——這門課不是力學，不是重力加速度，小心一點。

$$
\vec{g} = \epsilon_0\vec{E}\times\vec{B},\qquad \vec{p}_{EM} = \int_\Omega\vec{g}\,d\tau
$$

檢查量綱就是單位體積中的動量，即儲存在電磁場中的**動量密度**；體積分後是儲存在 $\Omega$ 區域電磁場中的總動量。

**動量守恆式與重新詮釋**（[▶ 02:38](https://youtu.be/_rFzJ95Qtok?t=158)–[▶ 03:42](https://youtu.be/_rFzJ95Qtok?t=222)）：得到「電磁場動量對時間的變化率的負，等於（電磁場對電荷的力）加（一項面積分）」：

$$
-\frac{d\vec{p}_{EM}}{dt} = \vec{F} + \oint_{\partial\Omega}d\vec{a}\cdot\overleftrightarrow{T}
$$

原先預期只有 $\vec{F}$ 那項，沒預期到面積分，而且它還很複雜——所以重新詮釋：這項的物理意義是**動量流**，化為面積分後「流量」的觀念更凸顯。「流量」二字加括號，因為一般流量是純量，這個流量是向量；但確實是流量的意義（[▶ 03:42](https://youtu.be/_rFzJ95Qtok?t=222)）。

**$\overleftrightarrow{T}$ 是對稱的二階張量場**（[▶ 04:12](https://youtu.be/_rFzJ95Qtok?t=252)–[▶ 05:49](https://youtu.be/_rFzJ95Qtok?t=349)）：各量都是 $\left(x, y, z, t\right)$ 的函數，所以 $\overleftrightarrow{T}$ 也是；可寫成並向量的和 $\overleftrightarrow{T} = \sum_{i,j=1}^{3}T_{ij}\vec{e}_i\vec{e}_j$。直角座標中的 $ij$ 分量仔細一看是**對稱**的：$T_{ij} = T_{ji}$。所以之後討論 $T_{ij}$ 的物理意義時，不必太斤斤計較區分它和 $T_{ji}$。

> 以下**不是逐字稿內容**，是依 Griffiths 的 Maxwell 應力張量（§8.2.2）與 Eq. 8.30 後的說明推論的（板書分量字幕未念出；第 103 集的記號以該集為準）：課本的應力張量是 $T^{\text{G}}_{ij} = \epsilon_0\left(E_iE_j - \frac{1}{2}\delta_{ij}E^2\right) + \frac{1}{\mu_0}\left(B_iB_j - \frac{1}{2}\delta_{ij}B^2\right)$，而動量流密度是 $-\overleftrightarrow{T}^{\text{G}}$。本集的動量密度流張量對應
> $$
> T_{ij} = -\epsilon_0\left(E_iE_j - \frac{1}{2}\delta_{ij}E^2\right) - \frac{1}{\mu_0}\left(B_iB_j - \frac{1}{2}\delta_{ij}B^2\right)
> $$
> 明顯對稱。

---

## 3. 為什麼 S = c²g：光量子觀點

[▶ 06:55](https://youtu.be/_rFzJ95Qtok?t=415)

再仔細看動量密度：Poynting 向量是 $\frac{1}{\mu_0}\vec{E}\times\vec{B}$，動量密度是 $\epsilon_0\vec{E}\times\vec{B}$，所以關係很簡單（[▶ 06:55](https://youtu.be/_rFzJ95Qtok?t=415)）：

$$
\vec{S} = c^2\vec{g},\qquad c^2 = \frac{1}{\mu_0\epsilon_0}
$$

為什麼成正比、比例常數是光速平方、方向相同？講者覺得最好的方法是**引入光量子理論**，把電磁場看成一粒一粒的光子（[▶ 07:26](https://youtu.be/_rFzJ95Qtok?t=446)–[▶ 09:31](https://youtu.be/_rFzJ95Qtok?t=571)）：

1. 光子靜質量為零（下學期特殊相對論會講到），能量與動量大小的關係是 $E = pc$。
2. 除以體積：每單位體積的能量＝每單位體積的動量大小乘光速，$u_{EM} = \left|\vec{g}\right|c$。
3. 上週講過：能量流的強度＝能量密度乘流速；電磁波在真空中以光速傳播，所以 $\left|\vec{S}\right| = u_{EM}c$。
4. 合起來：$\left|\vec{S}\right| = c^2\left|\vec{g}\right|$。
5. 拿掉絕對值，**為什麼連方向都一樣？想想看**：光子移動的方向不就是它的動量方向嗎？而光子在移動，不就是把能量也帶著流嗎？

【課本補充】Griffiths p. 367：Poynting 向量扮演兩個很不同的角色——$\vec{S}$ 本身是電磁場每單位面積、每單位時間輸送的能量，而 $\mu_0\epsilon_0\vec{S}$ 是儲存在場中的每單位體積動量（Eq. 8.29）；註腳說這不是巧合。

---

## 4. Tᵢⱼ 的物理意義與量綱

[▶ 09:31](https://youtu.be/_rFzJ95Qtok?t=571)

$\overleftrightarrow{T}$ 是動量流，這是廢話；要更進一步細問（[▶ 09:31](https://youtu.be/_rFzJ95Qtok?t=571)、[▶ 10:02](https://youtu.be/_rFzJ95Qtok?t=602)）：

- 它**沿著哪個方向流**？$x$、$y$ 還是 $z$？
- 它帶走的是**動量的哪個分量**？
- 三三得九，所以當然有 9 個分量。

**Step 1：簡化**（[▶ 10:34](https://youtu.be/_rFzJ95Qtok?t=634)）：為了分析方便，考慮 $\Omega$ 裡電磁場對電荷的作用剛好是零（$\vec{F} = \vec{0}$），動量守恆式剩下

$$
-\frac{d\vec{p}_{EM}}{dt} = \oint_{\partial\Omega}d\vec{a}\cdot\overleftrightarrow{T}
$$

這個守恆律是向量式：$d\vec{a}$ 和 $\overleftrightarrow{T}$ 內積得向量場，積分後是向量，有三個分量式。懂得第一個分量，就懂第二、第三個（舉一反二）（[▶ 10:34](https://youtu.be/_rFzJ95Qtok?t=634)、[▶ 11:05](https://youtu.be/_rFzJ95Qtok?t=665)）。

**Step 2：看第 1 分量**（[▶ 11:05](https://youtu.be/_rFzJ95Qtok?t=665)–[▶ 12:08](https://youtu.be/_rFzJ95Qtok?t=728)）：等式左側是電磁場動量**第 1 分量**時變率的負。依動量守恆，右側必定牽涉動量流——不管沿哪個方向流，帶走的必定是**動量的第 1 分量**。

**Step 3：把內積乘開**（[▶ 12:08](https://youtu.be/_rFzJ95Qtok?t=728)–[▶ 13:10](https://youtu.be/_rFzJ95Qtok?t=790)）：面積元是向量，方向是法線方向，$d\vec{a} = da_1\vec{e}_1 + da_2\vec{e}_2 + da_3\vec{e}_3$：

$$
-\frac{dp_{EM,1}}{dt} = \oint_{\partial\Omega}\left(da_1T_{11} + da_2T_{21} + da_3T_{31}\right)
$$

更正剛才的說法：不一定是「帶走」，也可能是「帶進來」。

**Step 4：讀出下標的意義**（[▶ 13:10](https://youtu.be/_rFzJ95Qtok?t=790)–[▶ 15:45](https://youtu.be/_rFzJ95Qtok?t=945)）：

- 三項的**右下標都是 1**：不管沿哪個方向流，帶出去或帶進來的是**動量的第 1 分量**。
- **左下標**：$da_1$ 的法線沿第 1 軸（$da_1$ 這個小面積元和 $x_1$ 軸垂直），$da_2$ 的法線沿第 2 軸，$da_3$ 的法線沿第 3 軸。所以 $T_{11}$ 是沿第 1 個方向、$T_{21}$ 是沿第 2 個方向、$T_{31}$ 是沿第 3 個方向，把動量的第 1 分量帶出去或帶進來。

$$
T_{ij}：\text{沿第 } i \text{ 個方向流動，帶進／帶出動量的第 } j \text{ 分量}
$$

例如 $T_{3\left(\ \right)}$：3 代表沿第三個方向流動，括號裡填的數字代表帶走的動量分量。因為 $T_{ij} = T_{ji}$，兩種讀法不必斤斤計較（§2）。

**Step 5：量綱為什麼和 $u_{EM}$ 一樣？**（[▶ 05:49](https://youtu.be/_rFzJ95Qtok?t=349)–[▶ 06:22](https://youtu.be/_rFzJ95Qtok?t=382)、[▶ 16:16](https://youtu.be/_rFzJ95Qtok?t=976)–[▶ 17:17](https://youtu.be/_rFzJ95Qtok?t=1037)）：$u_{EM}$ 的量綱是能量／長度³。$\overleftrightarrow{T}$ 是動量密度流，不管是二階張量、一階張量還是純量（零階張量），量綱一定是動量密度乘流速；動量乘速度是能量的量綱，再除以體積：

$$
\left[T_{ij}\right] = \frac{\text{動量}}{\text{體積}}\cdot\text{速度} = \frac{\text{能量}}{\text{體積}} = \left[u_{EM}\right]
$$

「難怪，應該的。」

---

## 5. 光壓

[▶ 17:17](https://youtu.be/_rFzJ95Qtok?t=1037)

這個主題還有兩個小問題。先講**光壓**：光照在物體上會帶給它壓力，概念非常簡單，只簡單解釋（[▶ 17:17](https://youtu.be/_rFzJ95Qtok?t=1037)–[▶ 19:50](https://youtu.be/_rFzJ95Qtok?t=1190)）：

1. 光打在物體表面上，接下來兩種可能：完全被吸收，或反射（也許全部反射，也許部分反射）。
2. 光是電磁波的一種，裡面有動量；用光量子理論看就更清楚。入射、反射前後，在垂直於表面的方向上，光（電磁場）攜帶的動量有變化 $\Delta p_\perp$。
3. 估算入射—反射過程的時間 $\Delta t$，相除取 $\Delta t \to 0$，得到加諸在電磁場（也就是光子）身上的力；它的負就是光沿垂直方向加在表面上的力。取絕對值、除以面積就是**光壓**。
4. 完全吸收時光壓相對較小；被反射、甚至完全反射時光壓相對較強。

> 以下**不是逐字稿內容**，是依 $\vec{S} = c^2\vec{g}$ 推論的：正向入射、強度 $I$（時間平均的 $\left|\vec{S}\right|$）的光，動量密度 $g = I/c^2$，$\Delta t$ 內打到面積 $A$ 的動量是 $gAc\,\Delta t$。完全吸收時 $\Delta p_\perp = gAc\,\Delta t$，光壓 $P = I/c$；完全反射時動量反向，$\Delta p_\perp$ 加倍，$P = 2I/c$。

【課本補充】Griffiths Eq. 9.64（p. 400）：光正向打在完全吸收體上，輻射壓（每單位面積的平均力）$P = \frac{1}{2}\epsilon_0E_0^2 = \frac{I}{c}$；完全反射時加倍。

---

## 6. 牛頓第三定律不成立沒什麼了不起

[▶ 19:50](https://youtu.be/_rFzJ95Qtok?t=1190)

第二個小子題講者覺得蠻重要：很多電磁學現象中，仔細檢查會發現**作用力與反作用力不成立**。很不得了嗎（[▶ 19:50](https://youtu.be/_rFzJ95Qtok?t=1190)、[▶ 20:20](https://youtu.be/_rFzJ95Qtok?t=1220)）？

【口頭】**牛頓第三定律的地位**（[▶ 20:20](https://youtu.be/_rFzJ95Qtok?t=1220)–[▶ 22:24](https://youtu.be/_rFzJ95Qtok?t=1344)）：

- 講者在理論力學（一）先講數學工具，再講「牛頓力學概說」：牛頓第一、第二定律，牛頓力學背後的基本公設（尤其著重**客觀性原則**），以及牛頓力學裡其實已經有相對論。當時就提醒學生：有沒有注意到我沒講牛頓第三定律？
- 為什麼？因為不太重視它。一般說法是「定律」，表面上和第一、第二定律並列、地位平等、很尊貴——「對不起，我不以為然。」
- **地位尊貴、可以取代牛頓第三定律的，是孤立系統動量守恆定律**；它來自空間平移不變性，這個基本公設檢查過沒問題，所以非常相信它。
- 所以在某些現象（尤其電磁學現象）中發現牛頓第三定律不成立，「這沒什麼了不起的啦」。

**例子：兩點電荷＋電磁場**（[▶ 22:54](https://youtu.be/_rFzJ95Qtok?t=1374)–[▶ 25:31](https://youtu.be/_rFzJ95Qtok?t=1531)）：剛講完電磁場中儲存有動量，馬上舉一個牛三律不成立的例子。

1. 空間區域 $\Omega$ 中有電磁場和兩個點電荷。注意現在看的**系統是包含兩個點電荷和電磁場的大系統**，並考慮它是孤立系統：邊界上也許有動量流，但在 $\partial\Omega$ 上做面積分後為零。
2. 孤立系統動量守恆（來自空間平移不變性；不迷信，凡事講道理）：
$$
\vec{p}_1 + \vec{p}_2 + \vec{p}_{EM} = \text{常數}\quad\Rightarrow\quad\frac{d\vec{p}_1}{dt} + \frac{d\vec{p}_2}{dt} + \frac{d\vec{p}_{EM}}{dt} = \vec{0}
$$
3. 整個問題相對良好的慣性系（實驗室參考系），牛頓第二定律成立，$\frac{d\vec{p}_1}{dt} = \vec{F}_1$、$\frac{d\vec{p}_2}{dt} = \vec{F}_2$：
$$
\vec{F}_1 + \vec{F}_2 = -\frac{d\vec{p}_{EM}}{dt}
$$
4. 不假思索、誤以為牛三律很尊貴的話，會以為作用力等於反作用力，$\vec{F}_1 + \vec{F}_2$ 一定為零。一定嗎？若 $\frac{d\vec{p}_{EM}}{dt} \neq \vec{0}$，兩個力加起來就不為零，作用力不等於反作用力，牛三律不成立。「牛三律成不成立有什麼了不起，重要的是孤立系統動量要守恆。」電磁學現象裡經常發現這種事。

【課本補充】Griffiths §8.2.1（pp. 360–362）：兩個分別沿 $x$、$y$ 軸等速運動的點電荷，彼此的磁力不滿足牛頓第三定律；課本指出這表示動量守恆在電動力學中危險了，解救之道是**場本身攜帶動量**——把場的動量算進去，總動量才守恆。

**收尾**（[▶ 25:31](https://youtu.be/_rFzJ95Qtok?t=1531)、[▶ 26:02](https://youtu.be/_rFzJ95Qtok?t=1562)）：上週沒講完的電磁場動量和動量流到此結束。下一個黑板開始講空間中**無源區的電磁波方程**，再求解單頻平面電磁波。

---

## 7. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 向量·二階張量 | $\vec{a}\cdot\overleftrightarrow{T} = \sum_{i,j}a_iT_{ij}\vec{e}_j$；27 項中 9 項不為零 | $\vec{e}_k\cdot\vec{e}_i = \delta_{ki}$ |
| 動量密度 | $\vec{g} = \epsilon_0\vec{E}\times\vec{B}$ | 動量守恆 ⇐ 空間平移不變 |
| 動量守恆 | $-\frac{d\vec{p}_{EM}}{dt} = \vec{F} + \oint d\vec{a}\cdot\overleftrightarrow{T}$ | 二階張量場的散度定理 |
| $\vec{S}$ 與 $\vec{g}$ | $\vec{S} = c^2\vec{g}$ | 光子 $E = pc$；$S = uc$ |
| $T_{ij}$ 意義 | 沿第 $i$ 方向流、帶動量第 $j$ 分量；$T_{ij} = T_{ji}$ | 看守恆式第 1 分量 |
| $T_{ij}$ 量綱 | 和 $u_{EM}$ 相同 | 動量密度 × 速度 |
| 光壓 | 吸收 $I/c$、全反射 $2I/c$（推論） | $\Delta p_\perp/\Delta t$ 除以面積 |
| 牛三律 | $\vec{F}_1 + \vec{F}_2 = -\frac{d\vec{p}_{EM}}{dt}$，不必為零 | 尊貴的是動量守恆 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 無源區的電磁波方程 | 第 105 集 |
| 單頻平面電磁波、強度 $I$ | 第 105 集之後 |
| $E = pc$、光子靜質量為零 | 下學期特殊相對論 |

---

## 附：本集一句話總結

> **電磁場攜帶動量密度 $\vec{g} = \epsilon_0\vec{E}\times\vec{B} = \vec{S}/c^2$（光子 $E = pc$ 的體現），動量密度流張量 $T_{ij}$ 對稱、量綱同能量密度，表示沿第 $i$ 方向輸送動量的第 $j$ 分量；光壓來自光動量的改變，而兩電荷間作用力不相等只說明場也帶走了動量——尊貴的是動量守恆，不是牛頓第三定律。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」2-1 錄影逐字稿（whisper large-v3-turbo，26:20）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §8.2、§9.2.3 整理。*
