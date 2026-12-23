---
course: 理論力學（一）（中興大學物理系，林立）
episode: 43
lecture: 14-3（哈密頓力學和牛頓力學的對比）
date: —
video: https://youtu.be/eehRUvHH_pg
notes: 課本 `Thornton & Marion` Ch. 7 §7.10 (pp. 265–267)
---

# 第 43 集 · 14-3：哈密頓力學和牛頓力學的對比 [▶ 影片](https://youtu.be/eehRUvHH_pg)

← 上一集：[42](42-hamiltonian-mechanics.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[44](44-hamiltonian-mechanics-examples.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 43 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（42:09，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§7.10, pp. 265–267
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「正則運動方程」聽成「政策運動方程」、「哈密頓力學」聽成「哈尼頓力學／哈密針力學／方麗頓力學／阿密頓力學／哈密頓歷史」、「拉氏力學」聽成「拉式立學／鑽石力學／拉什力學／拉斯利學／哈式力學」、「共軛動量」聽成「供額動量／共和重量／共惡動量」、「Euler–Lagrange 方程」聽成「Oil-La Grande／Boiler-Lagrange／Orile-LaGrange／Oral-la-Grange」、「慣性系」聽成「冠性系／換性系列」、「不定乘子」聽成「不定層子／不定成子」、「$\xi$」聽成「可si／cc」、「做功」聽成「做工」、「負梯度」聽成「負t度」、「向量代數」聽成「向量戰術」、「動能項」聽成「動名上」、「非保守力」聽成「保守力（31:48 老師當場口誤並立刻自行更正）」、「遑論」聽成「黃論」、「載珠弦」聽成「諸神」等。26:05–28:35、32:15–33:55 為擦寫黑板空檔，字幕出現雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 這一集延續[第 42 集](42-hamiltonian-mechanics.md)剛建立的哈密頓力學：先以三維保守力單質點驗證哈密頓方程確實等價於牛頓第二運動定律（並反過來幫助我們讀懂拉氏 EL 方程），接著用變分法把「有限制條件時的方法二」關鍵原理走完，再以**五點系統對比**哈密頓力學與牛頓力學，最後點出古典力學需要牛頓、拉氏、哈密頓三套理論的明確分工。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 能量守恆的補證與等價於牛頓第二運動定律](#1-能量守恆的補證與等價於牛頓第二運動定律)
  - [1.1 由變分法同樣可得時間全微分等於偏微分](#11-由變分法同樣可得時間全微分等於偏微分)
  - [1.2 三維單質點驗證與回看 EL 方程](#12-三維單質點驗證與回看-el-方程)
- [2. 哈密頓力學處理限制條件（方法二原理）](#2-哈密頓力學處理限制條件方法二原理)
- [3. 哈密頓力學與牛頓力學的五點對比](#3-哈密頓力學與牛頓力學的五點對比)
- [4. 古典力學三套理論的分工：牛頓、拉氏、哈密頓](#4-古典力學三套理論的分工牛頓拉氏哈密頓)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 補證 $\frac{dH}{dt} = \frac{\partial H}{\partial t}$ 與驗證哈密頓方程等價於牛二律 | [▶ 00:00](https://youtu.be/eehRUvHH_pg?t=0) | §7.10 (pp. 265–267) |
| 有限制條件（方法二）在哈密頓變分推導中的處理原則 | [▶ 12:38](https://youtu.be/eehRUvHH_pg?t=758) | 【口頭】 |
| 哈密頓力學 vs. 牛頓力學的五點對比 | [▶ 21:25](https://youtu.be/eehRUvHH_pg?t=1285) | 【口頭】（對照[第 35 集](35-analytical-vs-newtonian-mechanics.md)） |
| 牛頓、拉氏、哈密頓三套古典力學的分工定位 | [▶ 35:01](https://youtu.be/eehRUvHH_pg?t=2101) | 【口頭】 |

---

## 1. 能量守恆的補證與等價於牛頓第二運動定律

### 1.1 由變分法同樣可得時間全微分等於偏微分

[▶ 00:00](https://youtu.be/eehRUvHH_pg?t=0)

[第 42 集](42-hamiltonian-mechanics.md)用第二種方法（對 $q_l, p_l$ 獨立變分）推導哈密頓方程時，沒有順便跑出 $\dfrac{\partial H}{\partial t} = -\dfrac{\partial L}{\partial t}$。不過老師提醒：只要已經由變分法推出了哈密頓方程 $\dot q_l = \dfrac{\partial H}{\partial p_l}$、$\dot p_l = -\dfrac{\partial H}{\partial q_l}$，照樣用連鎖律一步就證出：

$$
\frac{dH}{dt} = \sum_l\left(\frac{\partial H}{\partial q_l}\dot q_l + \frac{\partial H}{\partial p_l}\dot p_l\right) + \frac{\partial H}{\partial t}
= \sum_l\left(-\dot p_l\dot q_l + \dot q_l\dot p_l\right) + \frac{\partial H}{\partial t}
= \frac{\partial H}{\partial t}
$$

因此，只要有時間平移不變性（$H$ 不顯含 $t$），一樣立刻得出 $H$ 守恆。

---

### 1.2 三維單質點驗證與回看 EL 方程

[▶ 02:09](https://youtu.be/eehRUvHH_pg?t=129)

如同在[第 34 集](34-analytical-mechanics-overview.md)對拉氏力學做過的驗證，我們以**三維空間中質量為 $m$、受一個或多個保守力作用的單質點**為例（總位能為各保守力位能線性疊加 $U\left(x, y, z\right) = \sum U_k$），驗證哈密頓方程確實等價於牛頓第二運動定律：

1. **拉氏量與共軛動量**：
   $$
   L = \frac{1}{2}m\left(\dot x^2 + \dot y^2 + \dot z^2\right) - U\left(x, y, z\right)
   $$
   $$
   p_x = \frac{\partial L}{\partial\dot x} = m\dot x, \quad p_y = m\dot y, \quad p_z = m\dot z
   \quad\Longrightarrow\quad
   \dot x = \frac{p_x}{m}, \quad \dot y = \frac{p_y}{m}, \quad \dot z = \frac{p_z}{m}
   $$
2. **計算哈密頓量 $H \equiv \sum_l \dot q_l p_l - L$**（把所有速度換成動量）[▶ 04:45](https://youtu.be/eehRUvHH_pg?t=285)：
   $$
   H = \dot x p_x + \dot y p_y + \dot z p_z - \left[\frac{1}{2}m\left(\dot x^2 + \dot y^2 + \dot z^2\right) - U\right]
   = \frac{1}{2m}\left(p_x^2 + p_y^2 + p_z^2\right) + U\left(x, y, z\right)
   = \frac{\left|\vec{p}\right|^2}{2m} + U
   $$
   果然是動能加位能（古典力學的能動量關係 $KE = p^2/2m$）。
3. **寫出六條哈密頓方程** [▶ 05:49](https://youtu.be/eehRUvHH_pg?t=349)：
   - 前三條：$\dot x = \dfrac{\partial H}{\partial p_x} = \dfrac{p_x}{m}$ 等（單純重複速度與動量關係）；
   - 後三條（真正的動力學！）：
     $$
     \dot p_x = -\frac{\partial H}{\partial x} = -\frac{\partial U}{\partial x}, \qquad
     \dot p_y = -\frac{\partial U}{\partial y}, \qquad
     \dot p_z = -\frac{\partial U}{\partial z}
     $$
     合寫成向量式即：
     $$
     \boxed{\dot{\vec{p}} = -\nabla U = \vec{F}_{\text{總保守力}}}
     $$
     這正是**牛頓第二運動定律**！於是古典力學三套理論（牛頓、拉氏、哈密頓）**兩兩等價**。

> **【口頭】學了哈密頓力學，回頭更能看懂拉氏 EL 方程！** [▶ 08:55](https://youtu.be/eehRUvHH_pg?t=535)
> 把拉氏力學的 EL 方程寫成：
> $$\frac{d}{dt}\underbrace{\left(\frac{\partial L}{\partial\dot x}\right)}_{=\,p_x} = \frac{\partial L}{\partial x}$$
> 現在知道 $\dfrac{\partial L}{\partial\dot x}$ 正是共軛動量 $p_x$，就一眼看透左邊是 $\dot p_x$、右邊是保守力 $F_x$！以後遇到**會做功的非保守力**需要「動手術」加入 EL 方程時，要加在哪一邊就更加一目了然。

---

## 2. 哈密頓力學處理限制條件（方法二原理）

[▶ 12:38](https://youtu.be/eehRUvHH_pg?t=758) 【口頭】

老師接著用[第 42 集](42-hamiltonian-mechanics.md#5-第二種推導變分)的變分推導架構，講解在哈密頓力學中如何用**方法二（不定乘子）**處理 $M$ 組**只和廣義坐標有關**的限制條件：

$$
g_j\left(q_1, \dots, q_N\right) = 0, \qquad j = 1, 2, \dots, M
$$

（若限制條件還含動量 $p_l$，道理完全一樣，依樣畫葫蘆推廣即可。）

**推導核心四步**：
1. **在限制範圍內做變分**：對任意 $\alpha$ 須滿足 $g_j\left(q_l + \alpha\eta_l\right) = 0$，故對 $\alpha$ 微分仍為零。
2. **加上「大有講究的零」** [▶ 14:43](https://youtu.be/eehRUvHH_pg?t=883)：每組限制條件配對一組不定乘子 $\lambda_j\left(t\right)$（不參與變分，不含 $\alpha$），把下面這個零加進 $\left.\dfrac{dS}{d\alpha}\right|_{\alpha=0} = 0$：
   $$
   \left.\frac{d}{d\alpha}\int dt\sum_{j=1}^{M}\lambda_j\left(t\right)g_j\left(q_l + \alpha\eta_l\right)\right|_{\alpha=0}
   = \int dt\sum_{l=1}^{N}\eta_l\sum_{j=1}^{M}\lambda_j\left(t\right)\frac{\partial g_j}{\partial q_l} = 0
   $$
3. **合併進 $\eta_l$ 的括號** [▶ 17:26](https://youtu.be/eehRUvHH_pg?t=1046)：因為 $g_j$ 不含 $p_l$，這項只併入 $\eta_l$ 對應的括號，$\xi_l$ 的括號完全不動：
   $$
   0 = \int dt\left\{
     \sum_{l=1}^{N}\eta_l\left(-\dot p_l - \frac{\partial H}{\partial q_l} + \sum_{j=1}^{M}\lambda_j\left(t\right)\frac{\partial g_j}{\partial q_l}\right)
     + \sum_{l=1}^{N}\xi_l\left(\dot q_l - \frac{\partial H}{\partial p_l}\right)
   \right\}
   $$
4. **數自由度並消括號** [▶ 18:42](https://youtu.be/eehRUvHH_pg?t=1122)：
   - 原本有 $2N$ 組變分（$N$ 組 $\eta_l$、$N$ 組 $\xi_l$），受 $M$ 組限制條件約束，**真正自由度為 $2N - M$ 組**。
   - 先用手中可自由選取的 **$M$ 組不定乘子 $\lambda_j\left(t\right)$**，把 $N$ 個 $\eta_l$ 括號裡的其中 $M$ 個選成 $0$；
   - 剩下的 $\left(N - M\right)$ 組 $\eta_l$ 與 $N$ 組 $\xi_l$ 共計 **$2N - M$ 組**，正好全是真正獨立自由的，因此其餘所有括號也必須分別為 $0$！

最終結果（由老師留給同學寫完、並於[第 44 集第 1.1 節](44-hamiltonian-mechanics-examples.md#11-方程組)正式公布）：$\dot q_l = \dfrac{\partial H}{\partial p_l}$ 不變，而 $\dot p_l = -\dfrac{\partial H}{\partial q_l} + \sum_{j=1}^{M}\lambda_j\left(t\right)\dfrac{\partial g_j}{\partial q_l}$，外加 $M$ 組限制條件 $g_j = 0$。

---

## 3. 哈密頓力學與牛頓力學的五點對比

[▶ 21:25](https://youtu.be/eehRUvHH_pg?t=1285) 【口頭】

呼應[第 35 集](35-analytical-vs-newtonian-mechanics.md)對拉氏力學的比較，老師把**哈密頓力學與牛頓力學**系統性地列出五點對比：

| 編號 | 對比內容 | 說明與老師評註 |
|---|---|---|
| **①** | **二者等價** | 哈密頓正則方程、拉氏 EL 方程與牛頓第二定律三者兩兩等價（正確答案只有一個） |
| **②** | **均只能用在慣性系中** | 與牛二律同源，最核心的前提限制 |
| **③** | **哈密頓力學可處理限制條件**（優點） | 變分推導的本質與拉氏力學完全相同，故同樣能用不定乘子處理約束並求出限制力 |
| **④** | **方程形式不變、處理純量較方便**（小優點） | 推導過程中從未限制 $q_j$ 須為直角坐標，因此 $\dot q_j = \frac{\partial H}{\partial p_j}$、$\dot p_j = -\frac{\partial H}{\partial q_j}$ 形式永遠不變，且處理純量比向量代數方便；但老師再次「打臉課本」：當初建構 $L$ 寫動能項 $KE$ 時（遇到非直角廣義坐標，先寫直角坐標再轉換）依然要付出代價，優點沒那麼誇張 |
| **⑤** | **無法處理有做功的非保守力**（缺點） | 和拉氏力學一樣，有做功的耗散力無法寫入 $H$，須以人為方式加入；至於不做功的非保守力（如純滾動靜摩擦力）會自然出現在不定乘子中（註：[▶ 31:48](https://youtu.be/eehRUvHH_pg?t=1908) 老師一時口誤說成「有做功的保守力」，當場立刻更正為「有做功的非保守力」） |

---

## 4. 古典力學三套理論的分工：牛頓、拉氏、哈密頓

[▶ 35:01](https://youtu.be/eehRUvHH_pg?t=2101) 【口頭】

最後老師總結：單純在**古典力學**範圍內，為什麼有了牛頓力學、又有了拉氏力學，還需要第三套哈密頓力學？

1. **牛頓力學**：簡單問題時「力」的物理圖像非常清楚；但遇到**有限制條件**的複雜問題，因為事先只知道限制力的幾何結果、不知道限制力的函數長相，等號右邊總力 $\sum\vec{F}$ **寫不完整**，運動方程連列都列不出來，遑論求解。
2. **拉氏力學**：用不定乘子處理限制條件，成功把**運動方程完整寫出來**了！但寫出來的方程（例如高次非線性常微分方程）往往**非常難解甚至解不出來**——方程寫完卻不會解，還是「死在半路上」。
3. **哈密頓力學**：補上最後一塊拼圖——它擁有一套**系統化的變數變換方法**（即研究所古典力學的正則變換，見[第 45 集第 3.1 節](45-poisson-brackets.md#31-古典力學理由正則變換求解運動方程)），設法透過變數變換製造出更多守恆量，藉此**求解運動方程**！

---

## 5. 一頁速查表

| 主題 | 核心式子 / 結論 | 關鍵要點 |
|---|---|---|
| 三維單質點驗證 | $H = \dfrac{p_x^2 + p_y^2 + p_z^2}{2m} + U\left(x, y, z\right) \implies \dot{\vec{p}} = -\nabla U$ | 哈密頓方程、EL 方程與牛二律**兩兩等價** |
| 反觀 EL 方程 | $\dfrac{d}{dt}\left(\dfrac{\partial L}{\partial\dot x}\right) = \dfrac{\partial L}{\partial x} \iff \dot p_x = F_x^{\text{保}}$ | 懂了 $p_x = \frac{\partial L}{\partial\dot x}$，更容易看出 EL 方程哪側是力 |
| 哈密頓方法二變分 | $\int dt\left\{\sum_l\eta_l\left(-\dot p_l - \frac{\partial H}{\partial q_l} + \sum_j\lambda_j\frac{\partial g_j}{\partial q_l}\right) + \sum_l\xi_l\left(\dot q_l - \frac{\partial H}{\partial p_l}\right)\right\} = 0$ | $M$ 組 $\lambda_j$ 消去 $M$ 個 $\eta_l$ 括號，其餘 $2N - M$ 組獨立歸零 |
| 五點對比 | ①等價 ②限慣性系 ③可解約束（優） ④純量與形式不變（小優，寫 $KE$ 仍有代價） ⑤不能自然處理做功非保守力（缺） | 與第 35 集拉氏對比完全平行 |
| 三套理論分工 | 牛頓：力直觀但寫不出約束方程 $\to$ 拉氏：寫得出約束方程但常難解 $\to$ 哈密頓：系統變數變換製造守恆量來**解方程** | 完整古典力學階梯（量子化理由續見第 45 集） |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 哈密頓力學方法二的變分原理 | [第 44 集](44-hamiltonian-mechanics-examples.md)（15-1）正式寫出完整方程組並解平面單擺（方法二）與球面擺（方法一） |
| 哈密頓系統變數變換與為何需要哈密頓力學 | [第 45 集](45-poisson-brackets.md)（15-2）引入波松括號，並進一步從**正則變換**與**量子力學量子化**兩大層面深入回答為何非有哈密頓力學不可 |
| 製造守恆量與對稱性 | 第 46 集（15-3）：對稱性與守恆律 |

---

## 附：本集一句話總結

> **哈密頓力學在慣性系中與牛頓、拉氏力學兩兩等價，承襲了處理限制條件與純量形式不變的優勢（也同有不能自然處理做功非保守力的短板），並以系統化變數變換求解方程的能力補上拉氏力學「列得出卻難解」的最後一環。**

---

*筆記依據林立教授「理論力學（一）」14-3 錄影逐字稿（whisper large-v3-turbo，42:09）、黑板影格核對與課本 `Thornton & Marion`（5th ed.）§7.10 整理。*
