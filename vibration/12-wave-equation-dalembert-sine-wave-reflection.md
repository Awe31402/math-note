---
course: 振動・波動論（京都大學全學共通科目，2012 前期，前川覺）
episode: 12
lecture: 第 12 回講義
date: 2012-07-06
video: https://youtu.be/mbPBdsSqIwk
notes: 無指定課本；章節依影片說明欄（§5 波動、§5.1、§5.2、§5.3 反射）
---

# 第 12 集 · 第 12 回：波動方程式、電磁波、d'Alembert 解、正弦波、固定端與自由端的反射 [▶ 影片](https://youtu.be/mbPBdsSqIwk)

← 上一集：[11](11-fourier-series-and-fourier-integral.md) ｜ [總目錄](README.md) ｜ 下一集：[13](13-three-dimensional-waves-superposition-and-dispersion.md) →

> **課程**：振動・波動論（Vibration and Wave Theory），京都大學全學共通科目，2012 年度前期 — 第 12 集
> **講者**：前川覺（人間・環境學研究科 教授）
> **來源**：YouTube 錄影逐字稿（1:37:14，YouTube 日語自動字幕）
> **標記說明**：
> - `【口頭】` 講者口頭補充
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「弾性体」聽成「男性体」、「張力」聽成「重力」、「流体の疎密波」聽成「粗密派」、「Coulomb」聽成「クロ／クーロ」、「磁荷」聽成「時価」、「電束密度」聽成「電測密度」、「磁束密度」聽成「時速密度」、「誘電率」聽成「有電率」、「透磁率」聽成「当時率」、「電場」聽成「バー」、「光速」聽成「高速」、「伝播」聽成「電波」、「光は波」聽成「光は涙」、「溶鉱炉」聽成「陽光路」、「窯」聽成「釜／カ」、「大論争」聽成「大論層」、「微視的」聽成「美子的」、「d'Alembert」聽成「ダランベール」（正確）、「正弦波」聽成「制限波」、「位相速度」正確、「群速度」聽成「軍速度」、「定在波」聽成「低波」、「入射波」聽成「入社波／入車波」、「応力」聽成「王力」、「自由端」聽成「自由タ」。以下正文依物理脈絡還原。

> 從這回開始進入**波動**。振動與波動本質上差不多：振動是有限範圍內偏離平衡的運動，波動是這種振動在空間中**傳播**。一維波動方程式 $\partial_t^2u - v^2\partial_x^2u = 0$ 和棒、弦、流體的方程式完全相同；Maxwell 方程式也導出同形的方程式，$v = 1/\sqrt{\varepsilon\mu}$ 恰好是光速——光就是電磁波（老師順帶講了光的波粒二象性與量子力學的誕生）。接著不用變數分離，直接證明**任何** $f\left(x - vt\right) + g\left(x + vt\right)$ 都是解（**d'Alembert 解**），意義是「形狀不變、以速度 $v$ 移動」。再看**正弦波** $A\cos\left(kx - \omega t - \phi\right)$：波數 $k = 2\pi/\lambda$、相速度 $v = \omega/k = f\lambda$；變數分離解（駐波）其實是兩個反向行進波的和（**定在波**）。最後只用 d'Alembert 解的形式推出**反射**：固定端反射時波形上下翻轉，自由端反射時不翻轉、端點跳得特別高。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. §5 波動：振動與波動](#1-5-波動振動與波動)
- [2. §5.1 一維波動方程式與波](#2-51-一維波動方程式與波)
  - [2.1 波動方程式](#21-波動方程式)
  - [2.2 電磁波：Maxwell 方程式導出的波動方程式](#22-電磁波maxwell-方程式導出的波動方程式)
  - [2.3 光是波還是粒子：量子物理的誕生](#23-光是波還是粒子量子物理的誕生)
  - [2.4 變數分離的解](#24-變數分離的解)
  - [2.5 d'Alembert 解](#25-dalembert-解)
  - [2.6 d'Alembert 解的意義：形狀不變地移動](#26-dalembert-解的意義形狀不變地移動)
- [3. §5.2 正弦波](#3-52-正弦波)
  - [3.1 正弦波的形式](#31-正弦波的形式)
  - [3.2 波長與波數](#32-波長與波數)
  - [3.3 相速度](#33-相速度)
  - [3.4 變數分離解與 d'Alembert 解的關係：定在波](#34-變數分離解與-dalembert-解的關係定在波)
- [4. §5.3 反射](#4-53-反射)
  - [4.1 a) 固定端反射](#41-a-固定端反射)
  - [4.2 b) 自由端反射](#42-b-自由端反射)
- [5. 事務聯絡](#5-事務聯絡)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 說明欄章節 |
|---|---|---|
| 振動與波動 | [▶ 00:00](https://youtu.be/mbPBdsSqIwk?t=0) | §5 波動 |
| 一維波動方程式 | [▶ 03:40](https://youtu.be/mbPBdsSqIwk?t=220) | §5.1 |
| 電磁波、光的本質 | [▶ 06:37](https://youtu.be/mbPBdsSqIwk?t=397) | 電磁波 |
| 變數分離解、d'Alembert 解 | [▶ 29:17](https://youtu.be/mbPBdsSqIwk?t=1757) | 変数分離法による解、ダランベールの解 |
| d'Alembert 解的意義 | [▶ 42:50](https://youtu.be/mbPBdsSqIwk?t=2570) | ダランベールの解の意味 |
| 正弦波與各物理量 | [▶ 55:15](https://youtu.be/mbPBdsSqIwk?t=3315) | §5.2 |
| 變數分離解與 d'Alembert 解的關係 | [▶ 1:08:46](https://youtu.be/mbPBdsSqIwk?t=4126) | 関係 |
| 反射：固定端、自由端 | [▶ 1:16:37](https://youtu.be/mbPBdsSqIwk?t=4597) | §5.3 a) 反射 |

---

## 1. §5 波動：振動與波動

[▶ 01:00](https://youtu.be/mbPBdsSqIwk?t=60)

`【口頭】` 上一回講了 Fourier 級數的一般論。進了學部還會遇到 Fourier 級數和積分，記得它們就是三角函數展開會很有幫助。今天開始講**波動**。

- **振動**：在有限範圍、有限大小的物體中，偏離平衡狀態一點點後的運動。
- **波動（波動，wave）**：振動狀態在寬廣的空間中**傳出去**——波的形狀（高度）在移動。水面的波、我的聲音以空氣疏密波傳到大家那裡都是。長笛管內的空氣在振動，那振動擴散到空間，就是波動。
- 本質上沒什麼不同。用力學系統考慮時，位移同樣由運動方程式決定，**運動方程式完全相同**。

---

## 2. §5.1 一維波動方程式與波

### 2.1 波動方程式

[▶ 03:40](https://youtu.be/mbPBdsSqIwk?t=220)

**一維波動方程式（波動方程式，wave equation）**：

$$
\frac{\partial^2u}{\partial t^2} - v^2\frac{\partial^2u}{\partial x^2} = 0
$$

和以前得到的式子完全相同：

| 系統 | $v$ |
|---|---|
| 彈性棒（第 9 回） | $\sqrt{E/\rho}$（$E$：Young 率，$\rho$：密度） |
| 弦（第 10 回） | $\sqrt{T/\sigma}$（$T$：張力，$\sigma$：線密度） |
| 流體的疏密波（第 10 回） | $\sqrt{1/\left(\kappa\rho_0\right)}$（$\kappa$：壓縮率） |

振動是微小位移時恢復力作用、拉回來又因慣性衝過頭的往復運動；波動也由完全相同的方程式描述。

### 2.2 電磁波：Maxwell 方程式導出的波動方程式

[▶ 06:37](https://youtu.be/mbPBdsSqIwk?t=397)

電磁學裡我們知道的波是**電磁波**。一年級的電磁學（物理學基礎論 B）最後學到：所有電磁現象都能用 **Maxwell 方程式**四個式子理解。

**電磁學的基本定律**（[▶ 07:30](https://youtu.be/mbPBdsSqIwk?t=450)）：

1. **電荷的 Coulomb 定律**。
2. **磁荷的 Coulomb 定律**：磁鐵同極相斥、異極相吸。
3. **Ampère 定律**：電流在周圍產生磁場——電流與磁場有關。（馬達的原理：線圈通電產生磁場，用磁場的斥力轉動。）
4. **Faraday 定律（電磁感應）**：磁場變動產生電流。例如棒磁鐵在線圈中進出 → 產生電流。這是**發電**的原理：水力、火力（鍋爐）、核能（燒開水產生蒸汽）都是用來轉渦輪，相當於讓磁鐵進出。

**電場的概念**（[▶ 11:30](https://youtu.be/mbPBdsSqIwk?t=690)）：Coulomb 定律是兩個電荷 $Q$、$Q'$ 之間與距離平方成反比的力。引入**電場** $\boldsymbol{E}$：正電荷周圍產生電場，另一個電荷感受到電場而受力 $\boldsymbol{F} = q\boldsymbol{E}$——空間中有「場」存在的想法。

**Maxwell 方程式**（微分形式，[▶ 12:30](https://youtu.be/mbPBdsSqIwk?t=750)）：

$$
\operatorname{div}\boldsymbol{D} = \rho, \qquad
\operatorname{div}\boldsymbol{B} = 0, \qquad
\operatorname{rot}\boldsymbol{H} = \boldsymbol{i} + \frac{\partial\boldsymbol{D}}{\partial t}, \qquad
\operatorname{rot}\boldsymbol{E} = -\frac{\partial\boldsymbol{B}}{\partial t}
$$

$$
\boldsymbol{D} = \varepsilon\boldsymbol{E}, \qquad \boldsymbol{B} = \mu\boldsymbol{H}
$$

- 第一式：電通密度的散度 = 電荷密度（Coulomb 定律）。
- 第二式：磁通密度的散度 = 0——自然界沒有只有 N 極或只有 S 極的東西（電荷則有單獨的正、負）。
- 第三式：Ampère 定律（$\boldsymbol{i}$ 是電流密度）。
- 第四式：Faraday 定律。
- $\varepsilon$：**介電率**；$\mu$：**透磁率**。div、rot 是向量分析的運算子，離本題太遠，省略。

**導出波動方程式**（[▶ 15:30](https://youtu.be/mbPBdsSqIwk?t=930)）：這些式子裡電場、磁場互相糾纏。用向量分析變形，可以得到只含 $\boldsymbol{E}$、只含 $\boldsymbol{H}$ 的式子。只看一維、$x$ 成分：

$$
\frac{\partial^2E_x}{\partial t^2} - \frac{1}{\varepsilon\mu}\frac{\partial^2E_x}{\partial x^2} = 0, \qquad
\frac{\partial^2H_x}{\partial t^2} - \frac{1}{\varepsilon\mu}\frac{\partial^2H_x}{\partial x^2} = 0
$$

（老師先寫成帶根號，再更正：係數是 $1/\left(\varepsilon\mu\right)$，對應 $v^2$。）

**Maxwell 的發現**（[▶ 17:30](https://youtu.be/mbPBdsSqIwk?t=1050)）：

- 這和已知的力學波動方程式**形式完全相同**，$v = 1/\sqrt{\varepsilon\mu}$。
- 波動方程式裡的 $v$ 是**波傳播的速度**（後面說明）。所以這表示電場、磁場以速度 $1/\sqrt{\varepsilon\mu}$ 在空間中傳播。
- 當時真空的 $\varepsilon$、$\mu$ 已經由實驗量出。代入計算，竟然**等於光速** $3 \times 10^8\ \mathrm{m/s}$。Maxwell 由此預言電磁場以光速傳播。
- `【口頭】` 老師說兩三年後 **Hertz** 實際放電製造電磁場的變動，在遠處捕捉到它，確認電磁場以光速在空間中傳播。

**光是電磁波**（[▶ 21:00](https://youtu.be/mbPBdsSqIwk?t=1260)）：Newton 的時代已知光會被透鏡折射、會干涉（Newton 環中反射波互相干涉而分出虹色），所以光是**波**。電磁波以光速傳播 → 反過來想，**光就是電磁波**。

- 眼睛看到的**可見光**只是電磁波某一段波長（頻率）範圍。外側是紫外線、紅外線；更短波長是 X 射線、γ 射線；更長是收音機、電視的電波。
- 光學與電磁學因此**統一**。之後講的反射、屈折，對光也一樣成立。

### 2.3 光是波還是粒子：量子物理的誕生

[▶ 23:30](https://youtu.be/mbPBdsSqIwk?t=1410)

`【口頭】` 到 1900 年左右，大家都認為光是波動現象。但出現了用波動無法說明的現象：

1. **溫度與光的顏色**：溶礦爐中燒紅的鐵、燒陶器的窯、烤麵包機，溫度升高會發紅光，再升高變白光。20 W 燈泡偏紅，100 W 偏白。陶藝家看火光顏色判斷燒得好不好。19 世紀末想用「光是電磁波」來解釋，怎麼都解釋不了。
2. **光電效應**：光照在金屬板上，電子會飛出來。但波的能量是散布在空間中的，那樣分散的能量無法集中在一個電子上把它打出來。若把光看成**粒子**，像撞球一樣把電子打飛就說得通。改變波長、強度做實驗，發現光帶有「**振動數 × Planck 常數**」的能量時一切都說得通；溫度與顏色的關係也能用光的粒子性說明。

但 Newton 環的干涉之類，用粒子圖像完全無法說明。20 世紀初爆發了「光是粒子還是波」的**大論爭**，結果誕生了和古典物理不同的體系——**量子物理學**：光**同時具有粒子與波的性質**，某些現象粒子性顯著、某些現象波動性顯著。量子力學支配原子、分子、原子核等**微觀**世界，光也由它說明。

總之：光也由和力學波動完全相同的方程式描述。

### 2.4 變數分離的解

[▶ 29:17](https://youtu.be/mbPBdsSqIwk?t=1757)

以前（第 9 回）用**變數分離**解過：假設解是「只含 $x$ 的函數 × 只含 $t$ 的函數」，得到

$$
u\left(x, t\right) = \sum_k\cos\left(kx + \phi\right)\cos\left(\omega_kt + \alpha\right)
$$

（空間、時間部分都是三角函數，再加起來。）但那是一開始就**假設**能分離；當時就說過還有別的解。

### 2.5 d'Alembert 解

[▶ 31:56](https://youtu.be/mbPBdsSqIwk?t=1916)

其實有**更一般、更簡單**的解：只要 $x$ 和 $t$ 以

$$
s = x \pm vt
$$

的組合出現，即

$$
u\left(x, t\right) = F\left(x \pm vt\right) = F\left(s\right)
$$

**不管 $F$ 是什麼函數**（不必是三角函數），都是波動方程式的解。

**驗證**（[▶ 35:00](https://youtu.be/mbPBdsSqIwk?t=2100)）：

對 $x$ 微分（$\partial s/\partial x = 1$）：

$$
\frac{\partial u}{\partial x} = \frac{dF}{ds}\frac{\partial s}{\partial x} = \frac{dF}{ds}, \qquad
\frac{\partial^2u}{\partial x^2} = \frac{d^2F}{ds^2}
$$

對 $t$ 微分（$\partial s/\partial t = \pm v$）：

$$
\frac{\partial u}{\partial t} = \pm v\frac{dF}{ds}, \qquad
\frac{\partial^2u}{\partial t^2} = v^2\frac{d^2F}{ds^2}
$$

代入：

$$
\frac{\partial^2u}{\partial t^2} - v^2\frac{\partial^2u}{\partial x^2} = v^2F'' - v^2F'' = 0
$$

所以只要寫成這種形式就滿足波動方程式，不必辛苦求解。

**正負兩種分開寫**（[▶ 40:30](https://youtu.be/mbPBdsSqIwk?t=2430)），兩者都是解，相加（線性）也是解：

$$
u\left(x, t\right) = f\left(x - vt\right) + g\left(x + vt\right)
$$

這叫 **d'Alembert 解（ダランベールの解）**。

### 2.6 d'Alembert 解的意義：形狀不變地移動

[▶ 42:50](https://youtu.be/mbPBdsSqIwk?t=2570)

$f$、$g$ 的具體形式不管，總之是解。但光這樣好像沒懂，看看它的性質就會恍然大悟。

看 $u = f\left(x - vt\right)$。$u$ 是 $x$、$t$ 兩個變數的函數。

1. 讓時間停在 $t = t_0$，$u$ 只是 $x$ 的函數，畫出這時的**波形**。在某點 $x_0$ 的值是

$$
u\left(x_0, t_0\right) = f\left(x_0 - vt_0\right)
$$

2. 經過時間 $t$ 後（時刻 $t_0 + t$），看位置 $x_0 + vt$（從 $x_0$ 移動了距離 $vt$）的值：

$$
u\left(x_0 + vt, t_0 + t\right) = f\left(x_0 + vt - v\left(t_0 + t\right)\right) = f\left(x_0 - vt_0\right) = u\left(x_0, t_0\right)
$$

$vt$ 消掉了，**值相同**。

3. 任取別的點也一樣：每一點經過時間 $t$ 都移動 $vt$、值不變 → **整個波形不變形地移動**。

移動距離 $vt$ ÷ 時間 $t$ = $v$ → **$v$ 是速度**。

> - $u = f\left(x - vt\right)$：形狀不變、以速度 $v$ 往 **$+x$ 方向**移動的波。
> - $u = g\left(x + vt\right)$：往 **$-x$ 方向**移動的波。
>
> 這裡的「波」指的就是：**某個形狀不變形地移動**。

---

## 3. §5.2 正弦波

[▶ 55:15](https://youtu.be/mbPBdsSqIwk?t=3315)

### 3.1 正弦波的形式

到上一回為止：任意連續函數都能用三角函數展開（Fourier）。所以研究波的性質時，只要好好研究**一個**三角函數的波，其餘只是相加的效果。

**正弦波（正弦波，sinusoidal wave）**：用三角函數表示、又是 d'Alembert 形式的波。只看往 $+x$ 方向的：

$$
u\left(x, t\right) = A\cos\left[k\left(x - vt\right) - \phi\right]
$$

令 $\omega = kv$：

$$
u = A\cos\left(kx - \omega t - \phi\right) = \mathrm{Re}\left[Ae^{i\left(kx - \omega t - \phi\right)}\right]
$$

### 3.2 波長與波數

[▶ 59:31](https://youtu.be/mbPBdsSqIwk?t=3571)

**相位**：$\theta = kx - \omega t - \phi$。

**波長 $\lambda$**：同一時刻，波形在空間中重複的最短長度。移動 $\lambda$ 時相位差 $2\pi$，$\cos$ 值相同：

$$
k\left(x + \lambda\right) - \omega t - \phi = \left(kx - \omega t - \phi\right) + 2\pi
\quad \Longrightarrow \quad
k\lambda = 2\pi, \qquad \lambda = \frac{2\pi}{k}
$$

**波數（波数，wave number）**：

$$
k = \frac{2\pi}{\lambda}
$$

- 把 $2\pi$ 看成一段長度：$k$ 就是長度 $2\pi$ 中**有幾個波長 $\lambda$ 的波**——像波的「密度」。
- 嚴格說，用 $1/\lambda$（每 1 m 有幾個波）更合理；但物理上 $2\pi$ 很麻煩，所以用「$2\pi$ 長度中的波數」這個定義。
- 量綱：$\mathrm{m}^{-1}$。之後常常出現，請記住 $k = 2\pi/\lambda$。

### 3.3 相速度

[▶ 1:04:30](https://youtu.be/mbPBdsSqIwk?t=3870)

由 d'Alembert 解，速度就是「同樣高度的地方」移動的速度。對三角函數來說，相位 $\theta$ 保持常數，高度就不變：

$$
kx - \omega t - \phi = \text{const}
$$

對 $t$ 微分：

$$
k\frac{dx}{dt} - \omega = 0 \quad \Longrightarrow \quad v = \frac{dx}{dt} = \frac{\omega}{k}
$$

這是**相位相同的地方**移動的速度，叫**相速度（位相速度，phase velocity）**。

- 波還有另一種速度——**群速度**，之後再講。目前的情況兩者相同；之後會出現不同的情形，所以這裡嚴格地稱它為相速度。這就是以前學的「波速」。
- 高中學的「波速 = 振動數 × 波長」：$\omega = 2\pi f$、$k = 2\pi/\lambda$，

$$
v = \frac{\omega}{k} = \frac{2\pi f}{2\pi/\lambda} = f\lambda
$$

### 3.4 變數分離解與 d'Alembert 解的關係：定在波

[▶ 1:08:46](https://youtu.be/mbPBdsSqIwk?t=4126)

變數分離得到的一個解（報告也要用這種方法求）：

$$
\cos\left(kx + \phi\right)\cos\left(\omega t + \alpha\right)
$$

用積化和差：

$$
= \frac{1}{2}\left[\cos\left(kx + \omega t + \phi + \alpha\right) + \cos\left(kx - \omega t + \phi - \alpha\right)\right]
$$

把常數合併成 $\phi_1 = \phi + \alpha$、$\phi_2 = \phi - \alpha$，提出 $k$：

$$
= \frac{1}{2}\left[\cos\left(k\left(x + \frac{\omega}{k}t\right) + \phi_1\right) + \cos\left(k\left(x - \frac{\omega}{k}t\right) + \phi_2\right)\right]
$$

- 第一項：d'Alembert 形式，$v = \omega/k$，往 **$-x$ 方向**的波。
- 第二項：往 **$+x$ 方向**的波，速度相同。
- 兩者振幅相同，相加再乘 $\frac{1}{2}$。

**意義**（[▶ 1:14:30](https://youtu.be/mbPBdsSqIwk?t=4470)）：左邊的式子是 $\cos\left(kx + \phi\right)$ 的形狀、整體以 $\cos\omega t$ 上下振動（每點的振幅以 $\cos\omega t$ 變化）——這就是振動狀態。它等於**同樣的波從右、從左各一個相向而行，重疊在一起**。

這種不前進、只在原地上下振動的波叫**定在波（定在波，standing wave）**。從波的觀點看，振動狀態就是「立著一個定在波」。

---

## 4. §5.3 反射

[▶ 1:16:37](https://youtu.be/mbPBdsSqIwk?t=4597)

只用 d'Alembert 解的形式，就能推出波的反射性質。

設定：$x$ 軸，波從左邊入射，在 $x = 0$ 的壁反射回來。例如我的聲音（空氣的疏密波）碰到牆壁反射、水波碰到岸壁反射。

### 4.1 a) 固定端反射

[▶ 1:20:41](https://youtu.be/mbPBdsSqIwk?t=4841)

**固定端**：在壁那裡完全不發生位移。

- 入射波往右：$u_I\left(x, t\right) = f\left(x - vt\right)$。
- 反射波往左，形式未知：$u_R\left(x, t\right) = g\left(x + vt\right)$。求 $g$。

我們聽聲音時分不出是反射波還是直接波，**實際觀測到的是兩者之和**：

$$
u\left(x, t\right) = f\left(x - vt\right) + g\left(x + vt\right)
$$

**固定端條件**：$x = 0$ 時所有時刻位移為 0：

$$
f\left(-vt\right) + g\left(vt\right) = 0 \quad \Longrightarrow \quad g\left(vt\right) = -f\left(-vt\right)
$$

$g$ 的形式必須對任意 $s$ 成立：

$$
g\left(s\right) = -f\left(-s\right)
$$

所以

$$
u_R\left(x, t\right) = g\left(x + vt\right) = -f\left(-x - vt\right) = -u_I\left(-x, t\right)
$$

**圖像**（[▶ 1:24:00](https://youtu.be/mbPBdsSqIwk?t=5040)）：

- 反射波 = 把入射波**以 $x = 0$ 為鏡面左右翻過去，再上下翻轉**。
- 實際觀測的只是 $x < 0$ 的區域。入射波（往右）不變形地走進「牆裡」，翻轉的反射波（往左）從牆裡走出來。
- 兩者相加：在 $x = 0$ 處一正一負互相抵消，觀測到的波在牆邊被折下去到 0——滿足「端點不動」的邊界條件。
- 時間再往後，觀測到的波變成上下翻轉、往左回來。

> **固定端反射：波形上下翻轉（相位反轉）**。

### 4.2 b) 自由端反射

[▶ 1:28:32](https://youtu.be/mbPBdsSqIwk?t=5312)

**自由端**：端點的**應力**為 0。應力 $= E\,\partial u/\partial x$（棒的情形），所以

$$
\left.\frac{\partial u}{\partial x}\right|_{x=0} = 0
$$

$$
\left.\frac{\partial f\left(x - vt\right)}{\partial x}\right|_{x=0} + \left.\frac{\partial g\left(x + vt\right)}{\partial x}\right|_{x=0} = f'\left(-vt\right) + g'\left(vt\right) = 0
$$

（$\partial f/\partial x = df/ds$，記為 $f'$。）所以對任意 $s$：

$$
g'\left(s\right) = -f'\left(-s\right)
$$

積分（$\frac{d}{ds}f\left(-s\right) = -f'\left(-s\right)$）：

$$
g\left(s\right) = f\left(-s\right) + C
$$

入射波為 0 時反射波也必須為 0，所以積分常數 $C = 0$：

$$
g\left(s\right) = f\left(-s\right), \qquad u_R\left(x, t\right) = f\left(-x - vt\right) = u_I\left(-x, t\right)
$$

**圖像**（[▶ 1:33:00](https://youtu.be/mbPBdsSqIwk?t=5580)）：

- 反射波 = 入射波**只左右翻過去**（不上下翻轉）。
- 入射波的峰到達端點時，入射與反射相加，端點**跳得特別高**。
- 例如在一條繩子上甩出一個波，另一端沒人拿著，那一端會「啪」地大大跳起來。
- 反射回來的波：**山還是山**。和固定端不同。

> **自由端反射：波形不翻轉；端點位移加倍**。

---

## 5. 事務聯絡

[▶ 1:35:30](https://youtu.be/mbPBdsSqIwk?t=5730)

`【口頭】`

- 發回上週報告的答案。
- 上週點名時剛好缺席的人，今天來簽名（上週簽過的人不用）。
- 老師明天起出國參加國際會議，**下週停課**，再下週上課。

---

## 6. 一頁速查表

**波動方程式**：$\partial_t^2u - v^2\partial_x^2u = 0$；棒 $\sqrt{E/\rho}$、弦 $\sqrt{T/\sigma}$、流體 $\sqrt{1/\left(\kappa\rho_0\right)}$、電磁波 $1/\sqrt{\varepsilon\mu} = c \approx 3 \times 10^8\ \mathrm{m/s}$。

**Maxwell 方程式**：$\operatorname{div}\boldsymbol{D} = \rho$，$\operatorname{div}\boldsymbol{B} = 0$，$\operatorname{rot}\boldsymbol{H} = \boldsymbol{i} + \partial_t\boldsymbol{D}$，$\operatorname{rot}\boldsymbol{E} = -\partial_t\boldsymbol{B}$；$\boldsymbol{D} = \varepsilon\boldsymbol{E}$，$\boldsymbol{B} = \mu\boldsymbol{H}$。

**d'Alembert 解**

$$
u = f\left(x - vt\right) + g\left(x + vt\right)
$$

關鍵一步：$s = x \pm vt$ ⇒ $\partial_x^2u = F''$，$\partial_t^2u = v^2F''$。意義：$u\left(x_0 + vt, t_0 + t\right) = u\left(x_0, t_0\right)$ → 形狀不變、速度 $v$（$f$ 往 $+x$，$g$ 往 $-x$）。

**正弦波**

$$
u = A\cos\left(kx - \omega t - \phi\right), \qquad k = \frac{2\pi}{\lambda}\ \left(\mathrm{m}^{-1}\right), \qquad v = \frac{\omega}{k} = f\lambda\ \text{（相速度）}
$$

**定在波**：$\cos\left(kx + \phi\right)\cos\left(\omega t + \alpha\right) = \frac{1}{2}\left[\cos\left(k\left(x + vt\right) + \phi_1\right) + \cos\left(k\left(x - vt\right) + \phi_2\right)\right]$。

**反射**（入射 $f\left(x - vt\right)$，壁在 $x = 0$）

| | 邊界條件 | 反射波 | 特徵 |
|---|---|---|---|
| 固定端 | $u\left(0, t\right) = 0$ | $u_R\left(x, t\right) = -u_I\left(-x, t\right)$ | 上下翻轉 |
| 自由端 | $\partial_xu\left(0, t\right) = 0$ | $u_R\left(x, t\right) = u_I\left(-x, t\right)$ | 不翻轉，端點加倍 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 一維正弦波 $e^{i\left(kx - \omega t\right)}$ | 第 13 回三維平面波 $e^{i\left(\boldsymbol{k}\cdot\boldsymbol{r} - \omega t\right)}$、三維波動方程式 |
| 相速度 $\omega/k$ | 第 13 回分散關係 $\omega\left(k\right)$；第 14 回群速度 |
| d'Alembert 解「形狀不變」 | 第 13 回有分散時形狀會變 |
| 定在波 | 第 14 回音階（弦的基準振動） |

---

## 附：本集一句話總結

> **波動方程式的解就是「任何形狀以速度 $v$ 不變形地移動」的 $f\left(x - vt\right) + g\left(x + vt\right)$；Maxwell 方程式導出同樣的方程式，速度正是光速，所以光是電磁波；正弦波的相速度 $v = \omega/k = f\lambda$，駐波是兩個反向波之和，固定端反射翻轉、自由端反射不翻轉。**

---

*筆記依據前川覺「振動・波動論」第 12 回講義錄影逐字稿（YouTube 日語自動字幕，1:37:14）整理。板書影格因 YouTube 存取限制本次未核對。*
