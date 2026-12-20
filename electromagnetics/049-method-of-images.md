---
course: 電磁學（一）（中興大學物理系）
episode: 49
lecture: 電磁學（一）17-1 虛像法
date: 2021-09-16（YouTube 上傳日）
video: https://youtu.be/JoxpROLIl-o
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.2.1–3.2.4（pp. 124–130，Example 3.2，Eqs. 3.9–3.19，Problem 3.11）（PDF pp. 143–149）
---

# 第 49 集 · 電磁學（一）17-1：虛像法（Method of Images）之原理奧秘、五大經典例題與靜電學八大解法總結 [▶ 影片](https://youtu.be/JoxpROLIl-o)

← 上一集：[048（多極展開之整理和例題）](048-multipole-expansion-summary-examples.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[050（絕緣介質的極化）](050-polarization-of-dielectrics.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 49 集（電磁學（一）壓軸）
> **講者**：中興大學物理系教授（姓名見第 1 集待確認）
> **來源**：YouTube 錄影逐字稿（1:28:46，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.2（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 常見聽錯包括「虛像法／虛像」→ 虛項法／虛上法／虛傷法／虛向法／趨向法／去上畫、「唯一性定理」→ 微信定理、「Dirichlet／Neumann」→ Directly／Neumann、「疊床架屋」→ 跌床乍污、「鏡射對稱」→ 近色對稱、「第一象限」→ 第一上線、「聯集符號」→ 連幾符號、「角平分線」→ 找平分線、「距離 $d, D, d_1, d_2$」→ 小低／大低／大敵／小第一／小D2、「$\tilde{q}$（$q$ tilde）」→ QTWT／Q推頭／Q吹頭／Q推特、「餘弦定理」→ 余弦定理、「複變函數」→ 負變函數、「Erwin Kreyszig」→ Irvin Kreisig、「增根」→ 增根、「畫蛇添足」→ 畫舌天族、「$\frac{1}{4\pi\epsilon_0}$」→ 四態一分零分之一／4KY0分之。

> 作為《電磁學（一）》的最終壓軸，本集用近 90 分鐘完整剖析求解靜電學問題的**第七種方法——虛像法（method of images）**：開篇一語道破虛像法的核心奧秘——**Poisson／Laplace 方程定解唯一性定理完全不管求解區域 $\Omega$ 以外發生的事**，因此我們得以在虛擬全空間問題的 $\Omega$ **之外**自由擺放虛電荷「湊出」$\partial\Omega$ 邊界條件，再由唯一性定理保證 $\Omega$ 內的解嚴格正確；隨後一口氣演練**五大經典例題**——① 無限大接地平面導體（含感應面電荷、吸引靜電力、與「**勢能須乘 $\frac{1}{2}$**」之對稱與準靜態做功雙重驗證）、② 垂直相交兩半無限接地平面（$90^\circ$，3 顆虛像）、③ $60^\circ$ 兩半無限接地平面（5 顆虛像與 $47^\circ$ 思考題）、④ 兩平行接地導體板（無窮多輪次虛像序列）、⑤ 接地導體球（Griffiths Ex. 3.2，以「$1$ 與 $\cos\theta$ 線性獨立」精確解出 $d_2 = R^2/d_1$ 與 $-\tilde{q} = -\left(R/d_1\right)q$）；最後統整靜電學**全部八種求解方法**（含複變解析函數法）並客觀點評虛像法的優勢與極限。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 虛像法的理論基石與核心奧秘](#1-虛像法的理論基石與核心奧秘)
- [2. 例題一：無限大接地導體平面旁的點電荷（Griffiths §3.2.1–3.2.3）](#2-例題一無限大接地導體平面旁的點電荷griffiths-321323)
  - [2.1 虛擬配置、靜電勢、靜電場與感應面電荷密度](#21-虛擬配置靜電勢靜電場與感應面電荷密度)
  - [2.2 靜電力與靜電勢能的 $\frac{1}{2}$ 陷阱（對稱論證＋準靜態做功驗證）](#22-靜電力與靜電勢能的-frac12-陷阱對稱論證準靜態做功驗證)
- [3. 例題二與例題三：兩相交半無限接地導體平面（$90^\circ$ 與 $60^\circ$）](#3-例題二與例題三兩相交半無限接地導體平面90circ-與-60circ)
- [4. 例題四：兩平行接地導體板之間的點電荷（無窮多輪虛像）](#4-例題四兩平行接地導體板之間的點電荷無窮多輪虛像)
- [5. 例題五：接地導體球外的點電荷（Griffiths Example 3.2）](#5-例題五接地導體球外的點電荷griffiths-example-32)
- [6. 虛像法的優缺點、思考題與靜電學八大方法總結](#6-虛像法的優缺點思考題與靜電學八大方法總結)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 虛像法原理與核心奧秘：唯一性定理完全不管 $\Omega$ 之外 | [▶ 00:00](https://youtu.be/JoxpROLIl-o?t=0) | §3.2.1（pp. 124–125） |
| 例題一：無限大接地平面導體（$V,\vec{E},\sigma,Q_{\text{ind}},\vec{F}$ 與 $U$ 的 $\frac{1}{2}$ 雙驗證） | [▶ 12:46](https://youtu.be/JoxpROLIl-o?t=766) | §3.2.1–3.2.3（pp. 124–127） |
| 例題二（$90^\circ$ 兩半平面，3 虛像）與例題三（$60^\circ$ 兩半平面，5 虛像＋$47^\circ$ 習題） | [▶ 40:48](https://youtu.be/JoxpROLIl-o?t=2448) | Problem 3.11（p. 130） |
| 例題四：兩平行接地導體板（無窮多輪次虛像，前三輪座標詳算） | [▶ 1:00:26](https://youtu.be/JoxpROLIl-o?t=3626) | —（經典多像問題） |
| 虛像法為何偏好接地導體、絕緣體與不接地思考題 | [▶ 1:14:30](https://youtu.be/JoxpROLIl-o?t=4470) | §3.2.4（p. 129） |
| 例題五：接地導體球（以 $1$ 與 $\cos\theta$ 線性獨立解兩條件式）與八大解法總結 | [▶ 1:17:38](https://youtu.be/JoxpROLIl-o?t=4658) | §3.2.4 Ex. 3.2（pp. 128–129） |

---

## 1. 虛像法的理論基石與核心奧秘

[▶ 00:00](https://youtu.be/JoxpROLIl-o?t=0)

- **背後的保護傘**：Poisson 方程（含特例 Laplace 方程）定解的**唯一性定理**（本集採自洽的 Dirichlet 邊界條件；Neumann 邊界條件下虛像法如何運作留作思考題）。有了唯一性定理護航，我們可以用「猜」與「湊」求解——只要湊出來的解滿足方程式與邊界條件，就一定是唯一正解！
- **關鍵奧秘（之前未特別點破的盲點）**（[▶ 04:20](https://youtu.be/JoxpROLIl-o?t=260)）：
  > **定解唯一性定理只管求解區域 $\Omega$ 內部及其邊界 $\partial\Omega$，完全不管 $\Omega$ 以外的空間發生什麼事！**
- **標準操作四步驟**（[▶ 06:28](https://youtu.be/JoxpROLIl-o?t=388)）：
  1. 明確界定真實問題的感興趣區域 $\Omega$、$\Omega$ 內的真實電荷分布 $\rho\left(\vec{r}\right)$，以及邊界 $\partial\Omega$ 上的 Dirichlet 邊界值。
  2. 在腦中（或紙上）構造一個**全空間的虛擬問題**：撤去導體，在 $\Omega$ 內保持與真實問題**完全相同**的 $\rho\left(\vec{r}\right)$。
  3. 在 **$\Omega$ 以外**的區域自由擺放若干**虛電荷／虛像（image charges）**，設法使「真實電荷＋虛像」共同產生的總靜電勢 $V_{\text{虛擬}}\left(\vec{r}\right)$ 在 $\partial\Omega$ 上處處等於真實問題的邊界值。
  4. **唯一性定理保證**：在區域 **$\Omega$ 內部**，$V_{\text{真實}}\left(\vec{r}\right) \equiv V_{\text{虛擬}}\left(\vec{r}\right)$！（切記：在 $\Omega$ 之外**毫無保證**！）

---

## 2. 例題一：無限大接地導體平面旁的點電荷（Griffiths §3.2.1–3.2.3）

[▶ 12:46](https://youtu.be/JoxpROLIl-o?t=766)

### 2.1 虛擬配置、靜電勢、靜電場與感應面電荷密度

- **真實問題與座標選擇**：
  取無限延伸接地導體平面為 $xy$ 平面（$z = 0$），$+z$ 軸指向點電荷 $q$ 一側。因沿 $xy$ 平面平移不變，不失一般性令 $q$ 位於 $\left(0, 0, d\right)$（$d > 0$）。
  - 感興趣區域：上半空間 $\Omega = \left\{z > 0\right\}$；邊界 $\partial\Omega$ 包含 $xy$ 平面（接地故 $V = 0$）與上半球無窮遠處（$V \to 0$）。
  - $\Omega$ 之外（可做文章區域）：下半空間 $z < 0$。
  - **為何不用先前方法？**（[▶ 18:32](https://youtu.be/JoxpROLIl-o?t=1112)）：感應面電荷分布事先未知，故不能直接套庫侖積分；$\Omega$ 內有源 $\rho\left(\vec{r}\right) = q\,\delta^3\left(\vec{r} - d\vec{e}_z\right)$ 屬 Poisson 方程而非 Laplace 方程，故分離變數法不適用；格林函數法（物數二）雖可行但較繁瑣——**虛像法最俐落**！

- **擺放虛像與求解 $V, \vec{E}$**（[▶ 25:52](https://youtu.be/JoxpROLIl-o?t=1552)）：
  在下半空間對稱點 $\left(0, 0, -d\right)$ 擺放一顆虛像 $-q$，立即滿足 $z = 0$ 處 $V = 0$ 與上半空間無窮遠 $V \to 0$！由唯一性定理得真實解（**僅適用 $z \ge 0$**）：
  $$
  V\left(x, y, z\right) = \frac{q}{4\pi\epsilon_0}\left[\frac{1}{\sqrt{x^2 + y^2 + \left(z - d\right)^2}} - \frac{1}{\sqrt{x^2 + y^2 + \left(z + d\right)^2}}\right] \qquad \left(z \ge 0\right)
  $$
  取負梯度即得靜電場 $\vec{E} = -\nabla V$（自洽檢驗：代入 $z = 0$ 得 $E_x = E_y = 0$，表面電場嚴格垂直導體面）。

- **感應面電荷密度 $\sigma\left(x, y\right)$ 與總感應電量**（[▶ 29:29](https://youtu.be/JoxpROLIl-o?t=1769)）：
  把真實平面導體視為具極薄厚度（$z = 0^-$ 為導體內部，$\vec{E} = \vec{0}$），由法向連接條件：
  $$
  \sigma\left(x, y\right) = \epsilon_0 E_z\left(x, y, 0^+\right) = -\epsilon_0\left.\frac{\partial V}{\partial z}\right|_{z=0} = -\frac{q d}{2\pi\left(x^2 + y^2 + d^2\right)^{3/2}}
  $$
  （與 $q$ 異號，合理！）轉為平面極座標積分即得總感應電荷量 $Q_{\text{ind}} = \iint_{\mathbb{R}^2}\sigma\,dx\,dy = -q$。
  - **指定習題**（[▶ 33:36](https://youtu.be/JoxpROLIl-o?t=2016)）：課本第三章第 38 題（以另一種思路計算 $\sigma\left(x, y\right)$）。

### 2.2 靜電力與靜電勢能的 $\frac{1}{2}$ 陷阱（對稱論證＋準靜態做功驗證）

[▶ 34:06](https://youtu.be/JoxpROLIl-o?t=2046)

- **感應電荷對 $q$ 的靜電吸引力**：因點電荷位在 $\Omega$ 內，直接套用虛擬兩電荷模型即得：
  $$
  \vec{F} = -\frac{q^2}{4\pi\epsilon_0\left(2d\right)^2}\vec{e}_z = -\frac{q^2}{16\pi\epsilon_0 d^2}\vec{e}_z
  $$
- **經典致命陷阱：靜電勢能 $U$ 絕不是 $-\dfrac{q^2}{8\pi\epsilon_0 d}$！**（[▶ 34:37](https://youtu.be/JoxpROLIl-o?t=2077)）：
  - 若直接抄虛擬兩點電荷的勢能公式 $-\dfrac{q^2}{4\pi\epsilon_0\left(2d\right)} = -\dfrac{q^2}{8\pi\epsilon_0 d}$，就錯了！因為虛擬問題的靜電場能量 $\frac{\epsilon_0}{2}\iiint \left|\vec{E}\right|^2 d^3r$ 遍布**上下兩個半空間**，而真實問題的下半空間（導體內）$\vec{E} = \vec{0}$、能量為零！
  - **方法一（鏡射對稱）**：虛擬問題對 $xy$ 平面完全鏡射對稱，上下兩半空間場能量各佔一半，故真實勢能為虛擬勢能的 $\frac{1}{2}$：
    $$
    U = \frac{1}{2}\left(-\frac{q^2}{8\pi\epsilon_0 d}\right) = -\frac{q^2}{16\pi\epsilon_0 d}
    $$
  - **方法二（規矩準靜態外力做功驗證）**（[▶ 36:40](https://youtu.be/JoxpROLIl-o?t=2200)）：
    讓外力 $\vec{F}_{\text{ext}} = -\vec{F} = +\dfrac{q^2}{16\pi\epsilon_0 z^2}\vec{e}_z$ 將 $q$ 沿 $z$ 軸由 $+\infty$ 無限緩慢推至 $z = d$（$\Delta K = 0$）。注意 $d\vec{r} = dz\,\vec{e}_z$ **切勿多添負號**（因積分上下限由 $+\infty$ 到 $d$，$dz$ 本身為負）：
    $$
    U = W_{\text{ext}} = \int_{\infty}^{d} \frac{q^2}{16\pi\epsilon_0 z^2}\,dz = \left[-\frac{q^2}{16\pi\epsilon_0 z}\right]_{\infty}^{d} = -\frac{q^2}{16\pi\epsilon_0 d}
    $$
    與對稱論證結果精確一致！

---

## 3. 例題二與例題三：兩相交半無限接地導體平面（$90^\circ$ 與 $60^\circ$）

[▶ 40:48](https://youtu.be/JoxpROLIl-o?t=2448)

### 例題二：夾角 $90^\circ$（Griffiths Problem 3.11）

- **設定**：兩半無限接地導體面構成第一象限 $\Omega = \left\{x > 0,\ y > 0,\ z \in \mathbb{R}\right\}$（$\partial\Omega$ 含兩導體半平面與無窮遠四分之一圓弧，皆 $V = 0$）。由 $z$ 平移不變令 $q$ 位於 $\left(x_0, y_0, 0\right)$。
- **兩輪湊齊 3 顆虛像**（在第二、三、四象限做文章，[▶ 48:36](https://youtu.be/JoxpROLIl-o?t=2916)）：
  - **第一輪**：分別對 $x$ 軸、$y$ 軸鏡射擺放 $-q$ 於 $\left(x_0, -y_0, 0\right)$ 與 $\left(-x_0, y_0, 0\right)$；但各自破壞另一平面的 $V = 0$。
  - **第二輪**：為同時修正兩面，在第三象限 $\left(-x_0, -y_0, 0\right)$ 擺放**單一顆 $+q$**，對稱性使兩半平面瞬間同時歸零！大功告成（共 3 顆虛像）。

### 例題三：夾角 $60^\circ$（$q$ 位於角平分線 $30^\circ$ 處）

[▶ 52:16](https://youtu.be/JoxpROLIl-o?t=3136)

- **設定**：以圓柱座標表示 $\Omega = \left\{s > 0,\ 0^\circ < \phi < 60^\circ,\ z \in \mathbb{R}\right\}$，可做文章區為其餘 $300^\circ$；將 $q$ 放在角平分線 $\phi = 30^\circ$ 上（角度設計對稱易算）。
- **三輪湊齊 5 顆虛像**（將 $360^\circ$ 均分六等分，每區 $60^\circ$，半徑同為 $s_0$）：
  - **第一輪**：兩顆 $-q$（分別在 $\phi = +90^\circ$ 即 $+y$ 軸與 $\phi = -30^\circ$）。
  - **第二輪**：兩顆 $+q$（分別在 $\phi = +150^\circ$ 與 $\phi = -90^\circ$）。
  - **第三輪**：單一顆 $-q$（在 $\phi = 210^\circ$，恰與 $q$ 過原點對稱），同時修好兩個導體面！大功告成（共 5 顆虛像）。
- **課後習題（醜陋角度考驗）**（[▶ 59:25](https://youtu.be/JoxpROLIl-o?t=3565)）：
  > 若兩接地半平面夾角改為 **$47^\circ$**，且 $q$ 不在角平分線上（距一邊 $19^\circ$、距另一邊 $28^\circ$），虛像法是否還能解？需要走幾輪？會不會沒完沒了？
  - 以下**不是逐字稿內容**，是依鏡像反射幾何推論的：
    唯有夾角滿足 $\alpha = \pi/n$（$n \in \mathbb{Z}^+$，即 $180^\circ, 90^\circ, 60^\circ, 45^\circ, \dots$）時，反射序列才會閉合且全數落在 $\Omega$ 之外（共 $2n - 1$ 顆虛像）；當 $\alpha = 47^\circ$（$180^\circ / 47^\circ$ 非整數）時，不斷鏡射出的虛像終將**掉進真實區域 $\Omega$ 內部**，從而改變 $\Omega$ 內的電荷源 $\rho$、破壞唯一性前提，故基本虛像法無法求解！

---

## 4. 例題四：兩平行接地導體板之間的點電荷（無窮多輪虛像）

[▶ 1:00:26](https://youtu.be/JoxpROLIl-o?t=3626)

- **設定**：兩無限大平行接地導體板位於 $x = 0$（左板）與 $x = D$（右板），感興趣區域 $\Omega = \left\{0 < x < D,\ y, z \in \mathbb{R}\right\}$，邊界 $\partial\Omega = \left\{x=0\right\} \cup \left\{x=D\right\} \cup \left\{y, z \to \pm\infty\right\}$。點電荷 $q$ 位於 $\left(d, 0, 0\right)$（$0 < d < D$）。
- **無窮多輪修正（前 3 輪詳表）**（[▶ 1:04:34](https://youtu.be/JoxpROLIl-o?t=3874)）：
  每輪左側新像對 $x=0$ 鏡射消除前輪右側像、右側新像對 $x=D$ 鏡射消除前輪左側像，正負交替永無止盡：

| 輪次 | 左側虛像（$x < 0$） | 右側虛像（$x > D$） |
|---|---|---|
| 第 1 輪（抵消原 $q$） | 左 1：$-q$ 於 $x = -d$ | 右 1：$-q$ 於 $x = 2D - d$ |
| 第 2 輪（抵消第 1 輪） | 左 2：$+q$ 於 $x = -\left(2D - d\right)$ | 右 2：$+q$ 於 $x = 2D + d$ |
| 第 3 輪（抵消第 2 輪） | 左 3：$-q$ 於 $x = -\left(2D + d\right)$ | 右 3：$-q$ 於 $x = 4D - d$ |
| 第 $4, 5, \dots$ 輪 | 電量正負交錯，座標依規律展開成無窮級數 | 同左 |

- 講者將找出左右兩列無窮虛像座標通項的規律留給同學練習；以下**不是逐字稿內容**，是依前三輪歸納推論的：
  對正整數 $k = 1, 2, 3, \dots$，奇數輪（帶電 $-q$）位於 $x_{L,2k-1} = -2\left(k-1\right)D - d$ 與 $x_{R,2k-1} = 2kD - d$；偶數輪（帶電 $+q$）位於 $x_{L,2k} = -2kD + d$ 與 $x_{R,2k} = 2kD + d$。

---

## 5. 例題五：接地導體球外的點電荷（Griffiths Example 3.2）

[▶ 1:17:38](https://youtu.be/JoxpROLIl-o?t=4658)

- **設定**：半徑為 $R$ 的接地導體球置於原點，外部 $+z$ 軸上距離球心 $d_1$（$d_1 > R$）處放置點電荷 $q$。
  - 感興趣區域：球外 $\Omega = \left\{r > R\right\}$；邊界 $\partial\Omega$ 為球面 $r = R$（$V = 0$）與無窮遠球面（$V \to 0$）。
  - 可做文章區：球體內部 $r < R$。
- **對稱性與自由度分析**（[▶ 1:20:12](https://youtu.be/JoxpROLIl-o?t=4812)）：
  - 由繞 $z$ 軸對稱性，單一虛像必位於球內的 $+z$ 軸上，設其位置為 $z = d_2$（$0 < d_2 < R$）、電量記為 $-\tilde{q}$（預先提出負號）。
  - 憑後見之明，邊界條件會給出**兩個**條件式，故正好需要 $\left(\tilde{q}, d_2\right)$ 這**兩個可調參數**！
- **由餘弦定理與「$1$、$\cos\theta$ 線性獨立」解出兩參數**（[▶ 1:22:15](https://youtu.be/JoxpROLIl-o?t=4935)）：
  1. 在球面 $r = R$ 上任意極角 $\theta \in \left[0, \pi\right]$ 處，要求 $V = 0$：
     $$
     \frac{q}{4\pi\epsilon_0\sqrt{R^2 + d_1^2 - 2R d_1\cos\theta}} - \frac{\tilde{q}}{4\pi\epsilon_0\sqrt{R^2 + d_2^2 - 2R d_2\cos\theta}} = 0
     $$
  2. 移項、消去 $1/\left(4\pi\epsilon_0\right)$ 並**兩側平方**（**警告**：平方會引入**增根**，解完須選取使 $-\tilde{q}$ 與 $q$ 異號的根！），交叉相乘後移至同側整理：
     $$
     \left[q^2\left(R^2 + d_2^2\right) - \tilde{q}^2\left(R^2 + d_1^2\right)\right]\cdot 1 + 2R\left(\tilde{q}^2 d_1 - q^2 d_2\right)\cos\theta = 0 \qquad \forall\theta \in \left[0, \pi\right]
     $$
  3. 呼應第 45 集函數線性獨立概念：常數函數 $1$ 與函數 $\cos\theta$ 在 $\left[0, \pi\right]$ 上**線性獨立**，欲使上式對所有 $\theta$ 恆成立，兩係數必分別為零：
     $$
     \begin{cases}
     \tilde{q}^2 d_1 - q^2 d_2 = 0 \\
     q^2\left(R^2 + d_2^2\right) - \tilde{q}^2\left(R^2 + d_1^2\right) = 0
     \end{cases}
     $$
  4. 聯立求解（剔除落在球外的平凡根 $d_2 = d_1$，保留球內根 $d_2 < R$），得著名結果（Griffiths Eqs. 3.15–3.16）：
     $$
     d_2 = \frac{R^2}{d_1}, \qquad -\tilde{q} = -\frac{R}{d_1}\,q
     $$

---

## 6. 虛像法的優缺點、思考題與靜電學八大方法總結

[▶ 1:14:30](https://youtu.be/JoxpROLIl-o?t=4470)、[▶ 1:25:54](https://youtu.be/JoxpROLIl-o?t=5154)

- **為何前五個例題全是「接地導體」？**
  - 接地導體邊界 $V = 0$ 極易用鏡像湊出；若邊界改為**絕緣介質（電介質）**（下學期《電磁學（二）》第四章起正式討論），介質雖會極化但邊界並非等勢面，虛像法往往極難甚至根本湊不出來！
- **課後思考題（不接地的電中性導體）**（[▶ 1:16:35](https://youtu.be/JoxpROLIl-o?t=4595)）：
  > 若將例題一至四（特別是例題一無限大平面導體）改為**原先電中性、但不接地**的導體，再於上方放一點電荷 $q$，物理與解答會發生什麼變化？（對有限球體則對應課本 Problem 3.9，需在球心補放第二顆虛像 $+ \frac{R}{d_1}q$ 維持球總電量為 $0$。）
- **《電磁學（一）》靜電學八大求解方法總盤點**（[▶ 1:25:54](https://youtu.be/JoxpROLIl-o?t=5154)）：
  - **方法一至六**：第二、三章介紹的靜電學理論基礎六種表述（庫侖場積分、電勢積分、高斯／旋度方程、Poisson／Laplace 方程與分離變數法等）。
  - **方法七**：**虛像法（method of images）**（本集）——成敗全看「湊」這一步方不方便。
  - **方法八**：**複變解析函數法（complex analysis / conformal mapping）**——專解二維靜電學問題，參見 Erwin Kreyszig, *Advanced Engineering Mathematics* 第 17 章（講者註明《物理數學三》僅講至第 16 章中段，鼓勵同學自修）。
  - **總結**：沒有任何一種方法是萬能的，每種方法各有其得心應手的適用題型。

---

## 7. 一頁速查表

| 例題 | 區域 $\Omega$ | 虛像配置（全在 $\Omega$ 之外） | 關鍵結果 / 提醒 |
|---|---|---|---|
| 例一：無限接地平面 | $z > 0$ | $-q$ 於 $\left(0, 0, -d\right)$ | $\sigma = -\frac{qd}{2\pi\left(x^2+y^2+d^2\right)^{3/2}}$，$Q_{\text{ind}} = -q$，$U = -\frac{q^2}{16\pi\epsilon_0 d}$（須乘 $\frac{1}{2}$！） |
| 例二：$90^\circ$ 兩接地半平面 | $x>0, y>0$ | 3 顆：$-q\left(x_0,-y_0\right)$、$-q\left(-x_0,y_0\right)$、$+q\left(-x_0,-y_0\right)$ | 2 輪完成 |
| 例三：$60^\circ$ 兩接地半平面 | $0^\circ < \phi < 60^\circ$ | 5 顆交替正負電荷，均布於圓周 $60^\circ$ 間隔 | 3 輪完成；$47^\circ$ 無法閉合 |
| 例四：兩平行接地板 | $0 < x < D$ | 左右兩側無窮多輪正負交替虛像 | 左 1: $-d$，右 1: $2D-d$，左 2: $-\left(2D-d\right)$，右 2: $2D+d$… |
| 例五：接地導體球 | $r > R$ | 單顆 $-\tilde{q} = -\dfrac{R}{d_1}q$ 於 $d_2 = \dfrac{R^2}{d_1}$（球內 $+z$ 軸） | 由 $1$ 與 $\cos\theta$ 線性獨立解出兩式；平方須留意增根 |

---

## 8. 與後續集數的連結

- **《電磁學（一）》全 49 集圓滿收官**：至此完成向量微積分工具、電磁學總覽、真空靜電學基礎、導體、Poisson／Laplace 方程分離變數法、多極展開與虛像法（對應 Griffiths 第 1–3 章）。
- **《電磁學（二）》啟航（第 50 集起）**：下一集正式邁入 Griffiths 第四章《物質中的電場》——從**絕緣介質的極化（polarization）**、電偶極在外場中的受力與力矩，一路推向束縛電荷與電位移場 $\vec{D}$！
