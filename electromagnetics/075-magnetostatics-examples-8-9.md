---
course: 電磁學（二）（中興大學物理系）
episode: 75
lecture: 電磁學（二）9-2 靜磁學的例題八九
date: 2021-04-30（YouTube 上傳日）
video: https://youtu.be/OiQTenUTzTU
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.3.3 Examples 5.9–5.10（pp. 235–239）
---

# 第 75 集 · 電磁學（二）9-2：例題八（全無限長理想螺線管內外磁場完整解）與例題九（甜甜圈螺線管幾何與對稱設定）[▶ 影片](https://youtu.be/OiQTenUTzTU)

← 上一集：[074（靜磁學的例題七八）](074-magnetostatics-examples-7-8.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[076（靜磁學的例題九十）](076-magnetostatics-examples-9-10.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 75 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（51:50，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.3.3（SI 單位制）

---

## 本集概要

1. **例題八（接續第 74 集，全無限長理想螺線管內外磁場，Griffiths Example 5.9）**：
   - 先回顧藉「電流反向等價於 $z \to -z$ 翻轉」論證徑向分量 $B_s = 0$；
   - 再利用「對場點垂足 $z_0$ 的左右對稱＋畢奧—沙伐定律」（特別提醒場點與源點的圓柱單位向量 $\vec{e}_s, \vec{e}_\phi$ 並不相同！），由左右對稱微段相消 $z$ 分量後與切向向量 $\vec{e}_{\phi'}$ 取外積僅落於 $z$ 軸，嚴格證得 $B_\phi = 0$，僅留 $\vec{B} = B_z\left(s\right)\vec{e}_z$（自動滿足 $\nabla\cdot\vec{B} = 0$）；
   - 取三個矩形安培迴路（全在管外、全在管內、跨接內外）求得管外 $\vec{B} = \vec{0}$、管內均勻場 $\vec{B} = \mu_0 n I \vec{e}_z$；課堂問答精闢對比「為何無限大載流平面遠處磁場不歸零（二維無限），但無限長螺線管遠處歸零（僅一維無限）」。
2. **例題九前半（甜甜圈形狀螺線管，Griffiths Example 5.10）**：
   - 定義總匝數 $N$、每匝穩恒電流 $I$、過中心軸之輻射截面形狀相同但形狀任意的理想環形螺線管（toroidal solenoid）；
   - 建立策略：先任選場點 $\vec{r}$，再選 $x$ 軸使場點落於 $xz$ 平面（$y = 0$），運用系統相對 $xz$ 平面的左右對稱性將畢奧—沙伐積分中的源點 $\vec{r}'_{\text{左}}$ 與 $\vec{r}'_{\text{右}}$（僅方位角 $\pm\phi'$ 反號）成對配對（外積推導與安培定律求解留待第 76 集接續）。

---

## 1. 例題八（接續）：全無限長理想螺線管全空間磁場

[▶ 00:00](https://youtu.be/OiQTenUTzTU?t=0) 對應 Griffiths 4th Ed. **Example 5.9**（pp. 235–237，Figs. 5.34–5.37）。橫截面半徑 $a$、單位長度 $n$ 匝、穩恒電流 $I$ 之全無限長理想螺線管（軸線沿 $z$ 軸）。

### 1.1 前置作業：證明 $B_s = 0$ 與 $B_\phi = 0$

1. **回顧 $B_s = 0$**：將電流反號（$I \to -I$），由畢奧—沙伐定律知整個 $\vec{B}$ 反號（故 $B_s \to -B_s$）；但另一方面，螺線管 $I \to -I$ 物理上等價於將螺線管上下翻轉（$z \to -z$），對徑向分量 $B_s$ 毫無影響（$B_s \to B_s$）。兩者同時成立唯一可能是 $B_s = 0$。
2. **證明 $B_\phi = 0$（對場點垂足之左右對稱＋畢奧—沙伐定律）** [▶ 02:03](https://youtu.be/OiQTenUTzTU?t=123)：
   - 任取場點 $\vec{r} = s_0\vec{e}_s + z_0\vec{e}_z$。因螺線管無限長，系統對 $z = z_0$ 平面具左右對稱性。
   - 將畢奧—沙伐收斂積分（求和）依加法交換／結合律，將位於 $z'_{\text{左}} = z_0 + \Delta z$ 與 $z'_{\text{右}} = z_0 - \Delta z$、具有**相同方位角 $\phi'$**（相同半徑 $a$）的左右對稱微段成對合併：
     - $d\vec{r}'_{\text{左}} = d\vec{r}'_{\text{右}} = a\,d\phi'\,\vec{e}_{\phi'}$（註：講者特別叮嚀**場點與源點的 $\vec{e}_s, \vec{e}_\phi$ 不同**，須以 $\vec{e}_{s'}, \vec{e}_{\phi'}$ 嚴格區分！）；
     - 兩相對位置向量為：
       $$\vec{\mathscr{r}}_{\text{左}} = \left(s_0\vec{e}_s - a\vec{e}_{s'}\right) - \Delta z\,\vec{e}_z, \qquad \vec{\mathscr{r}}_{\text{右}} = \left(s_0\vec{e}_s - a\vec{e}_{s'}\right) + \Delta z\,\vec{e}_z$$
       且距離相等（$\mathscr{r}_{\text{左}} = \mathscr{r}_{\text{右}}$）；
     - 兩者相加後 $\pm\Delta z\,\vec{e}_z$ 正好抵消，剩餘向量 $2\left(s_0\vec{e}_s - a\vec{e}_{s'}\right)$ 與 $d\vec{r}' = a\,d\phi'\,\vec{e}_{\phi'}$ **全部平行於 $xy$ 平面（垂直於 $z$ 軸）**！
     - 兩者取外積 $d\vec{r}'\times\left(\vec{\mathscr{r}}_{\text{左}} + \vec{\mathscr{r}}_{\text{右}}\right)$ 必嚴格指向 **$\pm z$ 方向**，無任何徑向或 $\phi$ 分量！故 $B_\phi = 0$！
3. **散度資訊到位**：綜合對稱性得 $\vec{B}\left(\vec{r}\right) = B_z\left(s\right)\vec{e}_z$，代入圓柱座標散度公式得 $\nabla\cdot\vec{B} = \frac{\partial B_z\left(s\right)}{\partial z} = 0$，散度資訊已補齊。

### 1.2 三個矩形安培迴路求解內外磁場

[▶ 13:47](https://youtu.be/OiQTenUTzTU?t=827)

1. **迴路一（全在管外，兩側距軸 $d, b$ 且 $b > d > a$）**：
   兩徑向短邊與 $\vec{B} \parallel \vec{e}_z$ 垂直無貢獻，迴路未包圍任何電流（$I_S = 0$）：
   $$\oint_{L_1} \vec{B}\cdot d\vec{\ell} = \left[B_z\left(d\right) - B_z\left(b\right)\right]L = 0 \implies B_z\left(s\right) = \text{常數} \quad \left(s > a\right)$$
   令 $s \to \infty$，管外磁場必衰減至 $0$，故管外處處 $\vec{B} = \vec{0}$！
   - **課堂精彩問答（二維無限 vs. 一維無限）** [▶ 18:59](https://youtu.be/OiQTenUTzTU?t=1139)：學生發問「為何上一題無限大面電流在 $z \to \infty$ 處磁場不歸零（為常數 $\frac{1}{2}\mu_0 K$），這裡無限長螺線管在 $s \to \infty$ 處卻歸零？」講者高度讚許並點出核心：**無限大平面在二維方向無限延伸，而無限長螺線管僅在一維方向無限延伸（「不夠力」），故無窮遠處磁場必趨近於零！**
2. **迴路二（全在管內，$0 < d' < b' < a$）** [▶ 20:34](https://youtu.be/OiQTenUTzTU?t=1234)：同理未包圍電流，故管內 $B_z\left(s\right)$ 亦為常數（與 $s$ 無關的均勻場）。
3. **迴路三（跨接內外，內側在 $s < a$，長 $L$）** [▶ 22:10](https://youtu.be/OiQTenUTzTU?t=1330)：
   外側邊因 $\vec{B}_{\text{外}} = \vec{0}$ 無貢獻，兩徑向邊垂直無貢獻，迴路包圍 $n L$ 匝電流（$I_S = n L I$）：
   $$B_z\left(s\right) L = \mu_0 n L I \implies B_z\left(s\right) = \mu_0 n I$$

故全空間靜磁場（不限中軸，處處適用！）為：
$$\vec{B}\left(\vec{r}\right) = \begin{cases} \mu_0 n I \vec{e}_z, & s < a \text{（管內均勻場）} \\ \vec{0}, & s > a \text{（管外）} \end{cases}$$

（註：[▶ 25:17](https://youtu.be/OiQTenUTzTU?t=1517) 學生課間另提問關於改選不同對稱配對角度之可行性，講者回應任何能使不必要分量相消的合法重排皆可，只要論證嚴謹即可。）

---

## 2. 例題九（前半）：甜甜圈形狀螺線管的幾何與對稱設定

[▶ 29:03](https://youtu.be/OiQTenUTzTU?t=1743) 對應 Griffiths 4th Ed. **Example 5.10**（pp. 238–239，Figs. 5.38–5.39）。

### 2.1 幾何定義

- 將理想螺線管截斷後彎成首尾相接的環形（甜甜圈形狀，toroidal coil），總共緊密均勻纏繞 $N$ 匝，每匝通有穩恒電流 $I$。
- **橫截面條件**：以中心軸（$z$ 軸）向外輻射切開所得之每個半平面橫截面，其**形狀皆完全相同，但形狀本身可以任意**（不必是圓形或矩形！）。
- 俯視 $xy$ 平面可見兩個同心圓（甜甜圈之內圈與外圈），整個系統繞 $z$ 軸具有軸對稱性。

### 2.2 場點座標選取與 $xz$ 平面左右對稱配對

[▶ 39:39](https://youtu.be/OiQTenUTzTU?t=2379) 為進行安培定律的前置作業，求空間中任一點的磁場方向：
1. **先選任一場點，再選座標軸**：固定 $z$ 軸為環中心軸、原點在環中心，接著旋轉選取 $+x$ 軸方向，使得所選的場點恰好落於 **$xz$ 平面內**（即場點座標為 $\vec{r} = \left(x, 0, z\right)$，$y = 0$）。
2. **利用相對 $xz$ 平面之左右對稱性** [▶ 43:31](https://youtu.be/OiQTenUTzTU?t=2611)：
   將畢奧—沙伐積分中的源點成對配對——選取位於方位角 $+\phi'$ 的「左源點」$\vec{r}'_{\text{左}}$ 與位於方位角 $-\phi'$ 的「右源點」$\vec{r}'_{\text{右}}$（兩者具有相同的 $s'$ 與 $z'$，僅 $y'$ 座標反號！）：
   $$\vec{r}'_{\text{左}} = \left(s'\cos\phi',\; s'\sin\phi',\; z'\right), \qquad \vec{r}'_{\text{右}} = \left(s'\cos\phi',\; -s'\sin\phi',\; z'\right)$$
   兩者到場點的距離相等（$\mathscr{r}_{\text{左}} = \mathscr{r}_{\text{右}}$），僅相對位置向量 $\vec{r} - \vec{r}'$ 的 $y$ 分量反號！

（接續之外積展開、證明 $\vec{B}$ 嚴格沿 $\vec{e}_\phi$ 方向，以及套用安培定律求內外磁場，將於 [第 76 集](076-magnetostatics-examples-9-10.md) 完成。）

---

## 本集重點小結

| 主題 | 核心公式 / 結論 | 關鍵要點 |
| :--- | :--- | :--- |
| 理想螺線管前置論證 | $B_s = 0$（翻轉對稱）；$B_\phi = 0$（左右配對外積僅沿 $\vec{e}_z$） | 區分場點與源點的 $\vec{e}_s, \vec{e}_\phi$；確認 $\nabla\cdot\vec{B} = 0$ |
| 全無限長理想螺線管 | 管內 $\vec{B} = \mu_0 n I\vec{e}_z$，管外 $\vec{B} = \vec{0}$ | 一維無限故無窮遠歸零（對比二維無限大平面不歸零） |
| 甜甜圈螺線管設定 | 輻射橫截面形狀相同但任意；選 $x$ 軸使場點在 $xz$ 平面 | 以 $xz$ 平面配對 $\pm\phi'$ 源點（外積與安培求解見第 76 集） |
